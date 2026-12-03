// Chapitre 7 — 40,3 → 44,2 s : la logistique en désordre se plie en une seule fiche d'itinéraire.
// Le gribouillis de carte se démêle et devient le fil d'or qui relie les étapes.
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const ORDER = 41.75;
  const ITEMS = [
    { kind: 'map', x: 300, y: 860, w: 360, h: 260, r: -0.25 }, { kind: 'note', x: 760, y: 780, w: 220, h: 200, r: 0.2, txt: 'Horaires ?' },
    { kind: 'key', x: 820, y: 1150, w: 240, h: 150, r: -0.4 }, { kind: 'note', x: 240, y: 1220, w: 210, h: 190, r: 0.3, txt: 'Transport ?' },
    { kind: 'phone', x: 560, y: 1080, w: 220, h: 420, r: 0.12 }, { kind: 'receipt', x: 430, y: 700, w: 170, h: 280, r: -0.1 },
    { kind: 'note', x: 900, y: 960, w: 190, h: 180, r: -0.15, txt: 'Guide ?' }, { kind: 'ticket', x: 210, y: 1020, w: 280, h: 130, r: 0.4 },
  ];
  function item(it, a) {
    const { kind, w, h } = it;
    K.softShadow(10, h / 2 + 14, w * 0.5, 18, 0.25 * a);
    if (kind === 'map') { K.rrect(-w / 2, -h / 2, w, h, 10); g.fillStyle = '#F3E6CC'; g.fill(); for (let i = 1; i < 3; i++) { g.fillStyle = 'rgba(0,0,0,0.06)'; g.fillRect(-w / 2 + i * w / 3, -h / 2, 3, h); }
      g.strokeStyle = 'rgba(31,111,168,0.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-w / 2 + 20, 30); g.quadraticCurveTo(0, -80, w / 2 - 20, 40); g.stroke(); }
    else if (kind === 'note') { g.fillStyle = '#F7E3A1'; g.fillRect(-w / 2, -h / 2, w, h); K.label(it.txt, 0, 0, { px: 28, w: 600, color: '#6B5A2E', align: 'center' }); }
    else if (kind === 'key') { K.rrect(-w / 2, -h / 2, w, h, 16); g.fillStyle = '#E9E4DA'; g.fill(); g.fillStyle = P.terracotta; g.fillRect(-w / 2, -h / 2 + 20, w, 26); K.label('Chambre ?', -w / 2 + 20, 30, { px: 24, w: 600, color: '#5A4A3A' }); }
    else if (kind === 'phone') { const s = A.phoneBody(w, h); for (let i = 0; i < 4; i++) { K.rrect(s.x + 16, s.y + 40 + i * 80, s.w * (0.6 + (i % 2) * 0.3), 56, 20); g.fillStyle = i % 2 ? 'rgba(233,180,76,0.85)' : 'rgba(255,255,255,0.18)'; g.fill(); } }
    else if (kind === 'receipt') { g.fillStyle = '#FBF8F2'; g.fillRect(-w / 2, -h / 2, w, h); for (let i = 0; i < 7; i++) { g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(-w / 2 + 18, -h / 2 + 30 + i * 32, w * (0.4 + (i % 3) * 0.15), 8); } }
    else if (kind === 'ticket') { K.rrect(-w / 2, -h / 2, w, h, 14); g.fillStyle = '#EAD7B5'; g.fill(); g.setLineDash([5, 7]); g.strokeStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.moveTo(w / 2 - 70, -h / 2); g.lineTo(w / 2 - 70, h / 2); g.stroke(); g.setLineDash([]); }
  }
  const STEPS = [['Prise en charge à votre hôtel', 'pin'], ['Excursion accompagnée', 'car'], ['Déjeuner chez l’habitant', 'food'], ['Retour à votre hôtel', 'home']];

  function draw(t) {
    const enter = K.easeInOut(K.inv(40.3, 40.75, t));
    if (enter <= 0) return;
    // le fond monte depuis le bas comme une feuille posée sur la table
    g.save(); g.beginPath(); g.rect(0, K.H * (1 - enter), K.W, K.H); g.clip();
    K.studio('#EFE4D0', '#E2D2B6', 0.6);
    const r = window.Motion.rng(9);
    // gribouillis de carte (désordre) → droit (fil)
    const order = K.easeInOut(K.inv(ORDER, ORDER + 0.7, t));
    const card = { x: 110, y: 640, w: 860, h: 740 };
    const stepY = (i) => card.y + 170 + i * 150;
    const scribble = []; for (let i = 0; i <= 80; i++) { const u = i / 80; const cx = 540 + Math.sin(u * 19) * 330 * Math.sin(u * 3.3 + 1) + Math.cos(u * 7) * 80, cy = 640 + u * 760 + Math.sin(u * 23) * 120;
      const tx = card.x + 92, ty = K.lerp(stepY(0), stepY(3), u); scribble.push([K.lerp(cx, tx, order), K.lerp(cy, ty, order)]); }
    if (order < 1) { g.save(); g.globalAlpha *= 1 - order; g.strokeStyle = 'rgba(120,70,40,0.5)'; g.lineWidth = 4; g.lineJoin = 'round'; K.strokePts(scribble.slice(0, Math.floor(81 * K.easeOut(K.inv(40.5, 41.4, t))) + 1)); g.restore(); }
    // objets : tremblent, puis volent dans la fiche (pliés)
    ITEMS.forEach((it, i) => {
      const fly = K.easeInOut(K.inv(ORDER + i * 0.04, ORDER + 0.45 + i * 0.04, t));
      if (fly >= 1) return;
      const pop = K.sp(t - 40.45 - i * 0.05, 'playful');
      const jx = Math.sin(t * 17 + i * 3) * 6, jy = Math.cos(t * 13 + i) * 6, jr = Math.sin(t * 11 + i * 2) * 0.05;
      const x = K.lerp(it.x + jx, 540, fly), y = K.lerp(it.y + jy, card.y + card.h / 2, fly);
      g.save(); g.translate(x, y); g.rotate((it.r + jr) * (1 - fly) + fly * 0.0); g.scale(pop * (1 - fly * 0.8), pop * (1 - fly * 0.8) * Math.cos(fly * Math.PI * 0.45)); item(it, 1 - fly); g.restore();
    });
    // la fiche d'itinéraire
    const cIn = K.sp(t - ORDER - 0.25, 'default');
    if (cIn > 0.001) {
      g.save(); g.translate(540, card.y + card.h / 2); g.scale(K.lerp(0.6, 1, cIn), K.lerp(0.2, 1, cIn)); g.translate(-540, -(card.y + card.h / 2));
      K.glass(card.x, card.y, card.w, card.h, 48, { tint: 'rgba(255,251,244,0.9)', shadow: 0.3 });
      K.label('VOTRE JOURNÉE', card.x + 60, card.y + 80, { px: 24, w: 700, color: P.goldDeep, track: 3, alpha: cIn });
      g.restore();
      // le fil relie les étapes (le gribouillis devenu droit)
      K.thread([[card.x + 92, stepY(0)], [card.x + 92, stepY(3)]], 0, K.easeInOut(K.inv(ORDER + 0.35, ORDER + 1.0, t)), 6, 1, true);
      STEPS.forEach(([txt, ic], i) => { const a = K.sp(t - ORDER - 0.45 - i * 0.12, 'snappy'); if (a <= 0.01) return;
        const y = stepY(i); g.save(); g.globalAlpha *= Math.min(1, a);
        g.fillStyle = P.night; g.beginPath(); g.arc(card.x + 92, y, 30 * Math.min(1.1, a), 0, 7); g.fill();
        g.fillStyle = P.goldHot; g.beginPath(); g.arc(card.x + 92, y, 9, 0, 7); g.fill();
        K.label(txt, card.x + 150 + (1 - a) * 30, y, { px: 36, w: 600, color: P.night });
        // coche « pris en charge »
        g.strokeStyle = P.gold; g.lineWidth = 6; g.lineCap = 'round'; g.lineJoin = 'round';
        const cx = card.x + card.w - 80; K.strokePts(K.subPath([[cx - 16, y], [cx - 4, y + 12], [cx + 18, y - 12]], 0, K.easeOut(K.inv(ORDER + 0.8 + i * 0.12, ORDER + 1.05 + i * 0.12, t))));
        g.restore(); });
    }
    K.headline(t, [[{ w: 'On' }, { w: 's’occupe' }, { w: 'du' }, { w: 'voyage.' }], [{ w: 'Vous' }, { w: 'profitez' }, { w: 'de' }], [{ w: 'chaque', it: true }, { w: 'instant.', it: true }]],
      { x: 84, y: 250, px: 90, tIn: ORDER + 0.25, tOut: 43.85, stagger: 0.06 });
    g.restore();
  }
  window.SCENES.push({ from: 40.3, to: 44.2, draw });
})();
