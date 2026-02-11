# Three.js reference

**Contents:** Scene, Camera, Renderer · Canvas and resize · Geometries and materials · Lights · Animation loop · OrbitControls · Import paths.

Full API: [threejs.org/docs](https://threejs.org/docs/).

---

## Scene, camera, renderer

```javascript
import * as THREE from 'three';

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, width / height, 0.1, 1000);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(width, height);
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
document.body.appendChild(renderer.domElement);
camera.position.z = 5;
```

- **PerspectiveCamera(fov, aspect, near, far):** fov in degrees; aspect = width/height; near/far clip planes.
- **WebGLRenderer:** Use `renderer.domElement` (canvas) and append to DOM. Call `renderer.setSize(w, h)` on resize.

---

## Canvas and resize

```javascript
function onResize() {
  const w = window.innerWidth, h = window.innerHeight;
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
  renderer.setSize(w, h);
}
window.addEventListener('resize', onResize);
```

---

## Geometries and materials

**Built-in geometries:** BoxGeometry, SphereGeometry, CylinderGeometry, PlaneGeometry, TorusGeometry, ConeGeometry, etc.

```javascript
const geometry = new THREE.BoxGeometry(1, 1, 1);
const material = new THREE.MeshStandardMaterial({ color: 0x4488ff });
const mesh = new THREE.Mesh(geometry, material);
scene.add(mesh);
```

- **MeshBasicMaterial:** Unaffected by lights; good for debug or flat color.
- **MeshStandardMaterial:** PBR; use with lights. Options: `color`, `metalness`, `roughness`, `map`, `normalMap`.
- **MeshPhongMaterial / MeshLambertMaterial:** Simpler lighting models.

---

## Lights

```javascript
scene.add(new THREE.AmbientLight(0xffffff, 0.5));
const dir = new THREE.DirectionalLight(0xffffff, 1);
dir.position.set(5, 10, 5);
scene.add(dir);
```

- **AmbientLight(color, intensity):** Uniform; no shadows.
- **DirectionalLight:** Sun-like; use for main light; supports shadows.
- **PointLight:** Omnidirectional; good for fill or lamps.
- **SpotLight:** Cone; position + target.

---

## Animation loop

```javascript
function animate() {
  requestAnimationFrame(animate);
  mesh.rotation.y += 0.01; // optional
  renderer.render(scene, camera);
}
animate();
```

---

## OrbitControls (addon)

Controls are in the addons directory. With npm:

```javascript
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.dampingFactor = 0.05;

// In animate():
function animate() {
  requestAnimationFrame(animate);
  controls.update();
  renderer.render(scene, camera);
}
```

Import path: `three/addons/controls/OrbitControls.js` (or equivalent for your bundler/CDN).

---

## Loading models and textures

See [threejs-loaders.md](threejs-loaders.md) for GLTFLoader, OBJLoader, and texture loading.
