// Chapitre 5 — 28,0 → 36,4 s : le liseré doré devient la route. Panorama en parallaxe, un seul plan continu :
// chaussée d'El Kantara (Djerba) → Ksar Ouled Soltane → Matmata en coupe → dunes de Douz (la route devient
// la crête ; la boussole devient le soleil) → Ksar Ghilane (l'épingle éclot en palmier).
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const T0 = 28.0, T1 = 36.4, SPEED = 900, VX = 300, ROADY = 1100;
  const start = (d) => 260 - 260 * Math.exp(-d * 3);                                          // départ vif depuis le liseré
  const camX = (t) => { const d = t - T0; let x;
    if (d <= 6) x = 900 * d; else if (d <= 7) x = 5400 + 900 * (d - 6) - 350 * (d - 6) ** 2; else { const e = Math.min(d - 7, 0.6); x = 5950 + 200 * e - 166.7 * e * e; }
    return x - start(d); };
  const carVX = (t) => VX + 400 * K.easeInOut(K.inv(34.2, 35.9, t));
  // repères des biomes (x monde, parallaxe 1)
  const B = { coast: 0, ksar: 1500, matmata: 2900, dune: 4300, oasis: 5900 };
  const bump = (x, a, b) => { const u = K.clamp((x - a) / (b - a)); return Math.sin(u * Math.PI) * (0.75 + 0.25 * Math.sin(u * Math.PI * 2 - 0.4)); };
  const roadY = (x) => ROADY - 330 * bump(x, B.dune - 150, B.oasis - 100) * 1;
  const mixKeys = (p, keys) => { for (let i = 1; i < keys.length; i++) if (p <= keys[i][0]) { const u = (p - keys[i - 1][0]) / (keys[i][0] - keys[i - 1][0]); return K.mix(keys[i - 1][1], keys[i][1], K.smooth(u)); } return K.hex(keys[keys.length - 1][1]); };

  function sky(t, cx) {
    const p = K.clamp(cx / 7200);
    const top = mixKeys(p, [[0, '#A9D6E0'], [0.35, '#BFD8D6'], [0.55, '#E9CBA0'], [0.75, '#EFA97A'], [1, '#D97A5A']]);
    const bot = mixKeys(p, [[0, '#F7ECD8'], [0.4, '#F6E4C4'], [0.6, '#FBE0B2'], [0.8, '#FDD49A'], [1, '#FBC98E']]);
    const gr = g.createLinearGradient(0, 0, 0, ROADY); gr.addColorStop(0, K.rgba(top)); gr.addColorStop(1, K.rgba(bot));
    g.fillStyle = gr; g.fillRect(0, 0, K.W, K.H);
    return p;
  }

  function draw(t) {
    const cx = camX(t), p = sky(t, cx);
    const wx = (x, par = 1) => x - cx * par;                 // monde → écran
    // ---- soleil = boussole (32,2 → 33,2) ----
    const comp = K.sp(t - 32.15, 'snappy'), toSun = K.easeInOut(K.inv(32.55, 33.4, t));
    const sunX = K.lerp(860, 760, toSun) - (t - 33.4 > 0 ? (t - 33.4) * 12 : 0), sunY = K.lerp(760, 930, toSun) + Math.max(0, t - 33.4) * 22;
    const sunR = K.lerp(56, 160, toSun);
    if (toSun > 0) { const gr = g.createRadialGradient(sunX, sunY, sunR * 0.2, sunX, sunY, sunR * 3.6); gr.addColorStop(0, `rgba(255,236,190,${0.95 * toSun})`); gr.addColorStop(0.3, `rgba(255,200,120,${0.45 * toSun})`); gr.addColorStop(1, 'rgba(255,200,120,0)');
      g.fillStyle = gr; g.fillRect(0, 0, K.W, K.H);
      g.fillStyle = K.mixS('#FFF4DA', '#FFD08A', toSun, toSun); g.beginPath(); g.arc(sunX, sunY, sunR * toSun, 0, 7); g.fill(); }

    // ---- lointain (parallaxe 0,35) ----
    const FAR = 0.35, hz = ROADY - 150;
    // mer à l'horizon sur la côte
    const seaA = 1 - K.inv(1100, 1700, cx);
    if (seaA > 0) { g.save(); g.globalAlpha *= seaA; const gr = g.createLinearGradient(0, hz, 0, ROADY + 300); gr.addColorStop(0, '#5BBFC4'); gr.addColorStop(1, '#2A9AAE'); g.fillStyle = gr; g.fillRect(0, hz, K.W, K.H - hz);
      // Djerba au loin : maisons blanches sur la ligne d'horizon
      for (let i = 0; i < 9; i++) { const x = wx(-300 + i * 70, FAR); g.fillStyle = '#FBF8F2'; g.fillRect(x, hz - 18 - (i % 3) * 6, 46, 20 + (i % 3) * 6); if (i % 3 === 0) { g.beginPath(); g.arc(x + 23, hz - 18 - (i % 3) * 6, 14, Math.PI, 0); g.fill(); } }
      g.restore(); }
    // mesas / collines / dunes lointaines
    const farHills = (x0, x1, h, col, seed) => { const r = window.Motion.rng(seed); g.fillStyle = col; g.beginPath(); g.moveTo(wx(x0, FAR), ROADY);
      for (let x = x0; x <= x1; x += 60) g.lineTo(wx(x, FAR), hz + 40 - h * (0.5 + 0.5 * Math.sin(x * 0.006 + seed)) - r() * 10); g.lineTo(wx(x1, FAR), ROADY); g.fill(); };
    farHills(300, 1500, 90, K.mixS('#D9B38A', '#E8C9A0', 0.3), 2);
    farHills(1400, 2300, 120, '#D3A77A', 5);
    farHills(2200, 3600, 140, K.mixS('#E0B07A', '#F0C28C', p), 9);

    // ---- COUPE DE MAQUETTE sous la route : chaque lieu montre ce qu'il cache ----
    const TOP = ROADY + 22, sect = (x0, x1, fn) => { const a = wx(x0) - 70, b = wx(x1) + 70; if (b < -100 || a > K.W + 100) return;
      g.save(); g.beginPath(); g.moveTo(a + 60, TOP); g.lineTo(b + 60, TOP); g.lineTo(b - 60, K.H); g.lineTo(a - 60, K.H); g.closePath(); g.clip(); fn(a, b); g.restore(); };
    // 1. la mer : eau turquoise, rais de lumière, herbiers de posidonie
    sect(-2000, B.ksar - 100, (a, b) => { const gr = g.createLinearGradient(0, TOP, 0, K.H); gr.addColorStop(0, '#5FD0C9'); gr.addColorStop(0.5, '#2AA3B5'); gr.addColorStop(1, '#13708F'); g.fillStyle = gr; g.fillRect(a - 80, TOP, b - a + 160, K.H);
      for (let i = 0; i < 7; i++) { const x = wx(-200 + i * 260, 0.9); g.fillStyle = `rgba(255,255,255,${0.07 + 0.04 * Math.sin(t * 2 + i)})`; g.beginPath(); g.moveTo(x, TOP); g.lineTo(x + 60, TOP); g.lineTo(x + 220, K.H); g.lineTo(x + 100, K.H); g.fill(); }
      const r = window.Motion.rng(13); for (let i = 0; i < 40; i++) { const x = wx(-300 + i * 45); const h = 90 + r() * 120; g.strokeStyle = K.mixS('#3E7F55', '#6FA35E', r()); g.lineWidth = 9; g.lineCap = 'round';
        g.beginPath(); g.moveTo(x, K.H - 40); g.quadraticCurveTo(x + Math.sin(t * 1.6 + i) * 18, K.H - 40 - h * 0.6, x + Math.sin(t * 1.6 + i) * 30, K.H - 40 - h); g.stroke(); }
      g.fillStyle = '#E8D3A6'; g.fillRect(a - 80, K.H - 50, b - a + 160, 60);
      for (let i = 0; i < 6; i++) { const fx = wx(i * 280 + 100, 1.15) + Math.sin(t * 1.3 + i) * 30, fy = TOP + 160 + (i % 3) * 110; g.fillStyle = 'rgba(14,76,107,0.55)'; g.beginPath(); g.ellipse(fx, fy, 22, 8, 0, 0, 7); g.moveTo(fx - 20, fy); g.lineTo(fx - 34, fy - 9); g.lineTo(fx - 34, fy + 9); g.fill(); }
      // surface de l'eau de part et d'autre de la chaussée
      const sg = g.createLinearGradient(0, ROADY - 120, 0, TOP); sg.addColorStop(0, '#77D3CB'); sg.addColorStop(1, '#46C2C0'); g.fillStyle = sg; g.fillRect(a - 80, ROADY - 2, b - a + 160, 26); });
    // 2. roche des ksour : strates ocre, pierres
    sect(B.ksar - 100, B.matmata - 100, (a, b) => { const C = ['#E0B47F', '#D4A36D', '#C8955F', '#BB8753', '#AE7A49', '#A06E40'];
      for (let i = 0; i < 6; i++) { g.fillStyle = C[i]; g.beginPath(); g.moveTo(a - 80, TOP + i * 125); for (let x = a - 80; x <= b + 80; x += 40) g.lineTo(x, TOP + i * 125 + Math.sin((x + cx) * 0.01 + i) * 10); g.lineTo(b + 80, K.H); g.lineTo(a - 80, K.H); g.fill(); }
      const r = window.Motion.rng(17); for (let i = 0; i < 30; i++) { const x = wx(B.ksar + r() * 1400), y = TOP + 60 + r() * 640; g.fillStyle = 'rgba(120,80,45,0.35)'; g.beginPath(); g.ellipse(x, y, 10 + r() * 18, 6 + r() * 8, r(), 0, 7); g.fill(); } });
    // 3. Matmata : strates + la cour creusée (habitat troglodyte)
    sect(B.matmata - 100, B.dune - 300, (a, b) => { const C = ['#E2B987', '#D6A673', '#CB9862', '#C08B57', '#B57F4D', '#A97446'];
      for (let i = 0; i < 6; i++) { g.fillStyle = C[i]; g.fillRect(a - 80, TOP + i * 125, b - a + 160, 126); }
      const mx = wx(B.matmata + 420), pw = 520, pd = 420, left = mx - pw / 2, top = TOP - 6;
      K.rrect(left, top, pw, pd, 46); g.fillStyle = '#8E6440'; g.fill();
      const lg = g.createLinearGradient(0, top, 0, top + pd); lg.addColorStop(0, 'rgba(255,236,200,0.6)'); lg.addColorStop(1, 'rgba(255,236,200,0)');
      g.fillStyle = lg; g.beginPath(); g.moveTo(left + 60, top); g.lineTo(left + pw - 140, top); g.lineTo(left + pw - 50, top + pd - 30); g.lineTo(left + 140, top + pd - 30); g.fill();
      for (let k = 0; k < 3; k++) { const dx = left + 80 + k * 140, dy = top + pd - 220; g.fillStyle = k === 1 ? P.blueDoor : '#5C3B22';
        g.beginPath(); g.moveTo(dx, dy + 190); g.lineTo(dx, dy + 60); g.quadraticCurveTo(dx + 42, dy - 8, dx + 84, dy + 60); g.lineTo(dx + 84, dy + 190); g.fill(); }
      g.fillStyle = '#D8B48A'; g.fillRect(left, top + pd - 36, pw, 30);
      A.person(left + pw - 80, top + pd - 36, 170, { top: '#F2EEE6', bottom: '#7A5A3A', skin: '#B57A55', scarf: P.terracotta }, { wave: t > 31.4 ? t : 0 });
      // pièces creusées sur deux niveaux, de part et d'autre
      for (const [ox, oy] of [[-260, 120], [pw + 40, 90], [-260, 330], [pw + 40, 320]]) { K.rrect(left + ox, top + oy, 200, 130, 60); g.fillStyle = 'rgba(110,75,45,0.6)'; g.fill(); } });
    // 4. le sable : strates fines, rides
    sect(B.dune - 300, B.oasis + 50, (a, b) => { for (let i = 0; i < 12; i++) { g.fillStyle = K.mixS('#F0C58A', '#C98850', i / 11); g.fillRect(a - 80, TOP + i * 66, b - a + 160, 67); }
      g.strokeStyle = 'rgba(255,240,210,0.3)'; g.lineWidth = 2; for (let k = 0; k < 12; k++) { g.beginPath(); for (let x = a - 80; x <= b + 80; x += 30) g.lineTo(x, TOP + 30 + k * 66 + Math.sin((x + cx) * 0.015 + k) * 8); g.stroke(); } });
    // 5. l'oasis : la nappe d'eau souterraine qui nourrit la source et les palmiers
    sect(B.oasis + 50, 12000, (a, b) => { const gr = g.createLinearGradient(0, TOP, 0, K.H); gr.addColorStop(0, '#E9B47A'); gr.addColorStop(0.35, '#C98A55'); gr.addColorStop(0.36, '#3E9FB3'); gr.addColorStop(0.7, '#2B7F99'); gr.addColorStop(0.71, '#A9774A'); gr.addColorStop(1, '#94653C');
      g.fillStyle = gr; g.fillRect(a - 80, TOP, b - a + 160, K.H);
      const wl = TOP + (K.H - TOP) * 0.355; g.strokeStyle = 'rgba(255,255,255,0.45)'; g.lineWidth = 3; g.beginPath(); for (let x = a - 80; x <= b + 80; x += 20) g.lineTo(x, wl + Math.sin(x * 0.03 + t * 3) * 4); g.stroke(); });
    // ---- Ksar Ouled Soltane (parallaxe 0,8) ----
    { const x = wx(B.ksar + 250, 0.8); if (x > -900 && x < 1300) { const grow = K.clamp((cx - B.ksar + 900) / 700);
      g.save(); g.fillStyle = '#D9A36C'; g.fillRect(x - 40, ROADY - 30, 960, 50); A.ghorfaFacade(x, ROADY - 20, 880, 560, 4, grow, '#DDA772'); g.restore(); } }

    // ---- dunes de Douz : grandes masses claires/ombrées (parallaxe 0,6 et 1) ----
    const dA = K.inv(B.dune - 900, B.dune - 200, cx);
    if (dA > 0) { g.save(); g.globalAlpha *= dA;
      for (const [x0, w, h, par] of [[B.dune - 200, 1100, 260, 0.6], [B.dune + 700, 1200, 300, 0.6], [B.oasis + 300, 1200, 220, 0.6]]) {
        const a = wx(x0, par), b = wx(x0 + w, par), m = a + (b - a) * 0.58;
        g.fillStyle = K.mixS('#F2C98F', '#F6B983', p); g.beginPath(); g.moveTo(a, ROADY + 20); g.quadraticCurveTo(m - (b - a) * 0.15, ROADY - h, m, ROADY - h); g.lineTo(b, ROADY + 20); g.fill();
        g.fillStyle = K.mixS('#D79A5E', '#C9795A', p); g.beginPath(); g.moveTo(m, ROADY - h); g.quadraticCurveTo(m + (b - m) * 0.4, ROADY - h * 0.4, b, ROADY + 20); g.lineTo(m + 30, ROADY + 20); g.fill(); }
      g.restore(); }

    // ---- la route = le fil (épais au départ : c'est le liseré de la portière) ----
    const pts = []; for (let x = cx - 200; x <= cx + K.W + 200; x += 20) pts.push([x - cx, roadY(x)]);
    const thick = K.lerp(46, 0, K.easeOut(K.inv(28.0, 28.45, t)));
    // corps de la route (asphalte clair) sauf sur la dune (piste de sable = crête)
    const asp = 1 - K.inv(B.dune - 300, B.dune + 100, cx + VX);
    if (asp > 0) { g.save(); g.globalAlpha *= asp; g.strokeStyle = '#BDAF98'; g.lineWidth = 34; g.lineCap = 'round'; K.strokePts(pts); g.restore(); }
    // dune principale sous la route (la route devient crête)
    { const a = B.dune - 150, b = B.oasis - 100; if (cx + K.W > a && cx < b) { g.save(); g.beginPath(); g.moveTo(a - cx, ROADY + 30);
      for (let x = a; x <= b; x += 20) g.lineTo(x - cx, roadY(x)); g.lineTo(b - cx, ROADY + 30); g.closePath();
      const gr = g.createLinearGradient(0, ROADY - 330, 0, ROADY); gr.addColorStop(0, K.mixS('#F6CF95', '#F8C08A', p)); gr.addColorStop(1, '#E3A96C'); g.fillStyle = gr; g.fill();
      // face à l'ombre
      g.beginPath(); for (let x = a + (b - a) * 0.5; x <= b; x += 20) g.lineTo(x - cx, roadY(x)); g.lineTo(b - cx, ROADY + 30); g.lineTo(a + (b - a) * 0.5 - cx + 120, ROADY + 30); g.closePath(); g.fillStyle = 'rgba(170,90,60,0.25)'; g.fill();
      // rides de sable
      g.strokeStyle = 'rgba(255,240,210,0.35)'; g.lineWidth = 2; for (let k = 0; k < 8; k++) { g.beginPath(); for (let x = a + 100; x <= b - 100; x += 30) g.lineTo(x - cx, roadY(x) + 40 + k * 32 + Math.sin(x * 0.02 + k) * 6); g.stroke(); }
      g.restore(); } }
    if (thick > 1) { g.save(); g.strokeStyle = '#FBF8F2'; g.lineWidth = thick * 6; g.globalAlpha *= K.clamp(thick / 46); g.beginPath(); g.moveTo(0, ROADY); g.lineTo(K.W, ROADY); g.stroke(); g.restore(); }
    K.thread(pts, 0, 1, Math.max(7, thick), 1, false);

    // ---- palmiers de l'oasis : le premier naît d'une épingle ----
    const PIN_X = 6300;
    { const sx = wx(PIN_X); const drop = K.inv(34.35, 34.6, t), sprout = K.easeOut(K.inv(34.6, 35.2, t));
      const baseY = ROADY + 20;
      if (t > 34.3) {
        if (sprout < 0.15) { const y = K.lerp(baseY - 700, baseY, drop * drop); K.pin(sx, y, 120, 1 - K.inv(0.05, 0.15, sprout)); }
        if (sprout > 0) { K.softShadow(sx + 60, baseY + 4, 120 * sprout, 16, 0.3); A.palm(sx, baseY, 420, { grow: sprout, sway: t, seed: 41 }); }
        // l'oasis pousse autour
        const rr = window.Motion.rng(5);
        for (let i = 0; i < 9; i++) { const ox = (i % 2 ? 1 : -1) * (120 + i * 70) + rr() * 50, h = 220 + rr() * 200; const gr = K.sp(t - 34.85 - i * 0.07, 'playful');
          if (gr > 0.01) A.palm(sx + ox, baseY + (i % 3) * 30 - 20, h, { grow: gr, sway: t + i, seed: 50 + i, dark: 0.35 * p }); }
        // source de Ksar Ghilane qui reflète le ciel
        const pool = K.easeOut(K.inv(35.0, 35.6, t)); if (pool > 0) { g.save(); g.beginPath(); g.ellipse(sx + 260, baseY - 6, 260 * pool, 30 * pool, 0, 0, 7);
          const gr = g.createLinearGradient(0, baseY - 36, 0, baseY + 24); gr.addColorStop(0, '#F7C08E'); gr.addColorStop(1, '#3CC4C0'); g.fillStyle = gr; g.fill(); g.restore(); }
      } }

    // ---- le 4x4 : suit la route, épouse la pente ----
    const VXc = carVX(t), vxw = cx + VXc, vy = roadY(vxw), slope = Math.atan2(roadY(vxw + 40) - roadY(vxw - 40), 80);
    const enter = K.easeOut(K.inv(28.0, 28.5, t));
    g.save(); g.translate(VXc - (1 - enter) * 600, vy - 4); g.rotate(slope);
    // poussière dans le désert
    if (vxw > B.ksar && t < 35.7) for (let i = 0; i < 7; i++) { const a = ((t * 3 + i / 7) % 1); g.fillStyle = `rgba(235,205,160,${0.4 * (1 - a)})`; g.beginPath(); g.arc(-230 - a * 260, -20 - a * 50, 24 + a * 60, 0, 7); g.fill(); }
    A.vehicleSide('suv', 0, 0, 0.85, { wheel: vxw / 40, bob: Math.sin(t * 14) * 1.5 * (1 - K.inv(35.6, 35.9, t)) });
    g.restore();

    // ---- étiquettes de lieux ----
    const place = (name, x0, x1) => { const a = K.inv(x0, x0 + 200, cx) * (1 - K.inv(x1 - 200, x1, cx)); if (a <= 0) return;
      g.save(); g.globalAlpha *= a; g.font = K.F.ui(30, 600); const w = g.measureText(name).width + 96; const x = 84, y = 1390 + (1 - a) * 20;
      K.glass(x, y, w, 64, 32, { shadow: 0.15 }); K.pin(x + 38, y + 50, 38, 1, 0); K.label(name, x + 66, y + 33, { px: 30, w: 600, color: P.night }); g.restore(); };
    place('Djerba · El Kantara', -400, 1250); place('Ksar Ouled Soltane', 1350, 2650); place('Matmata', 2700, 4000); place('Douz · Grand Erg', 4050, 5700); place('Ksar Ghilane', 5750, 9000);

    // ---- boussole de navigation (devient le soleil) ----
    if (comp > 0.01 && toSun < 1) { g.save(); g.globalAlpha *= (1 - toSun);
      const x = sunX, y = sunY, rr = K.lerp(56, 160, toSun) * comp;
      K.glass(x - rr, y - rr, rr * 2, rr * 2, rr, { shadow: 0.2 });
      const ang = K.tr(t, [[32.15, -2.4], [32.2, 0.6], [32.45, 0.25]], 'playful');
      g.translate(x, y); g.rotate(ang); g.fillStyle = P.terracotta; g.beginPath(); g.moveTo(0, -rr * 0.7); g.lineTo(rr * 0.14, 0); g.lineTo(-rr * 0.14, 0); g.fill();
      g.fillStyle = P.night; g.beginPath(); g.moveTo(0, rr * 0.7); g.lineTo(rr * 0.14, 0); g.lineTo(-rr * 0.14, 0); g.fill(); g.restore(); }

    K.headline(t, [[{ w: 'La' }, { w: 'Tunisie' }, { w: 'comme' }, { w: 'vous' }], [{ w: 'ne' }, { w: 'l’avez' }, { w: 'jamais', it: true }, { w: 'vécue.', it: true }]],
      { x: 84, y: 290, px: 96, tIn: 32.55, tOut: 35.75, accent: '#9A5A2E' });
  }
  window.SCENES.push({ from: 28.0, to: T1, draw });
})();
