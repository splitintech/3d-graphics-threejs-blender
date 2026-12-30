# 3d-graphics-threejs-blender functional readiness audit

30 December 2026 · Reviewed `main` at [92ea884939](https://github.com/splitintech/3d-graphics-threejs-blender/commit/92ea884939a6d85ffbb5e2eed4e094bd58f84372).

**Blender export verified. Browser starter and host compatibility have a narrower evidence base.**

This is a skill and example project for local Blender and browser Three.js. Its executable artifact is a 3D model or scene. There is no application service or database to provision.

## User workflows and backend coverage

| Workflow | Evidence at this revision | Remaining boundary |
| --- | --- | --- |
| Export a scene | The supplied launcher ran the Blender export snippet in a real headless Blender process. Independent parsing confirmed a glTF 2 binary container with a mesh and valid declared length. | A default mesh does not exercise material, animation, texture or coordinate-system fidelity for production assets. |
| View it in a browser | The Three.js example sets up a renderer and scene. The repository supplies a loader guide for the Blender-to-web handoff. | Visually compare a representative exported model in the intended browsers and graphics hardware. |

## Verification record

| Check | Entry point | Observed result |
| --- | --- | --- |
| export-default-scene | `python3 scripts/run_blender_script.py assets/blender-export-snippet.py` | Passed |
| glb-structure | `Parse GLB header, JSON chunk and mesh table` | Passed |

GitHub returned no check rollup for this commit. Local results above describe only the listed checks.

## Distribution and hosted evidence

GitHub listed no published release for this repository at the time of review. The source revision is identified above.

The [public engineering page](https://www.splitin.net/engineering/open-internal-tools/3d-graphics-threejs-blender) returned HTTP 200 with Vercel’s `react-request-ssr` response header and a heading in the original HTML. This checks the product page. The workflow results above describe the executable itself.

## Acceptance still open

For host acceptance, load a representative export into the target web viewer and inspect size, orientation, lighting and missing resources.

## Reviewed source

- [scripts/run_blender_script.py](https://github.com/splitintech/3d-graphics-threejs-blender/blob/92ea884939a6d85ffbb5e2eed4e094bd58f84372/scripts/run_blender_script.py)
- [assets/blender-export-snippet.py](https://github.com/splitintech/3d-graphics-threejs-blender/blob/92ea884939a6d85ffbb5e2eed4e094bd58f84372/assets/blender-export-snippet.py)
- [assets/threejs-minimal/main.js](https://github.com/splitintech/3d-graphics-threejs-blender/blob/92ea884939a6d85ffbb5e2eed4e094bd58f84372/assets/threejs-minimal/main.js)
- [references/blender-to-threejs.md](https://github.com/splitintech/3d-graphics-threejs-blender/blob/92ea884939a6d85ffbb5e2eed4e094bd58f84372/references/blender-to-threejs.md)
