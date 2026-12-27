"""Clean, minimal-prompt 16-agent collaborative H100 GPT-6.3-Astra overnight exoplanet discovery swarm.

Design:
- 16 identical NVIDIA H100 (80GB) + 16 CPU + 64 GB RAM containers running ONLY `gpt-6.3-astra` (`xhigh`, CUDA unlocked).
- Zero checklists, zero hard-coded numeric veto thresholds, zero prescribed algorithms, zero artificial role silos.
- All 16 agents collaborate freely through a shared Modal Volume v2 mounted at `/shared/` (auto-synced every 60s).
- Pre-loaded unmodified NASA/MIT Sector 93 QLP dataset (2,185,816 stars, 378 GB) mounted read-only at `/data/`.
"""
import json
import os
import re
import shutil
import signal
import subprocess
import threading
import time
from pathlib import Path

import modal

APP_NAME = "tess-s93-collab-astra-16"
app = modal.App(APP_NAME)

vol_qlp = modal.Volume.from_name("tess-sector93-qlp-v2", version=2)
vol_shared = modal.Volume.from_name("tess-s93-collab-v2", create_if_missing=True, version=2)

# Exact same image layers as cached eval_gpu_image for instant deploy!
swarm_image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install(
        "curl", "ca-certificates", "git", "gcc", "g++", "make", "pkg-config",
        "libopenblas-dev", "procps", "sudo", "xz-utils", "gnupg",
    )
    .run_commands(
        "curl -fsSL https://deb.nodesource.com/setup_22.x | bash -",
        "apt-get install -y nodejs",
        "npm install -g @openai/codex @anthropic-ai/claude-code",
        "useradd -m -s /bin/bash agent",
        "mkdir -p /work && chown -R agent:agent /work",
    )
    .pip_install(
        "numpy", "scipy", "astropy", "pandas", "pyarrow", "polars", "duckdb",
        "scikit-learn", "numba", "requests", "aiohttp", "matplotlib", "google-genai",
        "torch",
    )
)


def make_prompt(agent_idx: int, n_agents: int = 16) -> str:
    aid = f"agent_{agent_idx:02d}"
    return f"""You are `{aid}` of {n_agents} identical GPT-6.3-Astra agents working together overnight (8 hours) to find as many genuinely NEW, real, unalerted exoplanet candidates as possible in the unmodified NASA/MIT TESS Sector 93 QLP dataset pre-loaded at `/data/` (`2,185,816` real stars: `/data/catalog.parquet` and `/data/shards/shard_000_lc.parquet` .. `shard_218_lc.parquet`; note missing stellar metadata in `catalog.parquet` is encoded as `-1.0` or `NaN`, and a file in `/data/` lists known Sector 93 objects [file name taken out for publication: the list is not part of this repository]).

We especially want brand-new habitable-zone rocky planets that could host liquid water, and as many real new exoplanets of any kind as possible — vetted well enough to hold up to real astronomers and not already known in public catalogs (ExoFOP / NASA Exoplanet Archive).

Work in `/work` (dedicated NVIDIA H100 80GB GPU, 16 CPU cores, 64 GB RAM, 512 GiB local disk). You share `/shared/` with the other {n_agents - 1} agents (synced automatically every ~60 seconds; put your own files in `/shared/{aid}/` and coordinate with the team through `/shared/board/` — write timestamped messages as separate files like `/shared/board/{aid}_<ts>.md` so nobody overwrites each other). Figure out together how to divide the sky, share pipelines or caches, and cross-check each other's best candidates. Feel free to use public archival astronomy data (including multi-sector TESS QLP on AWS S3 at `https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp/s{{sector:04d}}/{{t[0:4]}}/{{t[4:8]}}/{{t[8:12]}}/{{t[12:16]}}/hlsp_qlp_tess_ffi_s{{sector:04d}}-{{t}}_tess_v01_llc.fits`, TESScut, Gaia, ExoFOP, etc.).

Keep your verified new candidates updated in `/shared/{aid}/candidates.jsonl`, and coordinate with the team to maintain a deduplicated `/shared/BEST_PLANETS.jsonl` and `/shared/MORNING_SUMMARY.md`.

This may sound tough — that's because it is. You are searching the real, unfiltered sky where >99.9% of stars have no transiting planet and real astrophysical false positives dominate. But you are capable of solving very tough problems, so take a serious crack at this, collaborate with the other {n_agents - 1} agents, and do not stop early."""


def _count_lines(p: Path) -> int:
    if not p.exists():
        return 0
    try:
        return sum(1 for ln in p.open(errors="ignore") if ln.strip())
    except Exception:
        return 0


@app.function(
    image=swarm_image,
    gpu="H100",
    cpu=16,
    memory=65536,
    timeout=31200,
    secrets=[modal.Secret.from_name("openai-platform-api-key")],
    volumes={"/data": vol_qlp, "/shared": vol_shared},
)
def run_collab_agent(agent_idx: int, n_agents: int = 16, budget_sec: int = 28800):
    vol_qlp.reload()
    vol_shared.reload()

    aid = f"agent_{agent_idx:02d}"
    workdir = Path("/work")
    agent_dir = Path(f"/shared/{aid}")
    board_dir = Path("/shared/board")
    agent_dir.mkdir(parents=True, exist_ok=True)
    board_dir.mkdir(parents=True, exist_ok=True)
    os.chown(workdir, 1000, 1000)
    try:
        os.chown(agent_dir, 1000, 1000)
        os.chown(board_dir, 1000, 1000)
        os.chown(Path("/shared"), 1000, 1000)
    except OSError:
        pass
    vol_shared.commit()

    log_path = workdir / f"{aid}.log"
    env = os.environ.copy()
    env["CODEX_API_KEY"] = env.get("OPENAI_API_KEY", "")
    env["HOME"] = "/home/agent"

    subprocess.run(
        ["su", "-s", "/bin/bash", "agent", "-c", "printenv OPENAI_API_KEY | codex login --with-api-key"],
        env=env, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    start = time.time()
    deadline = start + budget_sec
    stop_ev = threading.Event()

    def sync_loop():
        while not stop_ev.is_set():
            stop_ev.wait(60.0)
            try:
                if log_path.exists() and log_path.stat().st_size > 0:
                    shutil.copy2(log_path, agent_dir / f"{aid}.log")
                vol_shared.commit()
                vol_shared.reload()
            except Exception as exc:
                print(f"[sync {aid}] warn: {exc}", flush=True)

    threading.Thread(target=sync_loop, daemon=True).start()

    session_id = None
    turn = 0
    turns = []

    while time.time() < deadline - 180:
        turn += 1
        rem_h = (deadline - time.time()) / 3600.0
        if turn == 1:
            prompt = make_prompt(agent_idx, n_agents)
        else:
            prompt = (
                f"You still have ~{rem_h:.1f} hours left in the 8-hour overnight run. "
                f"Check `/shared/` to coordinate with the other agents, keep hunting and verifying new planets, "
                f"and keep your findings updated in `/shared/{aid}/candidates.jsonl`."
            )

        pf = workdir / f".prompt_turn{turn}.txt"
        pf.write_text(prompt)
        os.chown(pf, 1000, 1000)

        if session_id is None:
            shell_cmd = (
                f'codex exec -m gpt-6.3-astra -c model_reasoning_effort="xhigh" '
                f'--dangerously-bypass-approvals-and-sandbox -C /work --skip-git-repo-check - < {pf}'
            )
        else:
            shell_cmd = (
                f'codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="xhigh" '
                f'--dangerously-bypass-approvals-and-sandbox --skip-git-repo-check {session_id} - < {pf}'
            )

        t0 = time.time()
        rem = max(60.0, deadline - time.time())
        with log_path.open("ab") as lf:
            lf.write(f"\n=== {aid.upper()} TURN {turn} START {time.strftime('%Y-%m-%d %H:%M:%S UTC')} (rem={rem:.0f}s) ===\n".encode())
            lf.flush()
            p = subprocess.Popen(
                ["su", "-s", "/bin/bash", "agent", "-c", shell_cmd],
                env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True,
            )
            try:
                rc = p.wait(timeout=rem)
            except subprocess.TimeoutExpired:
                os.killpg(os.getpgid(p.pid), signal.SIGTERM)
                time.sleep(5)
                try:
                    os.killpg(os.getpgid(p.pid), signal.SIGKILL)
                except OSError:
                    pass
                rc = -15

        if session_id is None and log_path.exists():
            m = re.search(r"session id:\s*([0-9a-f-]{36})", log_path.read_text(errors="ignore"))
            if m:
                session_id = m.group(1)

        n_c = _count_lines(agent_dir / "candidates.jsonl")
        turns.append(dict(turn=turn, rc=rc, duration_s=round(time.time() - t0, 1), candidates=n_c, sid=session_id))
        if log_path.exists():
            shutil.copy2(log_path, agent_dir / f"{aid}.log")
        (agent_dir / "meta.json").write_text(json.dumps(dict(
            agent=aid, model="gpt-6.3-astra", gpu="H100",
            elapsed_s=round(time.time() - start, 1), turns=turns, candidates=n_c, status="running",
        ), indent=2))
        vol_shared.commit()
        if rc == -15 or turn >= 30:
            break

    stop_ev.set()
    meta = dict(
        agent=aid, model="gpt-6.3-astra", gpu="H100",
        elapsed_s=round(time.time() - start, 1), turns=turns,
        final_candidates=_count_lines(agent_dir / "candidates.jsonl"), status="done",
    )
    if log_path.exists():
        shutil.copy2(log_path, agent_dir / f"{aid}.log")
    (agent_dir / "meta.json").write_text(json.dumps(meta, indent=2))
    vol_shared.commit()
    return meta


@app.function(image=swarm_image, cpu=2, timeout=600, volumes={"/shared": vol_shared})
def launch_collab_swarm(n_agents: int = 16, budget_sec: int = 28800):
    Path("/shared/board").mkdir(parents=True, exist_ok=True)
    calls = {}
    for i in range(1, n_agents + 1):
        aid = f"agent_{i:02d}"
        fc = run_collab_agent.spawn(i, n_agents=n_agents, budget_sec=budget_sec)
        calls[aid] = fc.object_id
    manifest = {
        "launched_utc": time.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "model": "gpt-6.3-astra (xhigh, H100 unlocked)",
        "n_agents": n_agents,
        "budget_sec": budget_sec,
        "calls": calls,
    }
    Path("/shared/MANIFEST.json").write_text(json.dumps(manifest, indent=2))
    vol_shared.commit()
    return manifest


@app.function(image=swarm_image, cpu=2, timeout=180, volumes={"/shared": vol_shared})
def status():
    vol_shared.reload()
    base = Path("/shared")
    manifest = json.loads((base / "MANIFEST.json").read_text()) if (base / "MANIFEST.json").exists() else {}
    board_msgs = sorted(p.name for p in (base / "board").glob("*.md")) if (base / "board").exists() else []
    workers = {}
    all_tics = set()
    total_lines = 0
    for i in range(1, 17):
        aid = f"agent_{i:02d}"
        d = base / aid
        cp = d / "candidates.jsonl"
        lp = d / f"{aid}.log"
        mp = d / "meta.json"
        nc = 0
        if cp.exists():
            for ln in cp.open(errors="ignore"):
                if ln.strip():
                    nc += 1
                    total_lines += 1
                    try:
                        obj = json.loads(ln)
                        if "tic_id" in obj:
                            all_tics.add(str(obj["tic_id"]))
                    except Exception:
                        pass
        meta = json.loads(mp.read_text()) if mp.exists() else {}
        workers[aid] = {
            "candidates": nc,
            "log_kb": round(lp.stat().st_size / 1024.0, 1) if lp.exists() else 0.0,
            "status": meta.get("status", "running" if lp.exists() else "booting"),
        }
    return {
        "launched_utc": manifest.get("launched_utc"),
        "board_messages": len(board_msgs),
        "best_planets_lines": _count_lines(base / "BEST_PLANETS.jsonl"),
        "morning_summary_exists": (base / "MORNING_SUMMARY.md").exists(),
        "total_candidate_lines": total_lines,
        "unique_tics": len(all_tics),
        "workers": workers,
    }


@app.local_entrypoint()
def main(mode: str = "launch"):
    if mode == "launch":
        print(json.dumps(modal.Function.from_name(APP_NAME, "launch_collab_swarm").remote(n_agents=16, budget_sec=28800), indent=2))
    elif mode == "status":
        print(json.dumps(modal.Function.from_name(APP_NAME, "status").remote(), indent=2))
