// lib/motion.js — mouvements « purs » : chaque valeur est une fonction du temps t (secondes).
// Script classique (pas de module) pour marcher en file:// : tout est exposé dans window.Motion.
(function (root) {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

  // Ressort amorti en forme close, de 0 vers 1. k = raideur, d = amortissement.
  function spring(t, k = 170, d = 26) {
    if (t <= 0) return 0;
    const w0 = Math.sqrt(k), z = d / (2 * w0);
    if (z < 1) {
      const wd = w0 * Math.sqrt(1 - z * z);
      return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t));
    }
    return 1 - Math.exp(-w0 * t) * (1 + w0 * t); // z >= 1 traité comme critique
  }

  // Valeur qui change de cible plusieurs fois : somme d'un ressort par changement.
  // keys : [[temps, valeur], ...] triés par temps.
  function track(t, keys, k = 170, d = 26) {
    let v = keys[0][1];
    for (let i = 1; i < keys.length; i++) v += (keys[i][1] - keys[i - 1][1]) * spring(t - keys[i][0], k, d);
    return v;
  }

  // Indicateur d'onglet qui s'étire : bord avant plus raide que bord arrière.
  function indicator(t, stops, width = 120) {
    const lead = track(t, stops, 320, 30), trail = track(t, stops, 140, 22);
    return { left: Math.min(lead, trail), right: Math.max(lead, trail) + width };
  }

  // Texte dans un conteneur qui se transforme : entre après le début du morph, sort avant le suivant.
  function swapAlpha(t, tIn, tOut) {
    return Math.min(clamp((t - tIn - 0.08) / 0.12), clamp((tOut - 0.1 - t) / 0.1));
  }

  // Boucle parfaite : ramène t dans [0, dur).
  const loopT = (t, dur) => ((t % dur) + dur) % dur;

  // Bruit déterministe (mulberry32) — jamais Math.random dans un rendu.
  function rng(seed) {
    return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0;
      let x = Math.imul(seed ^ seed >>> 15, 1 | seed);
      x = x + Math.imul(x ^ x >>> 7, 61 | x) ^ x; return ((x ^ x >>> 14) >>> 0) / 4294967296; };
  }

  // Préréglages de ressorts (k, d).
  const PRESETS = { snappy: [320, 30], default: [170, 26], heavy: [90, 22], playful: [220, 14] };

  const Motion = { clamp, spring, track, indicator, swapAlpha, loopT, rng, PRESETS };
  root.Motion = Motion;
  if (typeof module !== 'undefined') module.exports = Motion;
})(typeof window !== 'undefined' ? window : globalThis);
