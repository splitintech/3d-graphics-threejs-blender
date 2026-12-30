// Keep the normal static starter usable without a CDN or bundler.
import { cp, mkdir } from 'node:fs/promises';
const target = new URL('../assets/threejs-minimal/vendor/', import.meta.url);
await mkdir(target, { recursive: true });
for (const path of ['build/three.module.js', 'examples/jsm/loaders/GLTFLoader.js', 'examples/jsm/controls/OrbitControls.js', 'examples/jsm/utils/BufferGeometryUtils.js', 'LICENSE']) {
  await cp(new URL(`../node_modules/three/${path}`, import.meta.url), new URL(path, target), { recursive: true, force: true });
}
