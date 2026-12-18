"""Initialize a drawing-only brief. No scene, template, reference or previous run is opened."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "examples/crimson"
SKILLS = ROOT / ".agents/skills"

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

def write(path, obj):
    with path.open("x", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check(path, expected):
    if not path.is_file() or digest(path) != expected:
        raise ValueError(f"Missing or changed: {path}")

def check_skills():
    lock = read(ROOT / "skills.lock.json")
    if {p.parent.name for p in SKILLS.glob("*/SKILL.md")} != set(lock):
        raise ValueError("Skill folders differ from skills.lock.json")
    for name, spec in lock.items():
        for path, expected in spec["sha256"].items():
            check(SKILLS / name / path, expected)
    print(f"Verified {len(lock)} skills", flush=True)

def run_path(name):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,47}", name):
        raise ValueError("Use a short alphanumeric ID with optional _ and -")
    p = ROOT / "runs" / name
    if not p.resolve().is_relative_to(ROOT):
        raise ValueError("Unexpected run location")
    return p

def blender():
    exe = os.getenv("BLENDER_EXE") or next((p for p in (
        "D:/Blender/5.2/blender.exe","C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"
    ) if Path(p).is_file()), None) or shutil.which("blender")
    if not exe:
        raise RuntimeError("Set BLENDER_EXE to Blender 5.2+")
    return [exe, "--background", "--factory-startup", "--disable-autoexec", "-t", "4",
            "--python-exit-code", "1", "--python"]

def init(name):
    run = run_path(name)
    if run.exists():
        raise ValueError("Run already exists. Resume it or choose a new ID.")
    refs = ["concept/front.png", "concept/pose.png"]
    manifest = read(CASE / "manifest.json")
    for ref in refs:
        check(CASE / ref, manifest[ref]["sha256"])
    run.mkdir(parents=True)
    (run / "brief").mkdir()
    for ref in refs:
        shutil.copyfile(CASE / ref, run / "brief" / Path(ref).name)
    write(run / "plan.json", {"parts": []})
    print("PHASE 1:", run, "Read brief/ and complete plan.json per docs/workflow.md.")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--run")
    ap.add_argument("--files-only", action="store_true", help="Maintenance: verify every input hash")
    ap.add_argument("--deep", action="store_true", help="Maintenance: test Blender imports in disposable scenes")
    args = ap.parse_args()
    if args.run and (args.files_only or args.deep):
        ap.error("Keep maintenance separate from the drawing-only phase.")
    check_skills()
    if args.run:
        init(args.run)
        return
    if args.files_only or args.deep:
        manifest = read(CASE / "manifest.json")
        for p, record in manifest.items():
            check(CASE / p, record["sha256"])
        print(f"Verified {len(manifest)} assets", flush=True)
    if args.deep:
        tool = SKILLS / "blender-core/scripts/run_in_blender.py"
        found = json.loads(subprocess.check_output([sys.executable, str(tool), "--list"], cwd=ROOT, text=True))["tools"]
        for name in ("garment", "qa_check", "review_shots", "env_report", "gn_builder", "sculpt_ops"):
            if name not in found:
                raise RuntimeError("Unresolved tool " + name)
        print("Tool entries:", len(found), flush=True)
        subprocess.run(blender() + [str(ROOT / "tools/scene.py")], check=True, cwd=ROOT)

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(str(exc))
