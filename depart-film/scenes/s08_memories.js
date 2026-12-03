// Chapitre 8 — 44,0 → 49,6 s : un moment vécu (famille sur la dune au couchant), l'obturateur le fige,
// il devient un tirage ; d'autres souvenirs arrivent et tournent en galerie 3D ; l'un part vers les proches.
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const SHUT = 45.05;
  const sil = '#3A2418';

  // ---------- scènes peintes (dans un rectangle) ----------
  function sunsetSky(x, y, w, h, a = '#F7C58A', b = '#E07E5A', c = '#9A4E5E') {
    const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, c); gr.addColorStop(0.45, b); gr.addColorStop(0.75, a); gr.addColorStop(1, '#FBE3B8');
    g.fillStyle = gr; g.fillRect(x, y, w, h);
  }
  function sun(x, y, r) { const gr = g.createRadialGradient(x, y, r * 0.3, x, y, r * 3); gr.addColorStop(0, 'rgba(255,240,200,0.95)'); gr.addColorStop(0.35, 'rgba(255,200,130,0.4)'); gr.addColorStop(1, 'rgba(255,200,130,0)');
    g.fillStyle = gr; g.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); g.fillStyle = '#FFF1D0'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
  const S = {
    family(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); sunsetSky(x, y, w, h); sun(x + w * 0.62, y + h * 0.56, w * 0.08);
      g.fillStyle = '#C26A4E'; g.beginPath(); g.moveTo(x, y + h * 0.7); g.quadraticCurveTo(x + w * 0.3, y + h * 0.58, x + w * 0.6, y + h * 0.66); g.quadraticCurveTo(x + w * 0.85, y + h * 0.72, x + w, y + h * 0.64); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fill();
      g.fillStyle = '#7A3A30'; g.beginPath(); g.moveTo(x, y + h * 0.86); g.quadraticCurveTo(x + w * 0.4, y + h * 0.66, x + w * 0.7, y + h * 0.74); g.quadraticCurveTo(x + w * 0.9, y + h * 0.8, x + w, y + h * 0.78); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fill();
      const by = y + h * 0.64, u = h * 0.13, k = Math.sin(t * 1.3) * 0.5;
      A.person(x + w * 0.36, by, u, { silhouette: sil }, { point: 1, flip: 1 }); A.person(x + w * 0.42, by + 2, u * 0.92, { silhouette: sil }, { wave: 0.2 + k * 0.01 });
      A.person(x + w * 0.465, by + 1, u * 0.62, { silhouette: sil }, { wave: 0.6 }); g.restore(); },
    couple(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); sunsetSky(x, y, w, h * 0.62, '#FBD39A', '#F09A6C', '#B9677A');
      const sea = g.createLinearGradient(0, y + h * 0.6, 0, y + h); sea.addColorStop(0, '#D98A7A'); sea.addColorStop(1, '#2E6D86'); g.fillStyle = sea; g.fillRect(x, y + h * 0.6, w, h * 0.4);
      sun(x + w * 0.5, y + h * 0.58, w * 0.07); g.fillStyle = 'rgba(255,220,170,0.6)'; for (let i = 0; i < 6; i++) g.fillRect(x + w * 0.5 - w * (0.1 - i * 0.012), y + h * (0.63 + i * 0.04), w * (0.2 - i * 0.024), 3);
      g.fillStyle = '#E9C9A0'; g.fillRect(x, y + h * 0.86, w, h * 0.14);
      A.person(x + w * 0.3, y + h * 0.9, h * 0.3, { silhouette: sil }, {}); A.person(x + w * 0.36, y + h * 0.9, h * 0.28, { silhouette: sil }, { flip: -1 });
      A.palm(x + w * 0.85, y + h * 0.9, h * 0.6, { silhouette: sil, seed: 4, sway: t }); g.restore(); },
    friends(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); sunsetSky(x, y, w, h, '#FBE0B0', '#F2B27C', '#E9A27A');
      g.fillStyle = '#E9B57E'; g.beginPath(); g.moveTo(x, y + h * 0.75); g.quadraticCurveTo(x + w * 0.5, y + h * 0.45, x + w, y + h * 0.7); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.fill();
      g.save(); g.translate(x + w * 0.5, y + h * 0.66); g.rotate(-0.08); A.vehicleSide('suv', 0, 0, w / 900, { wheel: t * 6 });
      for (let i = 0; i < 3; i++) A.person(-w * 0.12 + i * w * 0.09, -h * 0.2, h * 0.16, { top: [P.terracotta, P.turquoise, P.gold][i], skin: ['#C98E64', '#8D5A3B', '#E2B08A'][i] }, { armUp: 1 });
      g.restore(); g.restore(); },
    camels(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); sunsetSky(x, y, w, h, '#FCE2B4', '#F5B57C', '#DE8F6A'); sun(x + w * 0.25, y + h * 0.55, w * 0.06);
      g.fillStyle = '#EDBA80'; g.fillRect(x, y + h * 0.72, w, h * 0.28);
      for (let i = 0; i < 3; i++) { const cx = x + w * (0.5 + i * 0.16), cy = y + h * 0.72; g.fillStyle = sil;   // dromadaires (une bosse)
        g.beginPath(); g.ellipse(cx, cy - h * 0.16, w * 0.06, h * 0.06, 0, 0, 7); g.ellipse(cx - w * 0.01, cy - h * 0.21, w * 0.03, h * 0.05, 0, 0, 7); g.fill();
        g.lineWidth = w * 0.012; g.strokeStyle = sil; for (const dx of [-0.04, -0.02, 0.03, 0.045]) { g.beginPath(); g.moveTo(cx + w * dx, cy - h * 0.12); g.lineTo(cx + w * dx, cy); g.stroke(); }
        g.beginPath(); g.moveTo(cx + w * 0.05, cy - h * 0.17); g.quadraticCurveTo(cx + w * 0.09, cy - h * 0.2, cx + w * 0.09, cy - h * 0.28); g.lineWidth = w * 0.018; g.stroke(); }
      A.person(x + w * 0.3, y + h * 0.74, h * 0.2, { silhouette: sil }, { point: 1 }); g.restore(); },
    food(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = '#C9935E'; g.fillRect(x, y, w, h);
      for (let i = 0; i < 6; i++) { g.fillStyle = `rgba(90,50,25,${0.08 + (i % 2) * 0.05})`; g.fillRect(x, y + i * h / 6, w, 4); }
      g.fillStyle = '#F2EBDD'; g.beginPath(); g.ellipse(x + w * 0.42, y + h * 0.58, w * 0.3, h * 0.2, 0, 0, 7); g.fill();
      g.fillStyle = P.blueDoor; g.lineWidth = 6; g.strokeStyle = P.blueDoor; g.beginPath(); g.ellipse(x + w * 0.42, y + h * 0.58, w * 0.27, h * 0.17, 0, 0, 7); g.stroke();
      // bricks (triangles dorés)
      for (let i = 0; i < 2; i++) { const bx = x + w * (0.32 + i * 0.18), by = y + h * 0.6; g.fillStyle = '#D9A04E'; g.beginPath(); g.moveTo(bx - w * 0.1, by + h * 0.05); g.lineTo(bx + w * 0.09, by + h * 0.06); g.lineTo(bx, by - h * 0.08); g.fill();
        g.strokeStyle = 'rgba(140,80,20,0.5)'; g.lineWidth = 2; g.stroke(); }
      g.fillStyle = '#E6C64F'; g.beginPath(); g.ellipse(x + w * 0.6, y + h * 0.5, w * 0.03, h * 0.02, 0, 0, 7); g.fill();
      // thé à la menthe (verre)
      const gx = x + w * 0.8, gy = y + h * 0.55; g.fillStyle = 'rgba(200,120,40,0.85)'; g.beginPath(); g.moveTo(gx - w * 0.05, gy - h * 0.12); g.lineTo(gx + w * 0.05, gy - h * 0.12); g.lineTo(gx + w * 0.04, gy + h * 0.08); g.lineTo(gx - w * 0.04, gy + h * 0.08); g.fill();
      g.fillStyle = '#5E8A3A'; g.beginPath(); g.ellipse(gx, gy - h * 0.14, w * 0.04, h * 0.03, 0.4, 0, 7); g.fill();
      g.strokeStyle = 'rgba(255,255,255,0.5)'; g.lineWidth = 2; for (let i = 0; i < 2; i++) { g.beginPath(); g.moveTo(gx - 6 + i * 10, gy - h * 0.2); g.quadraticCurveTo(gx + 6 + i * 10 + Math.sin(t * 2) * 5, gy - h * 0.28, gx - 4 + i * 10, gy - h * 0.36); g.stroke(); }
      g.restore(); },
    potter(x, y, w, h, t) { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); const gr = g.createLinearGradient(x, y, x + w, y); gr.addColorStop(0, '#5A3424'); gr.addColorStop(1, '#C47A4E'); g.fillStyle = gr; g.fillRect(x, y, w, h);
      // lumière d'une porte (atelier de Guellala)
      g.fillStyle = 'rgba(255,220,170,0.55)'; g.beginPath(); g.moveTo(x + w * 0.75, y); g.lineTo(x + w, y); g.lineTo(x + w, y + h); g.lineTo(x + w * 0.35, y + h); g.fill();
      for (let i = 0; i < 4; i++) { const px = x + w * (0.12 + i * 0.1), py = y + h * 0.42; g.fillStyle = K.mixS(P.terracotta, '#8E4126', i / 4); g.beginPath(); g.ellipse(px, py, w * 0.035, h * 0.07, 0, 0, 7); g.fill(); g.fillRect(px - w * 0.012, py - h * 0.1, w * 0.024, h * 0.04); }
      g.fillStyle = '#3A2418'; g.fillRect(x, y + h * 0.48, w * 0.55, 6);
      const wx = x + w * 0.55, wy = y + h * 0.8; g.fillStyle = '#2A1A12'; g.beginPath(); g.ellipse(wx, wy, w * 0.14, h * 0.035, 0, 0, 7); g.fill();
      g.fillStyle = P.terracotta; g.beginPath(); g.moveTo(wx - w * 0.06, wy - 4); g.quadraticCurveTo(wx - w * 0.1, wy - h * 0.12, wx - w * 0.03, wy - h * 0.2); g.lineTo(wx + w * 0.03, wy - h * 0.2); g.quadraticCurveTo(wx + w * 0.1, wy - h * 0.12, wx + w * 0.06, wy - 4); g.fill();
      A.person(wx + w * 0.2, y + h * 0.95, h * 0.55, { silhouette: '#2A1A12' }, { lean: -0.25, point: 1, flip: -1 }); g.restore(); },
  };
  const PHOTOS = [['family', 'Douz'], ['couple', 'Djerba'], ['friends', 'Grand Erg'], ['camels', 'Douz'], ['food', 'Chez l’habitant'], ['potter', 'Guellala']];

  function photo(kind, cap, cx, cy, w, rot, sx, t, alpha = 1) {
    const h = w * 1.18, ph = w * 0.86;
    g.save(); g.globalAlpha *= alpha; g.translate(cx, cy); g.rotate(rot); g.scale(sx, 1);
    K.softShadow(10, h / 2 + 12, w * 0.5, 22, 0.35);
    g.fillStyle = sx > 0 ? '#FBF8F2' : '#E8DCC6'; g.fillRect(-w / 2, -h / 2, w, h);
    if (sx > 0) { S[kind](-w / 2 + w * 0.06, -h / 2 + w * 0.06, w * 0.88, ph, t); g.font = K.F.display(w * 0.12, true); g.fillStyle = '#6B5A44'; g.textBaseline = 'alphabetic'; g.fillText(cap, -w / 2 + w * 0.08, h / 2 - w * 0.07); }
    g.restore();
  }

  function draw(t) {
    if (t < 44.0) return;
    // plan 8.1 : le moment vécu, plein cadre, léger travelling avant
    const push = 1 + (t - 44) * 0.03;
    const toPhoto = K.sp(t - SHUT - 0.18, 'default');
    if (t < SHUT + 0.18) { const ent = K.easeInOut(K.inv(44.0, 44.4, t)); g.save(); g.beginPath(); g.arc(540, 960, ent * 1150, 0, 7); g.clip();
      g.translate(540, 960); g.scale(push, push); g.translate(-540, -960); S.family(0, 0, K.W, K.H, t); g.restore();
      if (ent < 1) { g.strokeStyle = K.rgba(P.goldHot, 1 - ent); g.lineWidth = 6; g.beginPath(); g.arc(540, 960, ent * 1150, 0, 7); g.stroke(); } }
    else {
      // fond studio sombre chaud pour la galerie
      const gr = g.createLinearGradient(0, 0, 0, K.H); gr.addColorStop(0, '#2B1D14'); gr.addColorStop(1, '#4A3021'); g.fillStyle = gr; g.fillRect(0, 0, K.W, K.H);
      const rg = g.createRadialGradient(540, 1000, 50, 540, 1000, 900); rg.addColorStop(0, 'rgba(233,180,76,0.25)'); rg.addColorStop(1, 'rgba(233,180,76,0)'); g.fillStyle = rg; g.fillRect(0, 0, K.W, K.H);
      // galerie en orbite (perspective) puis rangement
      const gather = K.easeInOut(K.inv(48.75, 49.5, t));
      const items = PHOTOS.map(([k, cap], i) => {
        const arrive = i === 0 ? 1 : K.sp(t - 45.55 - i * 0.12, 'default');
        const ang = (t - 45.3) * 0.9 + i / PHOTOS.length * Math.PI * 2;
        const ox = Math.sin(ang) * 330, oz = Math.cos(ang); const depth = (oz + 1) / 2;
        let cx = 540 + ox * arrive, cy = 1060 + Math.sin(ang * 2) * 30 - oz * 60;
        let w = K.lerp(330, 470, depth) * K.lerp(0.4, 1, arrive);
        if (i === 0) { const k = toPhoto; cx = K.lerp(540, cx, K.inv(45.5, 46.2, t)); cy = K.lerp(960, cy, K.inv(45.5, 46.2, t)); w = K.lerp(1180, w, k); }
        // partage : la photo 1 (couple) quitte l'orbite vers les proches
        const share = i === 1 ? K.easeInOut(K.inv(47.55, 48.05, t)) * (1 - K.easeInOut(K.inv(48.45, 48.85, t))) : 0;
        cx = K.lerp(cx, 540, share); cy = K.lerp(cy, 960, share); w = K.lerp(w, 420, share);
        cx = K.lerp(cx, 540, gather); cy = K.lerp(cy, 1060, gather); w = K.lerp(w, 260, gather);
        return { k, cap, cx, cy, w, rot: Math.sin(ang) * 0.12 * (1 - gather) + (i - 2.5) * 0.04 * gather, sx: Math.cos(ang * 0.0) * K.lerp(0.75 + 0.25 * Math.abs(oz), 1, share), depth: share ? 2 : depth, a: arrive * (1 - K.inv(49.35, 49.6, t)) };
      });
      items.sort((a, b) => a.depth - b.depth).forEach((it) => photo(it.k, it.cap, it.cx, it.cy, it.w, it.rot, it.sx, t, it.a));
      // réseau des proches : avatars + fils qui pulsent
      const net = K.sp(t - 47.6, 'snappy') * (1 - K.inv(48.6, 48.9, t));
      if (net > 0.01) { const N = [[220, 720], [860, 700], [180, 1330], [900, 1350], [540, 1460]];
        N.forEach(([x, y], i) => { const a = K.sp(t - 47.7 - i * 0.06, 'playful'); const lineU = K.easeOut(K.inv(47.75 + i * 0.05, 48.15 + i * 0.05, t));
          K.thread([[540, 960], [x, y]], 0, lineU, 3, net, true);
          g.save(); g.globalAlpha *= net; g.fillStyle = ['#C98E64', '#8D5A3B', '#E2B08A', '#B57A55', '#D9A27A'][i]; g.beginPath(); g.arc(x, y, 46 * a, 0, 7); g.fill();
          g.strokeStyle = P.goldHot; g.lineWidth = 4; g.stroke(); g.fillStyle = '#3A2418'; g.beginPath(); g.arc(x, y - 8 * a, 14 * a, 0, 7); g.fill(); g.beginPath(); g.ellipse(x, y + 22 * a, 22 * a, 14 * a, 0, Math.PI, 0); g.fill();
          if (lineU >= 1) { const hp = K.sp(t - 48.15 - i * 0.05, 'playful'); g.fillStyle = P.terracotta; g.save(); g.translate(x + 34, y - 34); g.scale(hp, hp); g.beginPath(); g.moveTo(0, 8); g.bezierCurveTo(-18, -6, -8, -20, 0, -10); g.bezierCurveTo(8, -20, 18, -6, 0, 8); g.fill(); g.restore(); }
          g.restore(); }); }
    }
    // obturateur : 6 lames qui se ferment et se rouvrent
    const sh = Math.max(0, 1 - Math.abs(t - SHUT) / 0.12);
    if (sh > 0) { g.save(); const R = 1300 * (1 - sh * 1.02); g.fillStyle = '#120C08'; g.beginPath(); g.rect(0, 0, K.W, K.H);
      for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + sh * 0.6; const x = 540 + Math.cos(a) * Math.max(0, R), y = 960 + Math.sin(a) * Math.max(0, R); i ? g.lineTo(x, y) : g.moveTo(x, y); }
      g.closePath(); g.fill('evenodd'); g.restore();
      if (t > SHUT - 0.02 && t < SHUT + 0.06) { g.fillStyle = 'rgba(255,250,235,0.5)'; g.fillRect(0, 0, K.W, K.H); } }
    K.headline(t, [[{ w: 'Bien' }, { w: 'plus' }, { w: 'que' }, { w: 'des' }], [{ w: 'excursions.' }], [{ w: 'Des', it: true }, { w: 'souvenirs', it: true }], [{ w: 'pour', it: true }, { w: 'la', it: true }, { w: 'vie.', it: true }]],
      { x: 84, y: 250, px: 92, tIn: 45.85, tOut: 49.05, color: P.paper, accent: P.goldHot, stagger: 0.06 });
  }
  window.SCENES.push({ from: 44.0, to: 49.6, draw });
  window.S08 = { S, photo };
})();
