// Extrait les contours de "DEPART" (Fraunces 600) en chemins SVG + longueur approx., pour l'écriture au trait.
import opentype from 'opentype.js';
import { writeFileSync } from 'node:fs';
const font = opentype.loadSync(new URL('../fonts/fraunces-600.ttf', import.meta.url).pathname);
const word = process.argv[2] || 'DEPART', size = 250, track = 18;
let x = 0; const glyphs = [];
for (const ch of word) {
  const gl = font.charToGlyph(ch);
  const p = gl.getPath(x, 0, size);
  // longueur approx. par échantillonnage
  let L = 0, cx = 0, cy = 0, sx = 0, sy = 0;
  for (const c of p.commands) {
    if (c.type === 'M') { cx = sx = c.x; cy = sy = c.y; }
    else if (c.type === 'L') { L += Math.hypot(c.x - cx, c.y - cy); cx = c.x; cy = c.y; }
    else if (c.type === 'Q' || c.type === 'C') {
      let px = cx, py = cy;
      for (let i = 1; i <= 16; i++) { const t = i / 16, u = 1 - t; let X, Y;
        if (c.type === 'Q') { X = u*u*cx + 2*u*t*c.x1 + t*t*c.x; Y = u*u*cy + 2*u*t*c.y1 + t*t*c.y; }
        else { X = u*u*u*cx + 3*u*u*t*c.x1 + 3*u*t*t*c.x2 + t*t*t*c.x; Y = u*u*u*cy + 3*u*u*t*c.y1 + 3*u*t*t*c.y2 + t*t*t*c.y; }
        L += Math.hypot(X - px, Y - py); px = X; py = Y; }
      cx = c.x; cy = c.y;
    } else if (c.type === 'Z') { L += Math.hypot(sx - cx, sy - cy); cx = sx; cy = sy; }
  }
  const bb = p.getBoundingBox();
  glyphs.push({ ch, d: p.toPathData(2), len: Math.round(L), x0: bb.x1, x1: bb.x2 });
  x += gl.advanceWidth * size / font.unitsPerEm + track;
}
const out = { width: x - track, size, ascent: font.ascender * size / font.unitsPerEm, glyphs };
writeFileSync(new URL('../js/glyphs.js', import.meta.url).pathname, 'window.GLYPHS=' + JSON.stringify(out) + ';\n');
console.log(word, 'width', out.width.toFixed(0), glyphs.map(g => g.ch + ':' + g.len).join(' '));
