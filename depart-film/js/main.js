// main.js — montage : chaque plan est une fonction pure de t.
const cv = document.getElementById('c'), g = cv.getContext('2d');
const DUR = 45;
window.DURATION = DUR;

function drawDoneText(g, t) {
  const D = World.DONE;
  g.save(); g.shadowColor = 'rgba(10,30,50,0.35)'; g.shadowBlur = 24;
  slotText(g, 'Done', D.x0, D.y, F.serif(D.size), D.size, C.chaux, t - 1.98, { align: 'left', preset: 'heavy', out: 1.45 });
  g.shadowColor = 'rgba(255,250,235,0.7)';
  slotText(g, "We'll draw the rest.", W / 2, 1640, F.serifI(108), 108, C.ink, t - 3.4, { out: 1.7, stagger: 0.07 });
  g.restore();
}

function draw(t) {
  t = ((t % DUR) + DUR) % DUR;
  g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = C.night; g.fillRect(0, 0, W, H);
  if (t < 3.2) {
    Lift.draw(g, t, () => { World.draw(g, Math.max(t, 1.85)); drawDoneText(g, t); });
  } else if (t < 11.25) {
    World.draw(g, t); drawDoneText(g, t);
  } else if (t < 41.0) {
    Scenes.draw(g, t);
  } else {
    Lift.draw(g, t, () => Scenes.draw(g, t));
  }
  finish(g, t, { grain: 0.07, vignette: t < 2 || t > 42.5 ? 0.45 : 0.3 });
}

window.READY = (async () => {
  await Promise.all([F.serif(40), F.serifI(40), F.ui(40, 600), F.ui(40, 500), F.logo(40)].map((f) => document.fonts.load(f)));
  g.font = F.serif(World.DONE.size); const dw = g.measureText('Done').width;
  World.init(dw);
  Scenes.init();
  return true;
})();
window.seek = (t) => { draw(t); return true; };
if (!navigator.webdriver) {
  window.READY.then(() => { const t0 = performance.now(); (function loop() { draw(((performance.now() - t0) / 1000) % DUR); requestAnimationFrame(loop); })(); });
}
