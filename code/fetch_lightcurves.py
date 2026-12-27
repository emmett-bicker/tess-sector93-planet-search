#!/usr/bin/env python3
"""Download the public TESS light curves of one or more stars and store them compactly.

    python code/fetch_lightcurves.py 279511283 38515255

Source: MIT Quick-Look Pipeline (QLP) light curves in NASA/MAST's public bucket, no account needed.
https://archive.stsci.edu/hlsp/qlp   https://doi.org/10.17909/t9-r086-e880
Each sector is averaged into 10-minute bins (good-quality points only) and written to
data/lightcurves/<TIC>.npz with arrays time (BTJD), flux (median 1 per sector) and sector.
Stars that are already stored are skipped; use --again to fetch them anew.
"""
import argparse
import http.client
import io
import threading
import time as clock
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from astropy.io import fits

warnings.filterwarnings("ignore")
OUT = Path(__file__).resolve().parent.parent / "data" / "lightcurves"
HOST = "stpubdata.s3.amazonaws.com"
LAST_SECTOR = 104
BIN = 10.0 / 1440.0
TRIES = 7                      # waits 1, 2, 4, 8, 16, 32 s in between: survives a minute without network
_local = threading.local()     # one kept-open connection per thread


def path_of(tic, sector):
    t = f"{tic:016d}"
    return (f"/mast/hlsp/qlp/s{sector:04d}/{t[0:4]}/{t[4:8]}/{t[8:12]}/{t[12:16]}/"
            f"hlsp_qlp_tess_ffi_s{sector:04d}-{t}_tess_v01_llc.fits")


def download(path):
    """Bytes of a file, or None if the server says it does not exist."""
    for attempt in range(TRIES):
        try:
            if getattr(_local, "conn", None) is None:
                _local.conn = http.client.HTTPSConnection(HOST, timeout=30)
            _local.conn.request("GET", path)
            r = _local.conn.getresponse()
            body = r.read()
            if r.status == 200:
                return body
            if r.status in (403, 404):        # this star was not observed in this sector
                return None
        except (OSError, http.client.HTTPException):
            pass
        if getattr(_local, "conn", None) is not None:
            _local.conn.close()
        _local.conn = None
        if attempt < TRIES - 1:
            clock.sleep(2 ** attempt)
    raise RuntimeError(f"download failed {TRIES} times: {path}")


def one_sector(job):
    tic, sector = job
    raw = download(path_of(tic, sector))
    if raw is None:
        return None
    with fits.open(io.BytesIO(raw), memmap=False) as h:
        d = h[1].data
        names = d.columns.names
        column = "KSPSAP_FLUX" if "KSPSAP_FLUX" in names else "DET_FLUX"
        time = np.asarray(d["TIME"], float)
        flux = np.asarray(d[column], float)
        good = (np.asarray(d["QUALITY"]) == 0) & np.isfinite(time) & np.isfinite(flux)
    time, flux = time[good], flux[good]
    if time.size < 100:
        return None
    flux = flux / np.median(flux)
    k = np.floor(time / BIN).astype(np.int64)
    k -= k.min()
    n = np.bincount(k)
    keep = n > 0
    t = np.bincount(k, time)[keep] / n[keep]
    f = np.bincount(k, flux)[keep] / n[keep]
    return sector, t, f


def fetch(tic, out, pool):
    parts = [p for p in pool.map(one_sector, [(tic, s) for s in range(1, LAST_SECTOR + 1)]) if p]
    if not parts:
        return None, []
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{tic}.npz"
    part = out / f"{tic}.part"
    with open(part, "wb") as fh:              # write aside, then rename: never leaves half a file
        np.savez_compressed(
            fh,
            time=np.concatenate([p[1] for p in parts]),
            flux=np.concatenate([p[2] for p in parts]).astype(np.float32),
            sector=np.concatenate([np.full(p[1].size, p[0], np.int16) for p in parts]),
        )
    part.replace(path)
    return path, [p[0] for p in parts]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tic", type=int, nargs="+")
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--again", action="store_true")
    a = ap.parse_args()
    with ThreadPoolExecutor(a.workers) as pool:
        for tic in a.tic:
            if (a.out / f"{tic}.npz").exists() and not a.again:
                print(f"TIC {tic}: already stored", flush=True)
                continue
            path, sectors = fetch(tic, a.out, pool)
            if path is None:
                print(f"TIC {tic}: no QLP light curve (faint, or only seen as a neighbour of another star)", flush=True)
            else:
                print(f"TIC {tic}: {len(sectors)} sectors, {path.stat().st_size / 1e6:.2f} MB -> {path.name}", flush=True)
