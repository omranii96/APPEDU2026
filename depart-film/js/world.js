// world.js — Djerba miniature vue du ciel (plans 2 et 3) : hôtel, coche « Done », la Ligne, l'île, le bac.
const World = (() => {
  // ---- géographie stylisée (km, x vers l'est, y vers le sud) ----
  const ISLAND = [[-4, -12.5], [0, -12.2], [5, -11.5], [9, -9], [12, -6], [14, -2], [14.5, 2], [12, 5], [9, 8.5], [5, 10], [0, 11],
    [-5, 10.5], [-9, 9], [-12, 7], [-13.5, 4], [-13, 0], [-12.5, -4], [-11, -8], [-8, -11]];
  const ISL = catmull([...ISLAND, ISLAND[0]], 0.25, 4, 60);
  const MAIN = catmull([[-80, -60], [-48, -32], [-30, -15], [-22, -5], [-18, 3], [-16.6, 8.2], [-13, 13.8], [-6, 15.6], [2, 16.6], [10, 17.2], [20, 15.5], [32, 22], [60, 40]], 0.3, 4, 80)
    .concat([[60, 160], [-260, 160], [-260, -60]]);
  const SPIT = catmull([[-1.2, -12.2], [0.2, -13.6], [2.2, -14.7], [4.4, -15.0], [6.0, -14.4]], 0.1);

  // repère local de l'hôtel (a le long de la côte vers le SE, b vers la mer au NE)
  const U = [Math.SQRT1_2, Math.SQRT1_2], V = [Math.SQRT1_2, -Math.SQRT1_2];
  // place l'hôtel à 0,34 km de la vraie côte (polygone lissé)
  const H0 = (() => { const g0 = [10, -7.0]; let b = 0; while (inPoly(g0[0] + b * V[0], g0[1] + b * V[1], ISL) && b < 5) b += 0.002; return [g0[0] + (b - 0.34) * V[0], g0[1] + (b - 0.34) * V[1]]; })();
  const loc = (a, b) => [H0[0] + a * U[0] + b * V[0], H0[1] + a * U[1] + b * V[1]];
  const S0 = 2000, C0 = loc(0, 0.115), R0 = -Math.PI / 4;

  // ---- caméra ----
  const T_MOVE = 3.75, T_END = 10.9;
  function zoomF(t) { return easeIO(inv(3.7, 7.0, t)); }
  const scaleAt = (t) => Math.exp(lerp(Math.log(S0), Math.log(46), zoomF(t)) + lerp(0, Math.log(27 / 46), easeIO(inv(8.6, 10.9, t))));
  function mk(cx, cy, s, rot) {
    const c = Math.cos(rot), sn = Math.sin(rot);
    return {
      cx, cy, s, rot,
      tf: (x, y) => { const dx = x - cx, dy = y - cy; return [W / 2 + (dx * c - dy * sn) * s, H / 2 + (dx * sn + dy * c) * s]; },
      itf: (X, Y) => { const rx = (X - W / 2) / s, ry = (Y - H / 2) / s; return [cx + rx * c + ry * sn, cy - rx * sn + ry * c]; },
    };
  }
  const CAM0 = mk(C0[0], C0[1], S0, R0);

  // ---- la route : coche (dessinée à l'écran, convertie en monde) puis l'île ----
  const DONE = { y: 430, size: 236 }; // mise en page du mot « Done »
  let route, sC, sE, sAjim, sJorf, headTab, marks = {};
  function build(doneWidth) {
    const x0 = W / 2 - (doneWidth + 150) / 2, xe = x0 + doneWidth + 18;
    DONE.x0 = x0;
    const A = [xe + 8, 352], B = [xe + 52, 408], Cc = [xe + 150, 250];
    const scr = [[xe + 240, 210], [985, 330], [1010, 640], [930, 950], [780, 1170], [610, 1268], [540, 1282]];
    const w = (p) => CAM0.itf(p[0], p[1]);
    const check = [A, B, Cc].map(w);
    const ckPts = catmull(check, 0.0005).slice(0, -1); // coin vif : on garde deux segments droits
    const checkPts = [check[0], check[1], check[2]];
    const swing = catmull([check[2], ...scr.map(w)], 0.002);
    const E = w([540, 1282]);
    const tail = catmull([E, w([440, 1322]), w([395, 1500]), loc(-0.09, -0.52), loc(-0.4, -0.78), loc(-1.4, -0.95), loc(-3.0, -1.0),
      [6.4, -10.4], [3.4, -11.5], [0.9, -11.7], [-2.2, -11.9], [-4.1, -11.6], [-4.6, -8.2], [-3.9, -4.2], [-4.6, 1.5], [-5.4, 6.4], [-6.2, 8.7],
      [-8.8, 8.6], [-11.0, 7.2], [-12.2, 6.6], [-13.0, 6.9]], 0.003, 6, 2000);
    const ferry = catmull([[-13.0, 6.9], [-14.2, 7.6], [-15.6, 8.3]], 0.003);
    const land = catmull([[-15.6, 8.3], [-16.6, 9.0], [-18.4, 9.6], [-19.6, 9.7]], 0.003);
    const pts = [...checkPts.slice(0, 2), ...swing.slice(0)];
    // la coche : A->B->C exactement ; puis l'envol
    const r1 = new Route([check[0], check[1]]);
    void r1;
    const all = [check[0], check[1], ...swing, ...tail.slice(1), ...ferry.slice(1), ...land.slice(1)];
    route = new Route(all);
    sC = Math.hypot(check[1][0] - check[0][0], check[1][1] - check[0][1]) + Math.hypot(check[2][0] - check[1][0], check[2][1] - check[1][1]);
    // positions caractéristiques
    const near = (p) => { let best = 0, bd = 1e9; for (let i = 0; i < route.p.length; i++) { const d = Math.hypot(route.p[i][0] - p[0], route.p[i][1] - p[1]); if (d < bd) { bd = d; best = i; } } return route.L[best]; };
    sE = near(E); sAjim = near([-13.0, 6.9]); sJorf = near([-15.6, 8.3]);
    marks.rasrmal = near([2.2, -11.6]); marks.houmt = near([-4.1, -11.6]); marks.guellala = near([-6.2, 8.7]);
    // tête de ligne au-delà de T_MOVE : vitesse écran ~ constante (∝ 1/s), départ et arrivée amortis
    headTab = []; let U2 = 0; const N = 3000;
    for (let i = 0; i <= N; i++) {
      const t = lerp(T_MOVE, T_END, i / N);
      headTab.push(U2);
      const rate = Math.pow(scaleAt(t), -0.8) * easeO(inv(T_MOVE, 4.7, t)) * (1 - 0.85 * easeI(inv(10.2, T_END, t)));
      U2 += rate;
    }
    const Ut = headTab[N]; headTab = headTab.map((u) => u / Ut);
    void pts; void ckPts;
  }
  function head(t) {
    if (t < 2.25) return 0;
    if (t < 2.75) { const x = inv(2.25, 2.75, t); return sC * (x < 0.35 ? 0.42 * easeO(x / 0.35) : 0.42 + 0.58 * easeIO((x - 0.35) / 0.65)); }
    if (t < 3.0) return sC;
    if (t < T_MOVE) return lerp(sC, sE, easeIO(inv(3.0, T_MOVE, t)));
    const f = inv(T_MOVE, T_END, t) * (headTab.length - 1), i = Math.floor(f), u = headTab[Math.min(i, headTab.length - 1)], u2 = headTab[Math.min(i + 1, headTab.length - 1)];
    return sE + (route.total - sE) * lerp(u, u2, f - i);
  }
  const carS = (t) => Math.max(sE, head(t) - 85 / scaleAt(t));
  function camAt(t) {
    const s = scaleAt(t), rot = R0 * (1 - zoomF(t));
    const cp = route.at(carS(Math.max(0, t - 0.22)));
    const follow = lerp(0, 1, easeIO(inv(3.5, 5.4, t)));
    let cx = lerp(C0[0], cp.x, follow), cy = lerp(C0[1], cp.y, follow);
    const wf = 0.55 * easeIO(inv(Math.log(140), Math.log(46), Math.log(s))) + 0.45 * easeIO(inv(8.6, 10.9, t));
    cx = lerp(cx, -4.6, wf); cy = lerp(cy, 0.2, wf);
    return mk(cx, cy, s, rot);
  }

  // ---- décor généré une fois ----
  const R = rng(4242);
  const OLIVES = [], MENZEL = [], HOTELS = [], HOUMT = [], JARS = [], FLAM = [], FIELDS = [], GLINT = [];
  (function () {
    while (OLIVES.length < 4200) { const x = lerp(-14, 15, R()), y = lerp(-13, 11.5, R()); if (inPoly(x, y, ISL)) OLIVES.push([x, y, 0.6 + R() * 0.7, R()]); }
    while (MENZEL.length < 340) { const x = lerp(-14, 15, R()), y = lerp(-13, 11.5, R()); if (inPoly(x, y, ISL)) MENZEL.push([x, y, R()]); }
    // hôtels le long de la zone touristique (côte NE puis E)
    const coast = catmull([[5.6, -11.2], [9, -8.6], [12, -5.6], [13.6, -2], [13.9, 1.5]], 0.05);
    for (let i = 0; i < coast.length; i += 7) { const [x, y] = coast[i]; if (Math.hypot(x - H0[0], y - H0[1]) < 0.7) continue; HOTELS.push([x - 0.35, y + 0.35, R()]); }
    for (let i = 0; i < 110; i++) { const a = R() * TAU, r = Math.sqrt(R()) * 1.4; HOUMT.push([-4.2 + Math.cos(a) * r, -11.2 + Math.sin(a) * r * 0.7, R(), i]); }
    for (let i = 0; i < 36; i++) { const a = R() * TAU, r = Math.sqrt(R()) * 0.9; JARS.push([-6.4 + Math.cos(a) * r, 9.2 + Math.sin(a) * r * 0.5, R(), i]); }
    for (let i = 0; i < 18; i++) FLAM.push([lerp(0.6, 4.8, R()), lerp(-12.9, -14.2, R()), R(), i]);
    for (let i = 0; i < 420; i++) { const x = lerp(-14, 15, R()), y = lerp(-13, 11.5, R()); if (!inPoly(x, y, ISL)) continue; const r = 0.35 + R() * 0.9, n = 7 + Math.floor(R() * 3), a0 = R() * TAU; const pts = []; for (let k = 0; k < n; k++) { const a = a0 + k / n * TAU, rr = r * (0.6 + R() * 0.5); pts.push([x + Math.cos(a) * rr, y + Math.sin(a) * rr * 0.8]); } FIELDS.push([pts, Math.floor(R() * 5)]); }
    for (let i = 0; i < 420; i++) GLINT.push([lerp(-40, 40, R()), lerp(-40, 30, R()), R() * TAU, 0.5 + R()]);
  })();
  // palmiers du jardin de l'hôtel (repère local)
  const PALMS = [];
  (function () {
    const r = rng(7);
    const spots = [[-0.17, 0.27], [-0.13, 0.29], [0.15, 0.28], [0.18, 0.24], [-0.19, 0.12], [0.19, 0.1], [-0.17, -0.02], [0.17, -0.03],
      [0, -0.08], [-0.08, -0.17], [0.08, -0.18], [-0.07, 0.235], [0.07, 0.24], [-0.21, -0.12], [0.22, -0.13], [-0.05, -0.33], [0.06, -0.3]];
    spots.forEach((p) => PALMS.push([p[0] + (r() - 0.5) * 0.01, p[1] + (r() - 0.5) * 0.01, 0.75 + r() * 0.45, r() * TAU]));
  })();

  // ---- dessin ----
  function palm(g, x, y, sc, rot, k) { // repère local, unités km
    const L = 0.024 * sc;
    g.save(); g.translate(x, y); g.rotate(rot);
    g.fillStyle = 'rgba(40,30,10,0.22)';
    for (let i = 0; i < 8; i++) { const a = (i / 8) * TAU; g.save(); g.translate(-0.006, 0.006); g.rotate(a); g.beginPath(); g.ellipse(L * 0.5, 0, L * 0.5, L * 0.13, 0, 0, TAU); g.fill(); g.restore(); }
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * TAU + Math.sin(k * 1.3 + i) * 0.04;
      g.save(); g.rotate(a);
      g.fillStyle = i % 2 ? '#3E6B3C' : '#4F7D45'; g.beginPath(); g.ellipse(L * 0.5, 0, L * 0.5, L * 0.13, 0, 0, TAU); g.fill();
      g.strokeStyle = 'rgba(210,230,170,0.35)'; g.lineWidth = L * 0.03; g.beginPath(); g.moveTo(0, 0); g.lineTo(L * 0.95, 0); g.stroke();
      g.restore();
    }
    g.fillStyle = '#6E5A3A'; g.beginPath(); g.arc(0, 0, L * 0.09, 0, TAU); g.fill();
    g.restore();
  }
  function hotel(g, t, cam) {
    // repère local : (a, -b) en km
    const o = cam.tf(H0[0], H0[1]);
    g.save(); g.translate(o[0], o[1]); g.rotate(cam.rot + Math.PI / 4); g.scale(cam.s, cam.s);
    const px = 1 / cam.s;
    // jardin
    g.fillStyle = '#C3C08A'; rrect(g, -0.23, -0.31, 0.46, 0.66, 0.03); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.08)'; rrect(g, -0.22, -0.30, 0.44, 0.64, 0.028); g.fill();
    // allée + rond-point + route d'accès
    g.fillStyle = '#E2D6BC'; g.beginPath(); g.arc(0, 0.08, 0.045, 0, TAU); g.fill();
    g.fillStyle = '#D6C9AC'; g.fillRect(-0.016, 0.08, 0.032, 0.6);
    g.fillStyle = '#BFD08A'; g.beginPath(); g.arc(0, 0.08, 0.022, 0, TAU); g.fill();
    // ombres des bâtiments
    const blocks = [[-0.115, -0.075, 0.23, 0.055], [-0.115, -0.2, 0.045, 0.13], [0.07, -0.2, 0.045, 0.13]];
    g.fillStyle = 'rgba(70,45,20,0.24)';
    blocks.forEach((b) => { g.fillRect(b[0] - 0.012, b[1] + 0.01, b[2], b[3]); });
    // piscine (entre les ailes)
    g.save(); rrect(g, -0.055, -0.19, 0.11, 0.095, 0.03); g.fillStyle = '#41C3C6'; g.fill(); g.clip();
    g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 1.6 * px;
    for (let i = 0; i < 9; i++) { g.beginPath(); for (let x = -0.06; x <= 0.06; x += 0.004) { const y = -0.19 + i * 0.012 + Math.sin(x * 140 + t * 2.4 + i * 1.7) * 0.0025; x === -0.06 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); }
    g.restore();
    g.strokeStyle = '#F7F3EA'; g.lineWidth = 0.006; rrect(g, -0.055, -0.19, 0.11, 0.095, 0.03); g.stroke();
    // bâtiments + coupoles
    blocks.forEach((b) => { g.fillStyle = '#F7F3EB'; g.fillRect(b[0], b[1], b[2], b[3]); g.fillStyle = 'rgba(0,0,0,0.05)'; g.fillRect(b[0], b[1] + b[3] * 0.55, b[2], b[3] * 0.45); });
    const domes = [[-0.0, -0.048, 0.02], [-0.092, -0.1, 0.012], [0.092, -0.1, 0.012], [-0.092, -0.165, 0.01], [0.092, -0.165, 0.01]];
    domes.forEach(([x, y, r]) => { const gr = g.createRadialGradient(x + r * 0.35, y - r * 0.35, r * 0.1, x, y, r); gr.addColorStop(0, '#FFFFFF'); gr.addColorStop(1, '#D9D2C4'); g.fillStyle = 'rgba(70,45,20,0.25)'; g.beginPath(); g.arc(x - r * 0.4, y + r * 0.4, r, 0, TAU); g.fill(); g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); });
    // transats + parasols sur la plage
    for (let i = 0; i < 9; i++) { const x = -0.2 + i * 0.05, y = -0.35; g.fillStyle = 'rgba(70,45,20,0.2)'; g.beginPath(); g.arc(x - 0.004, y + 0.004, 0.011, 0, TAU); g.fill();
      for (let k = 0; k < 8; k++) { g.fillStyle = k % 2 ? '#F4EFE6' : '#C1582F'; g.beginPath(); g.moveTo(x, y); g.arc(x, y, 0.011, k * TAU / 8, (k + 1) * TAU / 8); g.fill(); } }
    PALMS.forEach(([x, y, sc, r]) => palm(g, x, -y, sc, r, t));
    g.restore();
  }
  function car(g, x, y, ang, L, t, opts = {}) {
    const w = L * 0.47;
    g.save(); g.translate(x, y); g.rotate(ang);
    g.fillStyle = 'rgba(30,20,10,0.28)'; rrect(g, -L / 2 - L * 0.04, -w / 2 + L * 0.06, L, w, L * 0.1); g.fill();
    g.fillStyle = '#2A2C30'; rrect(g, -L / 2 - L * 0.07, -w * 0.28, L * 0.1, w * 0.56, L * 0.04); g.fill(); // roue de secours
    g.fillStyle = '#F8F6F1'; rrect(g, -L / 2, -w / 2, L, w, L * 0.1); g.fill();
    g.fillStyle = '#E4E0D6'; rrect(g, -L / 2, w * 0.18, L, w * 0.32, L * 0.08); g.fill();
    g.fillStyle = '#25344A'; // pare-brise + lunette
    g.beginPath(); g.moveTo(L * 0.17, -w * 0.4); g.lineTo(L * 0.3, -w * 0.34); g.lineTo(L * 0.3, w * 0.34); g.lineTo(L * 0.17, w * 0.4); g.closePath(); g.fill();
    g.fillRect(-L * 0.43, -w * 0.36, L * 0.06, w * 0.72);
    g.fillStyle = '#FBFAF7'; rrect(g, -L * 0.36, -w * 0.38, L * 0.5, w * 0.76, L * 0.05); g.fill(); // toit
    g.strokeStyle = '#8B8F96'; g.lineWidth = Math.max(1, L * 0.018); // galerie
    for (let i = 0; i < 5; i++) { const xx = -L * 0.32 + i * L * 0.105; g.beginPath(); g.moveTo(xx, -w * 0.33); g.lineTo(xx, w * 0.33); g.stroke(); }
    g.fillStyle = C.terra; rrect(g, -L * 0.3, -w * 0.25, L * 0.16, w * 0.26, L * 0.02); g.fill();
    g.fillStyle = C.door; rrect(g, -L * 0.12, -w * 0.05, L * 0.14, w * 0.3, L * 0.02); g.fill();
    g.fillStyle = C.saffron; g.fillRect(-L * 0.5, -w * 0.5, L * 0.9, w * 0.07); g.fillRect(-L * 0.5, w * 0.43, L * 0.9, w * 0.07); // liseré marque
    if (opts.lights) { g.fillStyle = 'rgba(255,240,200,0.9)'; g.beginPath(); g.arc(L * 0.49, -w * 0.33, L * 0.035, 0, TAU); g.arc(L * 0.49, w * 0.33, L * 0.035, 0, TAU); g.fill(); }
    g.restore();
  }
  function vehicle(g, x, y, ang, L, kind) {
    const w = L * (kind === 'coach' ? 0.3 : 0.42);
    g.save(); g.translate(x, y); g.rotate(ang);
    g.fillStyle = 'rgba(30,20,10,0.25)'; rrect(g, -L / 2 - L * 0.03, -w / 2 + L * 0.04, L, w, L * 0.06); g.fill();
    g.fillStyle = '#F6F4EE'; rrect(g, -L / 2, -w / 2, L, w, L * 0.06); g.fill();
    g.fillStyle = '#2B3B52'; g.fillRect(L * 0.38, -w * 0.4, L * 0.06, w * 0.8);
    g.fillStyle = C.saffron; g.fillRect(-L / 2, -w / 2, L, w * 0.12);
    g.restore();
  }
  function label(g, X, Y, name, sub, lt, dark) {
    if (lt <= 0 || lt > 1.6) return;
    const outT = 1.05;
    g.save();
    const fg = dark ? C.ink : C.chaux; g.shadowColor = dark ? 'rgba(255,250,235,0.6)' : 'rgba(20,16,10,0.35)'; g.shadowBlur = 14;
    slotText(g, name, X, Y, F.serifI(70), 70, fg, lt, { out: outT, align: 'left' });
    slotText(g, sub.toUpperCase(), X + 3, Y + 46, F.ui(22, 600), 22, dark ? 'rgba(26,23,18,0.8)' : 'rgba(244,239,230,0.85)', lt - 0.12, { out: outT - 0.12, align: 'left', tracking: 4 });
    g.restore();
    // fil d'attache vers le lieu
    const a = clamp(clamp(spr(lt, 'snappy')) * (1 - spr(lt - outT, 'snappy')));
    g.fillStyle = dark ? `rgba(26,23,18,${a})` : `rgba(244,239,230,${a})`; g.beginPath(); g.arc(X - 26, Y - 18, 7 * a, 0, TAU); g.fill();
  }

  function drawMap(g, t, cam) {
    const s = cam.s, tf = cam.tf;
    // mer
    g.fillStyle = '#1D6E92'; g.fillRect(0, 0, W, H);
    const tp = (P) => P.map((p) => tf(p[0], p[1]));
    const isl = tp(ISL), main = tp(MAIN);
    // eaux peu profondes (halo)
    g.save(); g.lineJoin = 'round';
    [[2.6, 'rgba(46,150,170,0.55)'], [1.2, 'rgba(70,185,190,0.6)'], [0.45, 'rgba(120,214,205,0.7)']].forEach(([wk, col]) => {
      const lw = Math.min(wk * s, wk * 240); g.lineWidth = lw; g.strokeStyle = col; poly(g, isl); g.stroke(); poly(g, main); g.stroke();
      const sp = tp(SPIT); strokePts(g, sp, lw * 0.8 + 0.25 * s, col);
    });
    g.restore();
    // continent (sable qui se réchauffe vers l'ouest)
    const mg = g.createLinearGradient(tf(-40, 0)[0], 0, tf(5, 0)[0], 0);
    mg.addColorStop(0, '#DDAE6E'); mg.addColorStop(1, '#E8D3A6');
    g.fillStyle = mg; poly(g, main); g.fill();
    // lagune de Ras Rmal + flèche de sable
    strokePts(g, tp(SPIT), Math.max(2, 0.28 * s), '#EFDFBE');
    // île
    g.fillStyle = '#E9DCBC'; poly(g, isl); g.fill();
    g.lineWidth = Math.max(1.5, 0.11 * s); g.strokeStyle = '#F3E6C9'; poly(g, isl); g.stroke();
    // ressac
    g.save(); g.setLineDash([Math.max(4, 0.05 * s), Math.max(6, 0.08 * s)]); g.lineDashOffset = -t * 30;
    g.lineWidth = Math.max(1, 0.012 * s); g.strokeStyle = 'rgba(255,255,255,0.65)';
    g.save(); g.translate(0, 0); poly(g, isl); g.stroke(); g.restore(); g.restore();
    // chaussée romaine d'El Kantara
    strokePts(g, [tf(8.6, 9.0), tf(9.4, 13), tf(10.1, 17.0)], Math.max(1.5, 0.09 * s), 'rgba(240,230,205,0.9)');
    // patchwork de champs
    const FC = ['#E4D5B2', '#DFCFA8', '#DCD3A6', '#E7D0AA', '#D9CB9C'];
    g.save(); poly(g, isl); g.clip(); g.globalAlpha = 0.75 * inv(320, 120, s);
    for (const [pts, k] of FIELDS) { const P = tp(pts); if (P.every(([X, Y]) => X < -50 || X > W + 50 || Y < -50 || Y > H + 50)) continue; g.fillStyle = FC[k]; poly(g, P); g.fill(); }
    g.restore();
    // reflets sur la mer
    if (s < 500) for (const [x, y, ph, k] of GLINT) { const [X, Y] = tf(x, y); if (X < -20 || X > W + 20 || Y < -20 || Y > H + 20) continue; const a = 0.5 + 0.5 * Math.sin(t * 2.2 + ph); g.fillStyle = `rgba(255,255,255,${0.35 * a * inv(500, 200, s)})`; g.fillRect(X - 9 * k, Y, 18 * k, 2); }
    // oliviers
    const vis = (X, Y, m) => X > -m && X < W + m && Y > -m && Y < H + m;
    const or = Math.max(1.8, 0.014 * s);
    if (s < 2600) for (const [x, y, k] of OLIVES) { const [X, Y] = tf(x, y); if (!vis(X, Y, 30)) continue; if (s > 600 && Math.hypot(x - H0[0], y - H0[1]) < 0.45) continue; const r = or * k; g.fillStyle = 'rgba(60,50,20,0.2)'; g.beginPath(); g.arc(X - r * 0.4, Y + r * 0.4, r, 0, TAU); g.fill(); g.fillStyle = k > 1 ? '#7B8746' : '#8E9650'; g.beginPath(); g.arc(X, Y, r, 0, TAU); g.fill(); }
    // menzels (fermes blanches)
    const mr = Math.max(1.4, 0.03 * s);
    for (const [x, y] of MENZEL) { const [X, Y] = tf(x, y); if (!vis(X, Y, 20)) continue; if (s > 600 && Math.hypot(x - H0[0], y - H0[1]) < 0.45) continue; g.fillStyle = 'rgba(70,45,20,0.2)'; g.fillRect(X - mr * 1.3, Y - mr * 0.6, mr * 2, mr * 2); g.fillStyle = '#FAF7F0'; g.fillRect(X - mr, Y - mr, mr * 2, mr * 2); }
    // hôtels de la zone touristique
    const ha = inv(90, 220, s) * (1 - inv(2400, 3400, s));
    if (ha > 0) for (const [x, y, k] of HOTELS) { const [X, Y] = tf(x, y); if (!vis(X, Y, 80)) continue; const hs = Math.max(4, 0.16 * s);
      g.globalAlpha = ha; g.fillStyle = 'rgba(70,45,20,0.22)'; g.fillRect(X - hs * 0.6, Y - hs * 0.35, hs, hs * 0.7);
      g.fillStyle = '#F8F5EE'; g.fillRect(X - hs * 0.5, Y - hs * 0.45, hs, hs * 0.7); g.fillStyle = '#41C3C6'; g.fillRect(X - hs * 0.2, Y - hs * 0.15 + (k - 0.5) * hs * 0.1, hs * 0.4, hs * 0.22); g.globalAlpha = 1; }
  }

  function draw(g, t) {
    const cam = camAt(t), s = cam.s, tf = cam.tf, h = head(t);
    drawMap(g, t, cam);
    if (s > 250) { g.save(); g.globalAlpha = inv(250, 520, s); hotel(g, t, cam); g.restore(); }
    // villages qui poussent quand la ligne passe
    const popAt = (sMark, i, k) => { // temps où la tête atteint sMark (approx. par recherche)
      return tReach(sMark) + i * k;
    };
    const tH = tReach(marks.houmt) - 0.35, tG = tReach(marks.guellala) - 0.3;
    for (const [x, y, k, i] of HOUMT) { const p = spr(t - tH - i * 0.008, 'play'); if (p <= 0.001) continue; const [X, Y] = tf(x, y); const r = Math.max(4.5, 0.06 * s) * p * (0.7 + k * 0.6);
      g.fillStyle = 'rgba(70,45,20,0.25)'; g.fillRect(X - r * 1.2, Y - r * 0.6, r * 2, r * 2); g.fillStyle = '#FFFFFF'; g.fillRect(X - r, Y - r, r * 2, r * 2); if (k > 0.6) { g.fillStyle = '#E9E3D6'; g.beginPath(); g.arc(X, Y, r * 0.6, 0, TAU); g.fill(); } }
    for (const [x, y, k, i] of JARS) { const p = spr(t - tG - i * 0.01, 'play'); if (p <= 0.001) continue; const [X, Y] = tf(x, y); const r = Math.max(5, 0.05 * s) * p * (0.7 + k * 0.6);
      g.fillStyle = 'rgba(70,35,10,0.3)'; g.beginPath(); g.arc(X - r * 0.4, Y + r * 0.4, r, 0, TAU); g.fill(); g.fillStyle = C.terra; g.beginPath(); g.arc(X, Y, r, 0, TAU); g.fill(); g.fillStyle = '#7A3218'; g.beginPath(); g.arc(X, Y, r * 0.42, 0, TAU); g.fill(); }
    // flotte : minibus et car sur d'autres lignes
    FLEET.forEach((f) => {
      const p = easeIO(inv(f.t0, f.t1, t)); if (p <= 0) return;
      const pts = f.r.slice(0, p * f.r.total, tf);
      g.save(); g.globalAlpha = 0.75 * inv(f.t0, f.t0 + 0.3, t); strokePts(g, pts, 6, C.saffron); g.restore();
      const a = f.r.at(p * f.r.total), b = f.r.at(Math.max(0, p * f.r.total - 0.05)); const P = tf(a.x, a.y), Q = tf(b.x, b.y);
      vehicle(g, P[0], P[1], Math.atan2(P[1] - Q[1], P[0] - Q[0]), f.kind === 'coach' ? 58 : 44, f.kind);
    });
    // LA LIGNE
    const lw = lerp(20, 13, inv(Math.log(2000), Math.log(60), Math.log(s)));
    const pts = route.slice(0, h, tf);
    drawTheLine(g, pts, lw, { head: true });
    // flamants
    const tF = tReach(marks.rasrmal) - 0.5;
    for (const [x, y, k, i] of FLAM) {
      const lift = Math.max(0, t - tF - k * 0.6); const [X0, Y0] = tf(x, y);
      if (lift <= 0) { if (s < 900) { g.fillStyle = C.pink; g.beginPath(); g.arc(X0, Y0, 3.2, 0, TAU); g.fill(); } continue; }
      const up = (easeI(clamp(lift / 1.6)) * 0.6 + lift * 0.25) * 420, drift = lift * 60;
      const X = X0 + drift + up * 0.35, Y = Y0 - up, sz = 12 + easeO(clamp(lift / 1.2)) * 18, fl = Math.sin(lift * 16 + i * 2.1) * 0.9;
      const al = 1 - inv(1.2, 1.9, lift); if (al <= 0) continue;
      g.save(); g.globalAlpha = al; g.translate(X, Y); g.rotate(-1.05);
      g.fillStyle = 'rgba(40,20,20,0.18)'; g.beginPath(); g.ellipse(sz * 0.4 + up * 0.08, sz * 0.4 + up * 0.08, sz * 0.5, sz * 0.12, 0, 0, TAU); g.fill();
      g.fillStyle = '#F29AAA'; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(-sz * 0.2, -sz * (0.6 + fl * 0.5), sz * 0.1, -sz * (1.0 + fl * 0.3)); g.quadraticCurveTo(sz * 0.2, -sz * 0.4, sz * 0.25, 0); g.fill();
      g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(-sz * 0.2, sz * (0.6 + fl * 0.5), sz * 0.1, sz * (1.0 + fl * 0.3)); g.quadraticCurveTo(sz * 0.2, sz * 0.4, sz * 0.25, 0); g.fill();
      g.fillStyle = '#F7B7C1'; g.beginPath(); g.ellipse(0, 0, sz * 0.5, sz * 0.11, 0, 0, TAU); g.fill();
      g.strokeStyle = '#E87C8E'; g.lineWidth = 2; g.beginPath(); g.moveTo(sz * 0.45, 0); g.lineTo(sz * 0.95, 0); g.stroke();
      g.fillStyle = '#2A2A2A'; g.beginPath(); g.arc(sz * 0.98, 0, 2.6, 0, TAU); g.fill();
      g.restore();
    }
    // bac + 4x4
    const cs = carS(t), cp = route.at(cs), cq = route.at(Math.max(0, cs - 0.02 / Math.max(1, s / 200))), cn = route.at(cs + 0.0001);
    const P = tf(cp.x, cp.y), Q = tf(cq.x, cq.y), Nn = tf(cn.x, cn.y);
    let ang = Math.atan2(Nn[1] - Q[1], Nn[0] - Q[0]);
    if (cs <= sE + 1e-6) { const e2 = route.at(sE + 0.01); const E2 = tf(e2.x, e2.y); ang = Math.atan2(E2[1] - P[1], E2[0] - P[0]); }
    const L = Math.max(46, 0.068 * s);
    const onFerry = inv(sAjim - 0.15, sAjim, cs) * (1 - inv(sJorf, sJorf + 0.15, cs));
    if (onFerry > 0) {
      g.save(); g.globalAlpha = onFerry;
      for (let k = 1; k < 14; k++) { const b = route.at(cs - k * 0.12); if (b.x > -12.9 && cs < sJorf) break; const B = tf(b.x, b.y); const sp = k * 4.5;
        g.strokeStyle = `rgba(255,255,255,${0.5 * (1 - k / 14)})`; g.lineWidth = 2.5; g.beginPath(); g.arc(B[0], B[1], sp, 0, TAU); g.stroke(); }
      g.translate(P[0], P[1]); g.rotate(ang); g.fillStyle = 'rgba(0,20,40,0.3)'; rrect(g, -L * 1.15 + 4, -L * 0.55 + 6, L * 2.3, L * 1.1, 8); g.fill();
      g.fillStyle = '#F2F0EA'; rrect(g, -L * 1.15, -L * 0.55, L * 2.3, L * 1.1, 8); g.fill(); g.fillStyle = '#B9C3C9'; g.fillRect(-L * 1.0, -L * 0.42, L * 2.0, L * 0.84);
      g.restore();
    }
    car(g, P[0], P[1], ang, L, t, { lights: t < 6 });
    // lumière d'aube chaude qui se dissipe
    const warm = 1 - inv(4, 8, t);
    if (warm > 0) { g.save(); g.globalCompositeOperation = 'soft-light'; g.fillStyle = `rgba(255,150,70,${0.55 * warm})`; g.fillRect(0, 0, W, H); g.restore(); }
    // étiquettes
    const lbl = [[marks.rasrmal, [2.6, -13.6], 'Ras Rmal', 'Flamingo lagoon', [-380, -120], 0], [marks.houmt, [-4.1, -11.6], 'Houmt Souk', 'Old town', [-20, 150], 1], [marks.guellala, [-6.2, 8.7], 'Guellala', "Potters' village", [-40, 120], 0]];
    lbl.forEach(([sm, p, n, sub, off, dk]) => { const T = tReach(sm) - 0.45; const [X, Y] = tf(p[0], p[1]); label(g, X + off[0], Y + off[1], n, sub, t - T, dk); });
    return { cam, head: h };
  }
  // temps où la tête atteint l'abscisse sm (recherche dichotomique, head est monotone)
  const reachCache = new Map();
  function tReach(sm) {
    if (reachCache.has(sm)) return reachCache.get(sm);
    let lo = T_MOVE, hi = T_END; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (head(m) < sm) lo = m; else hi = m; }
    reachCache.set(sm, hi); return hi;
  }
  let FLEET = [];
  function init(doneWidth) {
    build(doneWidth);
    FLEET = [
      { r: new Route(catmull([[12.6, -3.2], [9.6, 1.5], [8.6, 7.8], [9.4, 13], [10.1, 17.0]], 0.01)), t0: 7.4, t1: 10.8, kind: 'minibus' },
      { r: new Route(catmull([[7.2, -9.8], [3.5, -6.2], [-1.5, -2.4], [-8.5, -3.4], [-11.8, -7.2]], 0.01)), t0: 7.9, t1: 10.9, kind: 'coach' },
    ];
  }
  return { init, draw, get marks() { return marks; }, tReach, camAt, head, DONE, CAM0, get route() { return route; }, scaleAt, T_END, car };
})();
