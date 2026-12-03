// node scripts/stills.mjs out/stills 0.3 1.0 2.5 ...   (ou --range a b pas) → PNG + planche
import { createRequire } from 'node:module'; import { mkdirSync } from 'node:fs'; import { resolve } from 'node:path'; import { execSync } from 'node:child_process';
const req = createRequire('/opt/node22/lib/node_modules/'); const { chromium } = req('playwright');
const [dir, ...rest] = process.argv.slice(2); mkdirSync(dir, { recursive: true });
let times = []; if (rest[0] === '--range') { const [a, b, s] = rest.slice(1).map(Number); for (let t = a; t <= b + 1e-6; t += s) times.push(+t.toFixed(3)); } else times = rest.map(Number);
const q = process.env.CUT ? '?cut=' + process.env.CUT : '';
const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
const errs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto('file://' + resolve('index.html') + q); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const files = [];
for (const t of times) { await p.evaluate((t) => window.seek(t), t); const f = `${dir}/t${t.toFixed(2).padStart(6, '0')}.png`; await p.locator('canvas').screenshot({ path: f }); files.push(f); }
await br.close();
if (errs.length) console.log('ERREURS:', [...new Set(errs)].slice(0, 5).join('\n'));
const cols = Math.min(6, files.length), rows = Math.ceil(files.length / cols);
execSync(`ffmpeg -loglevel error -y ${files.map((f) => `-i ${f}`).join(' ')} -filter_complex "${files.map((_, i) => `[${i}]scale=270:480,drawtext=text='${times[i].toFixed(2)}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.5[v${i}]`).join(';')};${files.map((_, i) => `[v${i}]`).join('')}xstack=inputs=${files.length}:layout=${files.map((_, i) => `${(i % cols) * 270}_${Math.floor(i / cols) * 480}`).join('|')}:fill=black" ${dir}/sheet.png`);
console.log('OK', files.length, 'images ->', dir + '/sheet.png');
