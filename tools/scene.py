"""Blender-side validation. Reference data is discarded before opening the rig."""
import argparse
import json
import sys
from pathlib import Path
import bpy

root = Path(__file__).resolve().parents[1]
case = root / "examples/crimson"
skills = root / ".agents/skills"
argp = argparse.ArgumentParser()
argp.add_argument("--out", type=Path)
argp.add_argument("--head", type=Path)
argp.add_argument("--deep", action="store_true")
args = argp.parse_args(sys.argv[sys.argv.index("--") + 1:])
if bpy.app.version < (5, 2, 0):
    raise RuntimeError("Use Blender 5.2 or newer")
sys.dont_write_bytecode = True
for name in ("scenario-blender-expert", "scenario-blender-retopology", "scenario-blender-uv-baking",
             "blender-clothing", "blender-asset-qa"):
    sys.path.insert(0, str(skills / name / "scripts"))
import bx_audit, bx_review, bx_retopo, bx_uvbake, garment, qa_check, review_shots
assert all(callable(x) for x in (bx_audit.deliverable, bx_retopo.topology_report, bx_uvbake.uv_qa))
data = bpy.data
report = {"blender": bpy.app.version_string, "head": "template" if args.head else "from_scratch",
          "reference_imports": {}, "status": "preflight_only"}
if args.deep:
    for p in sorted((case / "tripo").iterdir()):
        if p.suffix not in {".glb", ".fbx"}:
            continue
        bpy.ops.wm.read_factory_settings(use_empty=True)
        op = bpy.ops.import_scene.gltf if p.suffix == ".glb" else bpy.ops.import_scene.fbx
        assert "FINISHED" in op(filepath=str(p))
        count = sum(len(m.vertices) for m in data.meshes)
        assert count > 0
        report["reference_imports"][p.name] = {"meshes": len(data.meshes), "vertices": count}
    assert len(report["reference_imports"]) == 8
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.open_mainfile(filepath=str(case / "rig/Quinn-review.blend"), load_ui=False, use_scripts=False)
scene = bpy.context.scene
rig = data.objects["Crimson_Quinn"]
assert len(data.objects) == 1 and not data.meshes and not data.libraries and not data.texts
assert len(rig.data.bones) == 161 and rig.animation_data.action.frame_range[:] == (1, 274)
assert scene.frame_start == 1 and scene.frame_end == 274 and scene.render.fps == 30
rig.data.pose_position = "POSE"
samples = set()
for frame in range(1, 275):
    scene.frame_set(frame)
    samples.add(tuple(round(n, 5) for n in rig.pose.bones["calf_l"].matrix.to_3x3()[0]))
assert len(samples) > 10, "No useful pose changes"
scene.frame_set(1)
rig.data.pose_position = "REST"
report.update(bones=161, tested_frames=274, distinct_calf_orientations=len(samples))
if args.head:
    with data.libraries.load(str(args.head), link=False) as (src, dst):
        dst.objects = ["头部"]
    obj = dst.objects[0]
    assert obj and len(obj.data.vertices) == 1727
    scene.collection.objects.link(obj)
    obj.name = "Head_Template_Local"
    obj["source"] = "Local study only. Fit to measurements before use."
    assert len(data.meshes) == 1
if args.out:
    for child in ("01_Body", "02_Head", "03_Hair", "04_Outfit", "05_Accessories", "06_Review"):
        scene.collection.children.link(data.collections.new(child))
    scene.name = "Crimson_NewBuild"
    scene.render.filepath = "//review/"
    bpy.context.preferences.filepaths.file_preview_type = "NONE"
    args.out.mkdir(parents=True, exist_ok=False)
    for child in ("review", "scripts", "checkpoints", "reference_only"):
        (args.out / child).mkdir()
    seed = args.out / "00_start.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(seed), compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(seed), load_ui=False, use_scripts=False)
    assert not data.libraries and len(data.meshes) == int(bool(args.head))
    assert len(data.objects["Crimson_Quinn"].data.bones) == 161
    (args.out / "preflight.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("New run:", args.out.name)
print("PREFLIGHT_OK", json.dumps(report))
