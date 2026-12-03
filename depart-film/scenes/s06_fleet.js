// Chapitre 6 — 36,2 → 40,6 s : la flotte selon le voyageur. Le nombre de voyageurs change, le véhicule adapté
// sort du sol (masque), puis rejoint la rangée de la flotte. Catégories seulement, aucune marque.
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const FLOOR = 1150;
  const STATES = [
    { n: 2, who: 'En couple', what: '4x4 privé', type: 'suv', t: 36.75 },
    { n: 4, who: 'En famille', what: 'SUV familial', type: 'suv2', t: 37.45 },
    { n: 6, who: 'Entre amis', what: 'Monospace', type: 'mpv', t: 38.15 },
    { n: 12, who: 'En petit groupe', what: 'Minibus', type: 'van', t: 38.85 },
    { n: 28, who: 'En grand groupe', what: 'Autocar', type: 'coach', t: 39.55 },
  ];
  const SLOT_S = 0.27, ROW_Y = 1390;
  const slots = (() => { let x = 84; return STATES.map((s) => { const w = A.FLEET[s.type].L * SLOT_S; const c = x + w / 2; x += w + 20; return c; }); })();
  const skins = ['#C98E64', '#8D5A3B', '#E2B08A', '#B57A55', '#6E4630', '#D9A27A'], tops = [P.terracotta, P.blueDoor, P.olive, P.gold, '#F2EEE6', P.turquoise, '#8E4126'];

  function draw(t) {
    // volet diagonal depuis la droite (le studio remplace le coucher de soleil)
    const w = K.easeInOut(K.inv(36.2, 36.75, t));
    if (w <= 0) return;
    g.save(); g.beginPath(); const X = K.lerp(K.W + 600, -600, w); g.moveTo(X, 0); g.lineTo(K.W + 10, 0); g.lineTo(K.W + 10, K.H); g.lineTo(X - 500, K.H); g.closePath(); g.clip();
    K.studio('#F3EBDD', '#E6D6BC', 0.7);
    // le fil d'or = le sol de la scène
    K.thread([[0, FLOOR + 4], [K.W, FLOOR + 4]], 0, 1, 6, 1, false);
    g.fillStyle = 'rgba(58,42,28,0.05)'; g.fillRect(0, FLOOR + 10, K.W, K.H);
    const cur = STATES.reduce((a, s, i) => (t >= s.t - 0.05 ? i : a), 0);
    // voyageurs : figures qui apparaissent par rebond
    const st = STATES[cur]; const n = st.n;
    for (let i = 0; i < Math.min(n, 28); i++) {
      const birth = STATES.find((s) => s.n > i) || st; const pop = K.sp(t - birth.t - (i % 6) * 0.025, 'playful');
      if (pop <= 0.01) continue;
      const cols = n <= 6 ? n : 14, row = Math.floor(i / cols), col = i % cols;
      const sp = n <= 6 ? 110 : 62, total = (Math.min(n, cols) - 1) * sp;
      const x = 540 - total / 2 + col * sp, y = 800 + row * 120;
      const h = (n <= 6 ? 190 : 110) * (i % 5 === 3 && n > 2 ? 0.75 : 1);
      g.save(); g.translate(x, y); g.scale(pop, pop); A.person(0, 0, h, { top: tops[i % tops.length], bottom: i % 2 ? '#2F4A5C' : '#E8DCC6', skin: skins[i % skins.length], hair: '#2A1D14' }, { flip: i % 2 ? 1 : -1 }); g.restore();
    }
    // compteur + profil
    const cIn = K.sp(t - 36.6, 'snappy');
    g.save(); g.globalAlpha *= cIn; K.glass(84, 640, 300, 70, 35, { shadow: 0.12 });
    const flip = K.sp(t - st.t, 'snappy');
    g.save(); g.beginPath(); g.rect(84, 640, 300, 70); g.clip();
    K.label(`${n} voyageurs`, 234, 675 + (1 - flip) * 50, { px: 32, w: 600, color: P.night, align: 'center' }); g.restore(); g.restore();
    // véhicule principal : sort du sol puis glisse vers sa place dans la rangée
    STATES.forEach((s, i) => {
      const rise = K.sp(t - s.t, 'default'); if (rise <= 0.001) return;
      const go = K.sp(t - (STATES[i + 1] ? STATES[i + 1].t : 99) + 0.05, 'default');
      const sc0 = Math.min(1.25, 860 / A.FLEET[s.type].L);
      const x = K.lerp(540, slots[i], go), y = K.lerp(FLOOR, ROW_Y, go), sc = K.lerp(sc0, SLOT_S, go);
      A.vehicleSide(s.type, x, y, sc, { reveal: go > 0 ? 1 : rise, wheel: go * 8 });
      if (go < 0.5) { const a = (1 - go * 2) * K.clamp(rise * 1.5);
        K.label(s.who, 540, FLOOR + 90, { px: 40, w: 600, color: P.night, align: 'center', alpha: a });
        K.label(s.what, 540, FLOOR + 140, { px: 30, w: 500, color: '#6B5A44', align: 'center', alpha: a }); }
    });
    K.headline(t, [[{ w: 'À' }, { w: 'chaque' }, { w: 'voyageur,' }], [{ w: 'son', it: true }, { w: 'aventure.', it: true }]], { x: 84, y: 300, px: 104, tIn: 36.85, tOut: 40.15 });
    g.restore();
  }
  window.SCENES.push({ from: 36.2, to: 40.6, draw });
})();
