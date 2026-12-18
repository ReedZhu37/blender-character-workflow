"""Read-only preflight by default. --run allocates a new ignored working directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples/crimson"
SKILLS = ROOT / ".agents/skills"
HEAD_SHA = "31c4a33cc9086f3a6bfe0346b094acdd16d103e20e931491a1b428f3a9bf188f"

def check(path, digest):
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"Missing or changed input: {path}")

def inputs():
    lock = json.loads((ROOT / "skills.lock.json").read_text(encoding="utf-8"))
    manifest = json.loads((SAMPLE / "manifest.json").read_text(encoding="utf-8"))
    if len(lock) != 6 or len(manifest) != 61:
        raise SystemExit("Unexpected snapshot size")
    for name, item in lock.items():
        for path, digest in item["sha256"].items():
            check(SKILLS / name / path, digest)
    for path, item in manifest.items():
        check(SAMPLE / path, item["sha256"])
    print(f"Verified {len(lock)} skills / {len(manifest)} sample files", flush=True)

def locate_head():
    explicit = os.environ.get("CRIMSON_HEAD_TEMPLATE")
    options = [Path(explicit)] if explicit else [
        ROOT / ".local/Head_Base.blend",
        Path.home() / "Documents/Codex/2026-12-16/https-www-bilibili-com-video-bv1ipcgzjesh/outputs/Head_Base.blend",
    ]
    for path in options:
        if path.is_file():
            check(path, HEAD_SHA)
            return path.resolve()
    if explicit:
        raise SystemExit("CRIMSON_HEAD_TEMPLATE does not point to a file")
    return None

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default=os.getenv("BLENDER_EXE"))
    parser.add_argument("--run", help="Fresh local run ID, e.g. crimson-01")
    parser.add_argument("--deep", action="store_true", help="Also test-import every 3D reference in isolation")
    parser.add_argument("--no-template", action="store_true", help="Force original head construction")
    parser.add_argument("--files-only", action="store_true")
    args = parser.parse_args()
    inputs()
    if args.files_only:
        if args.run or args.deep:
            parser.error("--files-only cannot create a run or test imports")
        return
    blender = args.blender or next((str(p) for p in [Path("D:/Blender/5.2/blender.exe"),
              Path("C:/Program Files/Blender Foundation/Blender 5.2/blender.exe")] if p.is_file()), None) or shutil.which("blender")
    if not blender:
        raise SystemExit("Blender 5.2 required. Set BLENDER_EXE or --blender.")
    template = None if args.no_template else locate_head()
    cmd = [blender, "--background", "--factory-startup", "--disable-autoexec", "-t", "6",
           "--python-exit-code", "1", "--python", str(ROOT / "tools/scene.py"), "--"]
    if template:
        cmd += ["--head", str(template)]
    if args.deep:
        cmd += ["--deep"]
    if args.run:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}", args.run):
            parser.error("Use a short alphanumeric run ID with optional _ or -")
        dst = ROOT / "runs" / args.run
        if dst.exists() or not dst.resolve().is_relative_to(ROOT):
            parser.error("Run exists or path is unsafe. Resume in place or choose a new ID.")
        cmd += ["--out", str(dst)]
    runner = SKILLS / "blender-core/scripts/run_in_blender.py"
    result = subprocess.check_output([sys.executable, str(runner), "--list"], cwd=ROOT, text=True)
    found = json.loads(result)["tools"]
    for name in ("garment", "qa_check", "review_shots", "env_report"):
        if name not in found:
            raise SystemExit("EL4CTEO tool not found: " + name)
    print("EL4CTEO tools resolved:", ", ".join(found), flush=True)
    subprocess.run(cmd, cwd=ROOT, check=True)
    if args.run and not (dst / "preflight.json").is_file():
        raise SystemExit("Blender did not complete setup")

if __name__ == "__main__":
    main()
