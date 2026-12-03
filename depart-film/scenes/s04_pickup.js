// Chapitre 4 — 16,9 → 28,0 s : SÉQUENCE SIGNATURE. L'épingle se plante sur un hôtel miniature de Djerba,
// le 4x4 blanc sort du sol, le fil GPS se trace, la caméra suit le véhicule (rond-point, avenue de palmiers,
// route côtière), arrivée, descente au niveau du sol, accueil, bagages, portière → plongée dans le liseré doré.
(function () {
  const { K, C3, A, WORLD } = window, g = K.g, P = K.PAL;
  const rng = window.Motion.rng;
  const HOTEL = [30, 52, 0], PARK = [30, 37.2], PARK_H = 0;

  // ---------- itinéraire du véhicule ----------
  const RB = [-30, -14], RBR = 8;
  const rbPts = [180, 225, 270, 315, 0, 45, 90].map((a) => [RB[0] + Math.cos(a * Math.PI / 180) * RBR, RB[1] + Math.sin(a * Math.PI / 180) * RBR]);
  const WAY = [[-110, -14], [-80, -14], [-55, -14], ...rbPts, [-30, 6], [-30, 20], [-25, 28.5], [-12, 30.5], [6, 30.5], [17, 31], [24, 35], [30, 37.2]];
  const PATH = WORLD.smoothPath(WAY, 8);
  const segL = []; let TOT = 0; for (let i = 1; i < PATH.length; i++) { const l = Math.hypot(PATH[i][0] - PATH[i - 1][0], PATH[i][1] - PATH[i - 1][1]); segL.push(l); TOT += l; }
  function at(s) { // position + cap à l'abscisse curviligne s
    s = K.clamp(s, 0, TOT); let acc = 0;
    for (let i = 0; i < segL.length; i++) { if (acc + segL[i] >= s) { const u = (s - acc) / segL[i], a = PATH[i], b = PATH[i + 1];
      return { x: K.lerp(a[0], b[0], u), y: K.lerp(a[1], b[1], u), h: Math.atan2(b[1] - a[1], b[0] - a[0]) }; } acc += segL[i]; }
    const a = PATH[PATH.length - 2], b = PATH[PATH.length - 1]; return { x: b[0], y: b[1], h: Math.atan2(b[1] - a[1], b[0] - a[0]) };
  }
  const D0 = 19.85, D1 = 24.7;                     // départ / arrivée
  function prog(t) { // profil de vitesse : accélération, croisière, freinage (fraction 0..1)
    const x = K.clamp((t - D0) / (D1 - D0)), a = 0.16;
    if (x < a) return x * x / (2 * a * (1 - a));
    if (x > 1 - a) return 1 - (1 - x) * (1 - x) / (2 * a * (1 - a));
    return (x - a / 2) / (1 - a);
  }
  const heading = (s) => { const a = at(Math.max(0, s - 1.2)), b = at(Math.min(TOT, s + 1.2)); return Math.atan2(b.y - a.y, b.x - a.x); };

  // ---------- la ville (fixe, déterministe) ----------
  const r = rng(77); const HOUSES = [];
  const roadNear = (x, y) => Math.abs(y + 14) < 7 || Math.abs(x + 30) < 6 && y > -14 && y < 30 || Math.abs(y - 30.5) < 6.5 || Math.hypot(x - RB[0], y - RB[1]) < 14;
  for (let i = 0; i < 260 && HOUSES.length < 70; i++) {
    const x = -120 + r() * 220, y = -70 + r() * 98; const w = 5 + r() * 5, d = 5 + r() * 4;
    if (roadNear(x, y) || (x > 2 && x < 60 && y > 26)) continue;
    if (HOUSES.some((h) => Math.abs(h.x - x) < (h.w + w) / 2 + 1.5 && Math.abs(h.y - y) < (h.d + d) / 2 + 1.5)) continue;
    HOUSES.push({ x, y, w, d, h: 3 + r() * 4, dome: r() > 0.7, door: r() > 0.5 ? P.blueDoor : '#2F7F8F', tone: r() });
  }
  const PALMS = [];
  for (let x = -105; x <= 95; x += 11) { PALMS.push([x, -20.5, 1]); PALMS.push([x + 5, -7.5, 0.9]); }
  for (let x = -100; x <= 100; x += 10) if (x < 4 || x > 58) PALMS.push([x, 36.5, 1.1]); else PALMS.push([x, 24.5, 1]);
  for (let y = -2; y <= 22; y += 9) { PALMS.push([-37, y, 1]); PALMS.push([-23, y + 4, 0.9]); }
  const HOTEL_PALMS = [[19, 47], [41, 47], [20, 69], [40, 69], [24, 72], [36, 72], [12, 74], [48, 74], [5, 50], [55, 50]];

  function roadStrip(cam, pts, w, style) {
    const L = [], Rr = [];
    for (let i = 0; i < pts.length; i++) { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)]; const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1;
      L.push([pts[i][0] - dy / l * w / 2, pts[i][1] + dx / l * w / 2, 0.02]); Rr.push([pts[i][0] + dy / l * w / 2, pts[i][1] - dx / l * w / 2, 0.02]); }
    // par tronçons pour un découpage correct près de la caméra
    for (let i = 0; i < pts.length - 1; i++) C3.fillClip(cam, [L[i], L[i + 1], Rr[i + 1], Rr[i]], style);
  }

  function drawTown(cam, t, buildGrow, glowS) {
    const nearCull = 46 * K.sp(t - 25.15, 'heavy'); const far = (x, y) => cam.depth([x, y, 0]) > nearCull;
    // sol, plage, mer
    C3.fillClip(cam, [[-400, -300, 0], [400, -300, 0], [400, 70, 0], [-400, 70, 0]], '#E9DCC3');
    C3.fillClip(cam, [[-400, 66, 0], [400, 66, 0], [400, 80, 0], [-400, 80, 0]], '#F2E2BF');
    const sea = C3.fillClip(cam, [[-400, 78, 0], [400, 78, 0], [400, 600, 0], [-400, 600, 0]], null);
    if (sea) { const a = cam.p([0, 78, 0]), b = cam.p([0, 200, 0]); const gr = g.createLinearGradient(0, a[1], 0, b[1]); gr.addColorStop(0, '#7FD9CE'); gr.addColorStop(0.25, '#3CC4C0'); gr.addColorStop(1, '#127A98'); g.fillStyle = gr; g.fill(); }
    // écume
    g.save(); g.strokeStyle = 'rgba(255,255,255,0.8)'; g.lineWidth = Math.max(1.5, cam.p([0, 78, 0])[3] * 0.3); g.beginPath();
    for (let x = -200; x <= 200; x += 4) { const q = cam.p([x, 78.4 + Math.sin(x * 0.2 + t * 2) * 0.5, 0.01]); x === -200 ? g.moveTo(q[0], q[1]) : g.lineTo(q[0], q[1]); } g.stroke(); g.restore();
    // reflets sur la mer
    const rr = rng(3); g.save(); for (let i = 0; i < 60; i++) { const x = -150 + rr() * 300, y = 82 + rr() * 80, ph = rr() * 6; const k = 0.5 + 0.5 * Math.sin(t * 2 + ph); if (k < 0.4) continue;
      const a = cam.p([x, y, 0.02]), b = cam.p([x + 2.5, y, 0.02]); g.strokeStyle = `rgba(255,255,255,${0.5 * k})`; g.lineWidth = Math.max(1, a[3] * 0.2); g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); } g.restore();
    // jardins de l'hôtel + piscine
    C3.fillClip(cam, [[2, 42, 0.01], [58, 42, 0.01], [58, 66, 0.01], [2, 66, 0.01]], '#A9B874');
    const pool = C3.fillClip(cam, [[20, 54, 0.03], [40, 54, 0.03], [40, 64, 0.03], [20, 64, 0.03]], null);
    if (pool) { const a = cam.p([20, 54, 0]), b = cam.p([40, 64, 0]); const gr = g.createLinearGradient(a[0], a[1], b[0], b[1]); gr.addColorStop(0, '#6FE0D8'); gr.addColorStop(1, '#22A9B9'); g.fillStyle = gr; g.fill();
      g.strokeStyle = '#FBF8F2'; g.lineWidth = Math.max(2, a[3] * 0.5); g.stroke();
      const pr = rng(8); g.save(); g.clip(); for (let i = 0; i < 14; i++) { const x = 21 + pr() * 18, y = 55 + pr() * 8; const q = cam.p([x + Math.sin(t * 1.5 + i) * 0.4, y, 0.04]);
        g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = Math.max(1, q[3] * 0.12); g.beginPath(); g.ellipse(q[0], q[1], q[3] * 1.2, q[3] * 0.4, 0, 0, 7); g.stroke(); } g.restore(); }
    // parvis
    C3.fillClip(cam, [[16, 33.5, 0.02], [46, 33.5, 0.02], [46, 43, 0.02], [16, 43, 0.02]], '#F1E7D4');
    // routes
    const asphalt = '#B3A894';
    roadStrip(cam, [[-200, -14], [200, -14]], 9, asphalt);
    roadStrip(cam, [[-30, -6], [-30, 22], [-25, 28.5], [-12, 30.5], [200, 30.5]], 8, asphalt);
    roadStrip(cam, [[-200, 30.5], [-25, 28.5]], 8, asphalt);
    roadStrip(cam, [[-30, -22], [-30, -60]], 8, asphalt);
    roadStrip(cam, [[17, 31], [24, 35], [30, 37]], 6, asphalt);
    { const ring = []; for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2; ring.push([RB[0] + Math.cos(a) * (RBR + 4.5), RB[1] + Math.sin(a) * (RBR + 4.5), 0.02]); } C3.fillClip(cam, ring, asphalt);
      const isl = []; for (let i = 0; i < 32; i++) { const a = i / 32 * Math.PI * 2; isl.push([RB[0] + Math.cos(a) * (RBR - 3.5), RB[1] + Math.sin(a) * (RBR - 3.5), 0.04]); } C3.fillClip(cam, isl, '#A9B874'); }
    // marquages
    g.save(); g.setLineDash([10, 14]); g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 2;
    for (const [a, b] of [[[-200, -14], [-38, -14]], [[-22, -14], [200, -14]], [[-12, 30.5], [200, 30.5]]]) { const pa = cam.depth([...a, 0]) > 2 && cam.depth([...b, 0]) > 2; if (!pa) continue; const A1 = cam.p([...a, 0.03]), B1 = cam.p([...b, 0.03]); g.beginPath(); g.moveTo(A1[0], A1[1]); g.lineTo(B1[0], B1[1]); g.stroke(); }
    g.restore();
    // la route sous le véhicule s'illumine
    const gA = 1 - K.sp(t - 24.9, 'default');
    if (glowS > 0 && gA > 0.01) { const s0 = Math.max(0, glowS - 22); const pts = []; for (let s = s0; s <= glowS; s += 1) { const p = at(s); pts.push(cam.p([p.x, p.y, 0.05])); }
      if (pts.length > 1) { g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; const w = pts[pts.length - 1][3];
        const gr = g.createLinearGradient(pts[0][0], pts[0][1], pts[pts.length - 1][0], pts[pts.length - 1][1]); gr.addColorStop(0, 'rgba(255,217,138,0)'); gr.addColorStop(1, `rgba(255,217,138,${0.55 * gA})`);
        g.strokeStyle = gr; g.lineWidth = w * 3.4; K.strokePts(pts); g.lineWidth = w * 1.2; K.strokePts(pts); g.restore(); } }
    // ---------- volumes triés ----------
    const L = C3.list(), sh = [];
    for (const h of HOUSES) { if (!far(h.x, h.y)) continue; const gr = K.sp(buildGrow - (h.y + 70) / 400 - 0.02 * h.tone, 'heavy'); if (gr <= 0.01) continue;
      sh.push(...A.djerbaHouse(L, cam, h.x, h.y, Math.min(h.w, h.d), gr, 0, { dome: h.dome, door: h.door })); }
    // hôtel : ailes, lobby à arcades, portail
    const hg = (d) => K.sp(buildGrow * 1.2 - d, 'heavy');
    const arches = (n, open = false) => (i, q, nrm) => {
      if (Math.abs(nrm[1]) < 0.5 && Math.abs(nrm[0]) < 0.5) return; const m = (a, b, t) => [K.lerp(a[0], b[0], t), K.lerp(a[1], b[1], t)];
      for (let k = 0; k < n; k++) for (let row = 0; row < (open ? 1 : 2); row++) {
        const u0 = (k + 0.25) / n, u1 = (k + 0.75) / n, v0 = open ? 0.0 : 0.12 + row * 0.45, v1 = open ? 0.62 : v0 + 0.3;
        const bl = m(m(q[0], q[1], u0), m(q[3], q[2], u0), v0), br = m(m(q[0], q[1], u1), m(q[3], q[2], u1), v0);
        const tl = m(m(q[0], q[1], u0), m(q[3], q[2], u0), v1), trr = m(m(q[0], q[1], u1), m(q[3], q[2], u1), v1);
        const top = m(m(q[0], q[1], (u0 + u1) / 2), m(q[3], q[2], (u0 + u1) / 2), v1 + (v1 - v0) * 0.28);
        g.beginPath(); g.moveTo(bl[0], bl[1]); g.lineTo(tl[0], tl[1]); g.quadraticCurveTo(top[0] - (trr[0] - tl[0]) * 0.0, top[1], trr[0], trr[1]); g.lineTo(br[0], br[1]); g.closePath();
        g.fillStyle = open ? 'rgba(70,55,40,0.55)' : K.rgba(C3.lit(row ? '#2F7F8F' : P.blueDoor, nrm, 0.6)); g.fill(); } };
    const bx = (o, d) => { const b = C3.box(L, cam, { ...o, h: o.h * hg(d), color: o.color || P.white }); sh.push(b.shadow); };
    bx({ x: 12, y: 57, w: 10, d: 24, h: 9, deco: arches(5) }, 0.05);
    bx({ x: 48, y: 57, w: 10, d: 24, h: 9, deco: arches(5) }, 0.1);
    bx({ x: 30, y: 46.5, w: 16, d: 7, h: 6, deco: arches(4, true) }, 0.0);
    bx({ x: 30, y: 49, w: 8, d: 5, h: 8.5 }, 0.15);
    { const dd = cam.p([30, 49, 8.5])[2]; L.add(dd - 0.4, () => { if (hg(0.3) > 0.5) C3.dome(cam, 30, 49, 8.5 * hg(0.15), 2.6 * K.clamp((hg(0.3) - 0.5) * 2)); }); }
    // transats
    for (let i = 0; i < 6; i++) bx({ x: 21.5 + i * 3.4, y: 66.8, w: 1.2, d: 2.4, h: 0.5, color: '#F3D9A6' }, 0.4);
    // parasols (disques terre cuite)
    for (let i = 0; i < 3; i++) { const q = cam.p([23 + i * 7, 68.2, 2.2]); L.add(q[2], () => { if (hg(0.5) < 0.3) return; g.fillStyle = P.terracotta; g.beginPath(); g.ellipse(q[0], q[1], q[3] * 1.6 * hg(0.5), q[3] * 0.7 * hg(0.5), 0, 0, 7); g.fill(); }); }
    // palmiers
    const palmAt = (x, y, s, gr) => { const c = cam.p([x, y, 0]); if (cam.depth([x, y, 0]) < 3 || !far(x, y)) return; L.add(c[2], () => { const hp = s * 7 * c[3];
      K.softShadow(c[0] + hp * 0.25, c[1] + 2, hp * 0.32 * gr, hp * 0.08, 0.28); A.palm(c[0], c[1], hp, { grow: gr, sway: t, seed: (x * 13 + y * 7) | 0 }); }); };
    for (const [x, y, s] of PALMS) palmAt(x, y, s, K.sp(buildGrow - (y + 70) / 400 - 0.06, 'playful'));
    for (const [x, y] of HOTEL_PALMS) palmAt(x, y, 1.15, K.sp(buildGrow * 1.2 - 0.25, 'playful'));
    palmAt(RB[0], RB[1], 1.3, K.sp(buildGrow - 0.2, 'playful'));
    return { L, sh };
  }

  // ---------- caméra ----------
  function camAt(t, V) {
    const MID = [-35, 12, 0], GROUND = [28.6, 36.4, 1.3];
    const a1 = K.sp(t - 18.15, 'default'), a2 = K.sp(t - 19.55, 'default'), a3 = K.sp(t - 25.15, 'heavy');
    const lerp3 = (p, q, u) => [K.lerp(p[0], q[0], u), K.lerp(p[1], q[1], u), K.lerp(p[2], q[2], u)];
    let T = lerp3(HOTEL, MID, a1); T = lerp3(T, [V.x, V.y + 4, 0], a2); T = lerp3(T, GROUND, a3);
    const dist = K.tr(t, [[16.6, 330], [18.15, 760], [19.55, 235], [25.15, 36]], 'default');
    const pitch = K.tr(t, [[16.6, 57], [18.15, 64], [19.55, 47], [25.15, 6.5]], 'default');
    const yaw = K.tr(t, [[16.6, -104], [18.15, -94], [19.55, -104], [25.15, -64]], 'default') + 20 * K.smooth(K.inv(19.6, 24.8, t)) * (1 - a3);
    return C3.camera({ target: T, dist, yaw, pitch, fov: 20, cx: 540, cy: K.lerp(1060, 1000, a3) });
  }

  // ---------- interface de navigation (illustrative) ----------
  function navUI(t, frac) {
    const inn = K.sp(t - 18.9, 'snappy') * (1 - K.sp(t - 25.2, 'snappy'));
    if (inn <= 0.01) return;
    g.save(); g.globalAlpha *= inn; g.translate(0, (1 - inn) * -60);
    const x = 60, y = 270, w = 960, h = 190;
    K.glass(x, y, w, h, 40, { tint: 'rgba(255,251,244,0.84)', shadow: 0.25 });
    // icône véhicule
    g.fillStyle = P.night; g.beginPath(); g.arc(x + 78, y + 72, 40, 0, 7); g.fill();
    A.vehicleSide('suv', x + 78, y + 92, 0.12, { wheel: t * 10 });
    K.label('Prise en charge', x + 140, y + 54, { px: 26, w: 500, color: '#6B7780' });
    K.label('Votre hôtel · Djerba', x + 140, y + 92, { px: 34, w: 600, color: P.night });
    const km = Math.max(0, 2.4 * (1 - frac));
    K.label(km.toFixed(1).replace('.', ',') + ' km', x + w - 40, y + 74, { px: 44, w: 700, color: P.night, align: 'right' });
    // barre de progression avec perle
    const bx0 = x + 40, bx1 = x + w - 40, by = y + 148;
    g.lineCap = 'round'; g.strokeStyle = 'rgba(11,34,51,0.1)'; g.lineWidth = 10; g.beginPath(); g.moveTo(bx0, by); g.lineTo(bx1, by); g.stroke();
    K.thread([[bx0, by], [bx1, by]], 0, Math.max(0.01, frac), 8, 1, true);
    g.restore();
  }
  function toast(t) {
    const inn = K.sp(t - 24.75, 'snappy') * (1 - K.sp(t - 25.9, 'snappy'));
    if (inn <= 0.01) return;
    g.save(); g.globalAlpha *= Math.min(1, inn); const y = 500 + (1 - inn) * -80;
    K.glass(110, y, 860, 150, 75, { tint: 'rgba(11,34,51,0.9)', shadow: 0.3 });
    g.fillStyle = P.gold; g.beginPath(); g.arc(190, y + 75, 44, 0, 7); g.fill();
    g.strokeStyle = P.night; g.lineWidth = 8; g.lineCap = 'round'; g.lineJoin = 'round';
    K.strokePts(K.subPath([[170, y + 76], [185, y + 92], [212, y + 62]], 0, K.easeOut(K.inv(24.85, 25.1, t))));
    K.label('Votre chauffeur est arrivé', 260, y + 58, { px: 36, w: 600, color: P.paper });
    K.label('4x4 blanc · devant l’entrée', 260, y + 102, { px: 26, w: 500, color: 'rgba(251,246,236,0.7)' });
    g.restore();
  }

  // ---------- personnages au sol ----------
  const PEOPLE = [
    { c: { top: '#F2EEE6', bottom: '#3B5566', skin: '#C98E64', hair: '#2A1D14', hat: '#E8D3A8' }, from: [29.5, 43.2], to: [25.6, 34.9], t0: 26.15, h: 1.75 },
    { c: { top: P.terracotta, bottom: '#E8DCC6', skin: '#E2B08A', hair: '#6B4A2E', scarf: P.gold }, from: [31.0, 43.4], to: [26.9, 34.7], t0: 26.25, h: 1.66 },
    { c: { top: P.turquoise, bottom: '#2F4A5C', skin: '#E2B08A', hair: '#3A2A1C' }, from: [30.3, 43.0], to: [24.6, 34.6], t0: 26.32, h: 1.12, child: true },
  ];
  const DRIVER = { c: { top: '#FBF8F2', bottom: '#1F2E38', skin: '#9C6A45', hair: '#1D1612' }, pos: [28.6, 35.0], h: 1.8 };

  function groundLife(L, cam, t, doorOpen) {
    const show = K.inv(25.7, 26.0, t); if (show <= 0) return;
    const add = (x, y, fn) => { const q = cam.p([x, y, 0]); L.add(q[2], () => fn(q)); };
    PEOPLE.forEach((p, i) => {
      const w = K.easeInOut(K.inv(p.t0, p.t0 + 0.75, t));
      const enter = K.easeInOut(K.inv(27.05 + i * 0.08, 27.35 + i * 0.08, t));
      let x = K.lerp(p.from[0], p.to[0], w), y = K.lerp(p.from[1], p.to[1], w);
      x = K.lerp(x, 29.4, enter); y = K.lerp(y, 35.9, enter);
      if (enter >= 1) return;
      add(x, y, (q) => { g.save(); g.globalAlpha *= show * (1 - K.clamp((enter - 0.6) / 0.4)); const hp = p.h * q[3];
        K.softShadow(q[0], q[1], hp * 0.22, hp * 0.05, 0.3);
        A.person(q[0], q[1], hp, p.c, { walk: w < 1 ? (t - p.t0) * 1.8 : 0, flip: x < p.to[0] - 0.1 ? 1 : -1, child: p.child, wave: i === 0 && w >= 1 && enter <= 0 ? (t - 26.9) : 0 });
        // valise à roulettes pour les adultes
        if (i < 2 && enter < 0.3 && K.sp(t - 26.95 - i * 0.08, 'snappy') < 0.5) A.suitcase(q[0] + hp * 0.22, q[1], hp * 0.24, hp * 0.36, i ? '#C4623A' : '#2F7F8F');
        g.restore(); });
    });
    // bagages chargés à l'arrière par le chauffeur
    for (let i = 0; i < 2; i++) { const lift = K.sp(t - 26.95 - i * 0.08, 'snappy'); if (lift < 0.5 || lift > 0) {} const u = K.easeInOut(K.inv(26.95 + i * 0.1, 27.25 + i * 0.1, t));
      if (u <= 0 || u >= 1) continue; const x = K.lerp(25.6 + i * 1.3, 26.0, u), y = K.lerp(34.9, 37.2, u), z = Math.sin(u * Math.PI) * 1.2 + 0.4;
      const q = cam.p([x, y, z]); L.add(q[2] - 1, () => { const hp = 1.7 * q[3]; A.suitcase(q[0], q[1], hp * 0.24, hp * 0.36, i ? '#C4623A' : '#2F7F8F'); }); }
    // chauffeur : accueille (salue), ouvre la portière
    add(DRIVER.pos[0], DRIVER.pos[1], (q) => { g.save(); g.globalAlpha *= show; const hp = DRIVER.h * q[3]; K.softShadow(q[0], q[1], hp * 0.22, hp * 0.05, 0.3);
      A.person(q[0], q[1], hp, DRIVER.c, { wave: t > 26.0 && t < 26.8 ? t - 26.0 : 0, point: t > 26.8 && t < 27.3 ? 1 : 0, flip: -1 }); g.restore(); });
  }

  // portière arrière (côté caméra) : charnière à l'avant, s'ouvre vers l'extérieur
  function door(cam, ang, x, y, hd) {
    const c = Math.cos(hd), s = Math.sin(hd);
    const W = (u, v, z) => cam.p([x + u * c - v * s, y + u * s + v * c, z]);
    const hinge = 0.12, len = 1.08, v0 = -1.0;
    const fu = hinge - Math.cos(ang) * len, fv = v0 - Math.sin(ang) * len;
    // ouverture sombre (habitacle)
    if (ang > 0.02) { K.poly([W(hinge, v0, 0.55), W(hinge - len, v0, 0.55), W(hinge - len, v0, 1.9), W(hinge, v0, 1.9)]); g.fillStyle = '#3A3430'; g.fill(); }
    const q = [W(hinge, v0, 0.5), W(fu, fv, 0.5), W(fu, fv, 1.95), W(hinge, v0, 1.95)];
    const n = C3.norm([Math.sin(ang) * c - (-Math.cos(ang)) * 0, 0, 0]);
    K.poly(q); g.fillStyle = K.rgba(C3.lit('#F7F6F2', [-s * Math.cos(ang) - c * Math.sin(ang) * 0.6, c * Math.cos(ang) - s * Math.sin(ang) * 0.6 - 0.2, 0.1], 0.88)); g.fill();
    // vitre de portière
    const m = (a, b, u) => [K.lerp(a[0], b[0], u), K.lerp(a[1], b[1], u)];
    const g1 = m(q[0], q[3], 0.52), g2 = m(q[1], q[2], 0.52), g3 = m(q[1], q[2], 0.92), g4 = m(q[0], q[3], 0.92);
    const ins = (p, o) => m(p, o, 0.08);
    K.poly([ins(g1, g3), ins(g2, g4), ins(g3, g1), ins(g4, g2)]); g.fillStyle = '#2A3A43'; g.fill();
    // liseré doré de la portière
    const l1 = m(q[0], q[3], 0.34), l2 = m(q[1], q[2], 0.34); g.strokeStyle = P.gold; g.lineWidth = Math.max(2, q[0][3] * 0.05); g.beginPath(); g.moveTo(l1[0], l1[1]); g.lineTo(l2[0], l2[1]); g.stroke();
    return { l1, l2 };
  }

  let lastStripe = null;
  function draw(t) {
    const frac = prog(t), s = frac * TOT, V = at(s), hd = t < D0 ? heading(0) : heading(s);
    const cam = camAt(t, V);
    // ciel (visible quand la caméra descend)
    const sky = g.createLinearGradient(0, 0, 0, 1200); sky.addColorStop(0, '#9FD0DC'); sky.addColorStop(0.5, '#F5E6CC'); sky.addColorStop(1, '#F3E3C6');
    g.fillStyle = sky; g.fillRect(0, 0, K.W, K.H);
    // révélation depuis la pointe de l'épingle
    const rev = K.easeOut(K.inv(16.9, 17.45, t));
    g.save(); g.beginPath(); g.arc(540, 1040, rev * 2300, 0, 7); g.clip();
    // zoom final dans le liseré doré
    const zIn = K.easeIn(K.inv(27.62, 28.0, t));
    const buildGrow = K.inv(17.05, 18.4, t) * 1.0 + K.inv(17.05, 18.4, t) * 0.25;
    const { L, sh } = drawTown(cam, t, buildGrow, t > D0 ? s : 0);
    // fil GPS : du véhicule à l'hôtel, consommé par le véhicule
    const draw0 = K.easeInOut(K.inv(18.95, 19.85, t));
    if (draw0 > 0 && t < 25.0) { const pts = []; for (let k = 0; k <= 160; k++) { const p = at(K.lerp(s, TOT, k / 160)); pts.push(cam.p([p.x, p.y, 0.12])); }
      K.thread(pts, 0, draw0, Math.max(4, pts[0][3] * 0.7), 1 - K.inv(24.6, 25.0, t)); }
    for (const f of sh) f();
    // véhicule : sort du sol (ressort), roule
    const rise = K.sp(t - 18.55, 'heavy');
    const speed = t > D0 && t < D1 ? 1 : 0;
    const doorAng = t < 25.9 ? 0 : 1.15 * K.sp(t - 26.05, 'snappy') - 1.15 * K.sp(t - 27.42, 'snappy');
    const vx = t < D0 ? at(0).x : V.x, vy = t < D0 ? at(0).y : V.y;
    const vDepth = cam.p([vx, vy, 1])[2];
    let stripe = null;
    L.add(vDepth, () => {
      g.save(); g.globalAlpha *= K.clamp(rise * 3);
      if (rise > 0.01) { const glowQ = cam.p([vx, vy, 0]); const gr = g.createRadialGradient(glowQ[0], glowQ[1], 0, glowQ[0], glowQ[1], glowQ[3] * 6);
        gr.addColorStop(0, `rgba(255,217,138,${0.45 * speed + 0.15})`); gr.addColorStop(1, 'rgba(255,217,138,0)'); g.fillStyle = gr; g.beginPath(); g.ellipse(glowQ[0], glowQ[1], glowQ[3] * 6, glowQ[3] * 3.4, 0, 0, 7); g.fill(); }
      A.suv3d(cam, vx, vy, t < D0 ? heading(0) : hd, { z: (rise - 1) * 2.2, bob: speed * Math.sin(t * 13) * 0.025 + (t > D1 ? 0.04 * Math.sin((t - D1) * 18) * Math.exp(-(t - D1) * 5) : 0), wheel: -s / 0.42, lights: rise > 0.9 ? 0.5 : 0 });
      if (t > 25.6) stripe = door(cam, Math.max(0, doorAng), vx, vy, hd);
      g.restore();
    });
    groundLife(L, cam, t, doorAng);
    L.draw();
    // repère de l'hôtel + épingle plantée
    const hq = cam.p([30, 46.5, 8]);
    const pinFall = K.inv(16.9, 17.3, t), land = t >= 17.3;
    const pinY = land ? hq[1] : K.lerp(1000 + 0.5 * 5200 * 0.0025, hq[1], pinFall * pinFall);
    const sq = land ? 1 + 0.3 * Math.sin((t - 17.3) * 20) * Math.exp(-(t - 17.3) * 6) : 1;
    const pinA = 1 - K.inv(19.2, 19.6, t) + K.inv(24.9, 25.2, t) * (1 - K.inv(25.4, 25.7, t));
    if (pinA > 0.01) { g.save(); g.translate(land ? hq[0] : K.lerp(540, hq[0], pinFall), pinY); g.scale(1 / sq, sq); K.pin(0, 0, 120, pinA, 1); g.restore();
      const lb = K.sp(t - 17.45, 'snappy') * (1 - K.inv(19.0, 19.4, t));
      if (lb > 0.01) { g.save(); g.globalAlpha *= lb; g.font = K.F.ui(30, 600); const w = g.measureText('Votre hôtel').width + 48;
        K.glass(hq[0] - w / 2, hq[1] - 210, w, 62, 31, { shadow: 0.15 }); K.label('Votre hôtel', hq[0], hq[1] - 178, { px: 30, w: 600, color: P.night, align: 'center' }); g.restore(); } }
    g.restore(); // fin révélation
    // plongée dans le liseré doré de la portière fermée → devient la route du chapitre suivant
    if (zIn > 0 && stripe) {
      const mx = (stripe.l1[0] + stripe.l2[0]) / 2, my = (stripe.l1[1] + stripe.l2[1]) / 2;
      const img = g.getImageData(0, 0, K.W, K.H); // copie de l'image courante
      const z = 1 + zIn * 22; const off = document.createElement('canvas'); off.width = K.W; off.height = K.H; off.getContext('2d').putImageData(img, 0, 0);
      g.fillStyle = '#FBF8F2'; g.fillRect(0, 0, K.W, K.H);
      g.save(); g.translate(540, 1100); g.scale(z, z); g.translate(-mx, -my); g.drawImage(off, 0, 0); g.restore();
    }
    navUI(t, frac); toast(t);
    K.headline(t, [[{ w: 'Votre' }, { w: 'aventure' }, { w: 'commence' }], [{ w: 'à', it: true }, { w: 'votre', it: true }, { w: 'hôtel.', it: true }]], { x: 84, y: 1250, px: 96, tIn: 26.1, tOut: 27.5 });
  }
  window.SCENES.push({ from: 16.9, to: 28.0, draw });
  window.S04 = { PATH, at };
})();
