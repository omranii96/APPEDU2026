// assets.js — éléments originaux dessinés en code : palmier, olivier, dune, personnages, maisons de
// Djerba, ghorfas, amphithéâtre, minaret carré, 4x4 en 3D, silhouettes de la flotte, téléphone.
(function (R) {
  const K = R.K, C3 = R.C3, g = K.g, P = K.PAL;

  // ---------- palmier (billboard) : base en (x, y) écran, hauteur h px, croissance grow 0..1 ----------
  function palm(x, y, h, { grow = 1, sway = 0, seed = 1, dark = 0, silhouette = null } = {}) {
    if (grow <= 0.01) return;
    const r = R.Motion.rng(seed);
    const lean = (r() - 0.5) * 0.3 + Math.sin(sway * 1.3) * 0.025;
    const H = h * grow;
    const tx = x + lean * H, ty = y - H;
    g.save(); g.lineCap = 'round';
    const trunk = silhouette || K.mixS('#8A6A44', '#3A2A1C', dark);
    g.strokeStyle = trunk; g.lineWidth = Math.max(1.5, h * 0.055);
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + lean * H * 0.15, y - H * 0.55, tx, ty); g.stroke();
    // anneaux du tronc
    if (!silhouette && h > 60) { g.strokeStyle = K.rgba('#5B4128', 0.5); g.lineWidth = 1.2;
      for (let i = 1; i < 9; i++) { const u = i / 9, px = K.lerp(x, tx, u) + lean * H * 0.15 * Math.sin(u * Math.PI) * 0.6, py = K.lerp(y, ty, u);
        g.beginPath(); g.moveTo(px - h * 0.03, py); g.lineTo(px + h * 0.03, py + 2); g.stroke(); } }
    // palmes
    const n = 9, fl = h * 0.42 * K.clamp(grow * 1.3 - 0.3);
    for (let i = 0; i < n; i++) {
      const a = -Math.PI / 2 + (i / (n - 1) - 0.5) * 3.3 + (r() - 0.5) * 0.25 + Math.sin(sway * 1.7 + i) * 0.04;
      const L = fl * (0.8 + r() * 0.35);
      const ex = tx + Math.cos(a) * L, ey = ty + Math.sin(a) * L * 0.7 + L * 0.45 * Math.abs(Math.cos(a));
      const mx = tx + Math.cos(a) * L * 0.55, my = ty + Math.sin(a) * L * 0.55 - L * 0.12;
      const col = silhouette || K.mixS(i % 2 ? P.palm : P.olive, '#22301A', dark * 0.85 + (i % 3) * 0.06);
      g.fillStyle = col; g.strokeStyle = col;
      g.beginPath(); g.moveTo(tx, ty); g.quadraticCurveTo(mx, my - L * 0.08, ex, ey); g.quadraticCurveTo(mx, my + L * 0.1, tx, ty); g.fill();
      if (h > 50) { g.lineWidth = Math.max(1, h * 0.008); // folioles
        for (let k = 1; k < 7; k++) { const u = k / 7; const qx = K.lerp(K.lerp(tx, mx, u), K.lerp(mx, ex, u), u), qy = K.lerp(K.lerp(ty, my, u), K.lerp(my, ey, u), u);
          g.beginPath(); g.moveTo(qx, qy); g.lineTo(qx + Math.cos(a + 1.2) * L * 0.12 * (1 - u * 0.6), qy + L * 0.14 * (1 - u * 0.5)); g.stroke();
          g.beginPath(); g.moveTo(qx, qy); g.lineTo(qx + Math.cos(a - 1.2) * L * 0.12 * (1 - u * 0.6), qy + L * 0.14 * (1 - u * 0.5)); g.stroke(); } }
    }
    if (!silhouette && h > 40) { g.fillStyle = '#B4702E'; g.beginPath(); g.arc(tx - h * 0.02, ty + h * 0.04, h * 0.03, 0, 7); g.arc(tx + h * 0.025, ty + h * 0.05, h * 0.025, 0, 7); g.fill(); }
    g.restore();
  }

  // ---------- olivier (petit, vue de haut-côté) ----------
  function olive(x, y, s, a = 1) {
    if (a <= 0) return;
    g.save(); g.globalAlpha = a;
    K.softShadow(x + s * 0.4, y + s * 0.1, s * 0.9, s * 0.3, 0.25);
    g.fillStyle = '#6B5A3E'; g.fillRect(x - s * 0.08, y - s * 0.6, s * 0.16, s * 0.6);
    g.fillStyle = P.olive; g.beginPath(); g.arc(x, y - s * 0.85, s * 0.55, 0, 7); g.fill();
    g.fillStyle = K.rgba('#A9B47A', 0.8); g.beginPath(); g.arc(x - s * 0.18, y - s * 1.02, s * 0.25, 0, 7); g.fill();
    g.restore();
  }

  // ---------- dune 3D simplifiée (monticule à crête, face au soleil claire) ----------
  function dune(cam, x, y, w, h, rise = 1, rot = 0) {
    if (rise <= 0.01) return;
    const c = Math.cos(rot), s = Math.sin(rot);
    const at = (u, v, z) => cam.p([x + u * c - v * s, y + u * s + v * c, z]);
    const H = h * rise, N = 14;
    const crest = [], left = [], right = [];
    for (let i = 0; i <= N; i++) { const u = (i / N - 0.5) * w; const bump = Math.cos((i / N - 0.5) * Math.PI);
      crest.push(at(u, 0.1 * w * Math.sin(i / N * Math.PI * 2), H * bump)); left.push(at(u, -w * 0.38 * (0.6 + 0.4 * bump), 0)); right.push(at(u, w * 0.3 * (0.6 + 0.4 * bump), 0)); }
    g.save();
    K.poly(left.concat(crest.slice().reverse())); g.fillStyle = K.rgba(P.sand); g.fill();
    K.poly(right.concat(crest.slice().reverse())); g.fillStyle = K.rgba(P.sandDeep); g.fill();
    g.strokeStyle = K.rgba('#FFF1D4', 0.8); g.lineWidth = Math.max(1, cam.p([x, y, 0])[3] * 0.06); K.strokePts(crest);
    g.restore();
  }

  // ---------- personnages stylisés (8 têtes, sans visage) ----------
  // (x, y) = pieds ; h = taille px ; pose : {walk, wave, point, arm, bag} ; c : {skin, top, bottom, hair}
  function person(x, y, h, c = {}, pose = {}) {
    const { skin = '#C98E64', top = '#F2EEE6', bottom = '#2F4A5C', hair = '#2A1D14', hat = null, silhouette = null, scarf = null } = c;
    const { walk = 0, wave = 0, point = 0, lean = 0, armUp = 0, flip = 1, child = false } = pose;
    const u = h / 8; // unité-tête
    g.save(); g.translate(x, y); g.scale(flip, 1); g.rotate(lean);
    g.lineCap = 'round'; g.lineJoin = 'round';
    const col = (v) => silhouette || v;
    const step = Math.sin(walk * Math.PI * 2);
    // jambes
    g.strokeStyle = col(bottom); g.lineWidth = u * 0.62;
    g.beginPath(); g.moveTo(-u * 0.22, -u * 4); g.lineTo(-u * 0.25 + step * u * 0.7, 0); g.stroke();
    g.beginPath(); g.moveTo(u * 0.22, -u * 4); g.lineTo(u * 0.25 - step * u * 0.7, 0); g.stroke();
    // buste
    g.fillStyle = col(top);
    g.beginPath(); g.moveTo(-u * 0.75, -u * 6.6); g.quadraticCurveTo(-u * 0.95, -u * 5, -u * 0.65, -u * 3.8);
    g.lineTo(u * 0.65, -u * 3.8); g.quadraticCurveTo(u * 0.95, -u * 5, u * 0.75, -u * 6.6); g.quadraticCurveTo(0, -u * 6.95, -u * 0.75, -u * 6.6); g.fill();
    if (scarf) { g.fillStyle = col(scarf); g.fillRect(-u * 0.55, -u * 6.75, u * 1.1, u * 0.45); }
    // bras
    g.strokeStyle = col(top); g.lineWidth = u * 0.45;
    const armA = (ang, len) => { g.beginPath(); g.moveTo(u * 0.7, -u * 6.3); g.lineTo(u * 0.7 + Math.sin(ang) * len, -u * 6.3 + Math.cos(ang) * len); g.stroke();
      g.fillStyle = col(skin); g.beginPath(); g.arc(u * 0.7 + Math.sin(ang) * len, -u * 6.3 + Math.cos(ang) * len, u * 0.24, 0, 7); g.fill(); };
    const front = wave ? Math.PI * 0.85 + Math.sin(wave * Math.PI * 4) * 0.35 : point ? Math.PI * 0.55 : armUp ? Math.PI * 0.9 : 0.12 - step * 0.25;
    armA(front * 1, u * 2.6);
    g.save(); g.scale(-1, 1); armA(armUp ? Math.PI * 0.9 : 0.12 + step * 0.25, u * 2.6); g.restore();
    // tête
    g.fillStyle = col(skin); g.beginPath(); g.ellipse(0, -u * 7.45, u * 0.5, u * 0.58, 0, 0, 7); g.fill();
    g.fillStyle = col(hair); g.beginPath(); g.ellipse(-u * 0.06, -u * 7.72, u * 0.52, u * 0.36, -0.2, Math.PI, 0); g.fill();
    if (hat) { g.fillStyle = col(hat); g.beginPath(); g.ellipse(0, -u * 7.85, u * 0.95, u * 0.2, 0, 0, 7); g.fill(); g.fillRect(-u * 0.45, -u * 8.3, u * 0.9, u * 0.5); }
    g.restore();
  }

  // ---------- valise ----------
  function suitcase(x, y, w, h, color = P.terracotta) {
    g.save(); K.rrect(x - w / 2, y - h, w, h, w * 0.12); g.fillStyle = color; g.fill();
    g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(x - w / 2, y - h * 0.5, w, h * 0.06);
    g.strokeStyle = '#2A2A2A'; g.lineWidth = Math.max(2, w * 0.06); g.beginPath(); g.moveTo(x - w * 0.2, y - h); g.lineTo(x - w * 0.2, y - h * 1.18); g.lineTo(x + w * 0.2, y - h * 1.18); g.lineTo(x + w * 0.2, y - h); g.stroke();
    g.restore();
  }

  // ---------- maison de Djerba (menzel) : cube blanc, porte bleue, coupole ----------
  function djerbaHouse(L, cam, x, y, s, rise = 1, rot = 0, opt = {}) {
    if (rise <= 0.01) return [];
    const h = s * 0.8 * rise, sh = [];
    const b = C3.box(L, cam, { x, y, w: s, d: s * 0.9, h, rot, color: P.white, deco: (i, q, n) => {
      if (rise < 0.6) return; // porte bleue en arc sur les faces avant
      if (i === 0 || i === 3) return;
      const mid = (a, b, t) => [K.lerp(a[0], b[0], t), K.lerp(a[1], b[1], t)];
      const bl = mid(q[0], q[1], 0.38), br = mid(q[0], q[1], 0.62);
      const tl = mid(mid(q[0], q[3], 0.55), mid(q[1], q[2], 0.55), 0.38), trr = mid(mid(q[0], q[3], 0.55), mid(q[1], q[2], 0.55), 0.62);
      g.beginPath(); g.moveTo(bl[0], bl[1]); g.lineTo(tl[0], tl[1]); g.quadraticCurveTo((tl[0] + trr[0]) / 2, (tl[1] + trr[1]) / 2 - (bl[1] - tl[1]) * 0.35, trr[0], trr[1]); g.lineTo(br[0], br[1]); g.closePath();
      g.fillStyle = K.rgba(C3.lit(opt.door || P.blueDoor, n, 0.6)); g.fill(); } });
    sh.push(b.shadow);
    if (opt.dome !== false && rise > 0.5) { const d = cam.p([x, y, h])[2] - 0.01; L.add(d - 0.5, () => C3.dome(cam, x, y, h, s * 0.32 * K.clamp((rise - 0.5) * 2))); }
    return sh;
  }

  // ---------- ghorfas (greniers voûtés des ksour) : façade en arcs empilés ----------
  function ghorfaFacade(x, y, w, h, levels = 4, grow = 1, col = '#D8A46E') {
    // façade frontale 2D : rangées de cellules voûtées
    g.save();
    const cellsPer = 5, cw = w / cellsPer, ch = h / levels;
    for (let l = 0; l < levels; l++) {
      const gl = K.clamp(grow * levels - l); if (gl <= 0) continue;
      const yy = y - (l + 1) * ch * 1 + (1 - K.sp(gl * 0.7, 'heavy')) * ch * 0.6;
      for (let c = 0; c < cellsPer; c++) {
        const xx = x + c * cw;
        g.fillStyle = K.mixS(col, '#B07040', ((c * 7 + l * 3) % 5) / 12);
        g.beginPath(); g.moveTo(xx + 2, yy + ch); g.lineTo(xx + 2, yy + ch * 0.32); g.quadraticCurveTo(xx + cw / 2, yy - ch * 0.18, xx + cw - 2, yy + ch * 0.32); g.lineTo(xx + cw - 2, yy + ch); g.closePath(); g.fill();
        g.fillStyle = 'rgba(60,35,20,0.55)'; K.rrect(xx + cw * 0.38, yy + ch * 0.5, cw * 0.24, ch * 0.34, cw * 0.08); g.fill();
        g.strokeStyle = 'rgba(255,240,215,0.5)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(xx + 3, yy + ch * 0.32); g.quadraticCurveTo(xx + cw / 2, yy - ch * 0.16, xx + cw - 3, yy + ch * 0.32); g.stroke();
      }
      // escalier extérieur caractéristique
      if (l > 0) { g.fillStyle = K.mixS(col, '#9A6438', 0.3); g.beginPath(); const sx = x + cw * (l % 2 ? 1 : 3);
        g.moveTo(sx, yy + ch * 2); g.lineTo(sx + cw * 0.9, yy + ch); g.lineTo(sx + cw * 0.9, yy + ch * 1.15); g.lineTo(sx + 6, yy + ch * 2); g.closePath(); g.fill(); }
    }
    g.restore();
  }

  // ---------- 4x4 premium blanc en 3D (inspiré d'un grand SUV tout-terrain, sans marque) ----------
  // Monde : longueur 4.9, largeur 2.0 ; heading en radians ; bob = suspension ; wheel = rotation roues.
  function suv3d(cam, x, y, heading, { bob = 0, wheel = 0, s = 1, z = 0, lights = 0, alpha = 1, doorOpen = 0 } = {}) {
    const c = Math.cos(heading), si = Math.sin(heading);
    const W2 = (u, v, h) => [x + (u * c - v * si) * s, y + (u * si + v * c) * s, z + h * s];
    const P3 = (u, v, h) => cam.p(W2(u, v, h));
    g.save(); g.globalAlpha = alpha;
    // ombre
    const sp = []; for (const u of [-2.5, 2.5]) for (const v of [-1.05, 1.05]) for (const h of [0, 1.9]) sp.push(W2(u, v, h));
    C3.shadowOf(cam, sp, z, 0.3 * alpha);
    K.poly([P3(-2.4, -1, 0.02), P3(2.4, -1, 0.02), P3(2.4, 1, 0.02), P3(-2.4, 1, 0.02)].map((q) => q)); g.fillStyle = K.rgba(P.shadow, 0.35 * alpha); g.fill();
    // roues (disques sur les flancs visibles)
    const wheels = [[1.55, -1.0], [-1.5, -1.0], [1.55, 1.0], [-1.5, 1.0]];
    const drawWheel = (u, v) => {
      const pts = []; for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; pts.push(P3(u + Math.cos(a) * 0.42, v, 0.42 + Math.sin(a) * 0.42)); }
      K.poly(pts); g.fillStyle = '#1E1E1E'; g.fill();
      const hub = []; for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; hub.push(P3(u + Math.cos(a) * 0.22, v * 1.02, 0.42 + Math.sin(a) * 0.22)); }
      K.poly(hub); g.fillStyle = '#BDBDBD'; g.fill();
      g.strokeStyle = '#6E6E6E'; g.lineWidth = Math.max(1, cam.p(W2(u, v, 0.4))[3] * 0.05);
      for (let k = 0; k < 3; k++) { const a = wheel + k * Math.PI * 2 / 3; const A = P3(u, v * 1.03, 0.42), B = P3(u + Math.cos(a) * 0.2, v * 1.03, 0.42 + Math.sin(a) * 0.2); g.beginPath(); g.moveTo(A[0], A[1]); g.lineTo(B[0], B[1]); g.stroke(); }
    };
    const camSide = C3.dot([-si, c, 0], C3.cross([0, 0, 1], [0, 0, 1])) ; // inutilisé, gardé simple
    // roues du côté caché d'abord
    const vis = (n, ctr) => cam.visible(n, W2(...ctr));
    const leftVisible = vis([-si, c, 0], [0, 1, 0.8]);
    for (const [u, v] of wheels) if ((v > 0) !== leftVisible) drawWheel(u, v);
    const b = bob;
    // carrosserie basse (prisme à base en plan) + habitacle (pans inclinés)
    const body = [[-2.45, -0.98], [2.2, -0.98], [2.45, -0.75], [2.45, 0.75], [2.2, 0.98], [-2.45, 0.98]];
    const z0 = 0.45 + b, z1 = 1.12 + b;
    // faces de carrosserie
    const faces = [];
    const n = body.length;
    for (let i = 0; i < n; i++) { const A = body[i], B = body[(i + 1) % n];
      const nn = C3.norm([(B[1] - A[1]) * c + (B[0] - A[0]) * si * 0 - 0, 0, 0]); // placeholder
      faces.push([A, B]); }
    const drawQuad = (q, nrm, col) => { const sc = q.map((p) => P3(...p)); K.poly(sc); g.fillStyle = K.rgba(C3.lit(col, nrm, 0.62)); g.fill(); return sc; };
    const worldN = (nu, nv, nh) => C3.norm([nu * c - nv * si, nu * si + nv * c, nh]);
    const sideFaces = [];
    for (let i = 0; i < n; i++) { const A = body[i], B = body[(i + 1) % n];
      const nu = B[1] - A[1], nv = -(B[0] - A[0]); const N = worldN(nu, nv, 0);
      const ctr = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2, (z0 + z1) / 2];
      if (vis(N, ctr)) sideFaces.push({ A, B, N, d: P3(...ctr)[2] }); }
    sideFaces.sort((p, q) => q.d - p.d);
    for (const f of sideFaces) {
      const sc = drawQuad([[f.A[0], f.A[1], z0], [f.B[0], f.B[1], z0], [f.B[0], f.B[1], z1], [f.A[0], f.A[1], z1]], f.N, '#F7F6F2');
      // bas de caisse sombre + liseré doré (le fil de la marque)
      const q2 = [[f.A[0], f.A[1], z0], [f.B[0], f.B[1], z0], [f.B[0], f.B[1], z0 + 0.14], [f.A[0], f.A[1], z0 + 0.14]].map((p) => P3(...p));
      K.poly(q2); g.fillStyle = K.rgba(C3.lit('#4A4A48', f.N, 0.6)); g.fill();
      if (Math.abs(f.A[1] - f.B[1]) < 0.01) { const a1 = P3(f.A[0], f.A[1] * 1.001, z0 + 0.42), b1 = P3(f.B[0], f.B[1] * 1.001, z0 + 0.42);
        g.strokeStyle = K.rgba(P.gold, 0.95); g.lineWidth = Math.max(1.2, a1[3] * 0.05); g.beginPath(); g.moveTo(a1[0], a1[1]); g.lineTo(b1[0], b1[1]); g.stroke(); }
      if (f.A[0] > 2.3 && f.B[0] > 2.3 && lights > 0) { // phares
        for (const v of [-0.6, 0.6]) { const L0 = P3(2.46, v, z1 - 0.18); K.bead(L0[0], L0[1], L0[3] * 0.09, lights); } }
    }
    // capot
    const hood = [[1.15, -0.95, z1], [2.2, -0.95, z1], [2.45, -0.72, z1 - 0.02], [2.45, 0.72, z1 - 0.02], [2.2, 0.95, z1], [1.15, 0.95, z1]];
    K.poly(hood.map((p) => P3(...p))); g.fillStyle = K.rgba(C3.lit('#FAF9F5', [0, 0, 1], 0.62, 0.05)); g.fill();
    // habitacle : toit + vitres
    const r0 = [-2.4, -0.9], z2 = 1.95 + b;
    const cab = [[-2.4, -0.88], [1.05, -0.88], [1.05, 0.88], [-2.4, 0.88]];
    const topC = [[-2.3, -0.8], [0.45, -0.8], [0.45, 0.8], [-2.3, 0.8]];
    const cabFaces = [];
    for (let i = 0; i < 4; i++) { const A = cab[i], B = cab[(i + 1) % 4], A2 = topC[i], B2 = topC[(i + 1) % 4];
      const nu = B[1] - A[1], nv = -(B[0] - A[0]); const slope = i === 1 ? 0.55 : 0.12; const N = worldN(nu, nv, Math.hypot(nu, nv) * slope);
      const ctr = [(A[0] + B[0] + A2[0] + B2[0]) / 4, (A[1] + B[1] + A2[1] + B2[1]) / 4, (z1 + z2) / 2];
      if (vis(N, ctr)) cabFaces.push({ q: [[A[0], A[1], z1], [B[0], B[1], z1], [B2[0], B2[1], z2], [A2[0], A2[1], z2]], N, i, d: P3(...ctr)[2] }); }
    cabFaces.sort((p, q) => q.d - p.d);
    for (const f of cabFaces) {
      const sc = drawQuad(f.q, f.N, '#F3F2EE');
      // vitre teintée en retrait
      const ins = (p, q, t) => [K.lerp(p[0], q[0], t), K.lerp(p[1], q[1], t)];
      const cen = [(sc[0][0] + sc[1][0] + sc[2][0] + sc[3][0]) / 4, (sc[0][1] + sc[1][1] + sc[2][1] + sc[3][1]) / 4];
      const gl = sc.map((p) => ins(p, cen, 0.16));
      K.poly(gl); const gr = g.createLinearGradient(gl[3][0], gl[3][1], gl[0][0], gl[0][1]);
      gr.addColorStop(0, '#5D7684'); gr.addColorStop(0.5, '#22313A'); gr.addColorStop(1, '#2E3F49'); g.fillStyle = gr; g.fill();
      if (f.i === 0 || f.i === 2) { // montant central
        const m1 = ins(gl[0], gl[1], 0.42), m2 = ins(gl[3], gl[2], 0.42); g.strokeStyle = '#F3F2EE'; g.lineWidth = Math.max(1.5, sc[0][3] * 0.12);
        g.beginPath(); g.moveTo(m1[0], m1[1]); g.lineTo(m2[0], m2[1]); g.stroke(); }
    }
    // toit + galerie de toit
    K.poly(topC.map(([u, v]) => P3(u, v, z2))); g.fillStyle = K.rgba(C3.lit('#FBFAF7', [0, 0, 1], 0.62, 0.08)); g.fill();
    g.strokeStyle = '#3B3B3B'; g.lineWidth = Math.max(1, P3(0, 0, z2)[3] * 0.05);
    for (const v of [-0.62, 0.62]) { const a1 = P3(-2.1, v, z2 + 0.14), b1 = P3(0.2, v, z2 + 0.14); g.beginPath(); g.moveTo(a1[0], a1[1]); g.lineTo(b1[0], b1[1]); g.stroke(); }
    for (let k = 0; k < 5; k++) { const u = -2.1 + k * 0.575; const a1 = P3(u, -0.62, z2 + 0.14), b1 = P3(u, 0.62, z2 + 0.14); g.beginPath(); g.moveTo(a1[0], a1[1]); g.lineTo(b1[0], b1[1]); g.stroke(); }
    // roues du côté visible
    for (const [u, v] of wheels) if ((v > 0) === leftVisible) drawWheel(u, v);
    g.restore();
  }

  // ---------- silhouettes de profil pour la flotte (catégories, sans marque) ----------
  // type : 'suv' (grand 4x4), 'suv2' (SUV familial), 'mpv' (monospace 7 places), 'van' (minibus toit haut), 'coach' (autocar)
  const FLEET = {
    suv:   { L: 490, H: 190, hood: 0.24, roofF: 0.3, roofR: 0.98, wins: 3, rack: true, wh: 0.19 },
    suv2:  { L: 480, H: 182, hood: 0.25, roofF: 0.33, roofR: 0.96, wins: 3, rack: false, wh: 0.18, round: true },
    mpv:   { L: 440, H: 165, hood: 0.2, roofF: 0.3, roofR: 0.95, wins: 3, rack: false, wh: 0.16, round: true },
    van:   { L: 560, H: 245, hood: 0.12, roofF: 0.16, roofR: 0.99, wins: 4, rack: false, wh: 0.15 },
    coach: { L: 1150, H: 330, hood: 0.0, roofF: 0.03, roofR: 0.995, wins: 8, rack: false, wh: 0.1 },
  };
  function vehicleSide(type, x, y, scale = 1, { wheel = 0, alpha = 1, bob = 0, color = '#F8F7F3', reveal = 1 } = {}) {
    const S = FLEET[type]; if (!S || alpha <= 0) return;
    const L = S.L * scale, Hh = S.H * scale, r = Hh * (S.round ? 0.16 : 0.1);
    g.save(); g.globalAlpha *= alpha;
    if (reveal < 1) { g.beginPath(); g.rect(x - L, y - Hh * 2, L * 2, Hh * 2 + 3); g.clip(); y += (1 - reveal) * Hh * 1.1; }   // sort du sol : le toit d'abord
    const x0 = x - L / 2, yb = y - Hh * 0.18 + bob, yt = y - Hh + bob, ybelt = y - Hh * 0.55 + bob;
    K.softShadow(x, y + 4, L * 0.55, Hh * 0.07, 0.35);
    // caisse
    g.beginPath();
    g.moveTo(x0 + L, yb); g.lineTo(x0 + L, ybelt + r);
    g.quadraticCurveTo(x0 + L, ybelt, x0 + L - r, ybelt - Hh * 0.02);
    g.lineTo(x0 + L * (1 - S.hood), ybelt - Hh * 0.05);
    g.quadraticCurveTo(x0 + L * (1 - S.roofF + 0.03), yt + Hh * 0.05, x0 + L * (1 - S.roofF), yt);
    g.lineTo(x0 + L * (1 - S.roofR) + r, yt); g.quadraticCurveTo(x0 + L * (1 - S.roofR), yt, x0 + L * (1 - S.roofR) - 2, yt + r);
    g.lineTo(x0, yb - r); g.quadraticCurveTo(x0, yb, x0 + r, yb); g.closePath();
    const gr = g.createLinearGradient(0, yt, 0, yb); gr.addColorStop(0, '#FFFFFF'); gr.addColorStop(0.55, color); gr.addColorStop(1, '#D9D5CC');
    g.fillStyle = gr; g.fill();
    // vitres
    const wy0 = yt + Hh * 0.08, wy1 = ybelt - Hh * 0.04;
    const wx0 = x0 + L * (1 - S.roofR) + Hh * 0.06, wx1 = x0 + L * (1 - S.roofF) - Hh * 0.05;
    const n = S.wins, gap = Hh * 0.05, ww = (wx1 - wx0 - gap * (n - 1)) / n;
    for (let i = 0; i < n; i++) { const a = wx0 + i * (ww + gap);
      g.beginPath(); if (i === n - 1 && S.hood > 0.05) { g.moveTo(a, wy1); g.lineTo(a, wy0); g.lineTo(a + ww - Hh * 0.08, wy0); g.lineTo(a + ww + Hh * 0.05, wy1); g.closePath(); }
      else K.rrect(a, wy0, ww, wy1 - wy0, Hh * 0.03);
      const gg = g.createLinearGradient(a, wy0, a + ww, wy1); gg.addColorStop(0, '#6C8796'); gg.addColorStop(0.6, '#23323B'); gg.addColorStop(1, '#3A4E5A'); g.fillStyle = gg; g.fill(); }
    // liseré doré + bas de caisse
    g.strokeStyle = P.gold; g.lineWidth = Math.max(2, Hh * 0.018); g.beginPath(); g.moveTo(x0 + L * 0.02, ybelt + Hh * 0.13); g.lineTo(x0 + L * 0.985, ybelt + Hh * 0.13); g.stroke();
    g.fillStyle = '#4A4A48'; g.fillRect(x0 + r * 0.5, yb - Hh * 0.06, L - r, Hh * 0.06);
    // phares / feux
    g.fillStyle = '#FFE9B8'; K.rrect(x0 + L - Hh * 0.05, ybelt + Hh * 0.02, Hh * 0.05, Hh * 0.08, 3); g.fill();
    g.fillStyle = '#C2412D'; K.rrect(x0 + 1, ybelt + Hh * 0.02, Hh * 0.04, Hh * 0.1, 3); g.fill();
    if (S.rack) { g.strokeStyle = '#3B3B3B'; g.lineWidth = Math.max(2, Hh * 0.025); g.beginPath(); g.moveTo(x0 + L * 0.1, yt - Hh * 0.06); g.lineTo(x0 + L * 0.66, yt - Hh * 0.06); g.stroke();
      for (let k = 0; k < 4; k++) { const xx = x0 + L * (0.12 + k * 0.17); g.beginPath(); g.moveTo(xx, yt - Hh * 0.06); g.lineTo(xx, yt); g.stroke(); } }
    // roues
    const wr = Hh * (S.wh + 0.07);
    const wpos = type === 'coach' ? [0.16, 0.3, 0.82] : [0.2, 0.8];
    for (const f of wpos) { const cx = x0 + L * f, cy = y - wr + bob * 0.2;
      g.fillStyle = '#2A2622'; g.beginPath(); g.arc(cx, cy - bob * 0.2, wr * 1.12, Math.PI, 0); g.fill();
      g.fillStyle = '#1B1B1B'; g.beginPath(); g.arc(cx, cy, wr, 0, 7); g.fill();
      g.fillStyle = '#C9C9C9'; g.beginPath(); g.arc(cx, cy, wr * 0.55, 0, 7); g.fill();
      g.strokeStyle = '#7A7A7A'; g.lineWidth = Math.max(1.5, wr * 0.09);
      for (let k = 0; k < 5; k++) { const a = wheel + k * Math.PI * 2 / 5; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * wr * 0.5, cy + Math.sin(a) * wr * 0.5); g.stroke(); }
      g.fillStyle = '#EDEDED'; g.beginPath(); g.arc(cx, cy, wr * 0.12, 0, 7); g.fill(); }
    g.restore();
    return { x0, L, H: Hh };
  }

  // ---------- téléphone (face, coins arrondis), dessiné dans le repère courant ----------
  function phoneBody(w, h, { thick = 16, color = '#E9E4DA', edge = '#B9B0A2' } = {}) {
    const r = w * 0.15;
    K.rrect(-w / 2 + thick * 0.35, -h / 2 + thick, w, h, r); g.fillStyle = edge; g.fill();       // épaisseur
    K.rrect(-w / 2, -h / 2, w, h, r); const gr = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2);
    gr.addColorStop(0, '#F7F3EB'); gr.addColorStop(1, color); g.fillStyle = gr; g.fill();
    const b = w * 0.035; K.rrect(-w / 2 + b, -h / 2 + b, w - 2 * b, h - 2 * b, r - b); g.fillStyle = '#10181D'; g.fill();
    return { x: -w / 2 + b * 1.6, y: -h / 2 + b * 1.6, w: w - b * 3.2, h: h - b * 3.2, r: r - b * 1.6 };
  }

  R.A = { palm, olive, dune, person, suitcase, djerbaHouse, ghorfaFacade, suv3d, vehicleSide, FLEET, phoneBody };
})(window);
