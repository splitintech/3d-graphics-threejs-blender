# 3d-graphics-threejs-blender implementation and acceptance plan

30 December 2026 · Proposed work · [Functional readiness audit](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/3d-graphics-threejs-blender/commit/0fff394e4503067a34466dda2fe8aef364f5dbb1).

**Starting point.** Blender export verified. Browser starter and host compatibility have a narrower evidence base.

**Accountable roles.** The starter maintainer owns the Blender-to-browser handoff. A target browser/device owner signs off visual fidelity.

**Prepare before starting.** Use a supported Blender build, a static HTTP server, a WebGL-capable browser and one original reference scene with known dimensions, orientation, materials and a texture.

## Remaining audit items

| Audited workflow | Open work recorded in the audit | Steps |
| --- | --- | --- |
| Export a scene | A default mesh does not exercise material, animation, texture or coordinate-system fidelity for production assets. | 1, 2, 4 |
| View it in a browser | Visually compare a representative exported model in the intended browsers and graphics hardware. | 2, 3, 4 |

## Implementation sequence

### 1. Freeze the reference scene

Record Blender and Three.js versions and the test scene’s axes, dimensions and expected mesh/material counts. Keep the existing default-mesh export as the short smoke case. Add an authored fixture with a clearly identifiable front, texture and, if claimed, an animation clip.

**Acceptance.** The scene has a small expected-outputs manifest and reference images that can be redistributed with the example.

### 2. Exercise the export path

Run the existing launcher with the export snippet. Inspect the resulting GLB for version, mesh count, bounding box, material slots, texture references and optional clips. Fix exporter settings or examples for a field whose meaning changes in transit.

**Acceptance.** Both fixtures produce loadable GLB files and expected attributes match within documented units. Missing dependencies yield a clear setup error.

### 3. Load the exported asset in the example viewer

Add or connect a GLB loader example using the documented Three.js version and relative asset paths. Load from a clean HTTP origin, inspect the console/network tab and check scale, orientation, lighting, alpha and animation as applicable.

**Acceptance.** The viewer loads its resources without missing requests and a reviewer can identify the authored front and material appearance on screen.

### 4. Qualify the target browsers

Repeat the same captured views on the supported desktop and mobile WebGL configurations. Document renderer/browser versions, any unsupported features and steps to reproduce from a clean source checkout.

**Acceptance.** The release links the scene manifest, exported file and viewer captures. A new user can reproduce the handoff using only the starter instructions.

## Verification

- Run the existing headless export in a disposable output workspace after setting the documented Blender executable. `python3 scripts/run_blender_script.py assets/blender-export-snippet.py`.
- Open the example viewer over HTTP. `python3 -m http.server 8000 --directory assets/threejs-minimal`.

## Recovery and handoff

Retain the previously verified starter and last render alongside the new fixture. If a browser changes material appearance, qualify or document that browser independently before changing the exporter defaults.

## Source and test references

- [scripts/run_blender_script.py](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/scripts/run_blender_script.py)
- [assets/blender-export-snippet.py](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/assets/blender-export-snippet.py)
- [assets/threejs-minimal/main.js](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/assets/threejs-minimal/main.js)
- [references/blender-to-threejs.md](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/references/blender-to-threejs.md)
