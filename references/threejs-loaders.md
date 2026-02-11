# Three.js loaders reference

**Contents:** GLTFLoader · DRACOLoader · OBJLoader · Texture loading · LoadingManager · Path resolution.

Full API: [threejs.org/docs](https://threejs.org/docs/) (Loaders section).

---

## GLTFLoader

Load glTF/GLB (recommended for Blender exports).

```javascript
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const loader = new GLTFLoader();
loader.load(
  'path/to/model.glb',
  (gltf) => {
    scene.add(gltf.scene);
    // gltf.scene, gltf.scenes, gltf.cameras, gltf.animations
  },
  (progress) => { /* optional */ },
  (err) => console.error(err)
);
```

- **Path:** Use a path relative to your HTML or set a base path (see below). For apps with a build step, put assets in `public/` or equivalent.
- **GLB:** Single binary file; same API as glTF.

---

## DRACOLoader (compressed meshes)

Use with GLTFLoader when loading Draco-compressed glTF.

```javascript
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const draco = new DRACOLoader();
draco.setDecoderPath('path/to/draco/'); // or CDN
const loader = new GLTFLoader();
loader.setDRACOLoader(draco);
loader.load('model.glb', (gltf) => scene.add(gltf.scene), undefined, (e) => console.error(e));
```

---

## OBJLoader

For .obj (and optionally .mtl with MTLLoader).

```javascript
import { OBJLoader } from 'three/addons/loaders/OBJLoader.js';

const loader = new OBJLoader();
loader.load('model.obj', (obj) => scene.add(obj), undefined, (e) => console.error(e));
```

---

## Texture loading

```javascript
import * as THREE from 'three';

const texLoader = new THREE.TextureLoader();
const map = texLoader.load('path/to/diffuse.png');
material.map = map;
material.needsUpdate = true; // not needed if material not yet used
```

- **CubeTextureLoader:** For skyboxes / environment maps (six images or equirectangular with PMREMGenerator).

---

## LoadingManager and base path

```javascript
const manager = new THREE.LoadingManager();
manager.onLoad = () => console.log('All assets loaded');
const loader = new GLTFLoader(manager);
loader.setPath('assets/models/');
loader.load('scene.glb', (gltf) => scene.add(gltf.scene));
```

- **setPath(path):** Prefix for relative URLs used by that loader.
- **LoadingManager:** Shared by multiple loaders for global progress/complete.

---

## Path and CDN notes

- **Development:** Serve assets from the same origin or configure dev server (e.g. Vite `public/`, or copy assets to output).
- **CDN:** Use full URLs for three.js and addons; for your own models, use a base path or absolute URLs.
- **CORS:** If loading from another origin, the server must send appropriate CORS headers.
