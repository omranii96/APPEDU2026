// Rend des images fixes à des instants donnés : node tools/frames.mjs out/qa/f 1.0 2.5 ...
// + planche contact optionnelle (--sheet out.png --cols 6 --w 270)
import { createRequire } from 'node:module';
import { execSync } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
const req = createRequire(execSync('npm root -g').toString().trim() + '/');
const { chromium } = req('playwright');
const args = process.argv.slice(2);
let sheet = null, cols = 6, tw = 270; const times = []; let prefix = 'out/qa/f';
for (let i = 0; i < args.length; i++) {
  if (args[i] === '--sheet') sheet = args[++i]; else if (args[i] === '--cols') cols = +args[++i]; else if (args[i] === '--w') tw = +args[++i];
  else if (isNaN(+args[i])) prefix = args[i]; else times.push(+args[i]);
}
mkdirSync(dirname(prefix), { recursive: true });
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
page.on('pageerror', (e) => console.error('PAGE ERROR', e.message));
page.on('console', (m) => { if (m.type() === 'error') console.error('console', m.text()); });
await page.goto('file://' + resolve('index.html'));
await page.evaluate(() => window.READY);
const files = [];
for (const t of times) {
  await page.evaluate((t) => window.seek(t), t);
  const f = `${prefix}_${t.toFixed(2)}.png`; await page.locator('canvas').screenshot({ path: f }); files.push(f);
}
await browser.close();
if (sheet) {
  const th = Math.round(tw * 1920 / 1080);
  const inputs = files.map((f) => `-i ${f}`).join(' ');
  const rows = Math.ceil(files.length / cols);
  const lay = files.map((_, i) => `${(i % cols) * tw}_${Math.floor(i / cols) * th}`).join('|');
  const sc = files.map((_, i) => `[${i}:v]scale=${tw}:${th},drawtext=text='${times[i].toFixed(2)}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.5[v${i}]`).join(';');
  const pad = files.length < rows * cols ? `:fill=black` : '';
  execSync(`ffmpeg -y -loglevel error ${inputs} -filter_complex "${sc};${files.map((_, i) => `[v${i}]`).join('')}xstack=inputs=${files.length}:layout=${lay}${pad}" ${sheet}`);
  console.log('sheet', sheet);
}
console.log(files.length, 'images');
