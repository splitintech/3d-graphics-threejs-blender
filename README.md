# 3D Graphics (Three.js & Blender)

**Go from a simple browser scene to a Blender model you can inspect on the web.**

![The starter scene showing the lit blue cube on a black canvas](docs/screenshots/overview.png)

*Screenshot of the included Three.js example. The example uses Three.js 0.160.0.*

[Run the example](#try-the-browser-scene) · [Install in Cursor](#install-cursor) · [Files and references](#structure)

## Try the browser scene

Use the starter to find out whether a rendering problem comes from the browser setup or from the model you are importing. The reference files also help an editor agent set up a product viewer, choose a loader or automate repeated exports.

From the repository root, start a local server.

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory assets/threejs-minimal
```

Open `http://127.0.0.1:8080`. Look for a rotating blue cube and resize the window. The import map loads the pinned Three.js modules from a CDN. If the scene is blank, check the browser console for module requests and WebGL errors first.

## Bring in your own model

1. Review the [Blender export snippet](assets/blender-export-snippet.py) and choose an output file for a copy of your scene.
2. Ask your editor agent to load the exported GLB into the [minimal scene](assets/threejs-minimal), keeping the cube as a size reference until the model is visible.
3. Check scale, materials and camera framing on a smaller screen. For multiple models, use the [headless runner](scripts/run_blender_script.py) with your reviewed Blender script.

The skill supplies instructions and examples. Install Blender separately for modeling and scripted export.

Cursor Agent Skill for creating 3D graphics with **Three.js** (web) and **Blender** (modeling and export).

## What it does

- **Three.js:** Build 3D scenes in the browser — scene, camera, renderer, geometries, materials, lights, loaders (GLTFLoader, OBJLoader), animation, OrbitControls.
- **Blender:** Script or automate Blender via the Python API (`bpy`); export glTF/GLB for use in Three.js or other engines.

## Install (Cursor)

**Project skill (this repo only):**  
Copy the entire `3d-graphics-threejs-blender` folder into your project:

```bash
mkdir -p .cursor/skills
cp -r 3d-graphics-threejs-blender .cursor/skills/
```

**Personal skill (all projects):**  
Copy into your Cursor skills directory:

```bash
mkdir -p ~/.cursor/skills
cp -r 3d-graphics-threejs-blender ~/.cursor/skills/
```

Do **not** place skills inside `~/.cursor/skills-cursor/` (reserved for Cursor).

## Structure

| Path | Purpose |
|------|---------|
| `SKILL.md` | Main instructions and triggers (required) |
| `references/` | threejs, loaders, Blender API, Blender→Three.js export |
| `scripts/run_blender_script.py` | Run a Blender Python script headless |
| `assets/threejs-minimal/` | Minimal HTML + JS Three.js template |
| `assets/blender-export-snippet.py` | Example glTF/GLB export script for Blender |

## Docs

- [Three.js](https://threejs.org/docs/) · [Blender Python API](https://docs.blender.org/api/current/) · [Blender Handbook](https://developer.blender.org/docs/handbook/)

## License

Use and adapt as needed for your projects.
