// Runs the normal static starter against actual GLB resources on a fresh origin.
import assert from 'node:assert/strict';
import { portableError } from './portable-error.mjs';
import { createServer } from 'node:http';
import { readFile, mkdir, writeFile } from 'node:fs/promises';
import { extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium, firefox, webkit, devices } from 'playwright';
const root = fileURLToPath(new URL('../assets/threejs-minimal/', import.meta.url));
const out = process.env.BROWSER_OUTPUT_DIR || fileURLToPath(new URL('../docs/verification/', import.meta.url));
await mkdir(out, { recursive: true });
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.glb': 'model/gltf-binary', '.json': 'application/json', '.png': 'image/png' };
const server = createServer(async (req, res) => {
  const path = resolve(root, `.${new URL(req.url, 'http://localhost').pathname === '/' ? '/index.html' : new URL(req.url, 'http://localhost').pathname}`);
  if (!path.startsWith(root.endsWith(sep) ? root : root + sep)) { res.writeHead(403).end(); return; }
  try { res.writeHead(200, { 'Content-Type': mime[extname(path)] || 'application/octet-stream' }).end(await readFile(path)); }
  catch { res.writeHead(404).end('Not found'); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const url = `http://127.0.0.1:${server.address().port}`;
const cases = [
  { name: 'chrome-desktop', type: chromium, launch: { channel: 'chrome' } },
  { name: 'chromium-desktop', type: chromium, launch: { channel: 'chromium' } },
  { name: 'firefox-desktop', type: firefox, launch: process.env.FIREFOX_MESA_X11 === '1' ? {
    headless: false,
    env: { ...process.env, LIBGL_ALWAYS_SOFTWARE: '1', GALLIUM_DRIVER: 'llvmpipe', MOZ_X11_EGL: '1' },
    firefoxUserPrefs: { 'webgl.force-enabled': true, 'webgl.forbid-software': false },
  } : {} },
  { name: 'webkit-desktop', type: webkit },
  { name: 'chrome-mobile-emulation', type: chromium, launch: { channel: 'chrome' }, context: devices['Pixel 7'] },
  { name: 'chromium-mobile-emulation', type: chromium, launch: { channel: 'chromium' }, context: devices['Pixel 7'] },
  { name: 'webkit-mobile-emulation', type: webkit, context: devices['iPhone 13'] },
];
const results = [];
try {
  for (const config of cases.filter((c) => !process.env.BROWSER_CASES || process.env.BROWSER_CASES.split(',').includes(c.name))) {
    let browser;
    const result = { name: config.name, physicalMobile: false };
    try {
      console.log(config.name, 'starting');
      browser = await config.type.launch({ headless: true, timeout: 60000, ...config.launch });
      result.browser = browser.version();
      const context = await browser.newContext({ viewport: { width: 1280, height: 800 }, ...config.context });
      const page = await context.newPage();
      result.viewport = page.viewportSize();
      result.emulation = config.context ? { deviceScaleFactor: config.context.deviceScaleFactor, isMobile: config.context.isMobile, hasTouch: config.context.hasTouch, userAgent: config.context.userAgent } : null;
      const errors = [], failures = [], external = [], responses = [];
      result.errors = errors; result.failedRequests = failures; result.externalRequests = external;
      page.on('pageerror', (e) => errors.push(e.message));
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('requestfailed', (r) => failures.push(r.url()));
      page.on('response', (r) => { responses.push({ path: new URL(r.url()).pathname, status: r.status() }); if (r.status() >= 400) failures.push(r.url()); });
      page.on('request', (r) => { if (!r.url().startsWith(url) && !r.url().startsWith('blob:') && !r.url().startsWith('data:')) external.push(r.url()); });
      await page.goto(url);
      await page.waitForFunction(() => document.querySelector('#status').dataset.state !== 'loading', null, { timeout: 45000 });
      assert.equal(await page.locator('#status').getAttribute('data-state'), 'ready', await page.locator('#status').textContent());
      result.reference = await page.evaluate(() => window.viewer.info);
      assert.equal(result.reference.three, '160');
      assert.deepEqual([...result.reference.meshes].sort(), ['Base', 'Beacon', 'Body', 'Front', 'GlassPanel']);
      for (const [i, n] of [2, 1.725, 1.2].entries()) assert.ok(Math.abs(result.reference.size[i] - n) < 1e-5);
      assert.equal(result.reference.materials.length, 5);
      assert.equal(result.reference.materials.filter((m) => m.textured).length, 1);
      const glass = result.reference.materials.find((m) => m.name === 'GlassCyan');
      assert.ok(glass.transparent && Math.abs(glass.opacity - .35) < 1e-5);
      assert.deepEqual(result.reference.clips, [{ name: 'BeaconSpin', duration: 2 }]);
      const rotation = () => page.evaluate(() => window.viewer.scene.getObjectByName('Beacon').quaternion.toArray());
      const before = await rotation();
      await page.getByRole('button', { name: 'Play beacon' }).click();
      await page.waitForTimeout(400);
      assert.notDeepEqual(await rotation(), before, 'Animation must advance after play');
      await page.getByRole('button', { name: 'Pause beacon' }).click();
      const paused = await rotation();
      await page.waitForTimeout(100);
      assert.deepEqual(await rotation(), paused, 'Animation must pause');
      await page.evaluate(() => { window.viewer.mixer.setTime(0); });
      const original = await page.evaluate(() => window.viewer.camera.position.toArray());
      await page.evaluate(() => { window.viewer.camera.position.x += 2; });
      await page.getByRole('button', { name: 'Reset view' }).click();
      const reset = await page.evaluate(() => window.viewer.camera.position.toArray());
      assert.ok(reset.every((value, i) => Math.abs(value - original[i]) < 1e-10));
      result.pixels = await page.evaluate(() => {
        const { renderer } = window.viewer;
        window.viewer.render();
        const gl = renderer.getContext();
        const pixels = new Uint8Array(gl.drawingBufferWidth * gl.drawingBufferHeight * 4);
        gl.readPixels(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight, gl.RGBA, gl.UNSIGNED_BYTE, pixels);
        const colors = new Set();
        for (let i = 0; i < pixels.length; i += 16) colors.add(`${pixels[i]},${pixels[i+1]},${pixels[i+2]}`);
        return { sampledColors: colors.size, width: gl.drawingBufferWidth, height: gl.drawingBufferHeight, error: gl.getError() };
      });
      assert.ok(result.pixels.sampledColors > 20, 'Rendered image must contain the model');
      assert.equal(result.pixels.error, 0);
      await page.screenshot({ path: `${out}/${config.name}.png` });
      // Real resize and controls: verify aspect/canvas and fitted bounds after resize.
      await page.setViewportSize({ width: 420, height: 740 });
      await page.waitForTimeout(150);
      assert.ok(await page.evaluate(() => Math.abs(window.viewer.camera.aspect - 420/740) < 1e-8 && document.querySelector('canvas').clientWidth === 420));
      await page.goto(`${url}/?asset=smoke`);
      await page.waitForFunction(() => window.viewer?.info.asset === 'smoke');
      result.smoke = await page.evaluate(() => window.viewer.info);
      assert.deepEqual(result.smoke.meshes, ['Cube']);
      assert.deepEqual(result.smoke.size, [2, 2, 2]);
      assert.equal(await page.getByRole('button', { name: 'Play beacon' }).isDisabled(), true);
      assert.deepEqual(errors, []); assert.deepEqual(failures, []); assert.deepEqual(external, []);
      result.resources = [...new Map(responses.map((r) => [r.path, r])).values()];
      result.errors = errors; result.failedRequests = failures; result.externalRequests = external;
      // Exercise clear failure UI on an isolated page, outside the clean-load record.
      const failurePage = await context.newPage();
      await failurePage.route('**/models/reference.glb', (route) => route.fulfill({ status: 404, body: 'fixture unavailable' }));
      await failurePage.goto(url);
      await failurePage.waitForFunction(() => document.querySelector('#status').dataset.state === 'error');
      result.missingAssetMessage = await failurePage.locator('#status').textContent();
      result.status = 'passed';
    } catch (error) { result.status = 'failed'; result.error = portableError(error); }
    finally { if (browser) await browser.close(); }
    results.push(result);
    console.log(config.name, result.status, result.error || result.reference?.renderer);
  }
} finally { server.close(); }
await writeFile(`${out}/browser-results.json`, JSON.stringify({ checkedAt: new Date().toISOString(), platform: process.platform, arch: process.arch, results }, null, 2) + '\n');
if (results.some((r) => r.status !== 'passed')) process.exitCode = 1;
