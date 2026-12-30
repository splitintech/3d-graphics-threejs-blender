# Blender to Three.js export reference

**Contents:** Recommended format (glTF/GLB) · Coordinate system (Y-up) · Scale and units · Materials · Naming and cleanup.

---

## Recommended format: glTF/GLB

- **glTF 2.0 / GLB** is the best choice for Three.js and the web: single file (GLB), PBR materials, animations, and good support in Blender and Three.js (GLTFLoader).
- Export from Blender: **File → Export → glTF 2.0 (.glb/.gltf)** or use `bpy.ops.export_scene.gltf(...)` in a script.

---

## Coordinate system (Y-up)

- **Blender:** Z-up (Z is height).
- **Three.js:** Y-up (Y is height).
- The glTF 2.0 exporter in Blender can export for **Y-up** (e.g. “+Y Up” in export options), which matches Three.js. Prefer Y-up when targeting the web so no rotation fix is needed in Three.js.
- If you export Z-up, rotate the loaded model in Three.js (e.g. rotateX(-Math.PI/2)) or use the loader’s orientation handling if available.

---

## Scale and units

- Blender default unit is meters. Match scale in Three.js (also often 1 unit = 1 meter).
- If your Blender scene is very large or very small, scale on export or scale the root of `gltf.scene` in Three.js: `gltf.scene.scale.set(s, s, s)`.

---

## Materials

- glTF exports Principled BSDF as metallic-roughness PBR; Three.js MeshStandardMaterial matches this.
- Textures (color, normal, metallic/roughness) are exported and loaded by GLTFLoader; assign images in Blender and they will be embedded or referenced as appropriate.
- For best compatibility, use Principled BSDF and avoid Blender-specific nodes that have no glTF equivalent.

---

## Naming and cleanup

- Name objects and materials clearly in Blender; names are preserved in glTF and can help when finding meshes in `gltf.scene.getObjectByName(...)`.
- Remove unused objects/materials before export to keep file size down.
- Apply modifiers and transforms before export (Blender export has “Apply Modifiers” and “Apply Transform” options) so the mesh in Three.js matches what you see in Blender.

## Executable reference handoff

The normal [starter](../assets/threejs-minimal/index.html) now loads the real
[reference GLB](../assets/threejs-minimal/models/reference.glb) with `GLTFLoader`.
Run `npm ci` once to prepare local pinned Three.js 0.160.0 modules, then serve
`assets/threejs-minimal` over HTTP. No CDN is needed during viewing.

The [authored fixture](../assets/create-reference-scene.py) starts from a clean
scene with metre units: Blender -Y is front, converted to glTF +Z. The up arrow
must remain upright, the base is 2 m wide, the cyan side panel has alpha .35,
and `BeaconSpin` lasts 2 s. The [manifest](../assets/threejs-minimal/models/manifest.json)
and `npm run verify:glb` check these independently of Blender. Exporting modifiers
with `export_apply=True` is not the same as baking all object transforms: loaders
must honor node TRS, as the supplied loader does.

The viewer uses sRGB output, ACES filmic tone mapping and explicit hemisphere/key
lighting. These are inspection lights, not a promise of pixel equality with the
Blender CPU render. Transparency uses glTF alpha BLEND; overlapping transparent
surfaces may have renderer-dependent sorting. See the owning readiness plan for
measured browser/graphics coverage and the remaining physical-device gates.
