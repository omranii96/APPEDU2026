// scenes.js — plans 4 à 9 : arches, désert, thé, nuit, conversation, logo.
const Scenes = (() => {
  // ================= 4. PICK A DOOR =================
  const AW = 280, AH = 370, GX = 40, GY = 62, AX0 = (W - (3 * AW + 2 * GX)) / 2, AY0 = 440;
  const cell = (i) => [AX0 + (i % 3) * (AW + GX), AY0 + Math.floor(i / 3) * (AH + GY)];
  const NAMES = ['LAGOON', 'POTTERY', 'MEDINA', 'KSOUR', 'SAHARA', 'MATMATA', 'OLIVES', 'CAMEL RIDE', 'COAST'];
  const PAINT = () => [Paint.lagoon, Paint.pottery, Paint.door, Paint.ksar, null, Paint.matmata, Paint.olives, Paint.camel, Paint.coast];
  let WALL = null, J = [130, 1230], selPath = null;
  function buildWall() {
    WALL = offscreen(W, H); const x = WALL.getContext('2d'), r = rng(77);
    x.fillStyle = '#F5F0E6'; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 160; i++) { const px = r() * W, py = r() * H, rr = 40 + r() * 160; const gr = x.createRadialGradient(px, py, 0, px, py, rr); const d = r() > 0.5; gr.addColorStop(0, d ? 'rgba(170,140,100,0.025)' : 'rgba(255,255,255,0.08)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(px - rr, py - rr, rr * 2, rr * 2); }
    const lg = x.createLinearGradient(0, 0, 0, H); lg.addColorStop(0, 'rgba(255,250,240,0.2)'); lg.addColorStop(1, 'rgba(120,100,80,0.12)'); x.fillStyle = lg; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 9; i++) { const [cx, cy] = cell(i);
      x.save(); x.lineWidth = 22; x.strokeStyle = C.door; archPath(x, cx - 5, cy - 5, AW + 10, AH + 10); x.stroke(); x.restore();
      x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = '#000'; archPath(x, cx, cy, AW, AH); x.fill(); x.restore();
      x.fillStyle = 'rgba(90,70,50,0.18)'; x.fillRect(cx - 18, cy + AH + 6, AW + 36, 8);
    }
  }
  function archOutline(cx, cy, w, h, pad) { // points le long du contour, du bas gauche au bas droit
    const r = w / 2 + pad, mx = cx + w / 2, sy = cy + (w / 2) * 1.02, pts = [];
    for (let y = cy + h + pad; y > sy; y -= 8) pts.push([cx - pad, y]);
    for (let a = Math.PI; a <= TAU + 1e-6; a += 0.05) pts.push([mx + Math.cos(a) * r, sy + Math.sin(a) * r]);
    for (let y = sy; y <= cy + h + pad; y += 8) pts.push([cx + w + pad, y]);
    return pts;
  }
  const TAPS = [ // [rayon, [[t, cellule], ...]]
    [34, [[12.45, 0], [13.0, 4]]], [34, [[12.7, 7], [13.22, 4]]], [24, [[12.92, 2], [13.42, 4]]],
  ];
  function tapPos(i, keys, t) {
    let x = cell(keys[0][1])[0] + AW / 2, y = cell(keys[0][1])[1] + AH * 0.62;
    for (let k = 1; k < keys.length; k++) { const [tx, ty] = [cell(keys[k][1])[0] + AW / 2 + (i - 1) * 46, cell(keys[k][1])[1] + AH * 0.62 + (i === 2 ? 40 : 0)]; const p = spr(t - keys[k][0] + 0.32, 'def'); x = lerp(x, tx, p); y = lerp(y, ty, p); }
    return [x, y];
  }
  function arches(g, t) {
    const tl = t - 11.25;
    // la carte reste derrière, figée et assombrie
    World.draw(g, 10.98);
    g.fillStyle = `rgba(16,21,43,${0.35 * easeO(clamp(tl / 0.5))})`; g.fillRect(0, 0, W, H);
    const rise = spr(tl, 'heavy'), wy = (1 - rise) * H;
    // zoom-portail vers le Sahara
    const zp = inv(14.15, 15.0, t), ze = zp * zp * (3 - 2 * zp);
    const Z = Math.exp(lerp(0, Math.log(9.5), Math.pow(ze, 1.6)));
    const [c4x, c4y] = cell(4), A4 = [c4x + AW / 2, c4y + AH * 0.56];
    const tgt = [lerp(A4[0], W / 2, ze), lerp(A4[1], H / 2, ze)];
    g.save();
    g.translate(0, wy);
    g.translate(tgt[0], tgt[1]); g.scale(Z, Z); g.translate(-A4[0], -A4[1]);
    const fns = PAINT(), chosen = inv(13.45, 13.8, t);
    for (let i = 0; i < 9; i++) {
      const [cx, cy] = cell(i);
      const tap = TAPS.reduce((m, [, keys]) => Math.max(m, ...keys.filter((k) => k[1] === i).map((k) => Math.max(0, 1 - Math.abs(t - k[0]) / 0.18))), 0);
      g.save(); archPath(g, cx, cy, AW, AH); g.clip();
      if (i === 4) {
        g.fillStyle = '#F3C98B'; g.fillRect(cx - 50, cy - 50, AW + 100, AH * 0.6); g.fillStyle = '#DE9A55'; g.fillRect(cx - 50, cy + AH * 0.55, AW + 100, AH); g.save(); const k = Math.min(1, Z * AW / 1080) / Z; g.translate(A4[0], A4[1]); g.scale(k, k); g.translate(-W / 2, -H / 2);
        const tl5 = t - 15, d = Paint.desert(g, tl5); drawDesertCar(g, tl5, d); Paint.desertFront(g, tl5, d.scroll, d.mood); g.restore();
      } else { g.save(); g.translate(cx, cy); const s = 1 - tap * 0.04; g.translate(AW / 2, AH / 2); g.scale(s, s); g.translate(-AW / 2, -AH / 2); fns[i](g, AW, AH, t + i); g.restore(); }
      if (i !== 4 && chosen > 0) { g.fillStyle = `rgba(20,16,30,${0.45 * chosen})`; g.fillRect(cx, cy, AW, AH); }
      // volets bleus qui s'ouvrent
      const op = clamp(spr(t - 11.62 - i * 0.075, 'play'), 0, 1.2);
      if (op < 1) {
        const sw = (AW / 2) * (1 - clamp(op));
        [[cx, 1], [cx + AW - sw, -1]].forEach(([sx]) => { g.fillStyle = '#2366AE'; g.fillRect(sx, cy, sw, AH); g.fillStyle = 'rgba(0,0,0,0.18)'; for (let y = cy + 70; y < cy + AH; y += 18) g.fillRect(sx, y, sw, 5); });
      }
      // ombre de l'embrasure
      g.lineWidth = 34; g.strokeStyle = 'rgba(60,45,30,0.22)'; archPath(g, cx - 4, cy - 4, AW + 8, AH + 8); g.stroke();
      g.restore();
    }
    g.drawImage(WALL, 0, 0);
    // étiquettes sous les arches
    g.font = F.ui(21, 600); g.letterSpacing = '4px'; g.textAlign = 'center';
    for (let i = 0; i < 9; i++) { const [cx, cy] = cell(i); const a = clamp(spr(t - 11.8 - i * 0.075)) * (i === 4 ? 1 : 1 - 0.75 * chosen); g.fillStyle = i === 4 ? mixc('#4A4034', '#B9761F', chosen) : `rgba(74,64,52,${a})`; if (i === 4) g.globalAlpha = a; g.fillText(NAMES[i], cx + AW / 2, cy + AH + 46); g.globalAlpha = 1; }
    g.letterSpacing = '0px'; g.textAlign = 'left';
    // la Ligne : attend au carrefour, puis entoure l'arche choisie
    const sh = easeIO(inv(13.45, 14.15, t));
    if (!selPath) { const [cx, cy] = cell(4); const out = archOutline(cx, cy, AW, AH, 16); selPath = new Route(catmull([J, [J[0] + 60, J[1] - 30], [cx - 60, cy + AH + 50], out[0]], 4).concat(out)); }
    const lp = selPath.slice(0, Math.max(0.01, sh * selPath.total), (x, y) => [x, y]);
    const jy = J[1] - wy * 0; void jy;
    drawTheLine(g, lp.length > 1 ? lp : [J, [J[0] + 0.1, J[1]]], 12, { head: sh < 0.999 });
    g.restore();
    // titre
    g.save(); g.shadowColor = 'rgba(255,255,255,0.6)'; g.shadowBlur = 10;
    slotText(g, 'Pick a door.', W / 2, 350 + wy, F.serif(132), 132, C.ink, t - 11.7, { out: 2.35, preset: 'heavy' });
    g.restore();
    // trois doigts (une famille) qui choisissent
    if (t < 14.1) TAPS.forEach(([r, keys], i) => {
      const a = clamp(inv(keys[0][0] - 0.25, keys[0][0], t)) * (1 - inv(13.7, 14.0, t)); if (a <= 0) return;
      const [x, y] = tapPos(i, keys, t);
      const press = keys.reduce((m, k) => Math.max(m, Math.max(0, 1 - Math.abs(t - k[0]) / 0.12)), 0);
      g.save(); g.globalAlpha = a;
      keys.forEach((k) => { const rt = t - k[0]; if (rt > 0 && rt < 0.6) { g.strokeStyle = `rgba(255,255,255,${0.8 * (1 - rt / 0.6)})`; g.lineWidth = 4; g.beginPath(); g.arc(x, y, r + rt * 140, 0, TAU); g.stroke(); } });
      g.fillStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.arc(x + 4, y + 8, r * (1 - press * 0.15), 0, TAU); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.92)'; g.beginPath(); g.arc(x, y, r * (1 - press * 0.15), 0, TAU); g.fill();
      g.restore();
    });
  }

  // ================= 5. DÉSERT =================
  const carX = (tl) => 440 + easeI(inv(4.9, 5.75, tl)) * 1000;
  function drawDesertCar(g, tl, d) {
    const L = d.L, x = carX(tl), s = d.scroll;
    const yr = Paint.dh(L, x - 128 + s * L.sp), yf = Paint.dh(L, x + 130 + s * L.sp);
    const ang = Math.atan2(yf - yr, 258), y = (yr + yf) / 2;
    // la Ligne = la trace
    const pts = []; for (let px = -20; px <= x - 128; px += 6) pts.push([px, Paint.dh(L, px + s * L.sp) + 3]);
    pts.push([x - 128, yr + 2]);
    drawTheLine(g, pts, 12, { head: false, shadow: false });
    // poussière + souvenirs
    dust(g, tl, d);
    const wave = inv(1.2, 1.5, tl) * (1 - inv(2.6, 2.9, tl));
    Paint.car4x4(g, x, y + 2, ang, tl, 1, wave);
  }
  function dust(g, tl, d) {
    const L = d.L;
    for (let i = 0; i < 70; i++) {
      const tb = 0.15 + i * 0.075; const a = tl - tb; if (a <= 0 || a > 3.6) continue;
      const xb = carX(tb) - 150, sb = tb * Paint.SPEED;
      const X = xb - a * 230, Yb = Paint.dh(L, xb + sb * L.sp);
      const isMem = i % 3 === 1 && tb > 0.9 && tb < 4.8;
      const flip = isMem ? clamp((a - 0.25) / 0.35) : 0;
      if (flip <= 0) {
        if (a > 1.1) continue;
        const r = 14 + a * 70, al = 0.42 * (1 - a / 1.1);
        g.fillStyle = `rgba(236,196,140,${al})`; g.beginPath(); g.arc(X - a * 30, Yb - 10 - a * 60, r, 0, TAU); g.fill();
      } else {
        const k = Math.floor(i / 3) % 9, up = Math.pow(a, 1.2) * (280 + (i % 4) * 40), sz = lerp(50, 120 + (i % 5) * 14, easeO(clamp(a / 1.4)));
        const hh = (Math.sin(i * 12.9898) * 43758.5453) % 1, h1 = Math.abs(hh); const px = xb + 40 - a * (40 + h1 * 260) + Math.sin(a * 1.6 + i) * 30, py = Yb - 60 - up;
        if (py < -200) continue;
        g.save(); g.translate(px, py); g.rotate(Math.sin(i * 1.7) * 0.25 + Math.sin(a * 2 + i) * 0.06);
        g.scale(Math.cos(Math.PI * (1 - flip)) * -1 || 0.01, 1);
        const fw = sz, fh = sz * 1.18;
        g.fillStyle = 'rgba(60,30,10,0.25)'; g.fillRect(-fw / 2 + 5, -fh / 2 + 7, fw, fh);
        g.fillStyle = flip < 0.5 ? '#E9C48C' : '#FBF8F1'; g.fillRect(-fw / 2, -fh / 2, fw, fh);
        if (flip >= 0.5) g.drawImage(Paint.THUMBS[k], -fw / 2 + fw * 0.07, -fh / 2 + fw * 0.07, fw * 0.86, fw * 0.86);
        g.restore();
      }
    }
  }
  function desertShot(g, t) {
    const tl = t - 15;
    const whip = easeI(inv(20.55, 21.0, t)) * 1500;
    g.fillStyle = '#E58A5A'; g.fillRect(0, 0, W, H);
    g.save(); g.translate(0, whip);
    const d = Paint.desert(g, tl);
    drawDesertCar(g, tl, d);
    Paint.desertFront(g, tl, d.scroll, d.mood);
    g.restore();
    if (whip > 0) { const gg = g.createLinearGradient(0, 0, 0, whip); gg.addColorStop(0, '#5A2E4A'); gg.addColorStop(1, '#E58A5A'); g.fillStyle = gg; g.fillRect(0, 0, W, whip); }
    const ink = '#3A2414';
    g.save(); g.shadowColor = 'rgba(255,240,210,0.5)'; g.shadowBlur = 12;
    slotText(g, 'The dust settles.', W / 2, 430 + whip, F.serif(110), 110, ink, tl - 1.85, { out: 3.5, preset: 'heavy' });
    slotText(g, "The memories don't.", W / 2, 560 + whip, F.serifI(122), 122, ink, tl - 3.35, { out: 2.0, preset: 'heavy' });
    g.restore();
    // la ligne tombe du ciel pendant le panoramique
    const fall = inv(20.6, 21.0, t);
    if (fall > 0) drawTheLine(g, [[TEA.x, -40], [TEA.x, lerp(-40, 1500, easeI(fall))]], 12, { shadow: false });
  }

  // ================= 6. THÉ =================
  const TEA = { x: 650, base: 1700, top: 1190, hwTop: 128, hwBot: 104 };
  const EMB = []; (function () { const r = rng(5); for (let i = 0; i < 60; i++) EMB.push([r(), r(), r()]); })();
  function skyTall(g, oy, starA) {
    // ciel continu de la nuit (y=-1900) au couchant (y=1400), décalé de oy
    const gr = g.createLinearGradient(0, -1900 + oy, 0, 1420 + oy);
    gr.addColorStop(0, '#0B1028'); gr.addColorStop(0.35, '#1A1D45'); gr.addColorStop(0.6, '#4B2A55'); gr.addColorStop(0.8, '#B5503F'); gr.addColorStop(0.93, '#EE8F4E'); gr.addColorStop(1, '#F7B467');
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
    if (starA > 0) stars(g, oy, starA, 0);
  }
  const STARS = []; (function () { const r = rng(12); for (let i = 0; i < 620; i++) { const band = r() < 0.45; let x = r() * W, y = r() * 2600 - 1900; if (band) { const u = r(); x = u * W; y = -1600 + u * 1500 + (r() - 0.5) * 380 * r(); } STARS.push([x, y, 0.5 + r() * r() * 2.4, r() * TAU, band]); } })();
  function stars(g, oy, a, tt) {
    // voie lactée
    g.save(); g.globalAlpha = a;
    for (let k = 0; k < 6; k++) { const u = k / 5, x = u * W, y = -1600 + u * 1500 + oy; const gr = g.createRadialGradient(x, y, 0, x, y, 340); gr.addColorStop(0, 'rgba(180,170,230,0.10)'); gr.addColorStop(1, 'rgba(180,170,230,0)'); g.fillStyle = gr; g.fillRect(x - 340, y - 340, 680, 680); }
    for (const [x, y, s, ph] of STARS) { const Y = y + oy; if (Y < -10 || Y > H + 10) continue; const tw = 0.55 + 0.45 * Math.sin(tt * 3 + ph * 7); g.fillStyle = `rgba(255,248,235,${(0.35 + 0.65 * tw) * Math.min(1, s / 1.4)})`; g.beginPath(); g.arc(x, Y, s, 0, TAU); g.fill(); }
    g.restore();
  }
  function teapot(g, tipX, tipY, tilt) {
    g.save(); g.translate(tipX, tipY); g.rotate(tilt);
    const mg = g.createLinearGradient(80, -260, 300, -20); mg.addColorStop(0, '#F3F1EC'); mg.addColorStop(0.4, '#A9ADB3'); mg.addColorStop(0.7, '#E2E3E5'); mg.addColorStop(1, '#6F747B');
    g.fillStyle = mg; g.strokeStyle = 'rgba(40,40,50,0.35)'; g.lineWidth = 2;
    // bec
    g.beginPath(); g.moveTo(-4, -6); g.quadraticCurveTo(40, -40, 70, -110); g.lineTo(120, -130); g.quadraticCurveTo(80, -60, 10, 8); g.closePath(); g.fill(); g.stroke();
    // corps
    g.beginPath(); g.moveTo(100, -60); g.bezierCurveTo(60, -120, 90, -230, 190, -240); g.bezierCurveTo(290, -230, 320, -120, 280, -60); g.closePath(); g.fill(); g.stroke();
    g.fillRect(150, -60, 80, 18);
    // couvercle
    g.beginPath(); g.moveTo(130, -236); g.quadraticCurveTo(190, -300, 250, -236); g.closePath(); g.fill(); g.stroke();
    g.beginPath(); g.arc(190, -300, 12, 0, TAU); g.fill();
    // anse
    g.strokeStyle = '#3B3D44'; g.lineWidth = 14; g.beginPath(); g.moveTo(288, -200); g.bezierCurveTo(370, -200, 370, -90, 284, -90); g.stroke();
    g.fillStyle = 'rgba(255,255,255,0.55)'; g.beginPath(); g.ellipse(150, -170, 14, 46, 0.3, 0, TAU); g.fill();
    g.restore();
  }
  function glassShape(g, y0, y1) { const { x, base, top, hwTop, hwBot } = TEA; const hw = (y) => lerp(hwBot, hwTop, (base - y) / (base - top)); g.beginPath(); g.moveTo(x - hw(y0), y0); g.lineTo(x + hw(y0), y0); g.lineTo(x + hw(y1), y1); g.lineTo(x - hw(y1), y1); g.closePath(); }
  function teaShot(g, t) {
    const tl = t - 21;
    const enter = -(1 - easeO(inv(21.0, 21.5, t))) * 1500;
    const tilt = easeIO(inv(24.6, 26.25, t)) * 1900;
    const oy = enter + tilt;
    skyTall(g, oy, clamp(inv(24.6, 26.0, t)));
    g.save(); g.translate(0, oy);
    // soleil sur l'horizon + dunes + tentes
    const sg = g.createRadialGradient(540, 1420, 30, 540, 1420, 700); sg.addColorStop(0, 'rgba(255,214,150,0.85)'); sg.addColorStop(1, 'rgba(255,170,100,0)'); g.fillStyle = sg; g.fillRect(0, 700, W, 1300);
    g.fillStyle = '#5A2B2E'; g.beginPath(); g.moveTo(0, 1460); for (let x = 0; x <= W; x += 20) g.lineTo(x, 1420 + Math.sin(x / 210 + 1) * 40 + Math.sin(x / 90) * 10); g.lineTo(W, H + 200); g.lineTo(0, H + 200); g.fill();
    const tent = (x, y, w) => { g.fillStyle = '#2C1718'; g.beginPath(); g.moveTo(x - w / 2, y); g.lineTo(x - w * 0.36, y - w * 0.32); g.quadraticCurveTo(x, y - w * 0.42, x + w * 0.36, y - w * 0.32); g.lineTo(x + w / 2, y); g.fill();
      const lg = g.createRadialGradient(x, y - w * 0.1, 0, x, y - w * 0.1, w * 0.4); lg.addColorStop(0, 'rgba(255,190,110,0.9)'); lg.addColorStop(1, 'rgba(255,150,70,0)'); g.fillStyle = lg; g.fillRect(x - w * 0.4, y - w * 0.5, w * 0.8, w * 0.5);
      g.fillStyle = '#FFC27A'; g.fillRect(x - w * 0.06, y - w * 0.18, w * 0.12, w * 0.18); };
    tent(190, 1480, 300); tent(930, 1470, 240);
    g.fillStyle = '#3A1D1F'; g.beginPath(); g.moveTo(0, 1560); for (let x = 0; x <= W; x += 20) g.lineTo(x, 1540 + Math.sin(x / 300 + 2) * 30); g.lineTo(W, H + 1700); g.lineTo(0, H + 1700); g.fill();
    // feu + braises
    const fx = 330, fy = 1590, fl = 0.85 + 0.15 * Math.sin(tl * 17) * Math.sin(tl * 5.3);
    const fg = g.createRadialGradient(fx, fy, 0, fx, fy, 260 * fl); fg.addColorStop(0, 'rgba(255,200,110,0.85)'); fg.addColorStop(0.3, 'rgba(255,130,50,0.35)'); fg.addColorStop(1, 'rgba(255,100,40,0)'); g.fillStyle = fg; g.fillRect(fx - 280, fy - 280, 560, 560);
    for (const [a, b, c] of EMB) { const life = (tl * (0.35 + c * 0.4) + a) % 1; const ex = fx + (b - 0.5) * 120 + Math.sin(life * 9 + c * 6) * 30, ey = fy - life * 520; g.fillStyle = `rgba(255,${170 + c * 60},90,${(1 - life) * 0.9})`; g.beginPath(); g.arc(ex, ey, 2 + c * 2.5, 0, TAU); g.fill(); }
    // plateau en laiton
    const tg = g.createLinearGradient(0, 1680, 0, 1900); tg.addColorStop(0, '#E8C26A'); tg.addColorStop(1, '#7E5A1E');
    g.fillStyle = 'rgba(30,10,5,0.5)'; g.beginPath(); g.ellipse(540, 1800, 580, 150, 0, 0, TAU); g.fill();
    g.fillStyle = tg; g.beginPath(); g.ellipse(540, 1780, 560, 135, 0, 0, TAU); g.fill();
    g.strokeStyle = 'rgba(255,235,170,0.6)'; g.lineWidth = 4; g.beginPath(); g.ellipse(540, 1780, 520, 118, 0, 0, TAU); g.stroke();
    g.strokeStyle = 'rgba(120,80,20,0.5)'; g.lineWidth = 2; for (let k = 0; k < 12; k++) { g.beginPath(); g.ellipse(540, 1780, 120 + k * 30, 30 + k * 7, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); }
    // verre de thé
    const { x, base, top } = TEA;
    const fill = easeO(inv(21.55, 23.9, t));
    const level = lerp(base - 8, top + 95, fill), slosh = Math.sin(tl * 7) * 6 * (1 - inv(23.9, 25.0, t));
    g.fillStyle = 'rgba(40,10,5,0.45)'; g.beginPath(); g.ellipse(x + 30, base + 6, 140, 26, 0, 0, TAU); g.fill();
    g.save(); glassShape(g, base, top); g.fillStyle = 'rgba(255,240,220,0.08)'; g.fill(); g.clip();
    if (fill > 0) {
      const lq = g.createLinearGradient(0, level, 0, base); lq.addColorStop(0, '#D0692A'); lq.addColorStop(0.5, '#A5401A'); lq.addColorStop(1, '#6E220C');
      g.fillStyle = lq; g.beginPath(); g.moveTo(x - 200, base); for (let xx = x - 200; xx <= x + 200; xx += 10) g.lineTo(xx, level + Math.sin(xx / 30 + tl * 6) * 3 + slosh * (xx - x) / 130); g.lineTo(x + 200, base); g.fill();
      const fo = Math.min(30, fill * 40);
      g.fillStyle = '#EED3A6'; g.beginPath(); for (let xx = x - 200; xx <= x + 200; xx += 10) { const yy = level + Math.sin(xx / 30 + tl * 6) * 3 + slosh * (xx - x) / 130; xx === x - 200 ? g.moveTo(xx, yy - fo * 0.2) : g.lineTo(xx, yy - fo * 0.2); } for (let xx = x + 200; xx >= x - 200; xx -= 10) g.lineTo(xx, level + fo + Math.sin(xx / 30 + tl * 6) * 3 + slosh * (xx - x) / 130); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.35)'; for (let k = 0; k < 14; k++) { g.beginPath(); g.arc(x - 110 + k * 17, level + 6 + (k % 3) * 6, 3 + (k % 2) * 2, 0, TAU); g.fill(); }
      if (fill > 0.6) { const a = inv(0.6, 0.9, fill); g.globalAlpha = a; [[x - 50, -0.5], [x + 40, 0.6], [x - 5, 0.1]].forEach(([mx, r], k) => { g.fillStyle = k === 2 ? '#7FB24A' : '#5E9A3A'; g.beginPath(); g.ellipse(mx, level - 6 + Math.sin(tl * 3 + k) * 3, 34, 13, r, 0, TAU); g.fill(); g.strokeStyle = 'rgba(30,60,20,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(mx - 28 * Math.cos(r), level - 6 - 28 * Math.sin(r)); g.lineTo(mx + 28 * Math.cos(r), level - 6 + 28 * Math.sin(r)); g.stroke(); });
        g.fillStyle = '#F6EAD2'; [[x + 80, 4], [x - 90, 10], [x + 10, 16], [x + 60, 20], [x - 30, 2]].forEach(([px, dy]) => { g.beginPath(); g.ellipse(px, level + dy, 9, 5, 0.4, 0, TAU); g.fill(); }); g.globalAlpha = 1; }
    }
    g.restore();
    // verre : reflets, liseré doré
    g.save(); glassShape(g, base, top); g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 3; g.stroke(); g.restore();
    g.fillStyle = 'rgba(255,255,255,0.28)'; g.beginPath(); g.moveTo(x - 110, top + 20); g.lineTo(x - 88, top + 20); g.lineTo(x - 72, base - 30); g.lineTo(x - 88, base - 30); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(x + 70, top + 30, 10, base - top - 70);
    g.strokeStyle = '#D8B25A'; g.lineWidth = 5; g.beginPath(); g.moveTo(x - 126, top + 45); g.lineTo(x + 126, top + 45); g.stroke();
    g.fillStyle = '#D8B25A'; for (let k = 0; k < 11; k++) { g.beginPath(); g.arc(x - 115 + k * 23, top + 62, 4, 0, TAU); g.fill(); }
    g.strokeStyle = 'rgba(255,255,255,0.6)'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, top, TEA.hwTop, 14, 0, 0, TAU); g.stroke();
    // théière : descend, verse de haut, repart
    const tipY = 0.0 + lerp(-60, 400, easeO(inv(21.15, 21.8, t))) - easeIO(inv(22.5, 23.3, t)) * 260 - easeI(inv(24.05, 24.6, t)) * 700;
    const tiltP = -0.45 + 0.35 * easeIO(inv(23.85, 24.2, t));
    // filet de thé = la Ligne
    const pourOn = t < 23.95, tail = easeI(inv(23.95, 24.3, t));
    if (t < 24.3) {
      const y0 = lerp(tipY + 6, level, tail), y1 = level;
      const pts = []; for (let y = y0; y <= y1; y += 14) pts.push([x - 2 + Math.sin(y * 0.02 + tl * 10) * 2.5, y]);
      pts.push([x - 2, y1]);
      if (pts.length > 1) drawTheLine(g, pts, 12, { shadow: false, head: pourOn });
      if (pourOn && fill > 0) { for (let k = 0; k < 8; k++) { const a = (tl * 3 + k / 8) % 1; g.fillStyle = `rgba(255,220,170,${0.6 * (1 - a)})`; g.beginPath(); g.arc(x - 2 + Math.sin(k * 2.3) * 40 * a, level - 30 * Math.sin(a * Math.PI) - 4, 4 * (1 - a) + 1, 0, TAU); g.fill(); } }
    }
    if (tipY > -400) teapot(g, x + 4, tipY, tiltP);
    // vapeur : la Ligne repart vers le ciel
    const st = inv(24.15, 26.25, t);
    if (st > 0) {
      for (let k = 0; k < 3; k++) { const pts = []; for (let i = 0; i <= 30; i++) { const u = i / 30, y = level - 10 - u * 260 * clamp(st * 3); pts.push([x - 50 + k * 50 + Math.sin(u * 8 + tl * 2 + k) * 18 * u, y]); } g.globalAlpha = 0.35 * (1 - inv(0.6, 1, st)); strokePts(g, pts, 5, 'rgba(255,245,235,0.8)'); g.globalAlpha = 1; }
      const headY = level - 10 - easeIO(st) * (level - 10 + 1900 - 800 + 1e-3) * 1.0;
      const pts = []; const yEnd = Math.max(headY, -1100);
      for (let y = level - 10; y >= yEnd; y -= 12) { const u = (level - y) / 400; pts.push([steamX(y, level, tl), y]); void u; }
      drawTheLine(g, pts, 11, { shadow: false });
    }
    g.restore();
    // texte
    g.save(); g.shadowColor = 'rgba(40,10,20,0.45)'; g.shadowBlur = 18;
    const ty = oy;
    slotText(g, 'Poured by', 70, 640 + ty, F.serif(100), 100, C.chaux, tl - 1.35, { align: 'left', out: 2.6, preset: 'heavy' });
    slotText(g, 'people who', 70, 750 + ty, F.serif(100), 100, C.chaux, tl - 1.5, { align: 'left', out: 2.5, preset: 'heavy' });
    slotText(g, 'call this home.', 70, 870 + ty, F.serifI(110), 110, C.chaux, tl - 1.65, { align: 'left', out: 2.4, preset: 'heavy' });
    g.restore();
  }
  const steamX = (y, level, tl) => TEA.x - 2 + Math.sin((level - y) * 0.009 - tl * 1.2) * Math.min(60, (level - y) * 0.12);
  // position écran de la tête de vapeur à la fin du plan thé (pour la raccorder à la nuit)
  function steamHeadAtEnd() { const level = lerp(TEA.base - 8, TEA.top + 95, 1); const y = -1100; return [steamX(y, level, 5.25), y + 1900]; }

  // ================= 7. NUIT : constellation + mosaïque =================
  // la constellation est une arche djerbienne (rime avec l'arche-signature du logo) ; la mosaïque s'y loge
  const AC = [540, 980], AR = 460, ABOT = 1480;
  const CROUTE = (() => {
    const p = [[860, 860], [AC[0] + AR, AC[1] + 30], [AC[0] + AR, ABOT - 40], [AC[0] + AR, ABOT], [AC[0] + AR - 40, ABOT], [AC[0], ABOT],
      [AC[0] - AR + 40, ABOT], [AC[0] - AR, ABOT], [AC[0] - AR, ABOT - 40], [AC[0] - AR, AC[1]]];
    for (let k = 1; k <= 12; k++) { const a = Math.PI + k * Math.PI / 12; p.push([AC[0] + AR * Math.cos(a), AC[1] + AR * Math.sin(a)]); }
    return p;
  })();
  const CONST = [[AC[0] + AR, ABOT], [AC[0], ABOT], [AC[0] - AR, ABOT], [AC[0] - AR, AC[1]], [AC[0] - AR * 0.707, AC[1] - AR * 0.707], [AC[0], AC[1] - AR], [AC[0] + AR * 0.707, AC[1] - AR * 0.707], [AC[0] + AR, AC[1]]];
  let MOS = null, MOSC = null; const MC = [540, 960], MR = 330;
  function buildMosaic() {
    const polys = []; const R1 = MR, r1 = MR * 0.7654, R2 = MR * 1.28;
    const P = (r, a) => [MC[0] + Math.cos(a) * r, MC[1] + Math.sin(a) * r];
    const oct = []; for (let k = 0; k < 8; k++) oct.push(P(r1, (k + 0.5) * TAU / 8 - Math.PI / 2));
    polys.push(oct);
    for (let k = 0; k < 8; k++) { const a = k * TAU / 8 - Math.PI / 2; polys.push([P(R1, a), P(r1, a + TAU / 16), P(r1, a - TAU / 16)]); }
    for (let k = 0; k < 8; k++) { const a = k * TAU / 8 - Math.PI / 2; polys.push([P(R1, a), P(R2, a + TAU / 16), P(R1, a + TAU / 8), P(r1, a + TAU / 16)]); }
    MOS = polys.map((p, i) => ({ p, c: [p.reduce((s, q) => s + q[0], 0) / p.length, p.reduce((s, q) => s + q[1], 0) / p.length], img: i === 0 ? 4 : (i * 5) % 9, order: i === 0 ? 16 : i - 1 }));
    // version figée pour la bulle de message
    MOSC = offscreen(W, H); const x = MOSC.getContext('2d'); MOS.forEach((m) => tile(x, m, 1, 0));
  }
  function tile(g, m, s, glow) {
    g.save(); g.translate(m.c[0], m.c[1]); g.scale(s, s); g.translate(-m.c[0], -m.c[1]);
    poly(g, m.p); g.save(); g.clip();
    const xs = m.p.map((q) => q[0]), ys = m.p.map((q) => q[1]); const x0 = Math.min(...xs), y0 = Math.min(...ys), sz = Math.max(Math.max(...xs) - x0, Math.max(...ys) - y0);
    g.drawImage(Paint.THUMBS[m.img], x0, y0, sz, sz);
    if (glow > 0) { g.fillStyle = `rgba(255,230,180,${glow})`; g.fillRect(x0, y0, sz, sz); }
    g.restore();
    g.lineJoin = 'round'; g.lineWidth = 7; g.strokeStyle = '#F4EFE6'; g.stroke();
    g.restore();
  }
  let constRoute = null, hookLen = null;
  function nightShot(g, t) {
    const tl = t - 26.25;
    skyTall(g, 1900, 1);
    const [hx, hy] = steamHeadAtEnd();
    if (!constRoute) constRoute = new Route(catmull([[hx, hy], ...CROUTE], 3));
    // reste de la vapeur sous la tête
    const level = lerp(TEA.base - 8, TEA.top + 95, 1), tail = []; for (let y = level - 10; y >= -1100; y -= 12) tail.push([steamX(y, level, 5.25), y + 1900]);
    // la ligne ne se coupe pas : elle se rétracte vers le haut et rentre dans l'arche
    const fadeC = (1 - 0.65 * inv(28.4, 29.6, t)) * (1 - easeIO(inv(30.5, 31.35, t)));
    const cut = lerp(H + 40, hy - 4, easeIO(inv(26.45, 27.55, t)));
    const tailV = tail.filter((q) => q[1] < cut); if (tailV.length < tail.length && tailV.length) tailV.unshift([steamX(cut - 1900, level, 5.25), cut]);
    g.save(); g.globalAlpha = fadeC; drawTheLine(g, tailV, 11, { head: false, shadow: false }); g.restore();
    if (hookLen == null) { let bd = 1e9; const [ex, ey] = CROUTE[1]; for (let k = 0; k < constRoute.p.length; k++) { const d = Math.hypot(constRoute.p[k][0] - ex, constRoute.p[k][1] - ey); if (d < bd) { bd = d; hookLen = constRoute.L[k]; } } }
    const cp = easeIO(inv(26.3, 28.4, t)), cs = cp * constRoute.total, cs0 = hookLen * easeIO(inv(27.35, 28.15, t));
    g.save(); g.globalAlpha = fadeC; drawTheLine(g, constRoute.slice(cs0, Math.max(cs0 + 1, cs), (x, y) => [x, y]), 6, { shadow: false, head: cp < 0.999 }); g.restore();
    // étoiles de la constellation
    CONST.forEach(([x, y], i) => {
      let sAt = 0, bd = 1e9; for (let k = 0; k < constRoute.p.length; k++) { const d = Math.hypot(constRoute.p[k][0] - x, constRoute.p[k][1] - y); if (d < bd) { bd = d; sAt = constRoute.L[k]; } }
      const lit = cs >= sAt ? spr((cs - sAt) / 220, 'play') : 0;
      if (lit <= 0) { g.fillStyle = 'rgba(255,248,235,0.5)'; g.beginPath(); g.arc(x, y, 3, 0, TAU); g.fill(); return; }
      const r = 8 * lit; glowHead(g, x, y, 46 * lit, 0.9 * fadeC);
      g.save(); g.globalAlpha = fadeC; g.fillStyle = '#FFF6E2'; g.beginPath(); g.moveTo(x, y - r * 3); g.lineTo(x + r * 0.35, y); g.lineTo(x, y + r * 3); g.lineTo(x - r * 0.35, y); g.fill(); g.beginPath(); g.moveTo(x - r * 3, y); g.lineTo(x, y + r * 0.35); g.lineTo(x + r * 3, y); g.lineTo(x, y - r * 0.35); g.fill(); g.restore();
    });
    // souvenirs : étoiles filantes qui deviennent une mosaïque
    const shim = inv(30.55, 31.3, t);
    MOS.forEach((m) => {
      const tland = 28.55 + m.order * 0.105, tstart = tland - 0.5, p = inv(tstart, tland, t);
      if (p <= 0) return;
      if (p < 1) {
        const sx = W + 140 - m.order * 18, sy = -160 + m.order * 30; const pos = (u) => { const e = easeO(u); return [lerp(sx, m.c[0], e), lerp(sy, m.c[1], e) - Math.sin(e * Math.PI) * 60]; };
        const a = pos(p), b = pos(Math.max(0, p - 0.25));
        const gr = g.createLinearGradient(b[0], b[1], a[0], a[1]); gr.addColorStop(0, 'rgba(255,220,160,0)'); gr.addColorStop(1, 'rgba(255,236,200,0.95)');
        g.strokeStyle = gr; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.moveTo(b[0], b[1]); g.lineTo(a[0], a[1]); g.stroke();
        glowHead(g, a[0], a[1], 26, 1);
        return;
      }
      const s = clamp(spr(t - tland, 'play'), 0, 1.25);
      const flash = Math.max(0, 1 - (t - tland) / 0.35) * 0.6;
      const sw = shim > 0 && shim < 1 ? Math.max(0, 1 - Math.abs((m.c[0] + m.c[1] * 0.6) / 1500 - (shim * 1.6 - 0.2)) * 6) * 0.35 : 0;
      tile(g, m, s, flash + sw);
    });
  }

  // ================= 8. « WE NEED TO DO THIS » =================
  function bubble(g, x, y, w, h, fill, tailRight) { rrect(g, x, y, w, h, 34); g.fillStyle = fill; g.fill(); }
  function shareShot(g, t) {
    const tl = t - 31.5;
    skyTall(g, 1900, 1 - 0.4 * inv(31.5, 32.2, t));
    g.fillStyle = `rgba(10,12,28,${0.35 * inv(31.5, 32.3, t) * (1 - inv(35.2, 35.95, t))})`; g.fillRect(0, 0, W, H);
    const up = easeI(inv(35.05, 35.5, t)) * -1300, fade = 1 - inv(35.1, 35.4, t);
    g.save(); g.translate(0, up); g.globalAlpha = fade;
    // la mosaïque devient une photo envoyée
    const p = clamp(spr(tl, 'def'), 0, 1.02);
    const size = lerp(MR * 2.6, 600, p), cx = lerp(540, 690, p), cy = lerp(960, 700, p), rad = lerp(size / 2, 44, p);
    g.save(); rrect(g, cx - size / 2, cy - size / 2, size, size, rad); g.clip();
    g.fillStyle = rgba('#1E2550', clamp(p * 1.2)); g.fillRect(cx - size / 2, cy - size / 2, size, size);
    const ms = lerp(1, 600 / (MR * 2.6), p); g.translate(cx, cy); g.scale(ms, ms); g.translate(-MC[0], -MC[1]); g.drawImage(MOSC, 0, 0); g.restore();
    // bulle envoyée
    const b1 = clamp(spr(tl - 0.9, 'play'), 0, 1.1);
    if (b1 > 0) { g.save(); g.translate(990, 1190); g.scale(b1, b1); g.translate(-990, -1190); g.font = F.ui(58, 500); const tw = g.measureText('We need to do this.').width; bubble(g, 990 - tw - 84, 1040, tw + 84, 140, C.saffron); g.fillStyle = '#21170A'; g.fillText('We need to do this.', 990 - tw - 42, 1130); g.restore(); }
    // en train d'écrire…
    const ty = inv(33.0, 33.15, t) * (1 - inv(33.95, 34.05, t));
    if (ty > 0) { g.save(); g.globalAlpha = fade * ty; bubble(g, 90, 1240, 180, 120, 'rgba(244,239,230,0.16)'); for (let k = 0; k < 3; k++) { const b = Math.max(0, Math.sin(tl * 9 - k * 0.9)); g.fillStyle = 'rgba(244,239,230,0.85)'; g.beginPath(); g.arc(140 + k * 40, 1300 - b * 10, 11, 0, TAU); g.fill(); } g.restore(); }
    // réponse
    const b2 = clamp(spr(t - 34.0, 'play'), 0, 1.1);
    let ul = null;
    if (b2 > 0) { g.save(); g.translate(90, 1380); g.scale(b2, b2); g.translate(-90, -1380); g.font = F.ui(58, 500); const s1 = 'When do we ', s2 = 'leave?'; const w1 = g.measureText(s1).width, w2 = g.measureText(s2).width;
      bubble(g, 90, 1240, w1 + w2 + 84, 140, 'rgba(244,239,230,0.16)'); g.fillStyle = C.chaux; g.fillText(s1, 132, 1330); g.fillText(s2, 132 + w1, 1330); g.restore(); ul = [132 + w1, 132 + w1 + w2, 1352]; }
    g.restore();
    // « leave » souligné par la Ligne, qui s'envole vers le logo
    if (ul) {
      const u = easeIO(inv(34.55, 34.95, t)), v = easeIO(inv(35.15, 35.95, t));
      const y = ul[2];
      const path = new Route(catmull([[ul[0], y], [ul[1], y], [ul[1] + 120, y - 80], [ul[1] + 40, y - 300], [LOGO.x0 - 40, LOGO.base - 40]], 3));
      const s1 = (ul[1] - ul[0]) * u, s2 = lerp(s1, path.total, v);
      const pts = path.slice(v > 0 ? path.total * easeI(v) * 0.92 : 0, Math.max(s1, s2), (a, b) => [a, b]);
      if (u > 0) drawTheLine(g, pts, 9, { shadow: false, head: true });
    }
  }

  // ================= 9. LOGO =================
  const LOGO = { k: 0.8, base: 1000 };
  LOGO.x0 = (W - window.GLYPHS.width * LOGO.k) / 2;
  let GP = null;
  function logoShot(g, t, under) {
    const dawn = easeIO(inv(36.3, 41.0, t));
    const gr = g.createLinearGradient(0, 0, 0, H);
    gr.addColorStop(0, mixc('#0B1028', '#1C2550', dawn)); gr.addColorStop(0.55, mixc('#1A1D45', '#6B5B8E', dawn)); gr.addColorStop(0.85, mixc('#3A2A55', '#E9A178', dawn)); gr.addColorStop(1, mixc('#4B2A55', '#F7C48C', dawn));
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
    stars(g, 0, 1 - dawn, t);
    logoGlyphs(g, t); logoRest(g, t);
  }
  function logoGlyphs(g, t) {
    if (!GP) GP = window.GLYPHS.glyphs.map((q) => ({ ...q, p: new Path2D(q.d) }));
    const { k, base, x0 } = LOGO;
    g.save(); g.translate(x0, base); g.scale(k, k);
    GP.forEach((q, i) => {
      const s0 = 35.75 + i * 0.2, sp = easeIO(inv(s0, s0 + 0.8, t));
      const f0 = 37.05 + i * 0.07, fp = easeO(inv(f0, f0 + 0.45, t));
      if (fp > 0) { g.save(); g.beginPath(); g.rect(-50, -260 + (1 - fp) * 300, 1200, 400); g.clip(); g.fillStyle = C.chaux; g.fill(q.p); g.restore(); }
      const so = 1 - inv(37.6, 38.2, t);
      if (sp > 0 && so > 0) { g.save(); g.globalAlpha = so; g.setLineDash([q.len * sp, q.len * 2]); g.lineWidth = 5 / k; g.strokeStyle = C.saffron; g.shadowColor = 'rgba(255,200,120,0.9)'; g.shadowBlur = 16; g.lineJoin = 'round'; g.lineCap = 'round'; g.stroke(q.p); g.restore(); }
    });
    g.restore();
  }
  function logoRest(g, t) {
    const { base } = LOGO;
    slotText(g, 'TRAVEL SERVICES', W / 2 + 6, base + 98, F.ui(34, 600), 34, 'rgba(244,239,230,0.92)', t - 37.75, { tracking: 14, preset: 'def' });
    slotText(g, 'Djerba · Tunisia', W / 2, base + 196, F.serifI(62), 62, C.chaux, t - 38.05, { preset: 'heavy' });
    // l'arche-signature tracée par la Ligne autour du logo
    const ap = easeIO(inv(38.4, 39.7, t));
    if (ap > 0) {
      if (!logoArch) logoArch = new Route(archOutline(70, 500, 940, 960, 0));
      const half = logoArch.total / 2, pa = logoArch.slice(half - half * ap, half + half * ap, (a, b) => [a, b]);
      drawTheLine(g, pa, 8, { shadow: false, head: false });
      const L1 = logoArch.at(half - half * ap), L2 = logoArch.at(half + half * ap);
      if (ap < 0.999) { glowHead(g, L1.x, L1.y, 32); glowHead(g, L2.x, L2.y, 32); }
    }
  }
  let logoArch = null;

  function init() { buildWall(); Paint.initThumbs(); buildMosaic(); const e = World.route.at(World.route.total); J = World.camAt(10.98).tf(e.x, e.y); }
  function draw(g, t, under) {
    if (t >= 11.25 && t < 15) arches(g, t);
    else if (t >= 15 && t < 21) desertShot(g, t);
    else if (t >= 21 && t < 26.25) teaShot(g, t);
    else if (t >= 26.25 && t < 31.5) nightShot(g, t);
    else if (t >= 31.5 && t < 36.0) { shareShot(g, t); logoGlyphs(g, t); }
    else if (t >= 36.0) logoShot(g, t, under);
  }
  return { init, draw };
})();
