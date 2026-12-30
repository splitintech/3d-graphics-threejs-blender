# 3D Graphics (Three.js & Blender)

**Go from a simple browser scene to a Blender model you can inspect on the web.**

![Original Blender reference object loaded by the starter](assets/threejs-minimal/models/blender-reference.png)

The normal starter loads a checked-in GLB authored by Blender. The front has a blue/yellow checker and white upward arrow; a cyan side panel uses 35% opacity, and the orange beacon has a two-second animation. The previous cube export remains available as a smoke fixture. Three.js is pinned to **0.160.0**.

## Try the browser scene

Requires Node.js 18+, npm, Python 3 and a WebGL-capable browser. From a clean checkout:

```sh
npm ci
python3 -m http.server 8080 --bind 127.0.0.1 --directory assets/threejs-minimal
```

Open <http://127.0.0.1:8080>. Drag to orbit, use **Play beacon** to animate, and **Reset view** to restore the reference angle. The **Default cube** link loads `models/smoke.glb`. The checked-in models work without Blender. `npm ci` copies pinned modules into the ignored `vendor/` folder; all viewer requests then stay on the local origin, with no CDN at runtime. A missing model or unavailable WebGL produces a visible setup error.

## Rebuild the Blender reference

Install Blender separately. Set `BLENDER_EXECUTABLE` to its executable when it is not on PATH (on macOS: `/Applications/Blender.app/Contents/MacOS/Blender`).

```sh
python3 scripts/run_blender_script.py assets/create-reference-scene.py
GLB_OUTPUT=assets/threejs-minimal/models/smoke.glb python3 scripts/run_blender_script.py assets/blender-export-snippet.py
npm run verify:glb
```

The authored script creates the scene from factory startup, writes an original generated texture, exports the GLB, saves an editable local `.blend` (ignored in Git), and renders a CPU reference image. It uses no external assets. `REFERENCE_OUTPUT_DIR` selects a disposable directory. The export snippet also works with an existing scene:

```sh
GLB_OUTPUT=/absolute/path/model.glb python3 scripts/run_blender_script.py assets/blender-export-snippet.py /absolute/path/scene.blend
```

The runner fails if Blender is missing, the input is invalid or the Blender Python script fails. On hosts whose sandbox prevents Metal initialization, run Blender with normal local graphics access. Export applies modifiers and preserves glTF node transforms; it does not silently rescale an existing scene.

## Verify the handoff

The [manifest](assets/threejs-minimal/models/manifest.json) records expected metre bounds, axes, mesh/material names, texture and animation. Blender Z-up / -Y-front becomes glTF Y-up / +Z-front. The checker arrow must point upward. The independent Python verifier decodes actual vertex data and node transforms and validates embedded PNG dimensions, alpha and animation targets.

```sh
npx playwright install chromium firefox webkit
npm run test:browser
```

Browser verification starts a fresh HTTP origin, exercises the normal starter in installed Chrome and Playwright Chromium/Firefox/WebKit, captures desktop and emulated mobile views, and writes `docs/verification/browser-results.json`. It checks actual GLB bounds, texture/alpha/clip loading, pixel variation, play/pause/reset, resize, smoke loading, failure UI and clean resource requests. Chrome must be installed for the Chrome case. Browser launch or graphics failures fail the check and remain visible in the report.

See the [readiness plan](docs/plans/2026-12-30-functional-readiness-implementation.md) for the measured host matrix and [captures](docs/verification/). Mobile emulation checks viewport and engine behavior; physical iOS/Android GPU and touch acceptance remains a separate gate. PBR lighting differs between the CPU reference and web lights; captures support structural/visual comparison rather than a pixel-equality claim.

## Bring in your own model

Export a copy using the snippet, replace `models/reference.glb`, and refresh the normal viewer. Keep the smoke fixture for setup diagnosis. Review scale, front orientation, materials, animation and transparency on each intended device; the supplied manifest applies only to the original fixture.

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
