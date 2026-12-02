// Rendu parallèle déterministe : N navigateurs rendent chacun une tranche de la timeline, puis concat sans réencodage.
// node prender.mjs --html index.html --out out/silent.mp4 --fps 30 --sub 2 --jobs 3 [--from 0 --to 45]
import { spawn, execSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const HTML = resolve(opt('html', 'index.html')), OUT = resolve(opt('out', 'out/silent.mp4'));
const FPS = +opt('fps', 30), SUB = +opt('sub', 2), JOBS = +opt('jobs', 3);
const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const browser = await chromium.launch();
const probe = await browser.newPage(); await probe.goto('file://' + HTML);
const DUR = +opt('to', await probe.evaluate(() => window.DURATION)), FROM = +opt('from', 0); await probe.close();
const nFrames = Math.round((DUR - FROM) * FPS), per = Math.ceil(nFrames / JOBS), tmp = dirname(OUT) + '/_parts';
mkdirSync(tmp, { recursive: true });
const vf = SUB > 1 ? `tmix=frames=${SUB},select='eq(mod(n\\,${SUB})\\,${SUB - 1})',setpts=N/${FPS}/TB` : 'null';
async function job(j) {
  const f0 = j * per, f1 = Math.min(nFrames, f0 + per); if (f0 >= f1) return null;
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + HTML); await page.evaluate(() => document.fonts.ready);
  const cdp = await page.context().newCDPSession(page), part = `${tmp}/p${j}.mp4`;
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS * SUB), '-i', '-',
    '-vf', vf, '-r', String(FPS), '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', part], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) for (let s = 0; s < SUB; s++) {
    // sous-images centrées sur l'image f (obturateur à 180°)
    const t = FROM + (f + (s + 0.5) / SUB * 0.5 - 0.25) / FPS;
    await page.evaluate(x => window.seek(Math.max(0, x)), t);
    const { data } = await cdp.send('Page.captureScreenshot', { format: 'png', optimizeForSpeed: true });
    if (!ff.stdin.write(Buffer.from(data, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
    if (s === 0 && (f - f0) % (FPS * 3) === 0) console.log(`job ${j} : ${((f - f0) / (f1 - f0) * 100).toFixed(0)} %`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); return part;
}
const parts = (await Promise.all([...Array(JOBS).keys()].map(job))).filter(Boolean);
await browser.close();
writeFileSync(`${tmp}/list.txt`, parts.map(p => `file '${p}'`).join('\n'));
execSync(`ffmpeg -y -loglevel error -f concat -safe 0 -i ${tmp}/list.txt -c copy ${OUT}`);
console.log('OK ->', OUT);
