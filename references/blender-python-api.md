# Blender Python API (bpy) reference

**Contents:** bpy.context · bpy.data · bpy.ops · Creating meshes and objects · Export (glTF/OBJ) · Running headless.

Full API: [docs.blender.org/api/current](https://docs.blender.org/api/current/index.html).

---

## bpy.context

Access current state: scene, active object, selection, mode.

```python
import bpy

scene = bpy.context.scene
obj = bpy.context.active_object
selected = bpy.context.selected_objects
# bpy.context.mode, bpy.context.view_layer
```

---

## bpy.data

Access datablocks: meshes, materials, objects, scenes, etc.

```python
# Collections
bpy.data.meshes
bpy.data.materials
bpy.data.objects
bpy.data.scenes

# Get or create
mesh = bpy.data.meshes.new("MyMesh")
mat = bpy.data.materials.new(name="MyMat")
obj = bpy.data.objects.new("MyObject", mesh)
scene.collection.objects.link(obj)
```

---

## bpy.ops

Call operators (actions): add primitives, apply modifiers, export.

```python
# Add a cube at 3D cursor
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
# Add other primitives: primitive_uv_sphere_add, primitive_cylinder_add, etc.

# Export glTF (current scene)
bpy.ops.export_scene.gltf(
    filepath="/path/to/output.glb",
    use_selection=False,
    export_format='GLB',
    export_apply=True
)

# Export OBJ
bpy.ops.wm.obj_export(filepath="/path/to/output.obj")
```

- Many operators require a context (e.g. active object, edit mode). Run from the right mode or use override context if scripting.

---

## Creating a mesh from vertices/faces

```python
import bpy

mesh = bpy.data.meshes.new("CustomMesh")
verts = [(0,0,0), (1,0,0), (0.5,1,0)]
faces = [(0, 1, 2)]
mesh.from_pydata(verts, [], faces)
mesh.update()

obj = bpy.data.objects.new("CustomObject", mesh)
bpy.context.scene.collection.objects.link(obj)
```

---

## Running scripts headless

```bash
blender --background --python script.py
blender file.blend --background --python script.py
```

- **--background:** No UI; suitable for automation.
- Script runs with one scene and no user context; create or load a .blend if you need a specific setup.
- Use this skill’s `scripts/run_blender_script.py` to invoke Blender with a given script and optional .blend file.

---

## Export operators (summary)

- **glTF/GLB:** `bpy.ops.export_scene.gltf(...)` — use for web (Three.js). Prefer GLB for single file.
- **OBJ:** `bpy.ops.wm.obj_export(...)` — widely supported.
- Set `filepath` to full path; ensure output directory exists.

See [blender-to-threejs.md](blender-to-threejs.md) for export settings and pipeline to Three.js.
