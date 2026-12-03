// Chapitre 1 — 0,0 → 7,6 s : épingle-goutte sur l'écran, onde, plongeon sans coupe, diorama de la Tunisie.
// Le chapitre accepte aussi t < 0 (fin du film → boucle) : le téléphone remonte et se pose.
(function () {
  const { K, C3, A, WORLD } = window, g = K.g, P = K.PAL;
  const PH = { w: 520, h: 1060 };
  const LAND_T = 0.55;                                  // impact de l'épingle sur l'écran
  const djerba = WORLD.W_('houmt');

  // Caméra du monde en fonction du temps (repère local du téléphone : centre = 0,0).
  function worldCam(t) {
    const tilt = K.easeInOut(K.inv(2.55, 4.1, t));          // 0 = zénith, 1 = diorama
    const orbit = K.smooth(K.inv(3.6, 7.6, t));
    const pitch = K.lerp(89.9, 40, tilt);
    const yaw = -90 + 9 * orbit - 3 * tilt;
    const dist = K.lerp(410, 700, tilt) - 30 * orbit;
    const tx = K.lerp(1.5, 0.5, tilt), ty = K.lerp(-0.8, -1, tilt);
    const push = K.easeInOut(K.inv(6.6, 7.6, t));             // plongée vers Djerba (vers les cartes)
    const T = [K.lerp(tx, djerba[0], push), K.lerp(ty, djerba[1], push), 0];
    return C3.camera({ target: T, dist: K.lerp(dist, 60, push * push), yaw: K.lerp(yaw, -84, push), pitch: K.lerp(pitch, 52, push), fov: 20, cx: 0, cy: K.lerp(0, 100, tilt) * (1 - push) });
  }

  // Transformation du téléphone : inclinaison 3D simulée → face → zoom à travers l'écran.
  function phoneXf(t) {
    const untilt = K.sp(t - 1.25, 'default');
    const rise = t < 0 ? K.tr(t, [[-0.9, 700], [-0.9, 0]], 'default') : 0;   // retour de boucle
    const zoom = K.easeIn(K.inv(1.7, 2.75, t)) * 1.2 + K.easeOut(K.inv(1.7, 2.75, t)) * 0.0;
    const s = 0.86 + 0.14 * untilt + zoom * 1.25;
    const rot = K.lerp(-0.12, 0, untilt), skew = K.lerp(0.16, 0, untilt), sq = K.lerp(0.86, 1, untilt);
    const bob = Math.sin(t * 2.2) * 8 * (1 - untilt);
    return { x: 540, y: 1010 + rise + bob - zoom * 80, s, rot, skew, sq };
  }
  function applyXf(x) { g.translate(x.x, x.y); g.rotate(x.rot); g.transform(1, 0, x.skew, 1, 0, 0); g.scale(x.s, x.s * x.sq); }

  // Position (locale) de l'épingle tombée : Djerba vue de dessus.
  function draw(t) {
    const xf = phoneXf(t);
    const scr = { x: -PH.w / 2 + 18, y: -PH.h / 2 + 18, w: PH.w - 36, h: PH.h - 36, r: 62 };
    const inside = K.inv(2.4, 3.6, t);                        // l'écran devient le monde
    // ombre portée du téléphone (avant le plongeon)
    if (inside < 1) { const a = 1 - K.inv(1.6, 2.4, t); K.softShadow(xf.x + 60, 1700 + (1 - a) * 200, 330 * xf.s, 60, 0.3 * a); }
    g.save(); applyXf(xf);
    if (inside < 1) { g.globalAlpha = 1; const b = A.phoneBody(PH.w, PH.h); scr.x = b.x; scr.y = b.y; scr.w = b.w; scr.h = b.h; scr.r = b.r; }
    // écran
    g.save(); if (inside < 1) { K.rrect(scr.x, scr.y, scr.w, scr.h, scr.r); g.clip(); }
    // fond : écran nuit → studio calcaire pendant la bascule
    g.fillStyle = K.mixS('#0F1A20', P.limestone, inside); g.fillRect(-2000, -3000, 4000, 6000);
    if (inside > 0) { g.save(); g.globalAlpha = inside; g.setTransform(1, 0, 0, 1, 0, 0); K.studio(); g.restore(); }
    const cam = worldCam(t);
    const land = cam.p([djerba[0], djerba[1], 0]);
    // onde de révélation : le monde apparaît dans un cercle qui s'ouvre depuis l'impact
    const rev = t < LAND_T ? 0 : K.easeOut((t - LAND_T) / 1.4);
    const R0 = rev * 1500;
    // contour faible de la Tunisie avant la révélation
    if (rev < 1) { g.save(); g.strokeStyle = 'rgba(233,180,76,0.35)'; g.lineWidth = 2; g.beginPath();
      for (const ring of WORLD.RINGS) ring.forEach(([x, y], i) => { const q = cam.p([x, y, 0]); i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); }); g.stroke(); g.restore();
      // lumières des villes, la nuit, qui scintillent doucement
      for (const k of ['tunis', 'sousse', 'sfax', 'gabes', 'houmt', 'tozeur', 'kairouan', 'douz', 'tataouine', 'midoun', 'eljem']) {
        const [x, y] = WORLD.W_(k); const q = cam.p([x, y, 0]); const tw = 0.6 + 0.4 * Math.sin(t * 5 + x * 3);
        K.bead(q[0], q[1], 4.5 * tw, 0.55); }
      // grille de carte
      g.save(); g.strokeStyle = 'rgba(255,255,255,0.05)'; g.lineWidth = 1; for (let i = -12; i <= 12; i++) { g.beginPath(); g.moveTo(i * 40, -900); g.lineTo(i * 40, 900); g.stroke(); g.beginPath(); g.moveTo(-600, i * 40); g.lineTo(600, i * 40); g.stroke(); } g.restore(); }
    if (rev > 0) {
      g.save(); if (rev < 1) { g.beginPath(); g.arc(land[0], land[1], R0, 0, Math.PI * 2); g.clip(); }
      const ext = K.sp(t - 2.9, 'heavy');
      WORLD.draw({ cam, ext, grow: K.inv(3.7, 6.6, t), t, roads: K.easeInOut(K.inv(4.6, 6.2, t)), route: K.easeInOut(K.inv(5.6, 7.4, t)) * 0.42, labels: K.inv(4.8, 5.4, t) * (1 - K.inv(6.6, 7.0, t)), trayDepth: ext, seaAlpha: 1 });
      g.restore();
      // anneaux d'onde
      for (let k = 0; k < 3; k++) { const tt = t - LAND_T - k * 0.16; if (tt < 0 || tt > 1.6) continue; const r = K.easeOut(tt / 1.6) * 900, a = (1 - tt / 1.6);
        g.strokeStyle = `rgba(255,217,138,${0.75 * a})`; g.lineWidth = 3 + 6 * a; g.beginPath(); g.ellipse(land[0], land[1], r, r * K.lerp(1, 0.75, inside), 0, 0, 7); g.stroke(); }
    }
    // tracé doré de la côte (0,9 → 2,0 s) pendant la vue zénithale
    if (t > 0.8 && t < 3.4) { const pts = WORLD.RINGS[0].map(([x, y]) => cam.p([x, y, 0.95 * K.sp(t - 2.9, 'heavy')]));
      K.thread(pts, 0, K.easeInOut(K.inv(0.85, 2.1, t)), 4, 1 - K.inv(2.9, 3.4, t)); }
    g.restore(); // fin de l'écran
    // reflet sur la vitre (avant plongeon)
    if (inside < 1) { g.save(); K.rrect(scr.x, scr.y, scr.w, scr.h, scr.r); g.clip(); g.globalAlpha = 0.5 * (1 - inside);
      const gr = g.createLinearGradient(scr.x, scr.y, scr.x + scr.w, scr.y + scr.h * 0.6); gr.addColorStop(0, 'rgba(255,255,255,0.18)'); gr.addColorStop(0.35, 'rgba(255,255,255,0.0)'); gr.addColorStop(0.36, 'rgba(255,255,255,0.06)'); gr.addColorStop(0.5, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.fillRect(scr.x, scr.y, scr.w, scr.h); g.restore(); }
    // épingle : chute (gravité), impact, puis se pose sur Djerba et suit la caméra
    const fall = t < LAND_T ? Math.pow(Math.max(0, t + 0.45) / (LAND_T + 0.45), 2) : 1;
    const pinS = 150 / xf.s;
    if (t < 2.6 && t >= -0.45) {
      const yOff = (1 - fall) * -1100;
      const squash = t >= LAND_T ? 1 + 0.25 * Math.sin((t - LAND_T) * 22) * Math.exp(-(t - LAND_T) * 7) : 1;
      g.save(); g.translate(land[0], land[1] + yOff); g.scale(1 / squash, squash);
      K.softShadow(0, 4, pinS * 0.3 * fall, pinS * 0.1, 0.4 * fall);
      K.pin(0, 0, pinS, 1 - K.inv(2.3, 2.6, t), 1); g.restore();
    }
    g.restore(); // fin du téléphone

    K.headline(t, [[{ w: 'Et' }, { w: 'si' }, { w: 'votre' }, { w: 'prochaine' }], [{ w: 'aventure' }, { w: 'commençait' }], [{ w: 'ici', it: true }, { w: '?' }]],
      { x: 84, y: 290, px: 104, tIn: 4.15, tOut: 6.75 });
  }
  window.SCENES.push({ from: -1, to: 7.6, draw });
  // pose écran de l'épingle (pour la boucle : l'épingle de la fin rejoint exactement celle du début)
  function pinPose(t) { const x = phoneXf(t), cam = worldCam(t), land = cam.p([djerba[0], djerba[1], 0]);
    const fall = Math.pow(Math.max(0, t + 0.45) / (LAND_T + 0.45), 2);
    let lx = land[0] * x.s, ly = (land[1] + (1 - fall) * -1100) * x.s * x.sq; lx += x.skew * ly;
    const c = Math.cos(x.rot), si = Math.sin(x.rot);
    return { x: x.x + lx * c - ly * si, y: x.y + lx * si + ly * c, rot: x.rot, skew: x.skew, sq: x.sq }; }
  window.S01 = { phoneXf, worldCam, pinPose };
})();
