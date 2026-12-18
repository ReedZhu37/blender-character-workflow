"""Maintainer smoke test. No scene is saved and no build files are generated."""
import importlib
import json
import sys
from pathlib import Path
import bpy

root = Path(__file__).resolve().parents[1]
case = root / "examples/crimson"
skills = root / ".agents/skills"
sys.dont_write_bytecode = True
if bpy.app.version < (5, 2, 0):
    raise RuntimeError("Use Blender 5.2 or newer")
scripts = sorted(skills.glob("scenario-blender-*/scripts"))
sys.path[:0] = [str(s) for s in scripts]
mods = [p.stem for d in scripts for p in d.glob("bx_*.py")]
for mod in mods:
    importlib.import_module(mod)
for name, mod in [("blender-clothing", "garment"), ("blender-asset-qa","qa_check"),
                  ("blender-asset-qa","review_shots")]:
    sys.path.insert(0, str(skills / name / "scripts"))
    importlib.import_module(mod)
print("Imported Blender modules", len(mods)+3)
count = 0
for p in sorted((case / "tripo").iterdir()):
    if p.suffix not in {".glb", ".fbx"}:
        continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    op = bpy.ops.import_scene.gltf if p.suffix == ".glb" else bpy.ops.import_scene.fbx
    assert "FINISHED" in op(filepath=str(p))
    assert sum(len(m.vertices) for m in bpy.data.meshes) > 0
    count += 1
assert count == 8
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.open_mainfile(filepath=str(case / "rig/Quinn-review.blend"), load_ui=False, use_scripts=False)
scene = bpy.context.scene
rig = bpy.data.objects["Crimson_Quinn"]
assert len(bpy.data.objects)==1 and not bpy.data.meshes and not bpy.data.libraries
assert len(rig.data.bones)==161 and rig.animation_data.action.frame_range[:]==(1,274)
assert scene.frame_start==1 and scene.frame_end==274 and scene.render.fps==30
rig.data.pose_position="POSE"
samples=set()
for frame in range(1,275):
    scene.frame_set(frame)
    samples.add(tuple(round(n,5) for n in rig.pose.bones["calf_l"].matrix.to_3x3()[0]))
assert len(samples)>10
print("PREFLIGHT_OK", json.dumps(dict(blender=bpy.app.version_string, reference_count=count, tested_frames=274)))
