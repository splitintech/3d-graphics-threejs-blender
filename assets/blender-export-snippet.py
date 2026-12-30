"""Export the current scene; GLB_OUTPUT selects a destination without editing code.

Modifiers are baked by export_apply; object transforms remain glTF node transforms.
Blender Z-up is converted to glTF Y-up. One Blender unit is one metre when
scene.unit_settings.scale_length is 1; this does not rescale existing scenes.
"""
import os
from pathlib import Path
import bpy

OUTPUT_PATH = Path(os.environ.get("GLB_OUTPUT", str(Path(bpy.data.filepath).parent / "output.glb") if bpy.data.filepath else "output.glb")).resolve()
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
if not hasattr(bpy.ops.export_scene, "gltf"):
    raise RuntimeError("glTF exporter unavailable. Install/enable Blender's bundled glTF exporter.")
bpy.ops.export_scene.gltf(
    filepath=str(OUTPUT_PATH), use_selection=False, export_format="GLB",
    export_apply=True, export_yup=True, export_cameras=False, export_lights=False,
    export_animations=True, export_anim_slide_to_zero=True,
)
print("Exported:", OUTPUT_PATH)
