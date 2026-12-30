---
name: 3d-graphics-threejs-blender
description: Creates and modifies 3D graphics for the web and for export. Use when the user or task involves (1) building 3D scenes or viewers in the browser with Three.js (scene, camera, renderer, geometries, materials, lights, loaders, animation, controls), (2) scripting or automating Blender with the Python API (bpy) for modeling, materials, or export, or (3) combining Blender-authored assets with web viewers (e.g. glTF/GLB export and Three.js). Covers Three.js and Blender. Trigger terms: Three.js, 3D web, WebGL, Blender, bpy, glTF, GLB, 3D modeling, scene export.
---

# 3D Graphics (Three.js & Blender)

This skill covers creating and modifying 3D graphics for the web (Three.js) and for authoring/export (Blender). Choose the tool based on the task: use Three.js for interactive browser scenes and viewers; use Blender for modeling, sculpting, and exporting assets (e.g. glTF/GLB) for use in Three.js or other engines.

## Choosing the right tool

- **Three.js:** Interactive web scenes, product viewers, games, XR. Use npm (`three`) or CDN. Build with Scene, Camera, WebGLRenderer, geometries, materials, lights, and loaders (GLTFLoader, OBJLoader). Add OrbitControls or other addons for interaction.
- **Blender:** Modeling, sculpting, animation, offline rendering. Export to glTF/OBJ for Three.js. Script with the Python API (`bpy`) or guide the user through manual steps.

## Three.js quick start

- **Install:** `npm install three` or use a CDN (e.g. `https://unpkg.com/three`).
- **Minimal flow:** Create a Scene, PerspectiveCamera, and WebGLRenderer; add a geometry (e.g. BoxGeometry) + material (MeshBasicMaterial or MeshStandardMaterial) as a Mesh; add to scene; add lights (AmbientLight, DirectionalLight); implement a render loop with `requestAnimationFrame`; handle window resize.
- **Details:** See [references/threejs.md](references/threejs.md) for full patterns. See [references/threejs-loaders.md](references/threejs-loaders.md) for GLTFLoader, OBJLoader, and textures.

## Blender quick start

- **Run scripts headless:** `blender --background --python script.py` or, with an existing .blend: `blender file.blend --background --python script.py`. Use `scripts/run_blender_script.py` in this skill to run a Blender Python script with correct paths.
- **Key modules:** `bpy.context` (current scene, selection), `bpy.data` (meshes, materials, objects), `bpy.ops` (operators: e.g. `mesh.primitive_cube_add`, `export_scene.gltf`), `bpy.types` (type definitions).
- **Export for web:** Prefer glTF/GLB. See [references/blender-python-api.md](references/blender-python-api.md) for bpy usage and [references/blender-to-threejs.md](references/blender-to-threejs.md) for export and pipeline to Three.js.

## References (progressive disclosure)

- **Three.js:** [threejs.md](references/threejs.md) — scene, camera, renderer, geometries, materials, lights, animation loop, OrbitControls. [threejs-loaders.md](references/threejs-loaders.md) — GLTFLoader, DRACOLoader, OBJLoader, texture loading.
- **Blender:** [blender-python-api.md](references/blender-python-api.md) — bpy overview and headless usage. [blender-to-threejs.md](references/blender-to-threejs.md) — exporting for Three.js (glTF/GLB, Y-up, scale, materials).

## Scripts

- **run_blender_script.py:** Run a Blender Python script headless. Usage: `python scripts/run_blender_script.py <path/to/script.py> [path/to/file.blend]`. Set `BLENDER_EXECUTABLE` if Blender is not on PATH.
- **blender-export-snippet:** See `assets/blender-export-snippet.py` for a minimal glTF/GLB export example.

## Assets

- **threejs-minimal:** Run `npm ci`, then serve `assets/threejs-minimal/` over HTTP. The normal entry loads the original Blender-authored reference GLB with GLTFLoader, OrbitControls, play/pause and resize. `?asset=smoke` retains the default cube export. Modules are pinned locally to Three.js 0.160.0.
- **create-reference-scene.py:** Rebuild the original textured, transparent, animated calibration object with the launcher. See `models/manifest.json`, `npm run verify:glb`, `npm run test:browser` and the readiness plan for measured host coverage. Emulated mobile captures do not qualify physical devices.
- **blender-export-snippet.py:** Short commented Blender Python snippet for exporting the current scene as glTF/GLB with sensible defaults.

## Documentation links

- **Three.js:** [Docs](https://threejs.org/docs/) · [Manual – Creating a scene](https://threejs.org/docs/#manual/en/introduction/Creating-a-scene)
- **Blender:** [Developer Handbook](https://developer.blender.org/docs/handbook/) · [Python API](https://docs.blender.org/api/current/) · [GitHub](https://github.com/blender/blender)
