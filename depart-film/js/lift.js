// lift.js — portes d'ascenseur (ouverture du film et boucle de fin)
const Lift = (() => {
  const TOP = 330, SEAM = W / 2;
  // texture d'acier brossé, générée une fois
  const steel = offscreen(W, H - TOP);
  (function () {
    const x = steel.getContext('2d'), r = rng(31);
    const gr = x.createLinearGradient(0, 0, W, 0);
    gr.addColorStop(0, '#8F949B'); gr.addColorStop(0.25, '#B9BDC3'); gr.addColorStop(0.5, '#9EA3AA'); gr.addColorStop(0.75, '#C3C7CC'); gr.addColorStop(1, '#8C9198');
    x.fillStyle = gr; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 2600; i++) { const xx = r() * W, v = Math.floor(120 + r() * 110); x.fillStyle = `rgba(${v},${v + 2},${v + 6},${0.08 + r() * 0.12})`; x.fillRect(xx, 0, 1 + (r() > 0.8 ? 1 : 0), H); }
    const vg = x.createLinearGradient(0, 0, 0, H - TOP); vg.addColorStop(0, 'rgba(255,255,255,0.10)'); vg.addColorStop(0.5, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.25)');
    x.fillStyle = vg; x.fillRect(0, 0, W, H);
  })();

  // chiffres de l'afficheur : [temps, valeur, sens(+1 descend, -1 monte)]
  const FLOORS = [[-1, '3', 1], [0.5, '2', 1], [1.0, '1', 1], [1.5, 'G', 1], [43.35, '1', -1], [43.85, '2', -1], [44.35, '3', -1]];
  function indicator(g, t, glow) {
    const cx = W / 2, cy = 175;
    g.save();
    g.fillStyle = '#0B0C10'; rrect(g, cx - 160, cy - 78, 320, 156, 26); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 2; rrect(g, cx - 160, cy - 78, 320, 156, 26); g.stroke();
    // flèche
    const up = t > 41.5 && t < 44.75;
    const flip = t > 44.75 ? -1 + 2 * spr(t - 44.75, 'snappy') : up ? -1 : 1;
    g.save(); g.translate(cx - 82, cy); g.scale(1, flip);
    const pulse = 0.65 + 0.35 * Math.sin(t * 9);
    g.fillStyle = `rgba(242,169,59,${pulse})`; g.beginPath(); g.moveTo(-22, -12); g.lineTo(22, -12); g.lineTo(0, 16); g.closePath(); g.fill(); g.restore();
    // chiffre qui roule
    let i = 0; for (let k = 0; k < FLOORS.length; k++) if (t >= FLOORS[k][0]) i = k;
    const [t1, v1, dir] = FLOORS[i], v0 = i > 0 ? FLOORS[i - 1][1] : '3';
    const p = spr(t - t1, 'snappy');
    g.save(); g.beginPath(); g.rect(cx - 40, cy - 62, 150, 124); g.clip();
    g.font = F.ui(104, 600); g.textAlign = 'center'; g.textBaseline = 'middle';
    g.shadowColor = 'rgba(242,169,59,0.9)'; g.shadowBlur = 18 + glow * 30; g.fillStyle = mixc(C.saffron, '#FFF1D0', glow);
    g.fillText(v1, cx + 34, cy + 4 + (1 - p) * -120 * dir);
    if (p < 1) g.fillText(v0, cx + 34, cy + 4 + p * 120 * dir);
    g.restore(); g.restore();
  }
  // texte gravé sur les portes : deux jeux de lignes qui roulent l'un vers l'autre
  const START = [['Your only job today:', F.serif(98), 98, 870], ['come downstairs.', F.serifI(136), 136, 1030]];
  const END = [['See you', F.serif(120), 120, 880], ['downstairs.', F.serifI(150), 150, 1040]];
  function engraved(g, str, font, x, y) {
    g.font = font; g.textAlign = 'center';
    g.fillStyle = 'rgba(255,255,255,0.45)'; g.fillText(str, x, y + 2);
    g.fillStyle = 'rgba(28,30,36,0.86)'; g.fillText(str, x, y);
  }
  function doorText(g, t) {
    // roll : 0 = START visible, 1 = END visible
    let roll = 0;
    if (t > 30) roll = 1 - spr(t - 44.05, 'def');
    const lines = [0, 1];
    lines.forEach((k) => {
      const A = START[k], B = END[k];
      const y = A[3], h = 190, top = y - 150;
      g.save(); g.beginPath(); g.rect(0, top, W, h + 40); g.clip();
      const off = roll * 230;
      if (roll < 0.999) engraved(g, A[0], A[1], W / 2, A[3] + off);
      if (roll > 0.001) engraved(g, B[0], B[1], W / 2, B[3] + off - 230);
      g.restore();
    });
  }
  function doors(g, t, open, behind) {
    // open : 0 fermé -> 1 ouvert. Le décor derrière est dessiné par behind().
    if (open > 0.001 && behind) behind();
    const dx = open * (SEAM + 40);
    const half = (side) => {
      g.save();
      const x0 = side < 0 ? 0 : SEAM, ox = side * dx;
      g.beginPath(); g.rect(x0 + ox, TOP, SEAM, H - TOP); g.clip();
      g.translate(ox, 0);
      g.drawImage(steel, 0, TOP);
      // reflet qui glisse
      const sx = ((t * 120) % 1800) - 400;
      const rg = g.createLinearGradient(sx, 0, sx + 420, 300); rg.addColorStop(0, 'rgba(255,255,255,0)'); rg.addColorStop(0.5, 'rgba(255,255,255,0.13)'); rg.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = rg; g.fillRect(0, TOP, W, H);
      doorText(g, t);
      // joint central
      const e = side < 0 ? SEAM - 6 : SEAM; g.fillStyle = 'rgba(20,22,26,0.7)'; g.fillRect(e, TOP, 6, H);
      g.restore();
      // ombre portée de la porte sur le décor quand elle s'ouvre
      if (open > 0.01) { const ex = side < 0 ? SEAM - dx : SEAM + dx; const sg = g.createLinearGradient(ex, 0, ex - side * 90, 0); sg.addColorStop(0, 'rgba(0,0,0,0.45)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sg; g.fillRect(Math.min(ex, ex - side * 90), TOP, 90, H); }
    };
    half(-1); half(1);
    // linteau
    g.fillStyle = '#1B1D22'; g.fillRect(0, 0, W, TOP);
    const lg = g.createLinearGradient(0, TOP - 30, 0, TOP); lg.addColorStop(0, 'rgba(0,0,0,0)'); lg.addColorStop(1, 'rgba(0,0,0,0.5)'); g.fillStyle = lg; g.fillRect(0, TOP - 30, W, 30);
    g.fillStyle = '#2A2D33'; g.fillRect(0, TOP - 6, W, 6);
  }
  // scène complète : push caméra au moment de l'ouverture
  function draw(g, t, behind) {
    const ding = Math.max(0, 1 - Math.abs(t - 1.55) / 0.35) + (t > 30 ? Math.max(0, 1 - Math.abs(t - 41.95) / 0.35) : 0);
    let open, push;
    if (t < 30) { open = spr(t - 1.88, 'heavy'); push = easeIO(inv(1.9, 3.0, t)); }
    else { open = 1 - spr(t - 42.05, 'heavy'); push = 1 - easeIO(inv(41.3, 42.5, t)); }
    open = clamp(open, 0, 1.05);
    const k = 1 + push * 1.25;
    g.save(); g.translate(W / 2, 1050); g.scale(k, k); g.translate(-W / 2, -1050);
    doors(g, t, open, behind ? () => { g.save(); g.translate(W / 2, 1050); g.scale(1 / k, 1 / k); g.translate(-W / 2, -1050); behind(); g.restore(); } : null);
    indicator(g, t, ding);
    g.restore();
  }
  return { draw };
})();
