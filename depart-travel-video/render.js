// Rendu image par image avec Chromium headless.
//   node render.js stills 1.0 5.2 ...        -> stills/t_XX.jpg
//   node render.js video <start> <end> <out> -> segment MP4 (frames [start,end))
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

(async () => {
  const [mode, ...args] = process.argv.slice(2);
  const browser = await chromium.launch({ args: ['--disable-gpu-vsync'] });
  const page = await browser.newPage();
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('CONSOLE', m.text()); });
  await page.goto('file://' + path.resolve(__dirname, 'index.html') + '?render');
  await page.evaluate(() => window.READY);

  if (mode === 'stills') {
    fs.mkdirSync(path.join(__dirname, 'stills'), { recursive: true });
    for (const t of args.map(Number)) {
      const b64 = await page.evaluate(f => window.frameJPEG(f, 0.85), Math.round(t * 30));
      fs.writeFileSync(path.join(__dirname, 'stills', `t_${t.toFixed(2)}.jpg`), Buffer.from(b64, 'base64'));
    }
  } else if (mode === 'video') {
    const [s, e, out] = [Number(args[0]), Number(args[1]), args[2]];
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', out], { stdio: ['pipe', 'inherit', 'inherit'] });
    const t0 = Date.now();
    for (let f = s; f < e; f++) {
      const b64 = await page.evaluate(fr => window.frameJPEG(fr, 0.94), f);
      if (!ff.stdin.write(Buffer.from(b64, 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
      if ((f - s) % 100 === 0) console.log(`[${out}] frame ${f} (${((Date.now() - t0) / 1000).toFixed(0)}s)`);
    }
    ff.stdin.end();
    await new Promise(r => ff.on('close', r));
  }
  await browser.close();
})();
