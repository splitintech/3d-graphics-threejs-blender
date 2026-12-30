import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const status = document.querySelector('#status');
const motion = document.querySelector('#motion');
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x162334);
const camera = new THREE.PerspectiveCamera(45, innerWidth / innerHeight, .01, 100);
let renderer;
try {
  renderer = new THREE.WebGLRenderer({ antialias: true });
} catch (error) {
  status.dataset.state = 'error';
  status.textContent = `WebGL unavailable: ${error.message}. Use a WebGL-capable browser.`;
  throw error;
}
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.2;
document.body.appendChild(renderer.domElement);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
scene.add(new THREE.HemisphereLight(0xffffff, 0x71849b, 2.2));
const key = new THREE.DirectionalLight(0xffffff, 3);
key.position.set(3, 5, 4);
scene.add(key);
const clock = new THREE.Clock();
let mixer, playing = false, home, assetBounds;
function fitView() {
  if (!assetBounds) return;
  const size = assetBounds.getSize(new THREE.Vector3());
  const center = assetBounds.getCenter(new THREE.Vector3());
  const distance = Math.max(size.x / camera.aspect, size.y, size.z) / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2))) * 1.7;
  home = { position: center.clone().add(new THREE.Vector3(.65, .45, 1).normalize().multiplyScalar(distance)), target: center };
  resetView();
}
function resetView() {
  if (!home) return;
  camera.position.copy(home.position);
  controls.target.copy(home.target);
  controls.update();
}
document.querySelector('#reset').addEventListener('click', resetView);
motion.addEventListener('click', () => {
  playing = !playing;
  motion.textContent = playing ? 'Pause beacon' : 'Play beacon';
  motion.setAttribute('aria-pressed', String(playing));
});
const asset = new URLSearchParams(location.search).get('asset') === 'smoke' ? 'smoke' : 'reference';
new GLTFLoader().load(`./models/${asset}.glb`, (gltf) => {
  scene.add(gltf.scene);
  const bounds = new THREE.Box3().setFromObject(gltf.scene);
  const size = bounds.getSize(new THREE.Vector3());
  assetBounds = bounds;
  fitView();
  mixer = new THREE.AnimationMixer(gltf.scene);
  gltf.animations.forEach((clip) => mixer.clipAction(clip).play());
  motion.disabled = !gltf.animations.length;
  const meshes = [], materials = new Set();
  gltf.scene.traverse((object) => { if (object.isMesh) { meshes.push(object); for (const material of Array.isArray(object.material) ? object.material : [object.material]) materials.add(material); } });
  const gl = renderer.getContext();
  const debug = gl.getExtension('WEBGL_debug_renderer_info');
  // Read-only diagnostics make the real loaded model and graphics host inspectable.
  window.viewer = { scene: gltf.scene, camera, controls, mixer, renderer, render: () => renderer.render(scene, camera),
    info: { asset, three: THREE.REVISION, meshes: meshes.map((mesh) => mesh.name),
      materials: [...materials].map((m) => ({ name: m.name, opacity: m.opacity, transparent: m.transparent, textured: Boolean(m.map) })),
      min: bounds.min.toArray(), max: bounds.max.toArray(), size: size.toArray(),
      clips: gltf.animations.map((clip) => ({ name: clip.name, duration: clip.duration })),
      webgl: gl.getParameter(gl.VERSION), renderer: debug ? gl.getParameter(debug.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER) } };
  status.dataset.state = 'ready';
  status.textContent = `${asset}: ${meshes.length} meshes · ${materials.size} materials · ${size.toArray().map((n) => n.toFixed(3)).join(' × ')} m`;
}, undefined, (error) => {
  status.dataset.state = 'error';
  status.textContent = `Cannot load ${asset}.glb. Serve this folder over HTTP and check models/. ${error.message || error}`;
});
window.addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
  fitView();
});
renderer.domElement.addEventListener('webglcontextlost', (event) => {
  event.preventDefault();
  status.dataset.state = 'error';
  status.textContent = 'Graphics context lost. Reload to restore the viewer.';
});
renderer.setAnimationLoop(() => {
  const delta = Math.min(clock.getDelta(), .1);
  if (playing && mixer) mixer.update(delta);
  controls.update();
  renderer.render(scene, camera);
});
