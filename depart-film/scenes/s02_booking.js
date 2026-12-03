// Chapitre 2 — 7,0 → 12,9 s : cartes d'expériences vivantes → choix du Sahara → calendrier → voyageurs → demande.
(function () {
  const { K, C3, A } = window, g = K.g, P = K.PAL;
  const T0 = 7.0;

  // ---------- mini-dioramas (dessinés dans un rectangle écran) ----------
  function sahara(x, y, w, h, t, k = 1) {
    g.save(); K.rrect(x, y, w, h, 28 * k); g.clip();
    const sky = g.createLinearGradient(0, y, 0, y + h); sky.addColorStop(0, '#F4C98E'); sky.addColorStop(0.45, '#F7DDB3'); sky.addColorStop(0.46, '#EBC48C'); sky.addColorStop(1, '#D9A866');
    g.fillStyle = sky; g.fillRect(x, y, w, h);
    // soleil bas
    K.bead(x + w * 0.72, y + h * 0.36, w * 0.05, 0.9);
    const z = K.clamp((k - 1) / 0.8); const cam = C3.camera({ target: [0, K.lerp(0, 2, z), 0], dist: K.lerp(120, 70, z), yaw: -90 + Math.sin(t * 0.3) * 4, pitch: K.lerp(24, 19, z), fov: 22, cx: x + w / 2, cy: y + h * K.lerp(0.62, 0.7, z) });
    // dunes lointaines → proches
    const dunes = [[-14, 22, 18, 3.5, 0.2], [12, 26, 20, 4.2, -0.3], [0, 14, 16, 3, 0.1], [-16, 4, 12, 2.4, 0.4], [16, 6, 13, 2.6, -0.2], [-6, -10, 10, 1.8, 0.3], [10, -14, 9, 1.6, 0]];
    for (const [dx, dy, dw, dh, r] of dunes) A.dune(cam, dx, dy, dw, dh, 1, r);
    // le 4x4 roule sur une piste en S entre les dunes
    const u = (t * 0.11) % 1;
    const px = Math.sin(u * Math.PI * 2) * 7, py = -6 + u * 22;
    const dx = Math.cos(u * Math.PI * 2) * 7 * Math.PI * 2, dy = 22;
    // piste
    g.save(); g.strokeStyle = 'rgba(160,110,60,0.35)'; g.lineWidth = 3 * k; g.beginPath();
    for (let i = 0; i <= 40; i++) { const v = i / 40; const q = cam.p([Math.sin(v * Math.PI * 2) * 7, -6 + v * 22, 0]); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); } g.stroke(); g.restore();
    // poussière
    for (let i = 0; i < 6; i++) { const back = 1.2 + i * 0.7; const q = cam.p([px - dx / Math.hypot(dx, dy) * back, py - dy / Math.hypot(dx, dy) * back, 0.4 + i * 0.15]);
      g.fillStyle = `rgba(230,200,150,${0.35 - i * 0.05})`; g.beginPath(); g.arc(q[0], q[1], q[3] * (0.6 + i * 0.25), 0, 7); g.fill(); }
    A.suv3d(cam, px, py, Math.atan2(dy, dx), { bob: Math.sin(t * 9) * 0.03, wheel: t * 8, s: 0.55 });
    g.restore();
  }
  function djerbaSea(x, y, w, h, t, k = 1) {
    g.save(); K.rrect(x, y, w, h, 28 * k); g.clip();
    const sky = g.createLinearGradient(0, y, 0, y + h * 0.5); sky.addColorStop(0, '#CFE7E6'); sky.addColorStop(1, '#F4EAD6'); g.fillStyle = sky; g.fillRect(x, y, w, h);
    const hz = y + h * 0.5;
    const sea = g.createLinearGradient(0, hz, 0, y + h); sea.addColorStop(0, '#2E9DB0'); sea.addColorStop(0.5, '#3CC4C0'); sea.addColorStop(1, '#8FE0D4'); g.fillStyle = sea; g.fillRect(x, hz, w, h);
    // plage + maison + palmier
    g.fillStyle = '#F0DDB8'; g.beginPath(); g.moveTo(x, hz + h * 0.02); g.quadraticCurveTo(x + w * 0.35, hz - h * 0.02, x + w * 0.62, hz + h * 0.03); g.lineTo(x, hz + h * 0.06); g.fill();
    const hx = x + w * 0.24, hy = hz + h * 0.015, hs = w * 0.16;
    const house = (yy, flip) => { g.save(); if (flip) { g.translate(0, 2 * yy); g.scale(1, -1); g.globalAlpha = 0.28; }
      g.fillStyle = '#FBF8F2'; g.fillRect(hx - hs / 2, yy - hs * 0.8, hs, hs * 0.8); g.fillStyle = '#E9E2D4'; g.fillRect(hx + hs / 2, yy - hs * 0.8, hs * 0.35, hs * 0.8);
      g.beginPath(); g.ellipse(hx, yy - hs * 0.8, hs * 0.32, hs * 0.3, 0, Math.PI, 0); g.fillStyle = '#FBF8F2'; g.fill();
      g.fillStyle = P.blueDoor; K.rrect(hx - hs * 0.12, yy - hs * 0.42, hs * 0.24, hs * 0.42, hs * 0.12); g.fill(); g.restore(); };
    house(hy, false);
    A.palm(x + w * 0.48, hy + 4, h * 0.34, { sway: t, seed: 3 });
    // reflets ondulés
    g.save(); g.beginPath(); g.rect(x, hz + h * 0.04, w, h); g.clip(); house(hz + h * 0.04, true); g.restore();
    for (let i = 0; i < 18; i++) { const yy = hz + h * 0.07 + i * h * 0.026; const ph = t * 2 + i * 0.9;
      g.strokeStyle = `rgba(255,255,255,${0.12 + 0.12 * Math.sin(ph)})`; g.lineWidth = 2 * k; g.beginPath();
      for (let j = 0; j <= 20; j++) { const xx = x + j * w / 20; g.lineTo(xx, yy + Math.sin(j * 0.9 + ph) * 3 * k); } g.stroke(); }
    // vagues sur le rivage
    const wv = 0.5 + 0.5 * Math.sin(t * 2.4);
    g.strokeStyle = `rgba(255,255,255,${0.5 + 0.3 * wv})`; g.lineWidth = 3 * k; g.beginPath(); g.moveTo(x, hz + h * 0.065 + wv * 4); g.quadraticCurveTo(x + w * 0.35, hz + h * 0.02 + wv * 4, x + w * 0.65, hz + h * 0.05 + wv * 4); g.stroke();
    g.restore();
  }
  function ksour(x, y, w, h, t, k = 1) {
    g.save(); K.rrect(x, y, w, h, 28 * k); g.clip();
    const sky = g.createLinearGradient(0, y, 0, y + h); sky.addColorStop(0, '#9CC9D9'); sky.addColorStop(0.6, '#F3E1C3'); sky.addColorStop(1, '#E2BE8A'); g.fillStyle = sky; g.fillRect(x, y, w, h);
    g.fillStyle = '#D6A673'; g.fillRect(x, y + h * 0.78, w, h * 0.22);
    const cyc = (t * 0.35) % 1; const grow = K.clamp(cyc * 2.2);
    A.ghorfaFacade(x + w * 0.1, y + h * 0.8, w * 0.8, h * 0.52, 4, grow);
    g.restore();
  }
  const CARDS = [
    { title: 'Djerba', sub: 'Lagune, médina, plages', draw: djerbaSea },
    { title: 'Sahara', sub: 'Douz · Ksar Ghilane', draw: sahara },
    { title: 'Ksour', sub: 'Tataouine · Ouled Soltane', draw: ksour },
  ];
  const CHIPS = ['Oasis', 'Villages berbères', 'Gastronomie', 'Excursion privée', 'En groupe', 'Évasion méditerranéenne'];

  function card(i, c, cx, cy, s, rot, t, alpha) {
    if (alpha <= 0) return;
    const w = 560, h = 780;
    g.save(); g.translate(cx, cy); g.rotate(rot); g.scale(s, s); g.globalAlpha = alpha;
    K.glass(-w / 2, -h / 2, w, h, 44, { shadow: 0.3 });
    c.draw(-w / 2 + 24, -h / 2 + 24, w - 48, h - 210, t, 1);
    g.font = K.F.display(64); g.fillStyle = P.night; g.textBaseline = 'alphabetic'; g.fillText(c.title, -w / 2 + 34, h / 2 - 96);
    K.label(c.sub, -w / 2 + 36, h / 2 - 52, { px: 28, w: 500, color: '#4A5A63' });
    // petite flèche-pastille
    g.fillStyle = P.night; g.beginPath(); g.arc(w / 2 - 70, h / 2 - 80, 34, 0, 7); g.fill();
    g.strokeStyle = P.goldHot; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(w / 2 - 82, h / 2 - 80); g.lineTo(w / 2 - 58, h / 2 - 80); g.moveTo(w / 2 - 68, h / 2 - 90); g.lineTo(w / 2 - 58, h / 2 - 80); g.lineTo(w / 2 - 68, h / 2 - 70); g.stroke();
    g.restore();
  }

  function touch(x, y, t0, t) {        // doigt : point lumineux qui appuie puis onde
    const d = t - t0; if (d < -0.35 || d > 0.7) return;
    const app = K.sp(d + 0.35, 'snappy') * (1 - K.inv(0.3, 0.7, d));
    const press = d > 0 && d < 0.18 ? 0.82 : 1;
    g.save(); g.globalAlpha = app;
    K.softShadow(x + 6, y + 10, 46, 46, 0.25);
    g.fillStyle = 'rgba(255,255,255,0.75)'; g.beginPath(); g.arc(x, y, 38 * press, 0, 7); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.95)'; g.lineWidth = 3; g.stroke();
    if (d > 0) { const r = K.easeOut(d / 0.6) * 120; g.strokeStyle = `rgba(255,217,138,${1 - d / 0.6})`; g.lineWidth = 4; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); }
    g.restore();
  }
  const cell = (n, gx, gy) => { const k = n + 1; return [gx + (k % 7) * 118 + 24, gy + 62 + Math.floor(k / 7) * 64]; };
  const TAP_SAHARA = 8.85, TAP_D1 = 10.15, TAP_D2 = 10.5, TAP_PLUS1 = 11.0, TAP_PLUS2 = 11.3, TAP_BTN = 11.95;

  function draw(t) {
    // voile de verre dépoli qui monte sur la carte (transition depuis le diorama)
    const veil = K.easeInOut(K.inv(7.0, 7.8, t));
    g.save(); g.beginPath(); g.rect(0, K.H * (1 - veil), K.W, K.H * veil + 2); g.clip();
    K.studio('#F1E6D4', '#E6D6BC', 0.8); g.restore();
    if (veil < 1) { g.fillStyle = 'rgba(255,250,240,0.85)'; g.fillRect(0, K.H * (1 - veil) - 3, K.W, 3); }

    const expand = K.sp(t - 9.05, 'default');                    // la carte choisie devient le décor
    // carrousel : position 0 = Djerba au centre ; 1 = Sahara au centre
    const pos = K.tr(t, [[7.2, 0], [8.05, 1]], 'default');
    const enter = (i) => K.sp(t - 7.25 - i * 0.08, 'default');
    for (const order of [0, 2, 1]) {    // côtés d'abord, centre au-dessus (selon pos)
      const idx = order === 1 ? (pos > 0.5 ? 1 : 0) : order === 0 ? (pos > 0.5 ? 0 : 1) : 2;
      const i = idx, rel = i - pos;              // -1, 0, 1
      if (i === 1 && expand > 0.001) continue;    // la carte Sahara est dessinée en dernier
      const e = enter(i);
      const cx = 540 + rel * 380, cy = 1010 + (1 - e) * 1100 + Math.abs(rel) * 70;
      const s = 0.98 - Math.abs(rel) * 0.2, rot = rel * 0.09;
      card(i, CARDS[i], cx, cy, s, rot, t - T0, (1 - Math.max(0, Math.abs(rel) - 1.2)) * (1 - expand));
    }
    // pastilles d'expériences (en parallaxe)
    CHIPS.forEach((c, i) => {
      const e = K.sp(t - 7.5 - i * 0.06, 'snappy') * (1 - expand);
      if (e <= 0.01) return;
      const row = i % 2, col = Math.floor(i / 2);
      const x = 70 + col * 330 + row * 120 - (t - 7.5) * (14 + row * 8), y = row ? 1500 : 455;
      g.save(); g.globalAlpha = e; g.font = K.F.ui(28, 600); const w = g.measureText(c).width + 56;
      g.translate(0, (1 - e) * 40);
      K.glass(x, y - 32, w, 64, 32, { shadow: 0.12 }); K.label(c, x + 28, y, { px: 28, w: 600, color: P.night });
      g.restore();
    });
    // carte Sahara : sélection puis expansion plein écran
    const rel = 1 - pos, e = enter(1);
    const cx = K.lerp(540 + rel * 380, 540, expand), cy = K.lerp(1010 + (1 - e) * 1100 + Math.abs(rel) * 70, 960, expand);
    const s0 = (0.98 - Math.abs(rel) * 0.2) * (1 + 0.03 * K.sp(t - TAP_SAHARA, 'playful') - 0.03 * K.sp(t - TAP_SAHARA - 0.12, 'playful'));
    if (expand < 0.999) {
      g.save(); g.translate(cx, cy); g.rotate(rel * 0.09 * (1 - expand));
      const w = K.lerp(560 * s0, K.W + 4, expand), h = K.lerp(780 * s0, K.H + 4, expand);
      g.globalAlpha = 1; K.glass(-w / 2, -h / 2, w, h, K.lerp(44, 0, expand), { shadow: 0.3 * (1 - expand) });
      const pad = K.lerp(24 * s0, 0, expand), bottom = K.lerp(210 * s0, 0, expand);
      sahara(-w / 2 + pad, -h / 2 + pad, w - 2 * pad, h - pad - bottom, t - T0, 1 + 0.8 * expand);
      g.globalAlpha = 1 - expand;
      g.font = K.F.display(64 * s0); g.fillStyle = P.night; g.fillText('Sahara', -w / 2 + 34 * s0, h / 2 - 96 * s0);
      K.label('Douz · Ksar Ghilane', -w / 2 + 36 * s0, h / 2 - 52 * s0, { px: 28 * s0, w: 500, color: '#4A5A63', alpha: 1 - expand });
      g.restore();
    } else sahara(0, 0, K.W, K.H, t - T0, 1.8);
    touch(540 + 20, 1080, TAP_SAHARA, t);

    // ---------- panneau de réservation ----------
    const pIn = K.sp(t - 9.55, 'default'), pOut = K.sp(t - 12.1, 'snappy');
    if (pIn > 0.001 && t < 12.9) {
      const px = 70, pw = 940, ph = 840, py = 630 + (1 - pIn) * 900;
      g.save(); g.globalAlpha = 1 - pOut;
      K.glass(px, py, pw, ph, 48, { tint: 'rgba(255,251,244,0.86)', shadow: 0.3 });
      K.label('Avril', px + 52, py + 70, { px: 40, w: 600, color: P.night });
      K.label('Dates du séjour', px + pw - 52, py + 70, { px: 26, w: 500, color: '#6B7780', align: 'right' });
      const days = ['L', 'M', 'M', 'J', 'V', 'S', 'D'], cw = 118, gx = px + 60, gy = py + 140;
      days.forEach((d, i) => K.label(d, gx + i * cw + 24, gy, { px: 24, w: 600, color: '#8A949A', align: 'center' }));
      // plage dorée qui s'étire (bord avant vif, bord arrière plus lent)
      const a = cell(14, gx, gy), b = cell(17, gx, gy);
      const s1 = K.sp(t - TAP_D1, 'snappy'), s2 = K.sp(t - TAP_D2, 'snappy'), s2b = K.sp(t - TAP_D2, 'default');
      if (s1 > 0.001) { const lead = K.lerp(a[0], b[0], s2), trail = K.lerp(a[0], b[0], 0) ;
        g.fillStyle = K.rgba(P.gold, 0.28); K.rrect(trail - 34, a[1] - 28, Math.max(68, lead - trail + 68) * s1, 56, 28); g.fill();
        g.fillStyle = P.gold; g.beginPath(); g.arc(a[0], a[1], 28 * s1, 0, 7); g.fill();
        if (s2 > 0.001) { g.beginPath(); g.arc(K.lerp(a[0], b[0], s2b), b[1], 28 * s2, 0, 7); g.fill(); } }
      for (let n = 1; n <= 30; n++) { const [x, y] = cell(n, gx, gy); const sel = (n === 14 && s1 > 0.5) || (n === 17 && s2 > 0.5); const inR = n > 14 && n < 17 && s2 > 0.5;
        K.label(String(n), x, y + 1, { px: 27, w: sel ? 700 : 500, color: sel ? P.night : inR ? P.goldDeep : '#33414A', align: 'center' }); }
      // voyageurs
      const vy = py + 600;
      g.strokeStyle = 'rgba(11,34,51,0.08)'; g.lineWidth = 2; g.beginPath(); g.moveTo(px + 50, vy - 48); g.lineTo(px + pw - 50, vy - 48); g.stroke();
      K.label('Voyageurs', px + 52, vy, { px: 32, w: 600, color: P.night });
      const n1 = K.sp(t - TAP_PLUS1, 'snappy'), n2 = K.sp(t - TAP_PLUS2, 'snappy');
      const num = n2 > 0.5 ? 4 : n1 > 0.5 ? 3 : 2;
      const flip = (n2 > 0.001 && n2 < 1 ? n2 : n1 > 0.001 && n1 < 1 ? n1 : 1);
      const nx = px + pw - 200;
      g.fillStyle = 'rgba(11,34,51,0.06)'; g.beginPath(); g.arc(nx - 90, vy, 34, 0, 7); g.fill(); g.beginPath(); g.arc(nx + 90, vy, 34, 0, 7); g.fillStyle = P.night; g.fill();
      K.label('–', nx - 90, vy - 2, { px: 40, w: 500, color: P.night, align: 'center' }); K.label('+', nx + 90, vy - 2, { px: 40, w: 500, color: P.goldHot, align: 'center' });
      g.save(); g.beginPath(); g.rect(nx - 40, vy - 30, 80, 60); g.clip(); K.label(String(num), nx, vy + (1 - flip) * 40, { px: 44, w: 700, color: P.night, align: 'center' }); g.restore();
      // petits personnages = nombre de voyageurs
      for (let i = 0; i < num; i++) { const pop = i < 2 ? 1 : K.sp(t - (i === 2 ? TAP_PLUS1 : TAP_PLUS2), 'playful');
        g.save(); g.globalAlpha = pop; A.person(px + 330 + i * 40, vy + 24, 52 * (i >= 2 ? 0.72 : 1) * pop, { top: [P.terracotta, P.blueDoor, P.olive, P.gold][i], bottom: '#2F4A5C', skin: ['#C98E64', '#8D5A3B', '#E2B08A', '#B57A55'][i] }); g.restore(); }
      g.restore();
    }
    // bouton → se contracte en cercle (devient l'anneau du paiement)
    const bIn = K.sp(t - 9.75, 'default');
    if (bIn > 0.001 && t < 12.9) {
      const press = K.sp(t - TAP_BTN, 'snappy'), morph = K.sp(t - TAP_BTN - 0.12, 'default');
      const bw = K.lerp(820, 150, morph), bh = K.lerp(120, 150, morph), bx = 540 - bw / 2, by = K.lerp(1370 + (1 - bIn) * 800, 1000, morph) - bh / 2;
      const sc = 1 - 0.04 * press * (1 - morph);
      g.save(); g.translate(540, by + bh / 2); g.scale(sc, sc); g.translate(-540, -(by + bh / 2));
      K.softShadow(540, by + bh + 14, bw * 0.45, 24, 0.3);
      K.rrect(bx, by, bw, bh, bh / 2); g.fillStyle = P.night; g.fill();
      K.label('Demander la réservation', 540, by + bh / 2, { px: 36, w: 600, color: P.paper, align: 'center', alpha: 1 - K.clamp(morph * 3) });
      // indicateur de chargement : un arc d'or qui tourne une fois
      if (morph > 0.3) { const a0 = (t - TAP_BTN) * 7; g.strokeStyle = P.gold; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.arc(540, by + bh / 2, 46, a0, a0 + 1.8 * K.clamp((morph - 0.3) * 2)); g.stroke(); }
      g.restore();
    }
    const G = [70 + 60, 630 + 140];
    touch(540, 1370, TAP_BTN, t); touch(...cell(14, ...G), TAP_D1, t); touch(...cell(17, ...G), TAP_D2, t);
    touch(70 + 940 - 200 + 90, 630 + 600, TAP_PLUS1, t); touch(70 + 940 - 200 + 90, 630 + 600, TAP_PLUS2, t);
  }
  window.SCENES.push({ from: 7.0, to: 12.9, draw });
  window.S02 = { sahara, djerbaSea, ksour };
})();
