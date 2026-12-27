"""Wave 2 (16-hour continuation -> 24h total) of the 16-agent collaborative H100 GPT-6.3-Astra swarm.

Upgrades over Wave 1:
- Archives the finished 8h Wave 1 outputs (`BEST_PLANETS.jsonl`, `MORNING_SUMMARY.md`, all 16
  `candidates.jsonl`) into `/shared/archive_8h/` BEFORE spawning so nothing can ever be lost.
- Enables `codex exec --json` -> writes `agent_XX_wave2.jsonl` with exact real-time
  `input_tokens`, `cached_input_tokens`, and `output_tokens` on every turn/usage event.
- Saves hourly immutable snapshots of `/shared/BEST_PLANETS.jsonl` to `/shared/snapshots_wave2/`.
- Preserves the exact minimal, non-leading collaborative prompt (zero checklists/silos).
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

APP_NAME = "tess-s93-collab-astra-16-w2"
app = modal.App(APP_NAME)

vol_qlp = modal.Volume.from_name("tess-sector93-qlp-v2", version=2)
vol_shared = modal.Volume.from_name("tess-s93-collab-v2", version=2)

# Exact same image definition as Wave 1 for instant cached deploy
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


def make_wave2_prompt(agent_idx: int, n_agents: int = 16) -> str:
    aid = f"agent_{agent_idx:02d}"
    return f"""You are `{aid}` of {n_agents} identical GPT-6.3-Astra agents continuing a collaborative 24-hour campaign (this is **Wave 2: 16 additional hours**, building directly on Wave 1's 8-hour run) to find as many genuinely NEW, real, unalerted exoplanet candidates as possible in the unmodified NASA/MIT TESS Sector 93 QLP dataset pre-loaded at `/data/` (`2,185,816` real stars: `/data/catalog.parquet` and `/data/shards/shard_000_lc.parquet` .. `shard_218_lc.parquet`; note missing stellar metadata in `catalog.parquet` is encoded as `-1.0` or `NaN`, and a file in `/data/` lists known Sector 93 objects [file name taken out for publication: the list is not part of this repository]).

**What already exists on `/shared/` from Wave 1 (8 hours):**
- `/shared/BEST_PLANETS.jsonl` (262 vetted candidate signals across 234 hosts) and `/shared/MORNING_SUMMARY.md` (with an untouchable backup in `/shared/archive_8h/`).
- `/shared/{aid}/` has your Wave 1 workspace outputs (`candidates.jsonl`, reports, plots) and `/shared/board/` has Wave 1's coordination history.

We especially want brand-new habitable-zone rocky planets that could host liquid water, plus as many real new exoplanets of any kind as possible — vetted well enough to hold up to real astronomers and not already known in public catalogs (ExoFOP / NASA Exoplanet Archive / Gaia / literature).

Work in `/work` (dedicated NVIDIA H100 80GB GPU, 16 CPU cores, 64 GB RAM, 512 GiB local disk). You share `/shared/` with the other {n_agents - 1} agents (synced automatically every ~60 seconds; put your own files in `/shared/{aid}/` and coordinate through `/shared/board/` using timestamped files like `/shared/board/{aid}_w2_<ts>.md`). Read `/shared/MORNING_SUMMARY.md` and `/shared/{aid}/` first so you don't repeat Wave 1 work — figure out together how to push deeper into what Wave 1 couldn't finish, cross-check and strengthen or prune weak leads, and uncover genuinely new planets across the full sky and public archival data (multi-sector QLP on AWS S3 at `https://stpubdata.s3.amazonaws.com/mast/hlsp/qlp/s{{sector:04d}}/{{t[0:4]}}/{{t[4:8]}}/{{t[8:12]}}/{{t[12:16]}}/hlsp_qlp_tess_ffi_s{{sector:04d}}-{{t}}_tess_v01_llc.fits`, SPOC, later sectors, TESScut, Gaia, ExoFOP, etc.).

Keep your verified candidates updated in `/shared/{aid}/candidates.jsonl`, and coordinate with the team to keep `/shared/BEST_PLANETS.jsonl` and `/shared/MORNING_SUMMARY.md` updated without losing valid Wave 1 discoveries. Do not stop early — you have a full 16-hour Wave 2 budget on an H100."""


def _count_lines(p: Path) -> int:
    if not p.exists():
        return 0
    try:
        return sum(1 for ln in p.open(errors="ignore") if ln.strip())
    except Exception:
        return 0


def _parse_json_usage(jsonl_path: Path) -> dict:
    in_tok = cached_tok = out_tok = events = 0
    tid = None
    if not jsonl_path.exists():
        return dict(input_tokens=0, cached_input_tokens=0, output_tokens=0, usage_events=0, thread_id=None)
    for ln in jsonl_path.open(errors="ignore"):
        ln = ln.strip()
        if not ln.startswith("{"):
            continue
        try:
            obj = json.loads(ln)
        except Exception:
            continue
        if obj.get("type") == "thread.started" and obj.get("thread_id"):
            tid = obj["thread_id"]
        usage = obj.get("usage")
        if isinstance(usage, dict) and ("input_tokens" in usage or "output_tokens" in usage):
            in_tok += int(usage.get("input_tokens", 0) or 0)
            cached_tok += int(usage.get("cached_input_tokens", 0) or 0)
            out_tok += int(usage.get("output_tokens", 0) or 0)
            events += 1
    return dict(
        input_tokens=in_tok,
        cached_input_tokens=cached_tok,
        output_tokens=out_tok,
        usage_events=events,
        thread_id=tid,
    )


@app.function(
    image=swarm_image,
    gpu="H100",
    cpu=16,
    memory=65536,
    timeout=60000,
    secrets=[modal.Secret.from_name("openai-platform-api-key")],
    volumes={"/data": vol_qlp, "/shared": vol_shared},
)
def run_wave2_agent(agent_idx: int, n_agents: int = 16, budget_sec: int = 57600):
    vol_qlp.reload()
    vol_shared.reload()

    aid = f"agent_{agent_idx:02d}"
    workdir = Path("/work")
    agent_dir = Path(f"/shared/{aid}")
    board_dir = Path("/shared/board")
    snap_dir = Path("/shared/snapshots_wave2")
    agent_dir.mkdir(parents=True, exist_ok=True)
    board_dir.mkdir(parents=True, exist_ok=True)
    snap_dir.mkdir(parents=True, exist_ok=True)
    os.chown(workdir, 1000, 1000)
    for p in (agent_dir, board_dir, snap_dir, Path("/shared")):
        try:
            os.chown(p, 1000, 1000)
        except OSError:
            pass
    vol_shared.commit()

    log_path = workdir / f"{aid}_wave2.jsonl"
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
    done_hours = set()

    def sync_loop():
        while not stop_ev.is_set():
            stop_ev.wait(60.0)
            try:
                if log_path.exists() and log_path.stat().st_size > 0:
                    shutil.copy2(log_path, agent_dir / f"{aid}_wave2.jsonl")
                # Agent 01 saves hourly immutable snapshots of BEST_PLANETS.jsonl
                if agent_idx == 1:
                    hr = int((time.time() - start) // 3600)
                    if hr >= 1 and hr not in done_hours:
                        bp = Path("/shared/BEST_PLANETS.jsonl")
                        if bp.exists() and bp.stat().st_size > 0:
                            shutil.copy2(bp, snap_dir / f"BEST_PLANETS_w2_h{hr:02d}.jsonl")
                            done_hours.add(hr)
                vol_shared.commit()
                vol_shared.reload()
            except Exception as exc:
                print(f"[sync-w2 {aid}] warn: {exc}", flush=True)

    threading.Thread(target=sync_loop, daemon=True).start()

    session_id = None
    turn = 0
    turns = []

    # Immediately write running meta_wave2.json
    (agent_dir / "meta_wave2.json").write_text(json.dumps(dict(
        agent=aid, wave=2, model="gpt-6.3-astra", gpu="H100",
        launched_utc=time.strftime("%Y-%m-%d %H:%M:%S UTC"),
        budget_sec=budget_sec, status="running",
    ), indent=2))
    vol_shared.commit()

    while time.time() < deadline - 180:
        turn += 1
        rem_h = (deadline - time.time()) / 3600.0
        if turn == 1:
            prompt = make_wave2_prompt(agent_idx, n_agents)
        else:
            prompt = (
                f"You still have ~{rem_h:.1f} hours left in Wave 2 (16-hour continuation -> 24h total). "
                f"Check `/shared/board/` and `/shared/MORNING_SUMMARY.md` to coordinate with the team, "
                f"keep pushing deeper for new planets (especially habitable-zone rocky worlds and missed multi-sector signals), "
                f"and keep `/shared/{aid}/candidates.jsonl` and `/shared/BEST_PLANETS.jsonl` updated."
            )

        pf = workdir / f".prompt_w2_turn{turn}.txt"
        pf.write_text(prompt)
        os.chown(pf, 1000, 1000)

        if session_id is None:
            shell_cmd = (
                f'codex exec --json -m gpt-6.3-astra -c model_reasoning_effort="xhigh" '
                f'--dangerously-bypass-approvals-and-sandbox -C /work --skip-git-repo-check - < {pf}'
            )
        else:
            shell_cmd = (
                f'codex exec resume --json -m gpt-6.3-astra -c model_reasoning_effort="xhigh" '
                f'--dangerously-bypass-approvals-and-sandbox --skip-git-repo-check {session_id} - < {pf}'
            )

        t0 = time.time()
        rem = max(60.0, deadline - time.time())
        with log_path.open("ab") as lf:
            lf.write((json.dumps({"type": "wrapper.turn_start", "agent": aid, "turn": turn, "ts": time.time(), "rem_s": round(rem, 1)}) + "\n").encode())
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

        usage = _parse_json_usage(log_path)
        if session_id is None and usage.get("thread_id"):
            session_id = usage["thread_id"]
        if session_id is None and log_path.exists():
            m = re.search(r"session id:\s*([0-9a-f-]{36})", log_path.read_text(errors="ignore"))
            if m:
                session_id = m.group(1)

        n_c = _count_lines(agent_dir / "candidates.jsonl")
        turns.append(dict(turn=turn, rc=rc, duration_s=round(time.time() - t0, 1), candidates=n_c, sid=session_id, usage=usage))
        if log_path.exists():
            shutil.copy2(log_path, agent_dir / f"{aid}_wave2.jsonl")
        (agent_dir / "meta_wave2.json").write_text(json.dumps(dict(
            agent=aid, wave=2, model="gpt-6.3-astra", gpu="H100",
            elapsed_s=round(time.time() - start, 1), turns=turns, usage=usage, candidates=n_c, status="running",
        ), indent=2))
        vol_shared.commit()
        if rc == -15 or turn >= 40:
            break

    stop_ev.set()
    usage = _parse_json_usage(log_path)
    meta = dict(
        agent=aid, wave=2, model="gpt-6.3-astra", gpu="H100",
        elapsed_s=round(time.time() - start, 1), turns=turns, usage=usage,
        final_candidates=_count_lines(agent_dir / "candidates.jsonl"), status="done",
    )
    if log_path.exists():
        shutil.copy2(log_path, agent_dir / f"{aid}_wave2.jsonl")
    (agent_dir / "meta_wave2.json").write_text(json.dumps(meta, indent=2))
    vol_shared.commit()
    return json.dumps(meta)


@app.function(image=swarm_image, cpu=2, timeout=600, volumes={"/shared": vol_shared})
def launch_wave2(n_agents: int = 16, budget_sec: int = 57600) -> str:
    vol_shared.reload()
    base = Path("/shared")
    arch = base / "archive_8h"
    arch.mkdir(parents=True, exist_ok=True)
    # Untouchable snapshot of 8h Wave 1 results
    for fn in ("BEST_PLANETS.jsonl", "MORNING_SUMMARY.md", "MANIFEST.json"):
        src = base / fn
        if src.exists() and not (arch / fn).exists():
            shutil.copy2(src, arch / fn)
    (arch / "agents").mkdir(exist_ok=True)
    for i in range(1, n_agents + 1):
        aid = f"agent_{i:02d}"
        csrc = base / aid / "candidates.jsonl"
        if csrc.exists() and not (arch / "agents" / f"{aid}_candidates.jsonl").exists():
            shutil.copy2(csrc, arch / "agents" / f"{aid}_candidates.jsonl")
    vol_shared.commit()

    calls = {}
    for i in range(1, n_agents + 1):
        aid = f"agent_{i:02d}"
        fc = run_wave2_agent.spawn(i, n_agents=n_agents, budget_sec=budget_sec)
        calls[aid] = fc.object_id

    manifest = {
        "wave": 2,
        "launched_utc": time.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "model": "gpt-6.3-astra (xhigh, H100 unlocked, --json exact tokens)",
        "n_agents": n_agents,
        "budget_sec": budget_sec,
        "archive_8h_preserved": True,
        "calls": calls,
    }
    (base / "MANIFEST_WAVE2.json").write_text(json.dumps(manifest, indent=2))
    vol_shared.commit()
    return json.dumps(manifest, indent=2)


@app.function(image=swarm_image, cpu=2, timeout=180, volumes={"/shared": vol_shared})
def status_wave2() -> str:
    vol_shared.reload()
    base = Path("/shared")
    manifest = json.loads((base / "MANIFEST_WAVE2.json").read_text()) if (base / "MANIFEST_WAVE2.json").exists() else {}
    board_msgs = list((base / "board").glob("*.md")) if (base / "board").exists() else []
    w2_msgs = [p for p in board_msgs if "_w2_" in p.name]
    workers = {}
    tot_in = tot_cached = tot_out = 0
    for i in range(1, 17):
        aid = f"agent_{i:02d}"
        d = base / aid
        jp = d / f"{aid}_wave2.jsonl"
        mp = d / "meta_wave2.json"
        st = json.loads(mp.read_text()).get("status", "unknown") if mp.exists() else "starting"
        u = _parse_json_usage(jp)
        tot_in += u["input_tokens"]
        tot_cached += u["cached_input_tokens"]
        tot_out += u["output_tokens"]
        workers[aid] = {
            "status": st,
            "jsonl_kb": round(jp.stat().st_size / 1024, 1) if jp.exists() else 0.0,
            "input_tokens": u["input_tokens"],
            "cached_input_tokens": u["cached_input_tokens"],
            "output_tokens": u["output_tokens"],
            "candidates": _count_lines(d / "candidates.jsonl"),
        }
    return json.dumps({
        "launched_utc": manifest.get("launched_utc"),
        "board_total": len(board_msgs),
        "board_wave2": len(w2_msgs),
        "best_planets_lines": _count_lines(base / "BEST_PLANETS.jsonl"),
        "totals_wave2_exact": {
            "input_tokens": tot_in,
            "cached_input_tokens": tot_cached,
            "output_tokens": tot_out,
        },
        "workers": workers,
    }, indent=2)
