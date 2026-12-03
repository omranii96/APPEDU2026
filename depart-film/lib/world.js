// world.js — la Tunisie en diorama : contour réel (Natural Earth), textures de terrain et de mer
// précalculées (constantes, déterministes), lieux, routes, monuments, palmeraies, dunes.
(function (R) {
  const K = R.K, C3 = R.C3, A = R.A, g = K.g, P = K.PAL;
  const LON0 = 9.55, LAT0 = 33.8, KX = 8.3, KY = 10;
  const ll = (lon, lat) => [(lon - LON0) * KX, (lat - LAT0) * KY];
  const RINGS = window.TUN.map((r) => r.map(([lo, la]) => ll(lo, la)).reverse());   // sens trigo
  const MAIN = RINGS[0];

  const PLACES = {
    tunis: [10.18, 36.80], sidibou: [10.34, 36.87], sousse: [10.64, 35.83], eljem: [10.71, 35.30], kairouan: [10.10, 35.68],
    sfax: [10.76, 34.74], gabes: [10.10, 33.88], matmata: [9.97, 33.54], houmt: [10.86, 33.87], midoun: [10.99, 33.81],
    hotel: [11.02, 33.83], guellala: [10.77, 33.73], tataouine: [10.45, 32.93], ouledsoltane: [10.33, 32.79], douz: [9.02, 33.46],
    ghilane: [9.63, 32.99], tozeur: [8.13, 33.92], kebili: [8.97, 33.70], tabarka: [8.76, 36.95], medenine: [10.50, 33.35],
    zarzis: [11.11, 33.50], kantaraA: [10.88, 33.69], kantaraB: [10.95, 33.62],
  };
  const W_ = (k) => ll(...PLACES[k]);
  const ROADS = [
    ['tunis', 'sousse', 'eljem', 'sfax', 'gabes'], ['tunis', 'kairouan', 'sfax'], ['tunis', 'tabarka'],
    ['gabes', 'medenine', 'tataouine', 'ouledsoltane'], ['gabes', 'matmata', 'douz', 'kebili', 'tozeur'],
    ['medenine', 'zarzis', 'kantaraB', 'kantaraA', 'midoun', 'houmt'], ['douz', 'ghilane', 'tataouine'],
  ].map((ks) => ks.map(W_));
  // L'itinéraire du fil : Djerba → El Kantara → Médenine → Matmata → Douz → Ksar Ghilane → Tataouine → Djerba
  const ROUTE = ['hotel', 'midoun', 'kantaraA', 'kantaraB', 'zarzis', 'medenine', 'matmata', 'douz', 'ghilane', 'ouledsoltane', 'tataouine', 'medenine', 'zarzis', 'kantaraB', 'kantaraA', 'hotel'].map(W_);
  // lissage Catmull-Rom pour un tracé élégant
  function smoothPath(pts, n = 8) { const out = [];
    for (let i = 0; i < pts.length - 1; i++) { const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
      for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t;
        out.push([0, 1].map((j) => 0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3))); } }
    out.push(pts[pts.length - 1]); return out; }
  const ROUTE_S = smoothPath(ROUTE, 10);

  // ---------- textures (précalculées une fois) ----------
  const TEX_RECT = [-20, -38, 20, 38], SEA_RECT = [-34, -46, 34, 46];
  function makeCanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
  function toTex(rect, c) { const [x0, y0, x1, y1] = rect; return ([x, y]) => [(x - x0) / (x1 - x0) * c.width, (y1 - y) / (y1 - y0) * c.height]; }

  const terrain = makeCanvas(800, 1520);
  (function paintTerrain() {
    const c = terrain.getContext('2d'), T = toTex(TEX_RECT, terrain), r = R.Motion.rng(11);
    const path = () => { c.beginPath(); for (const ring of RINGS) ring.forEach((p, i) => { const q = T(p); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); };
    path(); c.save(); c.clip();
    const y = (lat) => T(ll(9.5, lat))[1];
    const gr = c.createLinearGradient(0, y(37.4), 0, y(30.2));
    gr.addColorStop(0, '#8E9F5C'); gr.addColorStop(0.16, '#A9AE6C'); gr.addColorStop(0.3, '#C8BC82'); gr.addColorStop(0.45, '#D9C391');
    gr.addColorStop(0.58, '#E4C892'); gr.addColorStop(0.75, '#EAC98E'); gr.addColorStop(1, '#E8BF80');
    c.fillStyle = gr; c.fillRect(0, 0, terrain.width, terrain.height);
    // Kroumirie boisée
    const blob = (lon, lat, rx, ry, col, a) => { const q = T(ll(lon, lat)); const rg = c.createRadialGradient(q[0], q[1], 0, q[0], q[1], rx);
      rg.addColorStop(0, K.rgba(col, a)); rg.addColorStop(1, K.rgba(col, 0)); c.save(); c.translate(q[0], q[1]); c.scale(1, ry / rx); c.translate(-q[0], -q[1]); c.fillStyle = rg; c.beginPath(); c.arc(q[0], q[1], rx, 0, 7); c.fill(); c.restore(); };
    blob(8.9, 36.8, 120, 70, '#5E7A3A', 0.75); blob(9.9, 36.6, 160, 90, '#7D8C4B', 0.45); blob(10.7, 36.7, 80, 60, '#7D8C4B', 0.4);
    // Grand Erg Oriental : sable plus chaud + rides
    blob(8.9, 31.6, 260, 340, '#E9B877', 0.75); blob(9.6, 32.6, 140, 120, '#EDBE7E', 0.5);
    c.strokeStyle = 'rgba(176,118,60,0.28)'; c.lineWidth = 2;
    for (let i = 0; i < 160; i++) { const lon = 7.9 + r() * 2.2, lat = 30.4 + r() * 2.9; const q = T(ll(lon, lat)); c.beginPath(); c.moveTo(q[0] - 14, q[1]); c.quadraticCurveTo(q[0], q[1] - 6, q[0] + 14, q[1] + 2); c.stroke(); }
    // Chott el Djerid (sel) + Chott el Fejej, Chott el Gharsa
    const chott = (lon, lat, rx, ry, rot) => { const q = T(ll(lon, lat)); c.save(); c.translate(q[0], q[1]); c.rotate(rot);
      const rg = c.createRadialGradient(0, 0, 0, 0, 0, rx); rg.addColorStop(0, 'rgba(250,240,235,0.95)'); rg.addColorStop(0.7, 'rgba(236,214,206,0.85)'); rg.addColorStop(1, 'rgba(230,205,190,0)');
      c.scale(1, ry / rx); c.fillStyle = rg; c.beginPath(); c.arc(0, 0, rx, 0, 7); c.fill(); c.restore(); };
    chott(8.55, 33.75, 115, 40, -0.08); chott(9.3, 33.9, 60, 16, -0.05); chott(7.85, 34.1, 38, 18, 0);
    // Dorsale et Dahar : reliefs ombrés
    const ridge = (pts, w) => { c.lineCap = 'round'; c.lineJoin = 'round';
      c.strokeStyle = 'rgba(120,88,52,0.35)'; c.lineWidth = w; c.beginPath(); pts.forEach(([lo, la], i) => { const q = T(ll(lo, la)); i ? c.lineTo(q[0], q[1] + w * 0.25) : c.moveTo(q[0], q[1] + w * 0.25); }); c.stroke();
      c.strokeStyle = 'rgba(255,240,210,0.35)'; c.lineWidth = w * 0.45; c.beginPath(); pts.forEach(([lo, la], i) => { const q = T(ll(lo, la)); i ? c.lineTo(q[0] - w * 0.15, q[1] - w * 0.2) : c.moveTo(q[0] - w * 0.15, q[1] - w * 0.2); }); c.stroke(); };
    ridge([[8.4, 35.1], [8.9, 35.3], [9.4, 35.7], [10.0, 36.2], [10.3, 36.5]], 26);
    ridge([[10.05, 33.75], [10.0, 33.4], [10.15, 33.0], [10.25, 32.5], [10.35, 32.0]], 22);
    // oliveraies de Sfax et du Sahel : semis de points
    c.fillStyle = 'rgba(95,110,55,0.55)';
    for (let i = 0; i < 900; i++) { const lon = 9.9 + r() * 1.1, lat = 34.4 + r() * 1.6; const q = T(ll(lon, lat)); c.beginPath(); c.arc(q[0], q[1], 2.2, 0, 7); c.fill(); }
    c.restore();
    // liseré côtier clair
    path(); c.strokeStyle = 'rgba(255,246,226,0.9)'; c.lineWidth = 4; c.stroke();
  })();

  const sea = makeCanvas(900, 1220);
  (function paintSea() {
    const c = sea.getContext('2d'), T = toTex(SEA_RECT, sea);
    const gr = c.createLinearGradient(0, 0, sea.width, sea.height);
    gr.addColorStop(0, '#16658A'); gr.addColorStop(0.5, '#0F5576'); gr.addColorStop(1, '#0A4060');
    c.fillStyle = gr; c.fillRect(0, 0, sea.width, sea.height);
    const path = () => { c.beginPath(); for (const ring of RINGS) ring.forEach((p, i) => { const q = T(p); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath(); };
    c.lineJoin = 'round';
    const NB = Object.values(window.NEIGH).flat().map((r) => r.map(([lo, la]) => ll(lo, la)));
    const pathNB = () => { c.beginPath(); for (const ring of NB) ring.forEach((p, i) => { const q = T(p); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath(); };
    c.filter = 'blur(26px)'; path(); c.strokeStyle = 'rgba(46,170,180,0.95)'; c.lineWidth = 80; c.stroke();
    pathNB(); c.lineWidth = 60; c.strokeStyle = 'rgba(46,170,180,0.7)'; c.stroke();
    // golfe de Gabès peu profond
    const q = T(ll(10.9, 33.9)); const rg = c.createRadialGradient(q[0], q[1], 0, q[0], q[1], 150); rg.addColorStop(0, 'rgba(90,210,205,0.9)'); rg.addColorStop(1, 'rgba(90,210,205,0)'); c.fillStyle = rg; c.fillRect(0, 0, sea.width, sea.height);
    c.filter = 'blur(8px)'; path(); c.strokeStyle = 'rgba(126,217,207,0.95)'; c.lineWidth = 22; c.stroke();
    c.filter = 'none';
    // pays voisins (Algérie, Libye, Sicile, Pantelleria, Lampedusa) : terre neutre, calcaire
    // la Tunisie elle-même : terre neutre sous le relief (évite tout « fossé » d'eau le long des frontières terrestres)
    path(); c.fillStyle = '#E4D8C4'; c.fill();
    c.save(); for (const ring of NB) { c.beginPath(); ring.forEach((p, i) => { const q = T(p); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath();
      c.fillStyle = '#E4D8C4'; c.fill(); c.strokeStyle = '#E4D8C4'; c.lineWidth = 14; c.stroke(); }
    c.restore();
  })();

  // ---------- dessin du diorama ----------
  // st : { cam, ext (épaisseur 0..1), grow (0..1 croissance des éléments), t (temps pour l'eau),
  //        roads (0..1), route (0..1 tracé du fil), routeA (début), labels (alpha) }
  const TRAY = [[-30, -42], [30, -42], [30, 42], [-30, 42]];
  function trayRounded(r = 6) { const out = []; const [x0, y0, x1, y1] = [-30, -42, 30, 42];
    const corner = (cx, cy, a0) => { for (let i = 0; i <= 6; i++) { const a = a0 + i / 6 * Math.PI / 2; out.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); } };
    corner(x1 - r, y0 + r, -Math.PI / 2); corner(x1 - r, y1 - r, 0); corner(x0 + r, y1 - r, Math.PI / 2); corner(x0 + r, y0 + r, Math.PI); return out; }
  const TRAY_R = trayRounded(7);

  function draw(st) {
    const { cam, ext = 1, grow = 1, t = 0, roads = 1, route = 0, routeA = 0, labels = 0, trayDepth = 1, seaAlpha = 1 } = st;
    const hLand = 0.9 * ext, zSea = 0;
    // socle de mer : bloc translucide
    const trayH = 3.2 * trayDepth;
    if (trayDepth > 0.01) C3.prism(cam, TRAY_R, -trayH, zSea, { color: '#1C7C96', amb: 0.75, alpha: seaAlpha });
    C3.planeImage(cam, sea, SEA_RECT, zSea + 0.001, TRAY_R.map(([x, y]) => [x, y, zSea]), seaAlpha);
    // reflets de l'eau : rides animées
    waterGlints(cam, t, seaAlpha);
    // terre : murs + dessus texturé
    for (const ring of RINGS) landWalls(cam, ring, hLand);
    C3.planeImage(cam, terrain, TEX_RECT, hLand, null, 1);
    // (le planeImage du terrain n'est pas découpé : on découpe avec les anneaux)
    const L = C3.list(), shadows = [];
    features(L, cam, hLand, grow, t, shadows);
    // routes grises (fines) + fil d'or
    if (roads > 0) for (const rd of ROADS) { const pts = smoothPath(rd, 6).map(([x, y]) => cam.p([x, y, hLand + 0.02]));
      g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = K.rgba('#FFF7E6', 0.85); g.lineWidth = Math.max(1.2, pts[0][3] * 0.16);
      K.strokePts(K.subPath(pts, 0, roads)); g.restore(); }
    for (const s of shadows) s();
    L.draw();
    if (route > 0) { const pts = ROUTE_S.map(([x, y]) => cam.p([x, y, hLand + 0.05])); K.thread(pts, routeA, route, Math.max(3, pts[0][3] * 0.28)); }
    if (labels > 0) placeLabels(cam, hLand, labels);
  }

  function landWalls(cam, ring, h) {
    if (h <= 0.001) { // pas d'épaisseur : surface plate
      return; }
    // découpe : dessus texturé limité au contour
    const n = ring.length; const walls = [];
    for (let i = 0; i < n - 1; i++) { const a = ring[i], b = ring[i + 1];
      const N = C3.norm([b[1] - a[1], -(b[0] - a[0]), 0]);
      if (!cam.visible(N, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, h / 2])) continue;
      walls.push({ a, b, N, d: cam.p([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0])[2] }); }
    walls.sort((u, v) => v.d - u.d);
    for (const w of walls) { const q = [[w.a[0], w.a[1], 0], [w.b[0], w.b[1], 0], [w.b[0], w.b[1], h], [w.a[0], w.a[1], h]].map(cam.p);
      K.poly(q); g.fillStyle = K.rgba(C3.lit('#D8BE92', w.N, 0.55)); g.fill(); g.strokeStyle = g.fillStyle; g.lineWidth = 1; g.stroke(); }
  }

  // le dessus de la terre doit être découpé par le contour : on surcharge planeImage avec clip multi-anneaux
  const _plane = C3.planeImage;
  function landTop(cam, h) {
    g.save(); g.beginPath();
    for (const ring of RINGS) ring.forEach(([x, y], i) => { const q = cam.p([x, y, h]); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); });
    g.closePath(); g.clip(); _plane(cam, terrain, TEX_RECT, h); g.restore();
  }

  function waterGlints(cam, t, a) {
    const r = R.Motion.rng(5); g.save(); g.lineCap = 'round';
    for (let i = 0; i < 70; i++) {
      const x = -28 + r() * 56, y = -40 + r() * 80, ph = r() * 6.28, sp = 0.6 + r() * 0.6;
      if (inLand(x, y)) continue;
      const k = 0.5 + 0.5 * Math.sin(t * 2.2 * sp + ph); if (k < 0.35) continue;
      const p0 = cam.p([x - 1.1, y + Math.sin(t + ph) * 0.3, 0.01]), p1 = cam.p([x + 1.1, y + Math.sin(t + ph) * 0.3, 0.01]);
      g.strokeStyle = `rgba(220,250,245,${0.45 * k * a})`; g.lineWidth = Math.max(1, p0[3] * 0.12);
      g.beginPath(); g.moveTo(p0[0], p0[1]); g.quadraticCurveTo((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - p0[3] * 0.15, p1[0], p1[1]); g.stroke();
    }
    g.restore();
  }
  function inLand(x, y) { // test point dans polygone (anneau principal + îles)
    for (const ring of RINGS) { let c = false; for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) { const [xi, yi] = ring[i], [xj, yj] = ring[j];
      if (((yi > y) !== (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) c = !c; } if (c) return true; }
    return false;
  }

  // éléments : apparition ordonnée du nord au sud (grow 0..1)
  const rr = R.Motion.rng(21);
  const PALMS = [];
  const oasis = (k, n, sp) => { const [x, y] = W_(k); for (let i = 0; i < n; i++) PALMS.push([x + (rr() - 0.5) * sp, y + (rr() - 0.5) * sp, 0.7 + rr() * 0.5]); };
  oasis('tozeur', 9, 2.2); oasis('douz', 8, 2); oasis('kebili', 5, 1.5); oasis('gabes', 7, 1.6); oasis('ghilane', 6, 1.3); oasis('houmt', 4, 1.6); oasis('midoun', 5, 1.8); oasis('hotel', 4, 1); oasis('zarzis', 4, 1.5);
  const DUNES = []; for (let i = 0; i < 16; i++) DUNES.push([ll(8.0 + rr() * 1.9, 30.8 + rr() * 2.4), 2.2 + rr() * 1.6, 0.7 + rr() * 0.6, rr() * 0.6 - 0.3]);
  const growAt = (y, grow) => K.sp((grow * 1.25 - (34 - y) / 75) * 2.2, 'playful');   // nord d'abord

  function features(L, cam, h, grow, t, shadows) {
    if (grow <= 0) return;
    // dunes du Grand Erg
    for (const [[x, y], w, hh, rot] of DUNES) { const gr = growAt(y, grow); const d = cam.p([x, y, h])[2]; L.add(d, () => A.dune(cam, x, y + 0, w, hh, gr, rot)); }
    // Sidi Bou Saïd / Tunis : maisons blanches
    const town = (k, n, spread, s, dome) => { const [x, y] = W_(k); const r2 = R.Motion.rng(n * 7 + Math.round(x * 10));
      for (let i = 0; i < n; i++) { const xx = x + (r2() - 0.5) * spread, yy = y + (r2() - 0.5) * spread; const gr = growAt(yy, grow);
        if (inLand(xx, yy)) shadows.push(...A.djerbaHouse(L, cam, xx, yy, s, gr, r2() * 0.5, { dome: dome && r2() > 0.4 }).map((f) => f)); } };
    town('sidibou', 5, 1.6, 0.7, false); town('tunis', 6, 2.2, 0.75, false); town('sousse', 4, 1.6, 0.6, false); town('sfax', 4, 1.8, 0.6, false);
    town('houmt', 6, 1.4, 0.55, true); town('midoun', 4, 1.2, 0.55, true); town('guellala', 3, 0.8, 0.5, true);
    // hôtel de Djerba (repère)
    { const [x, y] = W_('hotel'); const gr = growAt(y, grow); const b = C3.box(L, cam, { x, y: y + 0.2, w: 1.6, d: 0.9, h: 1.0 * gr, z: h, color: P.white }); shadows.push(b.shadow); }
    // El Jem : amphithéâtre (anneau ellipse)
    { const [x, y] = W_('eljem'); const gr = growAt(y, grow); const d = cam.p([x, y, h])[2]; L.add(d, () => amphitheatre(cam, x, y, h, 1.5, 0.8 * gr)); }
    // Kairouan : minaret carré
    { const [x, y] = W_('kairouan'); const gr = growAt(y, grow); const b1 = C3.box(L, cam, { x, y, w: 1.4, d: 1.2, h: 0.4 * gr, z: h, color: '#E6D3AE' });
      const b2 = C3.box(L, cam, { x: x - 0.35, y: y + 0.3, w: 0.45, d: 0.45, h: 1.6 * gr, z: h, color: '#DCC49A' }); shadows.push(b1.shadow, b2.shadow); }
    // ksour de Tataouine / Ouled Soltane : blocs ocre empilés
    for (const k of ['ouledsoltane', 'tataouine']) { const [x, y] = W_(k); const gr = growAt(y, grow); const r3 = R.Motion.rng(x * 100 | 0);
      for (let i = 0; i < 5; i++) { const b = C3.box(L, cam, { x: x + (r3() - 0.5) * 1.6, y: y + (r3() - 0.5) * 1.6, w: 0.7, d: 0.5, h: (0.5 + r3() * 0.7) * gr, z: h, color: '#D29A63' }); shadows.push(b.shadow); } }
    // Matmata : cours troglodytes (cercles creusés)
    { const [x, y] = W_('matmata'); const gr = growAt(y, grow); const r4 = R.Motion.rng(9);
      for (let i = 0; i < 4; i++) { const xx = x + (r4() - 0.5) * 1.8, yy = y + (r4() - 0.5) * 1.8; const c = cam.p([xx, yy, h + 0.01]);
        L.add(c[2] + 50, () => { g.save(); g.fillStyle = 'rgba(120,80,45,0.75)'; g.beginPath(); g.ellipse(c[0], c[1], 0.45 * c[3] * gr, 0.45 * c[3] * gr * Math.abs(cam.up[2] > 0 ? 0.7 : 1), 0, 0, 7); g.fill(); g.restore(); }); } }
    // palmiers
    for (const [x, y, s] of PALMS) { const gr = growAt(y, grow); if (gr <= 0.01) continue; const c = cam.p([x, y, h]);
      L.add(c[2], () => { const hp = s * 1.25 * c[3]; K.softShadow(c[0] + hp * 0.35, c[1] + 1, hp * 0.35 * gr, hp * 0.1, 0.25); A.palm(c[0], c[1], hp, { grow: gr, sway: t, seed: (x * 97 + y * 31) | 0 }); }); }
  }

  function amphitheatre(cam, x, y, z, r, hh) {
    if (hh <= 0.01) return;
    const N = 28, outer = [], innerTop = [], top = [];
    for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2; outer.push([x + Math.cos(a) * r, y + Math.sin(a) * r * 0.78]); }
    // mur extérieur (faces visibles)
    C3.prism(cam, outer.map(([u, v]) => [u - x, v - y]), z, z + hh, { color: '#D9B98A', ox: x, oy: y, amb: 0.5, deco: (i, q) => {
      if (hh < 0.3) return; g.fillStyle = 'rgba(110,70,40,0.55)';
      for (let k = 0; k < 2; k++) { const m = (a, b, t) => [K.lerp(a[0], b[0], t), K.lerp(a[1], b[1], t)];
        const y0 = 0.15 + k * 0.45, y1 = y0 + 0.3; const p0 = m(m(q[0], q[3], y0), m(q[1], q[2], y0), 0.3), p1 = m(m(q[0], q[3], y1), m(q[1], q[2], y1), 0.3), p2 = m(m(q[0], q[3], y1), m(q[1], q[2], y1), 0.7), p3 = m(m(q[0], q[3], y0), m(q[1], q[2], y0), 0.7);
        g.beginPath(); g.moveTo(p0[0], p0[1]); g.lineTo(p1[0], p1[1]); g.lineTo(p2[0], p2[1]); g.lineTo(p3[0], p3[1]); g.closePath(); g.fill(); } } });
    // arène (creux)
    const ar = []; for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2; ar.push(cam.p([x + Math.cos(a) * r * 0.55, y + Math.sin(a) * r * 0.55 * 0.78, z + hh * 0.98])); }
    K.poly(ar); g.fillStyle = '#B98D5A'; g.fill();
    const ar2 = []; for (let i = 0; i < N; i++) { const a = i / N * Math.PI * 2; ar2.push(cam.p([x + Math.cos(a) * r * 0.35, y + Math.sin(a) * r * 0.35 * 0.78, z + 0.05])); }
    K.poly(ar2); g.fillStyle = '#E2C796'; g.fill();
  }

  function placeLabels(cam, h, a) {
    const items = [['Tunis', 'tunis', 0], ['El Jem', 'eljem', 0], ['Tozeur', 'tozeur', 0], ['Douz', 'douz', 0], ['Djerba', 'houmt', 1], ['Tataouine', 'tataouine', 0]];
    for (const [txt, k, hi] of items) { const [x, y] = W_(k); const c = cam.p([x, y, h + 2.4]); const sc = Math.min(1.6, c[3] / 20);
      g.save(); g.font = K.F.ui(24 * sc, 600); const w = g.measureText(txt).width + 22 * sc; K.rrect(c[0] - w / 2, c[1] - 17 * sc, w, 34 * sc, 17 * sc);
      g.globalAlpha = a; g.fillStyle = hi ? K.PAL.gold : 'rgba(251,248,242,0.92)'; g.fill(); g.restore();
      K.label(txt, c[0], c[1] + 1, { px: 24 * sc, w: 600, color: P.night, alpha: a, align: 'center' }); }
  }

  // le dessus doit passer par landTop : on enveloppe draw
  const drawRaw = draw;
  function drawWorld(st) {
    const { cam, ext = 1 } = st; const hLand = 0.9 * ext;
    // version complète en séquence correcte
    const { grow = 1, t = 0, roads = 1, route = 0, routeA = 0, labels = 0, trayDepth = 1, seaAlpha = 1 } = st;
    const trayH = 3.2 * trayDepth;
    if (trayDepth > 0.01) trayBlock(cam, trayH, seaAlpha);
    _plane(cam, sea, SEA_RECT, 0.001, TRAY_R.map(([x, y]) => [x, y, 0]), seaAlpha);
    waterGlints(cam, t, seaAlpha);
    for (const ring of RINGS) landWalls(cam, ring, hLand);
    landTop(cam, hLand);
    const L = C3.list(), shadows = [];
    features(L, cam, hLand, grow, t, shadows);
    if (roads > 0) for (const rd of ROADS) { const pts = smoothPath(rd, 6).map(([x, y]) => cam.p([x, y, hLand + 0.02]));
      g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = K.rgba('#FFF7E6', 0.9); g.lineWidth = Math.max(1.5, pts[0][3] * 0.18);
      K.strokePts(K.subPath(pts, 0, roads)); g.restore(); }
    for (const s of shadows) s();
    L.draw();
    if (route > 0) { const pts = ROUTE_S.map(([x, y]) => cam.p([x, y, hLand + 0.06])); K.thread(pts, routeA, route, Math.max(3, pts[0][3] * 0.3)); }
    if (labels > 0) placeLabels(cam, hLand, labels);
  }
  function trayBlock(cam, trayH, a) {
    // bloc d'eau : murs turquoise translucides avec reflet de surface
    const B = TRAY_R; const n = B.length; const faces = [];
    for (let i = 0; i < n; i++) { const p = B[i], q = B[(i + 1) % n]; const N = C3.norm([q[1] - p[1], -(q[0] - p[0]), 0]);
      if (!cam.visible(N, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, -trayH / 2])) continue; faces.push({ p, q, N, d: cam.p([(p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0])[2] }); }
    faces.sort((u, v) => v.d - u.d);
    g.save(); g.globalAlpha = a;
    // ombre du socle sur le studio
    const pts = []; for (const [x, y] of B) pts.push([x, y, -trayH]); C3.shadowOf(cam, pts.concat(B.map(([x, y]) => [x, y, 0])), -trayH, 0.18);
    for (const f of faces) { const q = [[f.p[0], f.p[1], -trayH], [f.q[0], f.q[1], -trayH], [f.q[0], f.q[1], 0], [f.p[0], f.p[1], 0]].map(cam.p);
      K.poly(q); const gr = g.createLinearGradient(0, q[3][1], 0, q[0][1]); gr.addColorStop(0, K.rgba(C3.lit('#E2D4BD', f.N, 0.7))); gr.addColorStop(1, K.rgba(C3.lit('#CDBB9F', f.N, 0.7)));
      g.fillStyle = gr; g.fill(); g.strokeStyle = g.fillStyle; g.lineWidth = 1; g.stroke(); }
    // arête lumineuse
    g.strokeStyle = 'rgba(255,252,244,0.9)'; g.lineWidth = 2.5; K.strokePts(B.concat([B[0]]).map(([x, y]) => cam.p([x, y, 0])).slice(0)); g.restore();
  }

  R.WORLD = { ll, W_, PLACES, RINGS, ROUTE_S, smoothPath, draw: drawWorld, inLand, terrain, sea, TEX_RECT, SEA_RECT, TRAY_R, landTop };
})(window);
