"""Original calibration object. Rebuild with the repository Blender launcher.
No external assets. Generated checker/arrow texture is embedded in the GLB.
"""
import math
import os
from pathlib import Path
import runpy
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("REFERENCE_OUTPUT_DIR", ROOT / "assets/threejs-minimal/models"))
OUT.mkdir(parents=True, exist_ok=True)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.scale_length = 1
scene.render.fps = 24
scene.frame_start, scene.frame_end = 1, 49


def material(name, color, metallic=0, roughness=.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = color
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Alpha"].default_value = color[3]
    return mat


def box(name, location, dimensions, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    return obj


base = material("BaseNavy", (.035, .08, .14, 1), .2)
body = material("BodyIvory", (.78, .7, .52, 1))
front = material("FrontChecker", (1, 1, 1, 1))
glass = material("GlassCyan", (.05, .7, .9, .35), roughness=.15)
glass.surface_render_method = "BLENDED"
beacon = material("BeaconOrange", (1, .12, .015, 1), .1)
image = bpy.data.images.new("OriginalCheckerArrow", width=64, height=64, alpha=True)
pixels = []
for y in range(64):
    for x in range(64):
        # White upward arrow over an asymmetric blue/yellow checkerboard.
        arrow = (27 <= x <= 36 and 12 <= y <= 43) or (40 <= y <= 54 and abs(x - 31.5) <= 54 - y)
        color = (1, 1, 1, 1) if arrow else ((.04, .23, .8, 1) if (x // 16 + y // 16) % 2 == 0 else (1, .65, .02, 1))
        pixels.extend(color)
image.pixels = pixels
image.filepath_raw = str(OUT / "checker-arrow.png")
image.file_format = "PNG"
image.save()
image.pack()
image.filepath = "//checker-arrow.png"
node = front.node_tree.nodes.new("ShaderNodeTexImage")
node.image = image
front.node_tree.links.new(node.outputs["Color"], front.node_tree.nodes.get("Principled BSDF").inputs["Base Color"])
box("Base", (0, 0, .1), (2, 1.2, .2), base)
box("Body", (0, 0, .8), (1.2, .8, 1.2), body)
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -.406, .8), rotation=(math.pi / 2, 0, 0))
obj = bpy.context.object
obj.name = "Front"
obj.scale = (.9, .8, 1)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
obj.data.materials.append(front)
box("GlassPanel", (.616, 0, .85), (.02, .65, .8), glass)
obj = box("Beacon", (0, 0, 1.6), (.25, .25, .25), beacon)
for frame, rotation in [(1, 0), (25, math.pi), (49, math.tau)]:
    obj.rotation_euler.z = rotation
    obj.keyframe_insert(data_path="rotation_euler", frame=frame)
obj.animation_data.action.name = "BeaconSpin"
scene.frame_set(1)
os.environ["GLB_OUTPUT"] = str(OUT / "reference.glb")
runpy.run_path(str(ROOT / "assets/blender-export-snippet.py"), run_name="__main__")
# Render only after exporting: camera/lights are reference aids, not asset meshes.
bpy.ops.object.camera_add(location=(3, -4.5, 2.8))
camera = bpy.context.object
camera.rotation_euler = (Vector((0, 0, .8)) - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.type = "ORTHO"
camera.data.ortho_scale = 3.5
scene.camera = camera
for location, energy, size in [((2, -3, 5), 600, 5), ((-3, -1, 3), 250, 3)]:
    bpy.ops.object.light_add(type="AREA", location=location)
    light = bpy.context.object
    light.data.energy, light.data.shape, light.data.size = energy, "DISK", size
    light.rotation_euler = (Vector((0, 0, .8)) - light.location).to_track_quat("-Z", "Y").to_euler()
scene.world.color = (.15, .15, .15)
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 16
scene.render.resolution_x, scene.render.resolution_y = 640, 480
scene.render.resolution_percentage = 100
scene.render.filepath = str(OUT / "blender-reference.png")
scene.render.filepath = "//blender-reference.png"
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "reference.blend"), compress=False)
scene.render.filepath = str(OUT / "blender-reference.png")
bpy.ops.render.render(write_still=True)

# Blender emits the local .blend filename in PNG text metadata by default.
runpy.run_path(str(ROOT / "scripts/portable_png.py"))["strip_text_metadata"](scene.render.filepath)
