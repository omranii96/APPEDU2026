// core.js — outils partagés : couleurs, ressorts, chemins, la Ligne, texte à masque, grain.
const { spring, clamp, rng } = window.Motion;
const W = 1080, H = 1920;
const lerp = (a, b, t) => a + (b - a) * t;
const inv = (a, b, x) => clamp((x - a) / (b - a));
const easeIO = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeO = (x) => 1 - Math.pow(1 - x, 3);
const easeI = (x) => x * x * x;
const SP = { snappy: [320, 30], def: [170, 26], heavy: [90, 22], play: [220, 14], soft: [60, 16] };
const spr = (t, p = 'def') => spring(t, SP[p][0], SP[p][1]);
const TAU = Math.PI * 2;

const C = {
  saffron: '#F2A93B', head: '#FFD58A', chaux: '#F4EFE6', night: '#10152B', door: '#1F5FA6',
  turq: '#33B6B0', med: '#1C7EA8', sand: '#E7C08A', sand2: '#D9A45E', terra: '#C1582F',
  olive: '#7A8443', pink: '#F08FA0', ink: '#1A1712',
};
function rgb(h) { if (Array.isArray(h)) return h; if (h[0] === 'r') return h.slice(h.indexOf('(') + 1, -1).split(',').slice(0, 3).map(Number); const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
function mixc(a, b, t) {
  const A = Array.isArray(a) ? a : rgb(a), B = Array.isArray(b) ? b : rgb(b); t = clamp(t);
  return `rgb(${Math.round(lerp(A[0], B[0], t))},${Math.round(lerp(A[1], B[1], t))},${Math.round(lerp(A[2], B[2], t))})`;
}
function rgbHex(c) { const [r, g, b] = rgb(c); return '#' + [r, g, b].map((v) => Math.round(v).toString(16).padStart(2, '0')).join(''); }
function rgba(h, a) { const [r, g, b] = rgb(h); return `rgba(${r},${g},${b},${a})`; }
// dégradé multi-arrêts évalué en un point : stops [[t, '#hex'], ...]
function ramp(stops, t) {
  if (t <= stops[0][0]) return mixc(stops[0][1], stops[0][1], 0);
  for (let i = 1; i < stops.length; i++) if (t <= stops[i][0])
    return mixc(stops[i - 1][1], stops[i][1], (t - stops[i - 1][0]) / (stops[i][0] - stops[i - 1][0]));
  return mixc(stops[stops.length - 1][1], stops[stops.length - 1][1], 0);
}

// ---------- chemins ----------
function catmull(ctrl, step = 0.01, minN = 6, maxN = 600) {
  const out = [];
  for (let i = 0; i < ctrl.length - 1; i++) {
    const p0 = ctrl[Math.max(0, i - 1)], p1 = ctrl[i], p2 = ctrl[i + 1], p3 = ctrl[Math.min(ctrl.length - 1, i + 2)];
    const n = Math.max(minN, Math.min(maxN, Math.ceil(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step)));
    for (let j = 0; j < n; j++) {
      const t = j / n, t2 = t * t, t3 = t2 * t;
      const f = (a, b, c, d) => 0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3);
      out.push([f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])]);
    }
  }
  out.push(ctrl[ctrl.length - 1].slice());
  return out;
}
class Route {
  constructor(pts) {
    this.p = pts; this.L = [0];
    for (let i = 1; i < pts.length; i++) this.L.push(this.L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
    this.total = this.L[this.L.length - 1];
  }
  idx(s) { let lo = 0, hi = this.L.length - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (this.L[m] <= s) lo = m; else hi = m; } return lo; }
  at(s) {
    s = clamp(s, 0, this.total); const i = Math.min(this.idx(s), this.p.length - 2);
    const a = this.p[i], b = this.p[i + 1], seg = this.L[i + 1] - this.L[i] || 1e-9, u = (s - this.L[i]) / seg;
    return { x: lerp(a[0], b[0], u), y: lerp(a[1], b[1], u), ang: Math.atan2(b[1] - a[1], b[0] - a[0]) };
  }
  // points [s0, s1] transformés par tf(x,y) -> [X,Y]
  slice(s0, s1, tf) {
    s0 = clamp(s0, 0, this.total); s1 = clamp(s1, 0, this.total); if (s1 <= s0) return [];
    const out = []; const a = this.at(s0); out.push(tf(a.x, a.y));
    for (let i = this.idx(s0) + 1; i < this.p.length && this.L[i] < s1; i++) out.push(tf(this.p[i][0], this.p[i][1]));
    const b = this.at(s1); out.push(tf(b.x, b.y)); return out;
  }
}

// ---------- LA LIGNE ----------
function strokePts(g, pts, width, color) {
  if (pts.length < 2) return;
  g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
  g.lineCap = 'round'; g.lineJoin = 'round'; g.lineWidth = width; g.strokeStyle = color; g.stroke();
}
function glowHead(g, x, y, r, a = 1) {
  const gr = g.createRadialGradient(x, y, 0, x, y, r);
  gr.addColorStop(0, `rgba(255,236,190,${0.95 * a})`); gr.addColorStop(0.25, `rgba(255,213,138,${0.55 * a})`);
  gr.addColorStop(1, 'rgba(242,169,59,0)');
  g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill();
}
// La ligne safran avec ombre portée douce et tête lumineuse
function drawTheLine(g, pts, width = 14, { head = true, shadow = true, alpha = 1 } = {}) {
  if (pts.length < 2) return;
  g.save(); g.globalAlpha *= alpha;
  if (shadow) { g.save(); g.translate(width * 0.35, width * 0.55); strokePts(g, pts, width * 1.1, 'rgba(40,20,0,0.22)'); g.restore(); }
  strokePts(g, pts, width, C.saffron);
  strokePts(g, pts, width * 0.32, 'rgba(255,228,170,0.55)');
  if (head) { const p = pts[pts.length - 1]; glowHead(g, p[0], p[1], width * 4.2, 1); g.fillStyle = '#FFF4DC'; g.beginPath(); g.arc(p[0], p[1], width * 0.55, 0, TAU); g.fill(); }
  g.restore();
}

// ---------- texte ----------
const F = {
  serif: (px) => `400 ${px}px 'Instrument Serif'`,
  serifI: (px) => `italic 400 ${px}px 'Instrument Serif'`,
  ui: (px, w = 600) => `${w} ${px}px Inter`,
  logo: (px) => `600 ${px}px Fraunces`,
};
// Texte qui monte mot par mot derrière une fente. t = temps local (0 = début de l'entrée).
// out = instant local de sortie (les mots repartent vers le haut).
function slotText(g, str, x, y, font, size, color, t, o = {}) {
  const { align = 'center', stagger = 0.055, out = null, preset = 'def', tracking = 0, shadow = null } = o;
  g.save(); g.font = font; g.textBaseline = 'alphabetic';
  if (tracking) g.letterSpacing = tracking + 'px';
  const words = str.split(' '), sp = g.measureText(' ').width;
  const ws = words.map((w) => g.measureText(w).width);
  const total = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  let cx = align === 'center' ? x - total / 2 : align === 'right' ? x - total : x;
  const top = y - size * 1.0, hgt = size * 1.32;
  words.forEach((w, i) => {
    const pin = spr(t - i * stagger, preset);
    const pout = out == null ? 0 : spr(t - out - i * stagger * 0.6, 'snappy');
    const dy = (1 - pin) * hgt - pout * hgt;
    if (pin > 0.001 && pout < 0.999) {
      g.save(); g.beginPath(); g.rect(cx - size * 0.3, top, ws[i] + size * 0.6, hgt); g.clip();
      if (shadow) { g.fillStyle = shadow; g.fillText(w, cx + 2, y + dy + 3); }
      g.fillStyle = color; g.fillText(w, cx, y + dy); g.restore();
    }
    cx += ws[i] + sp;
  });
  g.restore();
  return total;
}

// ---------- grain + vignette ----------
const GRAIN = [];
(function () {
  const r = rng(99);
  for (let k = 0; k < 6; k++) {
    const c = document.createElement('canvas'); c.width = 540; c.height = 960;
    const x = c.getContext('2d'), im = x.createImageData(540, 960);
    for (let i = 0; i < im.data.length; i += 4) { const v = Math.floor(r() * 255); im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
    x.putImageData(im, 0, 0); GRAIN.push(c);
  }
})();
function finish(g, t, { grain = 0.06, vignette = 0.35 } = {}) {
  g.save();
  if (vignette > 0) {
    const vg = g.createRadialGradient(W / 2, H * 0.48, H * 0.32, W / 2, H * 0.5, H * 0.78);
    vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(8,6,12,${vignette})`);
    g.fillStyle = vg; g.fillRect(0, 0, W, H);
  }
  g.globalCompositeOperation = 'overlay'; g.globalAlpha = grain;
  g.imageSmoothingEnabled = false;
  g.drawImage(GRAIN[Math.floor(t * 24) % 6], 0, 0, W, H);
  g.restore();
}

// petit utilitaire : canvas hors écran
function offscreen(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
function rrect(g, x, y, w, h, r) { r = Math.min(r, w / 2, h / 2); g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
function poly(g, pts) { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]); g.closePath(); }
function inPoly(x, y, P) { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { if ((P[i][1] > y) !== (P[j][1] > y) && x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; } return c; }
// arche djerbienne : piédroits verticaux + plein cintre légèrement outrepassé
function archPath(g, x, y, w, h) {
  const r = w / 2, cy = y + r * 1.02;
  g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, cy);
  g.arc(x + r, cy, r, Math.PI, 0); g.lineTo(x + w, y + h); g.closePath();
}
