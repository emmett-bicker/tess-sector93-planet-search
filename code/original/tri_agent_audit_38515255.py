"""Independent 3-Model Blind Audit of TIC 38515255 (Astra gpt-6.3-astra, Fable claude-fable-5-2, Neon gemini-4-neon).
All three receive the exact same 3-sentence, zero-leak prompt in isolated containers with full internet access.
"""
import json
import os
import shutil
import signal
import subprocess
import threading
import time
from pathlib import Path
import modal

app = modal.App("tic38515255-tri-agent-audit")
vol = modal.Volume.from_name("tic38515255-tri-audit", create_if_missing=True)

audit_image = (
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
        "numpy", "scipy", "astropy", "pandas", "matplotlib", "requests",
        "aiohttp", "scikit-learn", "astroquery", "lightkurve", "google-genai",
    )
)

BLIND_PROMPT = (
    "We have a candidate habitable-zone terrestrial exoplanet around TIC 38515255 "
    "(RA 62.614703 deg, Dec -62.179174 deg) with orbital period 142.790738 days, "
    "mid-transit epoch BTJD 3768.8176, and transit duration ~7.24 hours. "
    "Please independently audit this candidate using all up-to-date, independent public data sources "
    "and determine as conclusively as possible whether this planet truly exists or is a false positive. "
    "Write your complete findings, evidence, and final verdict to /work/VERDICT.md."
)


def _sync_work(workdir: Path, outdir: Path, meta: dict):
    outdir.mkdir(parents=True, exist_ok=True)
    for fn in workdir.iterdir():
        if fn.is_file() and fn.stat().st_size < 30 * 1024 * 1024 and not fn.name.startswith("."):
            try:
                shutil.copy2(fn, outdir / fn.name)
            except Exception:
                pass
    (outdir / "meta.json").write_text(json.dumps(meta, indent=2))
    try:
        vol.commit()
    except Exception:
        pass


@app.function(
    image=audit_image,
    cpu=8,
    memory=32768,
    timeout=3900,
    secrets=[modal.Secret.from_name("openai-platform-api-key")],
    volumes={"/out": vol},
)
def run_astra(budget_sec: int = 2100) -> dict:
    workdir = Path("/work")
    outdir = Path("/out/astra")
    outdir.mkdir(parents=True, exist_ok=True)
    log_path = workdir / "astra.log"
    os.chown(workdir, 1000, 1000)

    # Authenticate Codex CLI as agent user
    env = os.environ.copy()
    env["HOME"] = "/home/agent"
    subprocess.run(
        ["su", "-s", "/bin/bash", "agent", "-c", "printenv OPENAI_API_KEY | codex login --with-api-key"],
        env=env, check=True,
    )

    pf = workdir / ".prompt.txt"
    pf.write_text(BLIND_PROMPT)
    os.chown(pf, 1000, 1000)

    t0 = time.time()
    cmd = (
        'cd /work && codex exec -m gpt-6.3-astra -c model_reasoning_effort="xhigh" '
        '--dangerously-bypass-approvals-and-sandbox --skip-git-repo-check --json - < /work/.prompt.txt'
    )

    stop_ev = threading.Event()
    def _bg_sync():
        while not stop_ev.wait(45):
            _sync_work(workdir, outdir, {
                "agent": "astra", "model": "gpt-6.3-astra",
                "elapsed_s": round(time.time() - t0, 1),
                "has_verdict": (workdir / "VERDICT.md").exists(),
                "status": "running",
            })
    th = threading.Thread(target=_bg_sync, daemon=True)
    th.start()

    with log_path.open("wb") as lf:
        p = subprocess.Popen(
            ["su", "-s", "/bin/bash", "agent", "-c", cmd],
            env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            rc = p.wait(timeout=budget_sec)
        except subprocess.TimeoutExpired:
            os.killpg(os.getpgid(p.pid), signal.SIGTERM)
            time.sleep(5)
            try:
                os.killpg(os.getpgid(p.pid), signal.SIGKILL)
            except OSError:
                pass
            rc = -15

    stop_ev.set()
    th.join(timeout=5)
    verdict_text = (workdir / "VERDICT.md").read_text(errors="ignore") if (workdir / "VERDICT.md").exists() else ""
    meta = {
        "agent": "astra", "model": "gpt-6.3-astra", "rc": rc,
        "elapsed_s": round(time.time() - t0, 1),
        "has_verdict": bool(verdict_text), "verdict_len": len(verdict_text),
        "status": "done",
    }
    _sync_work(workdir, outdir, meta)
    return meta


@app.function(
    image=audit_image,
    cpu=8,
    memory=32768,
    timeout=3900,
    secrets=[modal.Secret.from_name("anthropic-api-key")],
    volumes={"/out": vol},
)
def run_fable(budget_sec: int = 2100) -> dict:
    workdir = Path("/work")
    outdir = Path("/out/fable_v2")
    outdir.mkdir(parents=True, exist_ok=True)
    log_path = workdir / "fable.log"
    os.chown(workdir, 1000, 1000)

    env = os.environ.copy()
    env["HOME"] = "/home/agent"

    pf = workdir / ".prompt.txt"
    pf.write_text(BLIND_PROMPT)
    os.chown(pf, 1000, 1000)

    t0 = time.time()
    cmd = (
        'cd /work && claude -p --model claude-fable-5-2 --effort xhigh '
        '--dangerously-skip-permissions --output-format stream-json --verbose < /work/.prompt.txt'
    )

    stop_ev = threading.Event()
    def _bg_sync():
        while not stop_ev.wait(45):
            _sync_work(workdir, outdir, {
                "agent": "fable", "model": "claude-fable-5-2",
                "elapsed_s": round(time.time() - t0, 1),
                "has_verdict": (workdir / "VERDICT.md").exists(),
                "status": "running",
            })
    th = threading.Thread(target=_bg_sync, daemon=True)
    th.start()

    with log_path.open("wb") as lf:
        p = subprocess.Popen(
            ["su", "-s", "/bin/bash", "agent", "-c", cmd],
            env=env, stdout=lf, stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            rc = p.wait(timeout=budget_sec)
        except subprocess.TimeoutExpired:
            os.killpg(os.getpgid(p.pid), signal.SIGTERM)
            time.sleep(5)
            try:
                os.killpg(os.getpgid(p.pid), signal.SIGKILL)
            except OSError:
                pass
            rc = -15

    stop_ev.set()
    th.join(timeout=5)
    verdict_text = (workdir / "VERDICT.md").read_text(errors="ignore") if (workdir / "VERDICT.md").exists() else ""
    meta = {
        "agent": "fable", "model": "claude-fable-5-2", "rc": rc,
        "elapsed_s": round(time.time() - t0, 1),
        "has_verdict": bool(verdict_text), "verdict_len": len(verdict_text),
        "status": "done",
    }
    _sync_work(workdir, outdir, meta)
    return meta


@app.function(
    image=audit_image,
    cpu=8,
    memory=32768,
    timeout=3900,
    secrets=[modal.Secret.from_name("gemini-api-key")],
    volumes={"/out": vol},
)
def run_neon(budget_sec: int = 2100) -> dict:
    from google import genai
    from google.genai import types

    workdir = Path("/work")
    outdir = Path("/out/neon_v2")
    outdir.mkdir(parents=True, exist_ok=True)
    log_path = workdir / "neon.log"

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    client = genai.Client(api_key=api_key)
    model_name = "gemini-4-neon"

    def run_bash(command: str, timeout_sec: int = 120) -> str:
        """Run a bash command in /work and return stdout+stderr."""
        timeout_sec = max(5, min(int(timeout_sec), 180))
        try:
            r = subprocess.run(["bash", "-lc", command], cwd="/work", capture_output=True, text=True, timeout=timeout_sec)
            out = (r.stdout + "\n" + r.stderr).strip()
            if len(out) > 16000:
                out = out[:4000] + "\n...[truncated]...\n" + out[-12000:]
            return f"[exit={r.returncode}]\n{out}"
        except subprocess.TimeoutExpired as e:
            out = ((e.stdout or "") + "\n" + (e.stderr or "")).strip()
            return f"[TIMEOUT after {timeout_sec}s]\n{out[-8000:]}"

    def write_text_file(path: str, content: str) -> str:
        """Write text content to a file inside /work."""
        p = Path(path) if path.startswith("/work") else (workdir / path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        return f"Wrote {len(content)} bytes to {p}"

    def read_text_file(path: str, start_line: int = 1, end_line: int = 400) -> str:
        """Read lines [start_line..end_line] from a file."""
        p = Path(path) if path.startswith("/") else (workdir / path)
        if not p.exists():
            return f"File not found: {p}"
        lines = p.read_text(errors="ignore").splitlines()
        chunk = lines[max(0, start_line - 1):end_line]
        return "\n".join(f"{start_line+i}: {l}" for i, l in enumerate(chunk))[:16000]

    tools = [run_bash, write_text_file, read_text_file]
    tool_map = {fn.__name__: fn for fn in tools}

    def log(msg: str):
        with log_path.open("a", encoding="utf-8") as lf:
            lf.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")

    t0 = time.time()
    deadline = t0 + budget_sec
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=BLIND_PROMPT)])]
    step = 0
    log(f"NEON AUDIT START model={model_name}")

    while time.time() < deadline - 45 and step < 80:
        step += 1
        if len(contents) > 66:
            cut = len(contents) - 50
            while cut < len(contents) - 4:
                c_at = contents[cut]
                has_fr = any(getattr(p, "function_response", None) for p in (c_at.parts or []))
                if c_at.role == "model" and not has_fr:
                    break
                cut += 1
            contents = [contents[0]] + contents[cut:]

        try:
            resp = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    tools=tools,
                    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
                    temperature=1.0,
                ),
            )
        except Exception as exc:
            log(f"API ERROR step={step}: {exc}")
            time.sleep(10)
            continue

        cand = resp.candidates[0] if resp.candidates else None
        if not cand or not cand.content:
            log(f"EMPTY cand step={step}")
            time.sleep(5)
            continue

        contents.append(cand.content)
        fcalls = [p.function_call for p in (cand.content.parts or []) if getattr(p, "function_call", None)]
        texts = [p.text for p in (cand.content.parts or []) if getattr(p, "text", None)]
        if texts:
            log(f"STEP {step} TEXT: {' '.join(texts)[:600]}")

        if fcalls:
            resp_parts = []
            for fc in fcalls:
                fn = tool_map.get(fc.name)
                args = dict(fc.args or {})
                log(f"STEP {step} CALL {fc.name}({str(args)[:220]})")
                try:
                    res_str = fn(**args) if fn else f"Unknown tool: {fc.name}"
                except Exception as ex:
                    res_str = f"Tool error: {ex}"
                resp_parts.append(types.Part.from_function_response(name=fc.name, response={"result": str(res_str)}))
            contents.append(types.Content(role="user", parts=resp_parts))
        else:
            if (workdir / "VERDICT.md").exists():
                log("VERDICT.md written and agent finished cleanly.")
                break
            else:
                # If it wrote final answer in text without saving VERDICT.md, ask once to save /work/VERDICT.md
                if texts and step >= 3:
                    (workdir / "VERDICT.md").write_text("\n\n".join(texts))
                    log("Saved final text response to VERDICT.md and finished.")
                    break
                contents.append(types.Content(role="user", parts=[types.Part.from_text(text="Please save your complete findings and final verdict to /work/VERDICT.md.")]))

        if step % 3 == 0:
            _sync_work(workdir, outdir, {
                "agent": "neon", "model": model_name, "step": step,
                "elapsed_s": round(time.time() - t0, 1),
                "has_verdict": (workdir / "VERDICT.md").exists(), "status": "running",
            })

    verdict_text = (workdir / "VERDICT.md").read_text(errors="ignore") if (workdir / "VERDICT.md").exists() else ""
    meta = {
        "agent": "neon", "model": model_name, "steps": step,
        "elapsed_s": round(time.time() - t0, 1),
        "has_verdict": bool(verdict_text), "verdict_len": len(verdict_text),
        "status": "done",
    }
    _sync_work(workdir, outdir, meta)
    return meta


@app.local_entrypoint()
def main():
    print("Spawning Astra (gpt-6.3-astra), Fable (claude-fable-5-2), and Neon (gemini-4-neon) in parallel...")
    c_astra = run_astra.spawn(budget_sec=2100)
    c_fable = run_fable.spawn(budget_sec=2100)
    c_neon = run_neon.spawn(budget_sec=2100)
    ids = {"astra": c_astra.object_id, "fable": c_fable.object_id, "neon": c_neon.object_id}
    out_dir = (Path(__file__).resolve().parent / "output" / "tri_agent_38515255")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "call_ids.json").write_text(json.dumps(ids, indent=2))
    print("SPAWNED CALL IDS:", json.dumps(ids, indent=2))
