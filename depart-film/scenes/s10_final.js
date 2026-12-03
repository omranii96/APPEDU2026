// Chapitre 10 — 52,85 → 59,0 s : petite planète de tous les décors du film, le 4x4 en fait le tour ;
// le fil d'or écrit la signature, l'appel à l'action se pose, puis l'épingle s'envole et le film revient au début.
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const C0 = [540, 1150], C1 = [540, 1085];        // centre de la planète : grand → final
  const R0 = 300, R1 = 190;
  const EXIT = 57.75, LIFT = 58.0;

  // ---- décors sur la planète (repère local : origine au sol, « haut » = -y, unité u = 1 pour R=300) ----
  function house(u) { g.fillStyle = '#FBF8F2'; g.fillRect(-36 * u, -50 * u, 72 * u, 50 * u); g.beginPath(); g.arc(8 * u, -50 * u, 22 * u, Math.PI, 0); g.fill();
    g.fillStyle = 'rgba(58,42,28,0.12)'; g.fillRect(14 * u, -50 * u, 22 * u, 50 * u);
    g.fillStyle = P.blueDoor; g.beginPath(); g.moveTo(-18 * u, 0); g.lineTo(-18 * u, -20 * u); g.arc(-10 * u, -20 * u, 8 * u, Math.PI, 0); g.lineTo(-2 * u, 0); g.fill(); }
  function ghorfa(u) { const col = '#D8A46E'; g.fillStyle = col; K.rrect(-60 * u, -96 * u, 120 * u, 96 * u, 14 * u); g.fill();
    g.fillStyle = '#8E5A34'; for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) { const x = -48 * u + c * 26 * u, y = -24 * u - r * 30 * u;
      g.beginPath(); g.moveTo(x, y + 14 * u); g.lineTo(x, y); g.quadraticCurveTo(x + 9 * u, y - 10 * u, x + 18 * u, y); g.lineTo(x + 18 * u, y + 14 * u); g.fill(); } }
  function dunes(u) { g.fillStyle = '#E9B57E'; g.beginPath(); g.moveTo(-110 * u, 2); g.quadraticCurveTo(-40 * u, -90 * u, 20 * u, -10 * u); g.quadraticCurveTo(60 * u, -60 * u, 110 * u, 2); g.fill();
    g.fillStyle = 'rgba(160,90,40,0.25)'; g.beginPath(); g.moveTo(-40 * u, -58 * u); g.quadraticCurveTo(-10 * u, -30 * u, 20 * u, -10 * u); g.lineTo(-20 * u, 2); g.fill(); }
  function amph(u) { g.fillStyle = '#D9B98A'; g.fillRect(-70 * u, -70 * u, 140 * u, 70 * u); g.fillStyle = '#9A7650';
    for (let r = 0; r < 2; r++) for (let c = 0; c < 6; c++) { const x = -62 * u + c * 22 * u, y = -10 * u - r * 32 * u; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - 12 * u); g.arc(x + 7 * u, y - 12 * u, 7 * u, Math.PI, 0); g.lineTo(x + 14 * u, y); g.fill(); } }
  function minaret(u) { g.fillStyle = '#E3CBA2'; g.fillRect(-20 * u, -120 * u, 40 * u, 120 * u); g.fillRect(-14 * u, -146 * u, 28 * u, 26 * u); g.fillStyle = '#B48A5C'; g.fillRect(-8 * u, -100 * u, 16 * u, 22 * u); }
  const DECOR = [   // [angle dans le repère planète, type, apparition]
    [-1.57, 'house', 53.25], [-1.25, 'palm', 53.3], [-0.95, 'house', 53.38], [-0.55, 'ghorfa', 53.45], [-0.15, 'palm', 53.5], [0.2, 'dunes', 53.55],
    [0.62, 'amph', 53.6], [1.0, 'palm', 53.65], [1.4, 'minaret', 53.7], [1.85, 'dunes', 53.75], [2.3, 'palm', 53.8], [2.75, 'ghorfa', 53.85],
    [3.2, 'house', 53.9], [3.6, 'palm', 53.95], [4.05, 'dunes', 54.0], [4.5, 'palm', 54.05],
  ];

  function planet(t, cx, cy, R, rot, out) {
    const u = R / 300;
    // ombre portée douce sous la planète
    K.softShadow(cx, cy + R + 30 * u, R * 0.9, 40 * u, 0.25 * out);
    g.save(); g.translate(cx, cy);
    // disque : sable chaud, mer turquoise sur un quartier (côte de Djerba)
    g.save(); g.beginPath(); g.arc(0, 0, R, 0, 7); g.clip();
    const gr = g.createRadialGradient(-R * 0.3, -R * 0.4, R * 0.1, 0, 0, R * 1.1); gr.addColorStop(0, '#F2D7A6'); gr.addColorStop(0.7, '#DDA56C'); gr.addColorStop(1, '#B9743F'); g.fillStyle = gr; g.fillRect(-R, -R, 2 * R, 2 * R);
    g.rotate(rot); const bx = Math.cos(-1.95) * R * 1.02, by = Math.sin(-1.95) * R * 1.02;
    g.fillStyle = '#F4E3C0'; g.beginPath(); g.arc(bx, by, R * 0.5, 0, 7); g.fill();
    const sg = g.createRadialGradient(bx, by, 0, bx, by, R * 0.46); sg.addColorStop(0, '#0E6E86'); sg.addColorStop(1, '#3CC4C0'); g.fillStyle = sg; g.beginPath(); g.arc(bx, by, R * 0.46, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.4)'; g.lineWidth = 2.5 * u + 1; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(bx, by, R * (0.3 + i * 0.05), 0.4, 2.6); g.stroke(); }
    // olivettes (points) sur un autre quartier
    const r = window.Motion.rng(31); g.fillStyle = '#7C8A4A'; for (let i = 0; i < 22; i++) { const a = 0.7 + r() * 1.6, d = R * (0.4 + r() * 0.48), ox = Math.cos(a) * d, oy = Math.sin(a) * d; g.fillStyle = 'rgba(90,60,30,0.18)'; g.beginPath(); g.ellipse(ox + 4 * u, oy + 4 * u, 9 * u, 5 * u, 0, 0, 7); g.fill(); g.fillStyle = i % 2 ? '#7C8A4A' : '#66753C'; g.beginPath(); g.arc(ox, oy, 8 * u, 0, 7); g.fill(); }
    g.restore();
    // route d'or autour de la planète
    const ring = []; for (let i = 0; i <= 96; i++) { const a = i / 96 * Math.PI * 2; ring.push([Math.cos(a) * R * 0.985, Math.sin(a) * R * 0.985]); }
    K.thread(ring, 0, K.easeInOut(K.inv(53.1, 54.0, t)), 5 * u + 1, out, false);
    // décors
    for (const [a0, kind, tb] of DECOR) {
      const k = K.sp(t - tb, 'playful') * out; if (k <= 0.01) continue;
      const a = a0 + rot;
      g.save(); g.rotate(a); g.translate(R, 0); g.rotate(Math.PI / 2); g.scale(k, k);
      if (kind === 'palm') A.palm(0, 0, 150 * u, { sway: t, seed: (a0 * 10) | 0 }); else if (kind === 'house') house(u); else if (kind === 'ghorfa') ghorfa(u);
      else if (kind === 'dunes') dunes(u); else if (kind === 'amph') amph(u); else if (kind === 'minaret') minaret(u);
      g.restore();
    }
    // le 4x4 fait le tour de la planète (plus vite que la rotation)
    const ka = K.sp(t - 53.35, 'default') * out;
    if (ka > 0.01) { const a = -2.0 + (t - 53.3) * 0.75 + rot; g.save(); g.rotate(a); g.translate(R + 2 * u, 0); g.rotate(Math.PI / 2); g.scale(ka, ka);
      A.vehicleSide('suv', 0, 0, 0.2 * u, { wheel: t * 9, bob: Math.sin(t * 14) * 0.6 }); g.restore(); }
    g.restore();
  }

  function wordmark(t) {
    const u = K.easeInOut(K.inv(54.4, 55.3, t)), out = K.inv(EXIT - 0.05, EXIT + 0.3, t);
    if (u <= 0 || out >= 1) return;
    g.save(); const lift = K.easeIn(out) * -60; g.globalAlpha *= 1 - K.easeIn(out); g.translate(0, lift);
    if (window.LOGO) {   // logo officiel fourni : brand/logo.png
      const im = window.LOGO, bw = 760, bh = 260, s = Math.min(bw / im.width, bh / im.height), w = im.width * s, h = im.height * s;
      g.save(); g.beginPath(); g.rect(540 - w / 2, 330, w * u, h + 40); g.clip(); g.drawImage(im, 540 - w / 2, 330 + (bh - h) / 2, w, h); g.restore();
    } else {
      g.font = K.F.brand(176, 600); g.textBaseline = 'alphabetic'; const w = g.measureText('Depart').width, x0 = 540 - w / 2;
      g.save(); g.beginPath(); g.rect(x0 - 10, 300, (w + 20) * u, 260); g.clip(); g.fillStyle = P.night; g.fillText('Depart', x0, 500); g.restore();
      K.thread([[x0, 530], [x0 + w, 530]], 0, u, 5, 1, u < 1);
      const sub = K.sp(t - 55.1, 'snappy'); g.save(); g.globalAlpha *= Math.min(1, sub); g.font = K.F.ui(30, 600); g.letterSpacing = '11px'; g.textAlign = 'center'; g.fillStyle = P.goldDeep;
      g.fillText('TRAVEL SERVICES', 545, 590 + (1 - Math.min(1, sub)) * 20); g.restore();
    }
    g.restore();
  }

  function cta(t) {
    const k = K.sp(t - 55.85, 'default'), out = K.easeIn(K.inv(EXIT, EXIT + 0.35, t)); if (k <= 0.01 || out >= 1) return;
    g.save(); const y0 = 1330 + (1 - Math.min(1, k)) * 60 + out * 80; g.globalAlpha *= Math.min(1, k) * (1 - out);
    K.glass(110, y0, 860, 150, 75, { tint: 'rgba(255,251,244,0.86)', shadow: 0.25 });
    const A1 = 'Votre prochaine aventure ', A2 = 'commence ici.'; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
    g.font = K.F.display(46); const w1 = g.measureText(A1).width; g.font = K.F.display(46, true); const w2 = g.measureText(A2).width; const x0 = 540 - (w1 + w2) / 2;
    g.font = K.F.display(46); g.fillStyle = P.night; g.fillText(A1, x0, y0 + 66); g.font = K.F.display(46, true); g.fillStyle = P.goldDeep; g.fillText(A2, x0 + w1, y0 + 66);
    K.label('Contactez-nous pour réserver.', 540, y0 + 110, { px: 32, w: 600, color: '#6B5A44', align: 'center' });
    g.restore();
  }

  function draw(t) {
    // fond : studio (identique à l'ouverture), avec une lueur de couchant qui s'éteint à la fin
    const wipe = K.easeInOut(K.inv(52.85, 53.35, t));
    if (wipe <= 0) return;
    g.save(); g.beginPath(); g.arc(540, 1080, wipe * 2300, 0, 7); g.clip();
    K.studio();
    const glow = (1 - K.inv(EXIT, LIFT + 0.2, t)) * Math.min(1, K.inv(52.9, 53.6, t));
    if (glow > 0) { const rg = g.createRadialGradient(540, 1100, 60, 540, 1100, 1000); rg.addColorStop(0, `rgba(255,205,140,${0.55 * glow})`); rg.addColorStop(1, 'rgba(255,205,140,0)'); g.fillStyle = rg; g.fillRect(0, 0, K.W, K.H); }
    // planète : naît du point, grandit, tourne, se réduit pour la signature, puis s'enfonce et disparaît
    const born = K.sp(t - 52.95, 'heavy'), shrink = K.sp(t - 54.2, 'default'), out = 1 - K.easeIn(K.inv(EXIT, EXIT + 0.4, t));
    const R = K.lerp(R0, R1, shrink) * born * K.lerp(0.6, 1, out), cx = K.lerp(C0[0], C1[0], shrink), cy = K.lerp(C0[1], C1[1], shrink) + (1 - out) * 260;
    const rot = -(t - 53) * 0.32;
    if (R > 2 && out > 0) planet(t, cx, cy, R, rot, out);
    wordmark(t);
    K.headline(t, [[{ w: 'Découvrez.' }, { w: 'Vivez.' }, { w: 'Revenez.', it: true }]], { x: 540, y: 610, px: 64, align: 'center', tIn: 55.25, tOut: EXIT, underline: false, stagger: 0.14 });
    cta(t);
    g.restore();
  }
  window.SCENES.push({ from: 52.85, to: 59.01, draw });
  // boucle : le téléphone remonte (t - 59 < 0), l'épingle retombe dedans → image 59 = image 0
  window.SCENES.push({ from: LIFT + 0.1, to: 59.01, draw: (t) => window.SCENES[0].draw(t - 59) });
  // l'épingle : se pose au sommet de la planète, puis s'envole et devient l'épingle qui tombe dans le téléphone (t = -0,45)
  const HAND = 58.55;
  function pinDraw(t) {
    const drop = K.sp(t - 55.5, 'heavy'); if (drop <= 0.01) return;
    const topY = C1[1] - R1 - 4, u = K.easeInOut(K.inv(LIFT, HAND, t));
    const end = window.S01.pinPose(-0.45);
    const x = K.lerp(540, end.x, u), y = K.lerp(K.lerp(-200, topY, Math.min(1, drop)), end.y, u) - Math.sin(u * Math.PI) * 220;
    const sq0 = t > 55.65 && t < 56.3 ? 1 + 0.2 * Math.sin((t - 55.65) * 20) * Math.exp(-(t - 55.65) * 8) : 1;
    g.save(); g.translate(x, y); g.rotate(end.rot * u); g.transform(1, 0, end.skew * u, 1, 0, 0); g.scale(1 / K.lerp(sq0, 1, u), K.lerp(sq0, end.sq, u));
    K.softShadow(0, 6, 40 * (1 - u), 12, 0.35 * (1 - u)); K.pin(0, 0, K.lerp(120, 150, u), 1, 1); g.restore();
    const tt = t - 55.67; if (tt > 0 && tt < 0.9) { g.strokeStyle = `rgba(255,217,138,${0.8 * (1 - tt / 0.9)})`; g.lineWidth = 4; g.beginPath(); g.ellipse(540, topY, 40 + tt * 260, (40 + tt * 260) * 0.3, 0, 0, 7); g.stroke(); }
  }
  window.SCENES.push({ from: 55.45, to: HAND, draw: pinDraw });
})();
