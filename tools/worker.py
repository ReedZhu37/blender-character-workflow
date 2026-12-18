"""One Blender process and one independent scene per job. Execute only reviewed job scripts."""
import os
from pathlib import Path
import runpy
import bpy

folder = Path(os.environ["JOB_DIR"])
assert folder.resolve() == Path.cwd().resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
bpy.context.scene.render.filepath = str(folder / "review") + os.sep
runpy.run_path(str(folder / "build.py"), run_name="__main__")
