# Blender Python snippet: export current scene as glTF/GLB for Three.js
# Run inside Blender (Scripting workspace) or headless: blender file.blend --background --python this_script.py
# Set OUTPUT_PATH to your desired file path before running.

import bpy
import os

# --- Configure ---
OUTPUT_PATH = os.path.join(os.path.dirname(bpy.data.filepath) or os.getcwd(), "output.glb")
EXPORT_FORMAT = "GLB"  # "GLB" (binary) or "GLTF" (JSON + bin)
EXPORT_APPLY = True    # Apply modifiers and transform

# --- Export ---
bpy.ops.export_scene.gltf(
    filepath=OUTPUT_PATH,
    use_selection=False,
    export_format=EXPORT_FORMAT,
    export_apply=EXPORT_APPLY,
    export_yup=True,   # Y-up for Three.js
)

print("Exported:", OUTPUT_PATH)
