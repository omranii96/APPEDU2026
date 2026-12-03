// core.js — canvas, palette, utilitaires, typographie cinétique, le fil d'or, panneaux de verre.
// Tout est fonction pure du temps : aucune variable d'état modifiée d'une image à l'autre.
(function (R) {
  const M = R.Motion;
  const cv = document.getElementById('c');
  const g = cv.getContext('2d');
  const W = cv.width, H = cv.height;

  const PAL = {
    limestone: '#F3EBDD', limestone2: '#E8DCC6', paper: '#FBF6EC',
    sand: '#E7CFA4', sandDeep: '#C99A5E', sandDark: '#A8763F',
    terracotta: '#C4623A', terraDark: '#8E4126',
    gold: '#E9B44C', goldHot: '#FFD98A', goldDeep: '#B9832A',
    turquoise: '#3CC4C0', lagoon: '#7ED9CF', ocean: '#0E4C6B', oceanDeep: '#083650',
    night: '#0B2233', ink: '#1B2A33', shadow: '#3A2A1C',
    olive: '#7D8C4B', oliveDark: '#55632F', palm: '#5E7A3A',
    white: '#FBF8F2', blueDoor: '#1F6FA8', sky: '#F6E3C4',
  };

  // ---------- utilitaires ----------
  const clamp = M.clamp;
  const lerp = (a, b, t) => a + (b - a) * t;
  const inv = (a, b, x) => clamp((x - a) / (b - a));           // 0..1 entre a et b
  const easeInOut = (t) => (t = clamp(t), t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const easeOut = (t) => 1 - Math.pow(1 - clamp(t), 3);
  const easeIn = (t) => Math.pow(clamp(t), 3);
  const expo = (t) => (t = clamp(t), t === 1 ? 1 : 1 - Math.pow(2, -10 * t));
  const smooth = (t) => (t = clamp(t), t * t * (3 - 2 * t));
  const sp = (t, preset = 'default') => M.spring(t, ...M.PRESETS[preset]);
  const tr = (t, keys, preset = 'default') => M.track(t, keys, ...M.PRESETS[preset]);

  const hex = (h) => { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; };
  const rgba = (c, a = 1) => { const [r, gg, b] = typeof c === 'string' ? hex(c) : c; return `rgba(${r | 0},${gg | 0},${b | 0},${a})`; };
  const mix = (a, b, t) => { const A = typeof a === 'string' ? hex(a) : a, B = typeof b === 'string' ? hex(b) : b;
    return [lerp(A[0], B[0], t), lerp(A[1], B[1], t), lerp(A[2], B[2], t)]; };
  const mixS = (a, b, t, al = 1) => rgba(mix(a, b, t), al);

  // ---------- polices ----------
  const F = {
    display: (px, italic) => `${italic ? 'italic ' : ''}400 ${px}px "Instrument Serif"`,
    ui: (px, w = 500) => `${w} ${px}px Inter`,
    brand: (px, w = 600) => `${w} ${px}px Fraunces`,
  };

  // ---------- formes ----------
  function rrect(x, y, w, h, r) {
    r = Math.max(0, Math.min(r, Math.abs(w) / 2, Math.abs(h) / 2));
    g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
    g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
  }
  function poly(pts) { g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.closePath(); }

  // Ombre douce (sans filtre coûteux) : dégradé radial elliptique.
  function softShadow(x, y, rx, ry, a = 0.25) {
    g.save(); g.translate(x, y); g.scale(1, ry / rx);
    const gr = g.createRadialGradient(0, 0, 0, 0, 0, rx);
    gr.addColorStop(0, rgba(PAL.shadow, a)); gr.addColorStop(1, rgba(PAL.shadow, 0));
    g.fillStyle = gr; g.beginPath(); g.arc(0, 0, rx, 0, Math.PI * 2); g.fill(); g.restore();
  }

  // Fond « studio » calcaire : dégradé chaud + vignette + grain déterministe fixe.
  function studio(top = PAL.limestone, bottom = PAL.limestone2, glow = 0.5) {
    const gr = g.createLinearGradient(0, 0, 0, H);
    gr.addColorStop(0, top); gr.addColorStop(1, bottom);
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
    const rg = g.createRadialGradient(W * 0.35, H * 0.3, 50, W * 0.5, H * 0.5, H * 0.75);
    rg.addColorStop(0, `rgba(255,246,228,${0.55 * glow})`); rg.addColorStop(1, 'rgba(120,90,60,0.16)');
    g.fillStyle = rg; g.fillRect(0, 0, W, H);
  }

  // ---------- le fil d'or ----------
  // pts : polyligne écran ; a, b : portion visible (0..1 en longueur) ; w : épaisseur.
  function pathLen(pts) { let L = 0; for (let i = 1; i < pts.length; i++) L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); return L; }
  function subPath(pts, a, b) {
    const L = pathLen(pts), A = a * L, B = b * L, out = []; let acc = 0;
    for (let i = 1; i < pts.length; i++) {
      const p = pts[i - 1], q = pts[i], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
      const s0 = acc, s1 = acc + l;
      if (s1 >= A && s0 <= B) {
        const u0 = l ? clamp((A - s0) / l) : 0, u1 = l ? clamp((B - s0) / l) : 1;
        if (!out.length) out.push([lerp(p[0], q[0], u0), lerp(p[1], q[1], u0)]);
        out.push([lerp(p[0], q[0], u1), lerp(p[1], q[1], u1)]);
      }
      acc = s1;
    }
    return out;
  }
  function pointAt(pts, u) { const s = subPath(pts, 0, clamp(u, 0.0001, 1)); return s.length ? s[s.length - 1] : pts[0]; }
  function strokePts(pts) { g.beginPath(); pts.forEach((p, i) => (i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]))); g.stroke(); }

  function thread(pts, a = 0, b = 1, w = 8, alpha = 1, head = true) {
    const s = subPath(pts, a, b); if (s.length < 2 || alpha <= 0) return;
    g.save(); g.lineCap = 'round'; g.lineJoin = 'round';
    g.strokeStyle = rgba(PAL.gold, 0.16 * alpha); g.lineWidth = w * 3.4; strokePts(s);
    g.strokeStyle = rgba(PAL.gold, 0.95 * alpha); g.lineWidth = w; strokePts(s);
    g.strokeStyle = rgba(PAL.goldHot, 0.9 * alpha); g.lineWidth = Math.max(1.5, w * 0.32); strokePts(s);
    if (head && b < 0.999) { const p = s[s.length - 1]; bead(p[0], p[1], w * 1.25, alpha); }
    g.restore();
  }
  function bead(x, y, r, alpha = 1) {
    const gr = g.createRadialGradient(x, y, 0, x, y, r * 3.2);
    gr.addColorStop(0, rgba(PAL.goldHot, 0.95 * alpha)); gr.addColorStop(0.3, rgba(PAL.gold, 0.45 * alpha)); gr.addColorStop(1, rgba(PAL.gold, 0));
    g.fillStyle = gr; g.beginPath(); g.arc(x, y, r * 3.2, 0, Math.PI * 2); g.fill();
    g.fillStyle = rgba('#FFF4D6', alpha); g.beginPath(); g.arc(x, y, r * 0.55, 0, Math.PI * 2); g.fill();
  }

  // Épingle de carte (forme goutte) dessinée pointe en (x, y). s = hauteur en px.
  function pinPath(x, y, s) {
    const r = s * 0.36, cy = y - s + r;
    g.beginPath(); g.moveTo(x, y);
    g.bezierCurveTo(x - r * 0.25, y - s * 0.18, x - r, cy + r * 0.55, x - r, cy);
    g.arc(x, cy, r, Math.PI, 0); g.bezierCurveTo(x + r, cy + r * 0.55, x + r * 0.25, y - s * 0.18, x, y); g.closePath();
    return { cx: x, cy, r };
  }
  function pin(x, y, s, alpha = 1, glow = 1) {
    if (alpha <= 0) return;
    g.save(); g.globalAlpha *= alpha;
    const c = pinPath(x, y, s);
    const gr = g.createLinearGradient(x - s * 0.4, y - s, x + s * 0.4, y);
    gr.addColorStop(0, PAL.goldHot); gr.addColorStop(0.55, PAL.gold); gr.addColorStop(1, PAL.goldDeep);
    g.fillStyle = gr; g.fill();
    g.fillStyle = PAL.paper; g.beginPath(); g.arc(c.cx, c.cy, c.r * 0.42, 0, Math.PI * 2); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.55)'; g.beginPath(); g.ellipse(c.cx - c.r * 0.45, c.cy - c.r * 0.35, c.r * 0.18, c.r * 0.32, -0.5, 0, Math.PI * 2); g.fill();
    g.restore();
    if (glow > 0) bead(x, y, s * 0.05, alpha * glow * 0.6);
  }

  // ---------- typographie cinétique ----------
  // words : [{w:'Et', it:false}, ...] ; disposées en lignes déjà découpées : lines = [[mots], [mots]]
  // tIn : début ; tOut : sortie ; x, y : coin haut-gauche de la 1re ligne ; px : taille.
  function headline(t, lines, { x = 84, y = 330, px = 108, tIn = 0, tOut = 99, color = PAL.night, accent = PAL.goldDeep,
    lh = 0.98, stagger = 0.07, underline = true, align = 'left', shadowSoft = false } = {}) {
    if (t < tIn - 0.01 || t > tOut + 0.9) return;
    g.save(); g.textBaseline = 'alphabetic';
    let k = 0; const lineH = px * lh;
    lines.forEach((words, li) => {
      g.font = F.display(px); let total = 0;
      const widths = words.map((wd) => { g.font = F.display(px, wd.it); const ww = g.measureText(wd.w).width; return ww; });
      const space = px * 0.24; total = widths.reduce((a, b) => a + b, 0) + space * (words.length - 1);
      let cx = align === 'center' ? x - total / 2 : x;
      const by = y + lineH * (li + 1) - px * 0.18;
      words.forEach((wd, wi) => {
        const ti = tIn + k * stagger, to = tOut + k * stagger * 0.5;
        const sIn = sp(t - ti, 'snappy'), sOut = sp(t - to, 'snappy');
        const rise = (1 - sIn) * lineH * 0.62 - sOut * lineH * 0.7;
        g.save(); g.beginPath(); g.rect(cx - 10, by - px * 1.02, widths[wi] + 20, px * 1.32); g.clip();
        g.font = F.display(px, wd.it); g.fillStyle = wd.it ? accent : color;
        if (shadowSoft) { g.shadowColor = 'rgba(30,20,10,0.35)'; g.shadowBlur = 24; }
        g.globalAlpha *= clamp(sIn * 1.4) * (1 - clamp(sOut * 1.2));
        g.fillText(wd.w, cx, by + rise); g.restore();
        cx += widths[wi] + space; k++;
      });
      if (underline && li === lines.length - 1) {
        const u0 = sp(t - tIn - 0.15, 'default'), u1 = sp(t - tOut, 'snappy');
        const ux = align === 'center' ? x - total / 2 : x;
        const yy = by + px * 0.2;
        thread([[ux, yy], [ux + total, yy]], u1, u0, 4, 1, false);
      }
    });
    g.restore();
  }
  // Petit texte d'interface / étiquette.
  function label(txt, x, y, { px = 32, w = 600, color = PAL.night, alpha = 1, align = 'left', track = 0 } = {}) {
    if (alpha <= 0) return;
    g.save(); g.globalAlpha *= alpha; g.font = F.ui(px, w); g.fillStyle = color; g.textAlign = align; g.textBaseline = 'middle';
    if (track) { g.letterSpacing = track + 'px'; }
    g.fillText(txt, x, y); g.restore();
  }

  // ---------- verre ----------
  function glass(x, y, w, h, r = 36, { alpha = 1, tint = 'rgba(255,252,246,0.62)', shadow = 0.22 } = {}) {
    if (alpha <= 0) return;
    g.save(); g.globalAlpha *= alpha;
    softShadow(x + w / 2, y + h + 18, w * 0.55, 34, shadow);
    rrect(x, y, w, h, r); g.fillStyle = tint; g.fill();
    const gr = g.createLinearGradient(x, y, x, y + h);
    gr.addColorStop(0, 'rgba(255,255,255,0.55)'); gr.addColorStop(0.45, 'rgba(255,255,255,0.08)'); gr.addColorStop(1, 'rgba(255,255,255,0.18)');
    g.fillStyle = gr; g.fill();
    g.lineWidth = 2; g.strokeStyle = 'rgba(255,255,255,0.8)'; rrect(x + 1, y + 1, w - 2, h - 2, r - 1); g.stroke();
    g.restore();
  }

  R.K = { M, cv, g, W, H, PAL, clamp, lerp, inv, easeInOut, easeOut, easeIn, expo, smooth, sp, tr, hex, rgba, mix, mixS, F,
    rrect, poly, softShadow, studio, pathLen, subPath, pointAt, strokePts, thread, bead, pinPath, pin, headline, label, glass };
})(window);
