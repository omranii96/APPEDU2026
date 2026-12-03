// Chapitre 9 — 49,4 → 53,0 s : le carnet de voyage s'ouvre, chaque aventure y laisse un tampon en forme de lieu ;
// la carte du Sud montre les routes parcourues en or et de nouvelles épingles qui s'allument à l'horizon.
(function () {
  const { K, WORLD } = window, g = K.g, P = K.PAL;
  const STAMPS = [
    { name: 'DJERBA', shape: 'dome', col: P.blueDoor, x: 240, y: 890, r: -0.2, t: 50.35 },
    { name: 'OULED SOLTANE', shape: 'ghorfa', col: P.terracotta, x: 255, y: 1150, r: 0.15, t: 50.6 },
    { name: 'MATMATA', shape: 'pit', col: '#7D5A3C', x: 425, y: 1270, r: 0.08, t: 50.85 },
    { name: 'DOUZ', shape: 'dune', col: '#B5702E', x: 420, y: 1010, r: 0.22, t: 51.1 },
  ];
  function stampShape(s, k) {
    g.lineWidth = 6; g.strokeStyle = s.col; g.fillStyle = s.col;
    g.beginPath(); g.arc(0, 0, 92, 0, 7); g.stroke(); g.lineWidth = 2.5; g.beginPath(); g.arc(0, 0, 80, 0, 7); g.stroke();
    g.lineWidth = 5;
    if (s.shape === 'dome') { g.beginPath(); g.moveTo(-34, 30); g.lineTo(-34, -6); g.arc(0, -6, 34, Math.PI, 0); g.lineTo(34, 30); g.stroke(); g.beginPath(); g.moveTo(-10, 30); g.lineTo(-10, 8); g.arc(0, 8, 10, Math.PI, 0); g.lineTo(10, 30); g.stroke(); }
    if (s.shape === 'ghorfa') for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) { const x = -42 + c * 28, y = 6 - r * 30; g.beginPath(); g.moveTo(x, y + 24); g.lineTo(x, y + 6); g.quadraticCurveTo(x + 12, y - 8, x + 24, y + 6); g.lineTo(x + 24, y + 24); g.stroke(); }
    if (s.shape === 'pit') { g.beginPath(); g.ellipse(0, 6, 44, 20, 0, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-44, 6); g.lineTo(-40, 36); g.lineTo(40, 36); g.lineTo(44, 6); g.stroke(); }
    if (s.shape === 'dune') { g.beginPath(); g.arc(18, -14, 14, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-50, 30); g.quadraticCurveTo(-10, -18, 20, 8); g.quadraticCurveTo(36, 20, 50, 30); g.stroke(); }
    g.font = K.F.ui(15, 700); g.textAlign = 'center'; g.letterSpacing = '2px'; g.fillText(s.name, 0, 64);
  }

  function draw(t) {
    const enter = K.sp(t - 49.4, 'default');
    if (enter <= 0.001) return;
    // fond : le studio calcaire chaud remonte (volet circulaire depuis le carnet)
    g.save(); g.beginPath(); g.arc(540, 1060, K.easeInOut(K.inv(49.35, 49.85, t)) * 2300, 0, 7); g.clip();
    K.studio('#F3EBDD', '#E3D2B5', 0.7);
    // carnet : s'ouvre (la couverture pivote)
    const open = K.easeInOut(K.inv(49.7, 50.25, t));
    const cx = 540, cy = 1080, pw = 455, ph = 640;
    K.softShadow(cx, cy + ph / 2 + 20, pw * 1.1, 40, 0.35);
    // page gauche (tampons) et droite (carte)
    const page = (x, w) => { K.rrect(x, cy - ph / 2, w, ph, 18); g.fillStyle = '#FBF6EC'; g.fill(); g.strokeStyle = 'rgba(58,42,28,0.12)'; g.lineWidth = 2; g.stroke();
      g.strokeStyle = 'rgba(58,42,28,0.05)'; for (let i = 1; i < 12; i++) { g.beginPath(); g.moveTo(x + 20, cy - ph / 2 + i * 50); g.lineTo(x + w - 20, cy - ph / 2 + i * 50); g.stroke(); } };
    page(cx - pw, pw);
    if (open > 0.5) page(cx, pw);
    // tampons
    STAMPS.forEach((s) => { const k = K.sp(t - s.t, 'playful'); if (k <= 0.01) return;
      g.save(); g.translate(s.x, s.y); g.rotate(s.r); const sc = K.lerp(1.8, 1, Math.min(1, k)) * 0.9; g.scale(sc, sc); g.globalAlpha *= Math.min(1, k * 1.4) * 0.9; stampShape(s, k); g.restore(); });
    // page droite : carte du Sud, routes parcourues + nouvelles destinations
    if (open > 0.5) {
      const mapX = cx + 30, mapY = cy - ph / 2 + 40, mw = pw - 60, mh = ph - 80;
      const LON0 = 7.8, LON1 = 11.4, LAT0 = 32.0, LAT1 = 34.6;
      const M = (lon, lat) => [mapX + (lon - LON0) / (LON1 - LON0) * mw, mapY + (LAT1 - lat) / (LAT1 - LAT0) * mh];
      g.save(); K.rrect(mapX, mapY, mw, mh, 12); g.clip(); g.fillStyle = '#9FD3D0'; g.fillRect(mapX, mapY, mw, mh);
      g.beginPath(); for (const ring of window.TUN) ring.forEach(([lo, la], i) => { const q = M(lo, la); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); }); g.closePath(); g.fillStyle = '#EFD9AE'; g.fill();
      g.strokeStyle = 'rgba(58,42,28,0.25)'; g.lineWidth = 1.5; g.stroke(); g.restore();
      const P2 = (k) => M(...WORLD.PLACES[k]);
      const done = [['houmt', 'medenine', 'matmata'], ['matmata', 'douz'], ['douz', 'ghilane', 'ouledsoltane'], ['ouledsoltane', 'medenine', 'houmt']];
      done.forEach((seg, i) => { const u = K.easeInOut(K.inv(50.45 + i * 0.25, 50.85 + i * 0.25, t)); K.thread(seg.map(P2), 0, u, 6, 1, u < 1); });
      // nouvelles destinations qui s'allument (sans nom : à définir avec le client)
      [[8.13, 33.92], [8.4, 34.3], [9.2, 33.95], [10.2, 32.35]].forEach(([lo, la], i) => { const k = K.sp(t - 51.5 - i * 0.18, 'playful'); if (k <= 0.01) return; const q = M(lo, la);
        const pulse = 0.5 + 0.5 * Math.sin((t - 51.5) * 6 - i); g.strokeStyle = `rgba(233,180,76,${0.6 * pulse})`; g.lineWidth = 3; g.beginPath(); g.arc(q[0], q[1] - 18, 26 + pulse * 10, 0, 7); g.stroke();
        K.pin(q[0], q[1], 60 * k, 1, 0.6); });
    }
    // couverture qui pivote vers la gauche (terre cuite, liseré doré)
    if (open < 1) { const w = pw * Math.cos(open * Math.PI); const x0 = w >= 0 ? cx : cx + w; g.save();
      K.rrect(Math.min(cx, cx + w), cy - ph / 2, Math.abs(w), ph, 18); g.fillStyle = w >= 0 ? '#9E4A2C' : '#7E3A22'; g.fill();
      if (w > 60) { g.strokeStyle = P.gold; g.lineWidth = 3; K.rrect(cx + 26, cy - ph / 2 + 26, w - 52, ph - 52, 10); g.stroke();
        g.save(); g.translate(cx + w / 2, cy); g.scale(w / pw, 1); g.font = K.F.display(46); g.fillStyle = P.goldHot; g.textAlign = 'center'; g.fillText('Carnet', 0, -20); g.fillText('d’aventures', 0, 34); g.restore(); }
      g.restore(); }
    g.restore();
    K.headline(t, [[{ w: 'Une' }, { w: 'aventure' }, { w: 'se' }, { w: 'termine.' }], [{ w: 'Une', it: true }, { w: 'autre', it: true }, { w: 'vous', it: true }, { w: 'attend.', it: true }]],
      { x: 84, y: 300, px: 92, tIn: 50.15, tOut: 52.65 });
  }
  window.SCENES.push({ from: 49.35, to: 53.1, draw });
})();
