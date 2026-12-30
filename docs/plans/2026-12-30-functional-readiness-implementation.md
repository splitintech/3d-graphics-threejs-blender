# 3d-graphics-threejs-blender implementation and acceptance plan

30 December 2026 · Implemented and locally measured; physical-device qualification remains open · [Functional readiness audit](https://github.com/splitintech/3d-graphics-threejs-blender/blob/0fff394e4503067a34466dda2fe8aef364f5dbb1/docs/audits/2026-12-30-functional-readiness.md) · [Planning baseline](https://github.com/splitintech/3d-graphics-threejs-blender/commit/0fff394e4503067a34466dda2fe8aef364f5dbb1).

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


## Execution and acceptance record — 30 December 2026

The normal source entries now implement the Blender-to-browser handoff. This is
local evidence from macOS 27.2.1 (26B131), arm64, Apple M2 with 10 GPU cores.
Blender is 5.2.3 LTS (`e13b728c6880`); Three.js remains pinned at 0.160.0.
There is no hosted viewer deployment or production-release claim in this work.

| Step | Implemented result | Measured acceptance |
| --- | --- | --- |
| 1. Freeze reference | Original five-mesh calibration object, generated blue/yellow checker with upward arrow, cyan alpha panel, orange animated beacon. Editable source script (which regenerates a local `.blend`), authored manifest, packed PNG and CPU reference capture are included. Original factory cube is retained. | Reference bounds are 2 × 1.725 × 1.2 m. Blender +Z/-Y-front converts to glTF +Y/+Z-front. Meshes: Base, Beacon, Body, Front, GlassPanel; five named materials; one embedded 64 × 64 PNG. All assets are original and redistributable under repository terms. |
| 2. Exercise export | Existing launcher and export snippet export both fixtures. Launcher uses factory startup without an input blend, rejects invalid explicit executables, catches launch errors, and propagates Blender Python errors. Export normalizes animation time to zero. | Independent standard-library GLB decoder passes header/chunks, actual transformed position bounds within 1e-5 m, material slots, embedded image dimensions, front translation, alpha BLEND/.35 and BeaconSpin target/duration. Normal reference GLB is 10,408 bytes; smoke is 1,936 bytes. Two independent reference rebuilds have SHA-256 `d0958746b3ba8f40ab58634af665be9d2e7fca4855492398a9445147ada2fde0`. Missing script/blend/executable and a real Blender Python exception all return exit 1. |
| 3. Load exported asset | Normal `assets/threejs-minimal/index.html` uses GLTFLoader on relative local model paths. Orbit, fit/reset, play/pause, resize, WebGL/missing-asset error messages and visible status are included. `npm ci` prepares local pinned modules. | Actual browser model bounds and named meshes/materials match the manifest. Captured views show an upright front arrow, ivory body, blue base, orange beacon and cyan side. Runtime clip is exactly 2 s. Browser checks exercise playback/pause, reset, resize, smoke export, varied rendered pixels and missing-file UI. Clean loads issue no missing or external requests and no console/page errors on passing hosts. |
| 4. Qualify available hosts | Same reference view captured in three desktop engines and Chrome/WebKit mobile viewport/UA/touch emulations. Host/version/renderer and all failures are retained in the browser JSON. | See host matrix below. Local engine/graphics evidence does not establish physical iOS/Android GPU, touch, battery/performance or native Safari acceptance. Those remain explicit device-owner gates. |

### Evidence and reproduction

- [Expected outputs and axes](../../assets/threejs-minimal/models/manifest.json), [authored fixture script](../../assets/create-reference-scene.py), [reference GLB](../../assets/threejs-minimal/models/reference.glb), [smoke GLB](../../assets/threejs-minimal/models/smoke.glb).
- [Blender CPU reference](../../assets/threejs-minimal/models/blender-reference.png), [independent GLB measurements](../verification/glb-results.json), [launcher/rebuild measurements](../verification/launcher-results.json), [browser/resource/graphics measurements](../verification/browser-results.json).
- From a clean checkout: `npm ci`; set `BLENDER_EXECUTABLE` when required; run `python3 scripts/run_blender_script.py assets/create-reference-scene.py`; run `GLB_OUTPUT=assets/threejs-minimal/models/smoke.glb python3 scripts/run_blender_script.py assets/blender-export-snippet.py`; run `npm run verify:glb`.
- Serve the normal starter with `python3 -m http.server 8080 --bind 127.0.0.1 --directory assets/threejs-minimal` and open `http://127.0.0.1:8080`. Checked-in models allow this step without Blender.
- Install browser builds with `npx playwright install chromium firefox webkit`, install Chrome separately, and run `npm run test:browser`. This creates a fresh ephemeral HTTP origin, records seven configurations, and exits nonzero for any failed host/check. `BROWSER_CASES` accepts comma-separated recorded case names for a focused rerun; `BROWSER_OUTPUT_DIR` selects a disposable evidence directory.

### Compatibility and remaining limits

Initial sandboxed Blender failed during Metal initialization before the Python
script ran. The installed Blender passed with normal local graphics access,
including CPU rendering; no renderer fallback is silently substituted. The
launcher intentionally reports native launch failures.

The browser test discovered an export semantic mismatch: Blender's frame-one
start produced a 2.0417 s Three.js clip although the keyed interval was 2 s.
`export_anim_slide_to_zero=True` now gives actual time keys 0–2 s; the independent
verifier checks both endpoints and the browser checks runtime duration.

Blender CPU and browser PBR light rigs differ. Captures establish visibility,
orientation and recognizable material/texture appearance, not pixel equality.
The fixture uses ordinary metallic/roughness PBR and alpha BLEND; it does not
qualify Draco, meshopt, KTX2, transmission, skinning, morph targets, physics, XR,
large-scene performance or all transparent-surface sorting cases.

Physical iOS Safari and Android Chrome devices, native Safari and other GPUs/OS
hosts were not available to this execution. Device owners should repeat the same
reference/smoke view, playback, orbit/touch, portrait/landscape resize, resource
and visual checks before claiming those configurations supported. Retain the
baseline `docs/screenshots/overview.png` and smoke fixture for diagnosis.

### Local browser matrix

| Configuration | Browser/version | Result | Graphics/evidence |
| --- | --- | --- | --- |
| Chrome desktop, 1280 × 800 | 159.0.8154.113 | Passed | Apple M2 through ANGLE Metal; [capture](../verification/chrome-desktop.png) |
| Chromium desktop, 1280 × 800 | 147.0.7727.15 | Passed | Apple M2 through ANGLE Metal; [capture](../verification/chromium-desktop.png) |
| Firefox desktop | cached 148.0.2 build 1511 | Host blocked | Child-process sandbox extension error and 20 s launch timeout. Earlier cached 146.0.1 also failed; no rendering qualification is claimed. |
| WebKit desktop, 1280 × 800 | 26.4 | Passed on serial retry | Apple GPU; [capture](../verification/retry/webkit-desktop.png). Initial readiness timeout retained. |
| Chrome mobile emulation | 159.0.8154.113; Pixel 7, 412 × 839 CSS px, emulated DPR 2.625 (render capped at 2) | Passed | Apple M2 through ANGLE Metal; [capture](../verification/chrome-mobile/chrome-mobile-emulation.png); no physical Android result. |
| Chromium mobile emulation | cached Chromium 147; Pixel 7 config | Host launch blocked | Initial 20 s and serial 60 s launch timeouts; no physical Android result. |
| WebKit mobile emulation | 26.4; iPhone 13 viewport/UA/touch | Passed on serial retry | Apple GPU; [capture](../verification/retry/webkit-mobile-emulation.png); no physical iPhone result. |

The full initial local matrix exits 1: two passed, one Firefox host launch failure
and three timeouts. Concurrent local browser work was observed during this run;
it is not used to explain away a failed result. The raw first-attempt record is
[retained](../verification/browser-results-initial.json). The [serial retry record](../verification/retry/browser-results.json) passes WebKit desktop and mobile emulation; cached Chromium still times out during launch. The consolidated report retains the latest observed result for each configuration. The current fixture/data checks pass independently.

A reproducible [Linux browser workflow](../../.github/workflows/reference-handoff.yml)
installs the pinned npm dependencies and browser/OS dependencies, verifies both
checked-in GLBs, exercises all seven configurations, and uploads captures/JSON even
on failure. Ubuntu 24.04 passed all seven profiles on 30 December 2026. The
four desktop profiles were Chrome, Chromium, Firefox and WebKit. The three
mobile profiles were Chrome and Chromium in a Pixel 7 layout and WebKit in an
iPhone 13 layout. Firefox rendered through Xvfb and Mesa llvmpipe. The job also
validated both distributed GLBs. Physical-device acceptance remains open for
Apple and Android hardware. [Hosted browser log and captures](https://github.com/splitintech/3d-graphics-threejs-blender/actions/runs/52829959456/job/163536865196)


Public evidence stores portable error classes/reasons rather than launch arguments or stack paths. The authored source script regenerates the editable `.blend` locally; that binary is excluded because Blender stores incidental host-directory metadata. Blender PNG text metadata is stripped without changing any image chunks, and all distributed GLB/PNG assets were checked with `strings` for host paths.
