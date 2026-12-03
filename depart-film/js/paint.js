// paint.js — petites scènes peintes (fenêtres des arches, souvenirs) + désert de profil.
const Paint = (() => {
  const sky = (g, w, h, top, bot, y1 = 0.6) => { const gr = g.createLinearGradient(0, 0, 0, h * y1); gr.addColorStop(0, top); gr.addColorStop(1, bot); g.fillStyle = gr; g.fillRect(0, 0, w, h); };
  function lagoon(g, w, h, t) {
    sky(g, w, h, '#8FCFE0', '#D9F0EE', 0.35);
    const sea = g.createLinearGradient(0, h * 0.35, 0, h); sea.addColorStop(0, '#2FA7B8'); sea.addColorStop(0.6, '#47C6C0'); sea.addColorStop(1, '#9BE3D4');
    g.fillStyle = sea; g.fillRect(0, h * 0.35, w, h);
    g.fillStyle = '#F1E2C0'; g.beginPath(); g.moveTo(0, h * 0.82); g.quadraticCurveTo(w * 0.5, h * 0.72, w, h * 0.86); g.lineTo(w, h); g.lineTo(0, h); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = Math.max(1, w * 0.008);
    for (let i = 0; i < 6; i++) { const y = h * (0.42 + i * 0.065); g.beginPath(); for (let x = 0; x <= w; x += w / 24) { const yy = y + Math.sin(x / w * 9 + t * 1.5 + i) * h * 0.006; x === 0 ? g.moveTo(x, yy) : g.lineTo(x, yy); } g.stroke(); }
    const bx = w * (0.3 + 0.08 * Math.sin(t * 0.6)), by = h * 0.56 + Math.sin(t * 2) * h * 0.005, s = w * 0.32;
    g.fillStyle = '#7A4A2A'; g.beginPath(); g.moveTo(bx - s * 0.5, by); g.lineTo(bx + s * 0.5, by); g.lineTo(bx + s * 0.38, by + s * 0.16); g.lineTo(bx - s * 0.4, by + s * 0.16); g.fill();
    g.fillStyle = '#FBF7EE'; g.beginPath(); g.moveTo(bx, by - s * 0.9); g.lineTo(bx + s * 0.42, by - s * 0.05); g.lineTo(bx, by - s * 0.05); g.fill();
    g.fillStyle = '#EDE5D6'; g.beginPath(); g.moveTo(bx - s * 0.03, by - s * 0.75); g.lineTo(bx - s * 0.36, by - s * 0.05); g.lineTo(bx - s * 0.03, by - s * 0.05); g.fill();
  }
  function jarPath(g, cx, base, s) {
    g.beginPath(); g.moveTo(cx - s * 0.16, base - s * 1.18); g.lineTo(cx + s * 0.16, base - s * 1.18);
    g.bezierCurveTo(cx + s * 0.18, base - s * 0.98, cx + s * 0.62, base - s * 0.9, cx + s * 0.55, base - s * 0.45);
    g.bezierCurveTo(cx + s * 0.5, base - s * 0.12, cx + s * 0.25, base, cx, base);
    g.bezierCurveTo(cx - s * 0.25, base, cx - s * 0.5, base - s * 0.12, cx - s * 0.55, base - s * 0.45);
    g.bezierCurveTo(cx - s * 0.62, base - s * 0.9, cx - s * 0.18, base - s * 0.98, cx - s * 0.16, base - s * 1.18); g.closePath();
  }
  function pottery(g, w, h, t) {
    g.fillStyle = '#A9471F'; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(0,0,0,0.12)'; for (let i = 0; i < 3; i++) g.fillRect(0, h * (0.25 + i * 0.2), w, h * 0.012);
    for (let i = 0; i < 4; i++) { g.fillStyle = 'rgba(80,25,8,0.45)'; jarPath(g, w * (0.15 + i * 0.24), h * 0.245, w * 0.17); g.fill(); }
    g.fillStyle = '#6B2A12'; g.fillRect(0, h * 0.78, w, h);
    g.fillStyle = '#4A3A30'; g.beginPath(); g.ellipse(w * 0.5, h * 0.8, w * 0.34, h * 0.035, 0, 0, TAU); g.fill();
    const s = w * 0.62, cx = w * 0.5, base = h * 0.79;
    g.save(); jarPath(g, cx, base, s); g.clip();
    const jg = g.createLinearGradient(cx - s * 0.6, 0, cx + s * 0.6, 0); jg.addColorStop(0, '#9A3D18'); jg.addColorStop(0.45, '#E07A45'); jg.addColorStop(1, '#8A3414');
    g.fillStyle = jg; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 9; i++) { const ph = ((i / 9 + t * 0.45) % 1); const x = cx + Math.cos(ph * Math.PI) * s * 0.6; g.fillStyle = `rgba(90,30,10,${0.25 * Math.sin(ph * Math.PI)})`; g.fillRect(x - 1.5, 0, 3, h); }
    g.fillStyle = 'rgba(255,240,220,0.25)'; g.fillRect(0, base - s * 0.62, w, s * 0.05);
    g.restore();
  }
  function door(g, w, h, t) {
    g.fillStyle = '#F3EEE3'; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(0,0,0,0.05)'; g.fillRect(0, h * 0.9, w, h);
    const dw = w * 0.62, dx = (w - dw) / 2, dy = h * 0.2, dh = h * 0.72;
    g.fillStyle = '#E7E0D2'; archPath(g, dx - w * 0.05, dy - w * 0.05, dw + w * 0.1, dh + w * 0.05); g.fill();
    g.fillStyle = C.door; archPath(g, dx, dy, dw, dh); g.fill();
    g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = Math.max(1, w * 0.008); g.beginPath(); g.moveTo(w / 2, dy + dw * 0.5); g.lineTo(w / 2, dy + dh); g.stroke();
    g.fillStyle = '#1A1A1A';
    for (let r = 0; r < 9; r++) for (let c = 0; c < 4; c++) { const x = dx + dw * (0.14 + c * 0.24), y = dy + dw * 0.55 + r * dh * 0.075; g.beginPath(); g.arc(x, y, Math.max(1, w * 0.011), 0, TAU); g.fill(); }
    g.strokeStyle = '#1A1A1A'; g.lineWidth = Math.max(1, w * 0.006); g.beginPath(); g.arc(w / 2, dy + dw * 0.52, dw * 0.28, Math.PI, 0); g.stroke();
    g.fillStyle = '#5E7A3A'; for (let i = 0; i < 14; i++) { const a = i * 0.9 + Math.sin(t + i) * 0.05; g.beginPath(); g.ellipse(w * 0.06 + Math.cos(a) * w * 0.07, h * 0.86 + Math.sin(a) * w * 0.07, w * 0.06, w * 0.02, a, 0, TAU); g.fill(); }
  }
  function ksar(g, w, h, t) {
    sky(g, w, h, '#4E9CD6', '#BFE0F0', 0.5);
    g.fillStyle = '#D9A36A'; g.fillRect(0, h * 0.86, w, h);
    const cw = w * 0.22, ch = h * 0.13;
    for (let r = 0; r < 4; r++) for (let c = -1; c < 5; c++) {
      const x = c * cw + (r % 2) * cw * 0.15, y = h * 0.86 - (r + 1) * ch;
      if (r === 3 && (c < 1 || c > 2)) continue;
      g.fillStyle = r % 2 ? '#CF955C' : '#C88B52'; g.beginPath(); g.moveTo(x, y + ch); g.lineTo(x, y + ch * 0.35); g.quadraticCurveTo(x + cw / 2, y - ch * 0.25, x + cw, y + ch * 0.35); g.lineTo(x + cw, y + ch); g.fill();
      g.strokeStyle = 'rgba(90,50,20,0.35)'; g.lineWidth = Math.max(1, w * 0.006); g.stroke();
      g.fillStyle = '#4A2C16'; rrect(g, x + cw * 0.38, y + ch * 0.45, cw * 0.24, ch * 0.42, cw * 0.05); g.fill();
    }
    g.fillStyle = 'rgba(255,255,255,0.0)';
  }
  function matmata(g, w, h, t) {
    g.fillStyle = '#D7A86E'; g.fillRect(0, 0, w, h);
    const cx = w / 2, cy = h * 0.52, r = w * 0.42;
    const pg = g.createRadialGradient(cx - r * 0.2, cy - r * 0.2, r * 0.1, cx, cy, r); pg.addColorStop(0, '#E9C08A'); pg.addColorStop(0.8, '#C68A4E'); pg.addColorStop(1, '#8E5A2C');
    g.fillStyle = pg; g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.fill();
    g.fillStyle = 'rgba(70,40,15,0.35)'; g.beginPath(); g.arc(cx, cy, r, Math.PI * 0.9, Math.PI * 1.9); g.arc(cx + r * 0.08, cy + r * 0.08, r * 0.92, Math.PI * 1.9, Math.PI * 0.9, true); g.fill();
    for (let i = 0; i < 7; i++) { const a = i / 7 * TAU + 0.3, x = cx + Math.cos(a) * r * 0.86, y = cy + Math.sin(a) * r * 0.86; g.save(); g.translate(x, y); g.rotate(a + Math.PI / 2); g.fillStyle = '#F4EFE6'; archPath(g, -w * 0.035, -w * 0.02, w * 0.07, w * 0.075); g.fill(); g.fillStyle = i === 2 ? C.door : '#3A2412'; archPath(g, -w * 0.022, -w * 0.008, w * 0.044, w * 0.06); g.fill(); g.restore(); }
    for (let i = 0; i < 5; i++) { const a = i * 1.7, x = w * (0.1 + (i * 0.21) % 0.8), y = h * (i % 2 ? 0.12 : 0.9); g.fillStyle = '#7B8446'; g.beginPath(); g.arc(x, y, w * 0.035, 0, TAU); g.fill(); void a; }
  }
  function olives(g, w, h, t) {
    sky(g, w, h, '#9CCBE3', '#F1E6CC', 0.55);
    g.fillStyle = '#B9673A'; g.fillRect(0, h * 0.55, w, h);
    for (let r = 0; r < 4; r++) {
      const y = h * (0.6 + r * 0.11), s = w * (0.07 + r * 0.035);
      for (let c = -1; c < 5; c++) { const x = (c + (r % 2) * 0.5) * w * 0.3 + w * 0.08;
        g.fillStyle = 'rgba(70,30,10,0.3)'; g.beginPath(); g.ellipse(x + s * 0.3, y + s * 0.15, s * 0.9, s * 0.18, 0, 0, TAU); g.fill();
        g.strokeStyle = '#5A4030'; g.lineWidth = s * 0.15; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - s * 0.6); g.stroke();
        g.fillStyle = r % 2 ? '#748446' : '#83924F'; g.beginPath(); g.ellipse(x, y - s * 0.85, s * 0.85, s * 0.5, Math.sin(t + c) * 0.03, 0, TAU); g.fill();
        g.fillStyle = 'rgba(220,230,190,0.25)'; g.beginPath(); g.ellipse(x - s * 0.2, y - s * 1.0, s * 0.4, s * 0.2, 0, 0, TAU); g.fill(); }
    }
  }
  function camel(g, w, h, t) {
    const gr = g.createLinearGradient(0, 0, 0, h * 0.62); gr.addColorStop(0, '#E9785A'); gr.addColorStop(1, '#FFC98A'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#FFE4B0'; g.beginPath(); g.arc(w * 0.68, h * 0.52, w * 0.13, 0, TAU); g.fill();
    g.fillStyle = '#3F6E8A'; g.fillRect(0, h * 0.6, w, h * 0.1);
    g.fillStyle = '#E3B27A'; g.fillRect(0, h * 0.7, w, h);
    const s = w * 0.5, x = w * 0.42 + (t * w * 0.04) % (w * 0.2), y = h * 0.8;
    g.fillStyle = '#3B2316';
    const leg = (dx, ph) => { const sw = Math.sin(t * 4 + ph) * s * 0.06; g.fillRect(x + dx + sw, y - s * 0.38, s * 0.05, s * 0.4); };
    leg(-s * 0.28, 0); leg(-s * 0.18, 2); leg(s * 0.12, 1); leg(s * 0.2, 3);
    g.beginPath(); g.ellipse(x - s * 0.03, y - s * 0.45, s * 0.33, s * 0.13, 0, 0, TAU); g.fill();
    g.beginPath(); g.ellipse(x - s * 0.05, y - s * 0.55, s * 0.16, s * 0.12, 0, 0, TAU); g.fill();
    g.beginPath(); g.moveTo(x + s * 0.25, y - s * 0.5); g.quadraticCurveTo(x + s * 0.42, y - s * 0.55, x + s * 0.42, y - s * 0.78); g.lineTo(x + s * 0.5, y - s * 0.78); g.lineTo(x + s * 0.5, y - s * 0.72); g.quadraticCurveTo(x + s * 0.48, y - s * 0.45, x + s * 0.3, y - s * 0.4); g.fill();
    g.fillStyle = C.door; g.fillRect(x - s * 0.16, y - s * 0.7, s * 0.2, s * 0.08);
  }
  function coast(g, w, h, t) {
    sky(g, w, h, '#2F86C9', '#A9D6EE', 0.5);
    g.fillStyle = '#1C7EA8'; g.fillRect(0, h * 0.5, w, h * 0.12);
    g.fillStyle = '#F4EFE6'; g.fillRect(w * 0.1, h * 0.45, w * 0.8, h);
    g.fillStyle = '#ECE5D8'; g.beginPath(); g.arc(w * 0.62, h * 0.45, w * 0.22, Math.PI, 0); g.fill();
    g.fillStyle = 'rgba(0,0,0,0.06)'; g.beginPath(); g.arc(w * 0.62, h * 0.45, w * 0.22, Math.PI * 1.5, 0); g.lineTo(w * 0.62, h * 0.45); g.fill();
    g.fillStyle = C.door; archPath(g, w * 0.22, h * 0.58, w * 0.18, h * 0.22); g.fill();
    rrect(g, w * 0.55, h * 0.6, w * 0.14, h * 0.1, w * 0.02); g.fill();
    g.strokeStyle = '#6E5A3A'; g.lineWidth = w * 0.025; g.beginPath(); g.moveTo(w * 0.88, h); g.quadraticCurveTo(w * 0.86, h * 0.55, w * 0.8, h * 0.32); g.stroke();
    for (let i = 0; i < 7; i++) { const a = -Math.PI * 0.95 + i * 0.33 + Math.sin(t * 1.5 + i) * 0.04; g.fillStyle = i % 2 ? '#3E6B3C' : '#4F7D45'; g.save(); g.translate(w * 0.8, h * 0.32); g.rotate(a); g.beginPath(); g.ellipse(w * 0.14, 0, w * 0.15, w * 0.035, 0.25, 0, TAU); g.fill(); g.restore(); }
  }

  // ---------- DÉSERT DE PROFIL (plein écran 1080×1920, coordonnées écran) ----------
  const LAY = [
    { base: 1010, amp: 120, f: 1 / 520, p: 0.3, sp: 0.12, lit: '#F0CF98', sh: '#DDB07A' },
    { base: 1150, amp: 150, f: 1 / 640, p: 1.7, sp: 0.3, lit: '#EDBE80', sh: '#D29A5C' },
    { base: 1330, amp: 120, f: 1 / 820, p: 0.9, sp: 1.0, lit: '#E9AE68', sh: '#BF8044' },
    { base: 1690, amp: 160, f: 1 / 700, p: 2.4, sp: 1.6, lit: '#DE9A55', sh: '#A8652F' },
  ];
  function ridge(u) { u = u - Math.floor(u); const c = 0.68; return u < c ? Math.pow(Math.sin((u / c) * Math.PI / 2), 1.6) : Math.pow(1 - (u - c) / (1 - c), 1.7); }
  function dh(L, x) { return L.base - L.amp * (0.75 * ridge(x * L.f + L.p) + 0.35 * ridge(x * L.f * 2.3 + L.p * 3.1)) ; }
  const SPEED = 560; // px/s pour la couche de la voiture
  function duneLayer(g, L, scroll, mood) {
    const off = scroll * L.sp, lit = mixc(L.lit, '#F7B56A', mood * 0.35), mid = mixc(mixc(L.lit, L.sh, 0.35), '#E79A5A', mood * 0.3), shc = mixc(L.sh, '#9A4A32', mood * 0.45);
    // silhouette éclairée, plus sombre vers le bas
    g.beginPath(); g.moveTo(0, H);
    for (let x = 0; x <= W; x += 8) g.lineTo(x, dh(L, x + off));
    g.lineTo(W, H); g.closePath();
    const gr = g.createLinearGradient(0, L.base - L.amp, 0, L.base + 420); gr.addColorStop(0, lit); gr.addColorStop(1, mid);
    g.fillStyle = gr; g.fill();
    // ombre des versants sous le vent : un triangle courbe sous chaque pente descendante
    g.save(); g.clip();
    const pts = []; for (let x = -300; x <= W + 300; x += 6) pts.push([x, dh(L, x + off)]);
    const sg = g.createLinearGradient(0, L.base - L.amp, 0, L.base + 200); sg.addColorStop(0, rgba(rgbHex(shc), 0.8)); sg.addColorStop(1, rgba(rgbHex(shc), 0.35));
    g.fillStyle = sg;
    for (let k = 1; k < pts.length - 1; k++) {
      if (!(pts[k][1] <= pts[k - 1][1] && pts[k][1] < pts[k + 1][1])) continue; // crête (y minimal)
      let m = k + 1; while (m < pts.length - 1 && pts[m + 1][1] >= pts[m][1]) m++;   // creux suivant
      const [xc, yc] = pts[k], [xt, yt] = pts[m]; if (yt - yc < 8) continue;
      g.beginPath(); g.moveTo(xc, yc); for (let q = k; q <= m; q++) g.lineTo(pts[q][0], pts[q][1]);
      g.quadraticCurveTo(xc + (xt - xc) * 0.55, yt + (yt - yc) * 0.25, xc - (xt - xc) * 0.12, yt + (yt - yc) * 0.55);
      g.closePath(); g.fill();
    }
    g.restore();
    // liseré de lumière sur la crête
    g.beginPath(); for (let x = 0; x <= W; x += 8) { const y = dh(L, x + off); x ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.strokeStyle = 'rgba(255,240,210,0.45)'; g.lineWidth = 2; g.stroke();
  }
  function car4x4(g, x, y, ang, t, scale = 1, wave = 0) {
    g.save(); g.translate(x, y); g.rotate(ang); g.scale(scale, scale);
    const bob = Math.sin(t * 11) * 2.2;
    g.fillStyle = 'rgba(60,30,10,0.35)'; g.beginPath(); g.ellipse(0, 4, 230, 16, 0, 0, TAU); g.fill();
    const wheel = (wx) => { g.save(); g.translate(wx, -46); g.fillStyle = '#1E1F22'; g.beginPath(); g.arc(0, 0, 47, 0, TAU); g.fill(); g.fillStyle = '#C9CDD2'; g.beginPath(); g.arc(0, 0, 25, 0, TAU); g.fill();
      g.rotate(t * SPEED / 47); g.strokeStyle = '#6E7379'; g.lineWidth = 6; for (let k = 0; k < 5; k++) { g.rotate(TAU / 5); g.beginPath(); g.moveTo(0, 0); g.lineTo(22, 0); g.stroke(); } g.restore(); };
    wheel(-128); wheel(130);
    g.translate(0, bob);
    // roue de secours
    g.fillStyle = '#26272A'; rrect(g, -232, -175, 30, 96, 12); g.fill();
    // carrosserie
    g.fillStyle = '#F7F5F0';
    g.beginPath(); g.moveTo(-206, -66); g.lineTo(-208, -160); g.quadraticCurveTo(-208, -172, -196, -172); g.lineTo(96, -172); g.lineTo(196, -158); g.quadraticCurveTo(212, -155, 212, -140); g.lineTo(214, -70); g.quadraticCurveTo(214, -58, 200, -58); g.lineTo(-196, -58); g.closePath(); g.fill();
    // passages de roue
    g.fillStyle = '#2A2B2E'; [-128, 130].forEach((wx) => { g.beginPath(); g.arc(wx, -50, 58, Math.PI, 0); g.lineTo(wx + 58, -58); g.lineTo(wx - 58, -58); g.fill(); });
    g.fillStyle = '#1E1F22'; [-128, 130].forEach((wx) => { g.beginPath(); g.arc(wx, -46, 47, Math.PI * 1.05, -0.05); g.fill(); });
    // habitacle
    g.fillStyle = '#EEEBE3'; g.beginPath(); g.moveTo(-200, -170); g.lineTo(-196, -262); g.quadraticCurveTo(-195, -270, -186, -270); g.lineTo(52, -270); g.quadraticCurveTo(62, -270, 68, -262); g.lineTo(112, -172); g.closePath(); g.fill();
    g.fillStyle = '#2C3B52';
    g.beginPath(); g.moveTo(-186, -178); g.lineTo(-184, -254); g.lineTo(-112, -254); g.lineTo(-112, -178); g.fill();
    g.beginPath(); g.moveTo(-100, -178); g.lineTo(-100, -254); g.lineTo(-10, -254); g.lineTo(-10, -178); g.fill();
    g.beginPath(); g.moveTo(2, -178); g.lineTo(2, -254); g.lineTo(50, -254); g.lineTo(90, -178); g.fill();
    // reflets vitres
    g.fillStyle = 'rgba(255,255,255,0.18)'; g.beginPath(); g.moveTo(-170, -254); g.lineTo(-150, -254); g.lineTo(-180, -190); g.lineTo(-184, -200); g.fill();
    // conducteur + bras qui salue
    g.fillStyle = '#4A3326'; g.beginPath(); g.arc(30, -222, 17, 0, TAU); g.fill(); g.fillRect(14, -205, 34, 30);
    if (wave > 0) { g.save(); g.translate(46, -196); g.rotate(-0.6 - wave * 0.9 + Math.sin(t * 14) * 0.25 * wave); g.fillStyle = '#4A3326'; rrect(g, -6, -4, 62, 13, 6); g.fill(); g.beginPath(); g.arc(60, 2, 9, 0, TAU); g.fill(); g.restore(); }
    // galerie + bagages
    g.fillStyle = '#5B5F66'; g.fillRect(-190, -284, 240, 7); for (let i = 0; i < 6; i++) g.fillRect(-186 + i * 46, -284, 5, 16);
    g.fillStyle = C.terra; rrect(g, -176, -322, 86, 40, 7); g.fill(); g.fillStyle = C.door; rrect(g, -82, -314, 70, 32, 7); g.fill(); g.fillStyle = '#E7D6B5'; rrect(g, -4, -308, 44, 26, 6); g.fill();
    // détails
    g.fillStyle = 'rgba(0,0,0,0.12)'; g.fillRect(-206, -112, 420, 3); g.fillRect(-14, -170, 3, 110); g.fillRect(-108, -170, 3, 110);
    g.fillStyle = '#2A2B2E'; rrect(g, 196, -96, 24, 30, 5); g.fill(); rrect(g, -214, -92, 18, 26, 5); g.fill();
    g.fillStyle = '#FFF1C9'; rrect(g, 200, -146, 14, 22, 4); g.fill();
    g.fillStyle = C.saffron; g.fillRect(-206, -82, 420, 9);
    g.font = F.ui(19, 700); g.letterSpacing = '5px'; g.fillStyle = C.saffron; g.fillText('DEPART', -94, -128); g.letterSpacing = '0px';
    g.restore();
  }
  function desert(g, t, o = {}) {
    // t local (0 = début du plan désert)
    const mood = clamp(o.mood ?? inv(0, 6, t));
    const sk = g.createLinearGradient(0, 0, 0, 1150);
    sk.addColorStop(0, mixc('#F2C98A', '#E58A5A', mood)); sk.addColorStop(0.7, mixc('#F8E0B2', '#F7B479', mood)); sk.addColorStop(1, mixc('#FBEBC8', '#FBC98F', mood));
    g.fillStyle = sk; g.fillRect(0, 0, W, H);
    const sy = lerp(660, 840, mood), sx = 300;
    const sg = g.createRadialGradient(sx, sy, 20, sx, sy, 420); sg.addColorStop(0, 'rgba(255,244,214,0.9)'); sg.addColorStop(0.25, 'rgba(255,226,170,0.35)'); sg.addColorStop(1, 'rgba(255,210,150,0)');
    g.fillStyle = sg; g.fillRect(0, 0, W, H);
    g.fillStyle = mixc('#FFF3D6', '#FFE0A8', mood); g.beginPath(); g.arc(sx, sy, 105, 0, TAU); g.fill();
    const scroll = t * SPEED;
    duneLayer(g, LAY[0], scroll, mood); duneLayer(g, LAY[1], scroll, mood);
    const L = LAY[2];
    duneLayer(g, L, scroll, mood);
    return { scroll, L, mood };
  }
  function desertFront(g, t, scroll, mood) { duneLayer(g, LAY[3], scroll, mood); }
  const THUMBS = [];
  function initThumbs() {
    const fns = [lagoon, pottery, door, ksar, null, matmata, olives, camel, coast];
    fns.forEach((fn, i) => { const c = offscreen(300, 300), x = c.getContext('2d');
      if (fn) fn(x, 300, 300, 1.3 + i); else { x.save(); x.scale(300 / 1080, 300 / 1080); x.translate(0, -800); desert(x, 2.0); desertFront(x, 2.0, 2.0 * SPEED, 0.3); x.restore(); }
      THUMBS.push(c); });
  }
  return { lagoon, pottery, door, ksar, matmata, olives, camel, coast, desert, desertFront, car4x4, dh, LAY, SPEED, THUMBS, initThumbs, jarPath };
})();
