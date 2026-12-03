// Chapitre 3 — 12,3 → 17,2 s : volet circulaire depuis le bouton, carte générique en métal, ondes sans contact,
// anneau → coche, billet, pliage origami en épingle, chute vers l'hôtel. + titre « Choisissez. Réservez. Évadez-vous. »
(function () {
  const { K, A } = window, g = K.g, P = K.PAL;
  const WIPE0 = 12.35, CX = 540, CY = 1000;
  const wipeR = (t) => K.easeInOut(K.inv(WIPE0, WIPE0 + 0.65, t)) * 2300;
  const CHECK = 15.0;

  function darkBg() {
    const gr = g.createLinearGradient(0, 0, 0, K.H); gr.addColorStop(0, '#2B1D14'); gr.addColorStop(0.55, '#3A281B'); gr.addColorStop(1, '#22170F');
    g.fillStyle = gr; g.fillRect(0, 0, K.W, K.H);
    const rg = g.createRadialGradient(540, 980, 40, 540, 980, 900); rg.addColorStop(0, 'rgba(233,180,76,0.22)'); rg.addColorStop(1, 'rgba(233,180,76,0)');
    g.fillStyle = rg; g.fillRect(0, 0, K.W, K.H);
  }

  // carte bancaire générique : aucun réseau, aucune banque (à valider par le client)
  function bankCard(x, y, rot, tiltX, tiltY, t, alpha = 1) {
    const w = 620, h = 391;
    g.save(); g.globalAlpha *= alpha; g.translate(x, y); g.rotate(rot); g.transform(1, tiltY * 0.25, 0, Math.cos(tiltX), 0, 0);
    // épaisseur + ombre
    K.softShadow(30, h * 0.7, w * 0.5, 40, 0.45);
    K.rrect(-w / 2 + 3, -h / 2 + 7, w, h, 30); g.fillStyle = '#6E5430'; g.fill();
    K.rrect(-w / 2, -h / 2, w, h, 30);
    const gr = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); gr.addColorStop(0, '#E9D3A6'); gr.addColorStop(0.45, '#C9A46A'); gr.addColorStop(1, '#8E6B3C');
    g.fillStyle = gr; g.fill();
    g.save(); K.rrect(-w / 2, -h / 2, w, h, 30); g.clip();
    // métal brossé : fines lignes
    for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(255,255,255,${0.03 + (i % 3) * 0.012})`; g.lineWidth = 1; g.beginPath(); g.moveTo(-w / 2, -h / 2 + i * 4.4); g.lineTo(w / 2, -h / 2 + i * 4.4 + 6); g.stroke(); }
    // motif de vagues gravé (signature méditerranéenne)
    g.strokeStyle = 'rgba(255,240,210,0.22)'; g.lineWidth = 2;
    for (let k = 0; k < 6; k++) { g.beginPath(); for (let i = 0; i <= 40; i++) { const xx = -w / 2 + i * w / 40; g.lineTo(xx, h * 0.12 + k * 22 + Math.sin(i * 0.5 + k) * 8); } g.stroke(); }
    // reflet spéculaire qui balaie selon l'inclinaison
    const sx = (tiltY * 2.2 + Math.sin(t * 1.3) * 0.25) * w;
    const sg = g.createLinearGradient(sx - 200, -h, sx + 200, h); sg.addColorStop(0, 'rgba(255,255,255,0)'); sg.addColorStop(0.5, 'rgba(255,250,235,0.55)'); sg.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = sg; g.fillRect(-w / 2, -h / 2, w, h);
    g.restore();
    // puce
    K.rrect(-w / 2 + 56, -h / 2 + 120, 86, 66, 12); const cg = g.createLinearGradient(0, -60, 0, 0); cg.addColorStop(0, '#F6E2AE'); cg.addColorStop(1, '#B98B3F'); g.fillStyle = cg; g.fill();
    g.strokeStyle = 'rgba(110,80,30,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-w / 2 + 56, -h / 2 + 153); g.lineTo(-w / 2 + 142, -h / 2 + 153); g.moveTo(-w / 2 + 99, -h / 2 + 120); g.lineTo(-w / 2 + 99, -h / 2 + 186); g.stroke();
    // symbole sans contact générique (4 arcs)
    g.strokeStyle = 'rgba(60,40,20,0.7)'; g.lineWidth = 4; g.lineCap = 'round';
    for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(-w / 2 + 170 + k * 2, -h / 2 + 153, 10 + k * 9, -0.75, 0.75); g.stroke(); }
    K.label('•••• •••• •••• ••••', -w / 2 + 56, h / 2 - 72, { px: 30, w: 600, color: 'rgba(60,40,20,0.75)' });
    g.restore();
  }

  function ticketShape(fold, morph) {
    // renvoie un contour (polyligne fermée) : billet → épingle
    const N = 64, out = [];
    const w = 560, h0 = 300, h = h0 * K.lerp(1, 0.5, fold);
    for (let i = 0; i < N; i++) {
      const u = i / N; // tour du rectangle
      let rx, ry; const per = 2 * (w + h), d = u * per;
      if (d < w) { rx = -w / 2 + d; ry = -h / 2; } else if (d < w + h) { rx = w / 2; ry = -h / 2 + (d - w); } else if (d < 2 * w + h) { rx = w / 2 - (d - w - h); ry = h / 2; } else { rx = -w / 2; ry = h / 2 - (d - 2 * w - h); }
      // contour de l'épingle (même paramètre angulaire)
      const a = Math.atan2(ry, rx); const pr = 110; let px = Math.cos(a) * pr, py = Math.sin(a) * pr - 60;
      if (py > 0) { const k = K.clamp(py / 60); px *= (1 - k * 0.95); py = py + k * 180 * (1 - Math.abs(px) / pr * 0.2); }
      out.push([K.lerp(rx, px, morph), K.lerp(ry, py, morph)]);
    }
    return out;
  }

  function draw(t) {
    const R0 = wipeR(t);
    g.save(); g.beginPath(); g.arc(CX, CY, R0, 0, 7); g.clip(); darkBg();
    // particules d'or lentes (poussière dans la lumière)
    const r = window.Motion.rng(4);
    for (let i = 0; i < 40; i++) { const x = r() * K.W, y = (r() * K.H - t * (10 + r() * 20)) % K.H; const a = 0.15 + 0.25 * Math.sin(t * 2 + i);
      g.fillStyle = `rgba(255,217,138,${a})`; g.beginPath(); g.arc(x, (y + K.H) % K.H, 1.5 + r() * 2, 0, 7); g.fill(); }

    // carte : entre par la gauche, flotte
    const cIn = K.sp(t - 12.75, 'default'), cOut = K.sp(t - 14.62, 'default');
    const tap = K.sp(t - 14.15, 'snappy') - K.sp(t - 14.55, 'default');
    const cx = K.lerp(-500, 470, cIn) + tap * 40 - cOut * 900, cy = 1060 + Math.sin(t * 1.6) * 12 - tap * 30;
    if (t < 15.9) bankCard(cx, cy, -0.18 + 0.12 * cIn + tap * 0.05, 0.35 - 0.2 * cIn + 0.08 * Math.sin(t * 1.2), 0.3 * Math.sin(t * 0.9) - 0.2 + tap * 0.2, t);
    // terminal / téléphone qui approche par la droite (inclinaison)
    const pIn = K.sp(t - 13.3, 'default'), pOut = K.sp(t - 14.62, 'default');
    const ph = { x: K.lerp(1500, 700, pIn) + pOut * 800, y: 880 - tap * 10 };
    if (t < 15.9) { g.save(); g.translate(ph.x, ph.y); g.rotate(0.22); g.transform(1, 0, -0.12, 0.92, 0, 0);
      K.softShadow(-20, 560, 260, 40, 0.4); const s = A.phoneBody(380, 780, { color: '#D9D2C4' });
      K.rrect(s.x, s.y, s.w, s.h, s.r); const sg = g.createLinearGradient(0, s.y, 0, s.y + s.h); sg.addColorStop(0, '#1A262D'); sg.addColorStop(1, '#0F171C'); g.fillStyle = sg; g.fill();
      // écran : montant + symbole
      K.label('Paiement', 0, -170, { px: 26, w: 500, color: 'rgba(255,255,255,0.6)', align: 'center' });
      K.label('Sahara · 4 voyageurs', 0, -120, { px: 30, w: 600, color: P.paper, align: 'center' });
      g.strokeStyle = P.goldHot; g.lineWidth = 5; g.lineCap = 'round'; for (let k = 0; k < 4; k++) { g.beginPath(); g.arc(-30 + k * 3, 60, 16 + k * 16, -0.8, 0.8); g.stroke(); }
      K.label('Approchez la carte', 0, 220, { px: 26, w: 500, color: 'rgba(255,255,255,0.6)', align: 'center' });
      g.restore(); }
    // ondes sans contact : depuis le point de contact
    const NX = 640, NY = 960;
    for (let k = 0; k < 4; k++) { const d = t - 14.15 - k * 0.14; if (d < 0 || d > 0.9) continue;
      const rr = K.easeOut(d / 0.9) * 420, a = 1 - d / 0.9;
      g.strokeStyle = `rgba(255,217,138,${0.85 * a})`; g.lineWidth = 6 * a + 1.5; g.beginPath(); g.arc(NX, NY, rr, 0, 7); g.stroke(); }
    // les ondes se resserrent en anneau de confirmation au centre
    const ring = K.easeInOut(K.inv(14.55, 15.0, t)), rOut = K.sp(t - 15.45, 'default');
    const RX = 540, RY = 1000;
    if (ring > 0 && t < 15.9) {
      g.save(); g.globalAlpha *= 1 - K.inv(15.6, 15.9, t);
      g.strokeStyle = 'rgba(255,217,138,0.18)'; g.lineWidth = 14; g.beginPath(); g.arc(RX, RY, 120, 0, 7); g.stroke();
      g.strokeStyle = P.gold; g.lineCap = 'round'; g.lineWidth = 14; g.beginPath(); g.arc(RX, RY, 120, -Math.PI / 2, -Math.PI / 2 + ring * Math.PI * 2); g.stroke();
      const ck = K.sp(t - CHECK, 'snappy');
      if (ck > 0) { g.fillStyle = P.gold; g.beginPath(); g.arc(RX, RY, 120 * K.clamp(ck), 0, 7); g.fill();
        const path = [[RX - 46, RY + 2], [RX - 12, RY + 36], [RX + 52, RY - 34]]; g.strokeStyle = '#2B1D14'; g.lineWidth = 16; g.lineJoin = 'round';
        K.strokePts(K.subPath(path, 0, K.easeOut(K.inv(CHECK + 0.05, CHECK + 0.3, t)))); }
      g.restore();
    }
    // billet de confirmation → pliage → épingle → chute
    const tk = K.sp(t - 15.5, 'default');
    if (tk > 0.001 && t < 16.92) {
      const fold = K.easeInOut(K.inv(16.0, 16.38, t)), morph = K.easeInOut(K.inv(16.38, 16.85, t));
      const fallT = Math.max(0, t - 16.85), fy = 0.5 * 5200 * fallT * fallT;
      const scale = K.lerp(0.4, 1, tk);
      const w = 560, h = 300;
      g.save(); g.translate(540, 1000 + fy); g.scale(scale, scale);
      const ticketFace = () => {
        K.rrect(-w / 2, -h / 2, w, h, 26); g.fillStyle = P.paper; g.fill();
        g.fillStyle = '#2B1D14'; g.beginPath(); g.arc(w / 2 - 170, -h / 2, 22, 0, 7); g.arc(w / 2 - 170, h / 2, 22, 0, 7); g.fill();
        g.setLineDash([6, 10]); g.strokeStyle = 'rgba(43,29,20,0.3)'; g.lineWidth = 3; g.beginPath(); g.moveTo(w / 2 - 170, -h / 2 + 30); g.lineTo(w / 2 - 170, h / 2 - 30); g.stroke(); g.setLineDash([]);
        K.label('RÉSERVATION CONFIRMÉE', -w / 2 + 40, -h / 2 + 52, { px: 22, w: 700, color: P.goldDeep, track: 3 });
        g.font = K.F.display(64); g.fillStyle = P.night; g.textBaseline = 'alphabetic'; g.fillText('Sahara', -w / 2 + 38, -h / 2 + 140);
        K.label('14 → 17 avril', -w / 2 + 40, -h / 2 + 192, { px: 28, w: 600, color: '#33414A' });
        K.label('4 voyageurs · prise en charge à l’hôtel', -w / 2 + 40, -h / 2 + 236, { px: 22, w: 500, color: '#5A666E' });
        K.pin(w / 2 - 85, 40, 90, 1, 0);
      };
      if (morph <= 0) {
        K.softShadow(0, h / 2 + 30, w * 0.45, 30, 0.4);
        // moitié haute fixe
        g.save(); g.beginPath(); g.rect(-w, -h, 2 * w, h); g.clip(); ticketFace(); g.restore();
        // rabat bas qui se replie vers le haut (cos) : face avant puis dos plus sombre
        const c = Math.cos(fold * Math.PI);
        g.save(); g.scale(1, c);
        if (c > 0) { g.beginPath(); g.rect(-w, 0, 2 * w, h); g.clip(); ticketFace(); g.fillStyle = `rgba(60,40,20,${0.25 * fold})`; g.fillRect(-w / 2, 0, w, h / 2); }
        else { g.beginPath(); g.rect(-w, 0, 2 * w, h); g.clip(); K.rrect(-w / 2, -h / 2, w, h, 26); g.fillStyle = K.mixS('#E8DCC6', '#CDBB9F', -c); g.fill(); }
        g.restore();
      } else {
        // billet plié (w × h/2) → disque → épingle
        const mA = K.easeInOut(K.clamp(morph / 0.55)), mB = K.easeInOut(K.clamp((morph - 0.55) / 0.45));
        const bw = K.lerp(w, 240, mA), bh = K.lerp(h / 2, 240, mA), cy = K.lerp(-h / 4, -150, mA);
        K.softShadow(0, 150, 170, 24, 0.35 * Math.max(0, 1 - fallT * 4));
        const col = g.createLinearGradient(-120, cy - 120, 120, cy + 200);
        col.addColorStop(0, K.mixS(P.paper, P.goldHot, mA)); col.addColorStop(1, K.mixS('#E8DCC6', P.goldDeep, mA));
        g.fillStyle = col;
        K.rrect(-bw / 2, cy - bh / 2, bw, bh, K.lerp(26, 120, mA)); g.fill();
        if (mB > 0) { const r = 120, d = K.lerp(r * 0.7, r * 1.8, mB);   // la pointe pousse vers le bas
          g.beginPath(); g.moveTo(0, cy + d); g.bezierCurveTo(-r * 0.25, cy + d * 0.82, -r, cy + r * 0.55, -r, cy); g.lineTo(r, cy); g.bezierCurveTo(r, cy + r * 0.55, r * 0.25, cy + d * 0.82, 0, cy + d); g.fill(); }
        g.fillStyle = P.paper; g.beginPath(); g.arc(0, cy, 46 * mB, 0, 7); g.fill();
        g.fillStyle = 'rgba(255,255,255,0.5)'; g.beginPath(); g.ellipse(-55, cy - 45, 18 * mA, 34 * mA, -0.5, 0, 7); g.fill();
      }
      g.restore();
    }
    g.restore(); // fin du volet
    // titre en trois temps : couleur selon le fond (clair sur sombre dans le volet, sombre dehors)
    const lines = (col, acc) => {
      const o = { x: 84, px: 108, tOut: 16.15, color: col, accent: acc, underline: false };
      K.headline(t, [[{ w: 'Choisissez.' }]], { ...o, y: 270, tIn: 8.85 });
      K.headline(t, [[{ w: 'Réservez.' }]], { ...o, y: 270 + 106, tIn: 11.95 });
      K.headline(t, [[{ w: 'Évadez-vous.', it: true }]], { ...o, y: 270 + 212, tIn: CHECK, underline: true });
    };
    g.save(); g.beginPath(); g.rect(0, 0, K.W, K.H); g.arc(CX, CY, R0, 0, 7, true); g.clip(); lines(P.night, P.goldDeep); g.restore();
    g.save(); g.beginPath(); g.arc(CX, CY, R0, 0, 7); g.clip(); lines(P.paper, P.goldHot); g.restore();
  }
  window.SCENES.push({ from: 8.8, to: 17.25, draw });
})();
