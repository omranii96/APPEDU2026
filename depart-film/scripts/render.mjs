// Rendu déterministe : appelle window.seek(t) image par image et envoie les PNG à ffmpeg.
// node render.mjs --html index.html --out out/silent.mp4 --fps 60 --dur 15 --sub 4 [--from 0]
// --sub N : N sous-images par image, moyennées (tmix) pour un flou de mouvement.
import { spawn, execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const HTML = resolve(opt('html', 'index.html')), OUT = opt('out', 'out/silent.mp4');
const FPS = Number(opt('fps', 60)), SUB = Number(opt('sub', 4)), FROM = Number(opt('from', 0)), JPG = Number(opt('jpeg', 0)), QS = opt('query', '');
mkdirSync(dirname(OUT), { recursive: true });

// Playwright : celui du projet d'abord, sinon l'installation globale (npm i -g playwright).
function loadPlaywright() {
  try { return createRequire(process.cwd() + '/')('playwright'); } catch {}
  const g = execSync('npm root -g').toString().trim();
  return createRequire(g + '/')('playwright');
}
const { chromium } = loadPlaywright();
const browser = await chromium.launch();
const page = await browser.newPage({ deviceScaleFactor: 1 });
await page.goto('file://' + HTML + QS);
const size = await page.evaluate(() => { const c = document.querySelector('canvas');
  return c ? { w: c.width, h: c.height } : { w: innerWidth, h: innerHeight }; });
await page.setViewportSize({ width: size.w, height: size.h });
await page.evaluate(() => document.fonts.ready);       // le texte canvas a besoin des polices chargées
const DUR = Number(opt('dur', await page.evaluate(() => window.DURATION || 15)));

const vf = SUB > 1 ? `tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB - 1})',setpts=N/${FPS}/TB` : 'null';
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', ...(JPG ? ['-c:v', 'mjpeg'] : []), '-framerate', String(FPS * SUB), '-i', '-',
  '-vf', vf, '-r', String(FPS), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', OUT],
  { stdio: ['pipe', 'inherit', 'inherit'] });

const target = (await page.$('canvas')) ? page.locator('canvas').first() : page;
const total = Math.round(DUR * FPS * SUB); const T0 = Date.now();
for (let i = 0; i < total; i++) {
  await page.evaluate((t) => window.seek(t), FROM + i / (FPS * SUB));
  const png = await target.screenshot(JPG ? { type: 'jpeg', quality: JPG } : { type: 'png' });
  if (!ff.stdin.write(png)) await new Promise((r) => ff.stdin.once('drain', r));
  if (i % (FPS * SUB) === 0) console.log(`rendu ${(i / (FPS * SUB)).toFixed(0)} s / ${DUR} s  (${((Date.now() - T0) / 1000).toFixed(0)} s)`);
}
ff.stdin.end();
const code = await new Promise((r) => ff.on('close', r));
await browser.close();
if (code !== 0) { console.error('ffmpeg a échoué'); process.exit(1); }
console.log('OK ->', OUT);
