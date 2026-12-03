// cam3d.js — mini moteur 3D pour Canvas 2D : caméra en perspective (focale longue = effet maquette),
// boîtes et prismes éclairés, ombres portées au sol, panneaux (billboards), liste triée par profondeur.
(function (R) {
  const K = R.K, g = K.g;
  const D2R = Math.PI / 180;
  const LIGHT = norm([-0.5, -0.62, 0.62]);             // vers le soleil (haut-gauche, légèrement de face)

  function norm(v) { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];

  // target : point visé ; dist ; yaw/pitch en degrés ; fov en degrés ; cx, cy : centre écran.
  function camera({ target = [0, 0, 0], dist = 100, yaw = -90, pitch = 40, fov = 20, cx = K.W / 2, cy = K.H / 2, roll = 0 }) {
    const y = yaw * D2R, p = Math.min(89.95, pitch) * D2R;
    const dir = [Math.cos(p) * Math.cos(y), Math.cos(p) * Math.sin(y), Math.sin(p)];
    const pos = [target[0] + dir[0] * dist, target[1] + dir[1] * dist, target[2] + dir[2] * dist];
    const fwd = [-dir[0], -dir[1], -dir[2]];
    let right = [-Math.sin(y), Math.cos(y), 0];
    let up = cross(right, fwd);
    if (roll) { const c = Math.cos(roll * D2R), s = Math.sin(roll * D2R);
      const r2 = [right[0] * c + up[0] * s, right[1] * c + up[1] * s, right[2] * c + up[2] * s];
      up = [up[0] * c - right[0] * s, up[1] * c - right[1] * s, up[2] * c - right[2] * s]; right = r2; }
    const f = (K.H / 2) / Math.tan(fov * D2R / 2);
    const cam = { pos, fwd, right, up, f, cx, cy, dist };
    cam.p = (P) => { const v = sub(P, pos); const z = dot(v, fwd); const k = f / Math.max(0.001, z);
      return [cx + dot(v, right) * k, cy - dot(v, up) * k, z, k]; };
    cam.visible = (n, c) => dot(n, sub(pos, c)) > 0;
    cam.depth = (P) => dot(sub(P, pos), fwd);
    return cam;
  }

  // Polygone 3D découpé contre le plan proche (pour les grands sols quand la caméra descend au ras du sol).
  function fillClip(cam, pts3, style, near = 2) {
    const out = []; const n = pts3.length;
    for (let i = 0; i < n; i++) {
      const A = pts3[i], B = pts3[(i + 1) % n], da = cam.depth(A) - near, db = cam.depth(B) - near;
      if (da >= 0) out.push(A);
      if ((da >= 0) !== (db >= 0)) { const u = da / (da - db); out.push([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u, A[2] + (B[2] - A[2]) * u]); }
    }
    if (out.length < 3) return null;
    const s = out.map(cam.p); K.poly(s); if (style) { g.fillStyle = style; g.fill(); } return s;
  }

  // ----- éclairage -----
  const SH = K.hex(K.PAL.shadow);
  function lit(color, n, amb = 0.5, extra = 0) {
    const d = Math.max(0, dot(n, LIGHT));
    const s = K.clamp(amb + (1 - amb) * d + extra);
    const c = K.hex(color);
    // ombres chaudes : on glisse vers SH plutôt que vers le noir
    const k = 0.55 + 0.5 * s;
    return [K.lerp(SH[0], c[0] * k, 0.25 + 0.75 * s), K.lerp(SH[1], c[1] * k, 0.25 + 0.75 * s), K.lerp(SH[2], c[2] * k, 0.25 + 0.75 * s)];
  }

  // ----- liste d'affichage -----
  function list() {
    const items = [];
    return {
      add(depth, fn) { items.push({ depth, fn }); },
      draw() { items.sort((a, b) => b.depth - a.depth); for (const it of items) it.fn(); },
    };
  }

  // Polygone 3D plein (sol, routes, toits). Retourne les points écran.
  function fill3(cam, pts3, style, alpha = 1) {
    const s = pts3.map(cam.p); g.save(); g.globalAlpha = alpha; K.poly(s); g.fillStyle = style; g.fill(); g.restore(); return s;
  }

  // Ombre projetée sur le sol z = z0 d'un ensemble de points 3D (enveloppe convexe).
  function shadowOf(cam, pts3, z0 = 0, a = 0.22) {
    const pr = pts3.map((P) => { const h = (P[2] - z0) / LIGHT[2]; return cam.p([P[0] - LIGHT[0] * h, P[1] - LIGHT[1] * h, z0]); });
    const hull = convexHull(pr.map((q) => [q[0], q[1]]));
    g.save(); K.poly(hull); g.fillStyle = K.rgba(K.PAL.shadow, a); g.fill(); g.restore();
  }
  function convexHull(P) {
    P = P.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
    const lo = [], up = [];
    for (const p of P) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
    for (let i = P.length - 1; i >= 0; i--) { const p = P[i]; while (up.length >= 2 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); }
    up.pop(); lo.pop(); return lo.concat(up);
  }

  // Prisme vertical : base polygonale (x,y) en sens trigo, de z0 à z1, tourné de rot autour de (cx,cy).
  // opts : {color, top, rot, cx, cy, amb, faceDeco(fn(i, corners2d))}
  function prism(cam, base, z0, z1, opts = {}) {
    const { color = K.PAL.white, top = null, rot = 0, ox = 0, oy = 0, amb = 0.64, deco = null, alpha = 1, stroke = null } = opts;
    const c = Math.cos(rot), s = Math.sin(rot);
    const B = base.map(([x, y]) => [ox + x * c - y * s, oy + x * s + y * c]);
    g.save(); g.globalAlpha = alpha;
    const n = B.length;
    // faces latérales visibles, de la plus lointaine à la plus proche
    const faces = [];
    for (let i = 0; i < n; i++) {
      const a = B[i], b = B[(i + 1) % n];
      const nn = norm([b[1] - a[1], -(b[0] - a[0]), 0]);
      const ctr = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (z0 + z1) / 2];
      if (!cam.visible(nn, ctr)) continue;
      faces.push({ i, a, b, nn, depth: cam.p(ctr)[2] });
    }
    faces.sort((u, v) => v.depth - u.depth);
    for (const f of faces) {
      const q = [[f.a[0], f.a[1], z0], [f.b[0], f.b[1], z0], [f.b[0], f.b[1], z1], [f.a[0], f.a[1], z1]].map(cam.p);
      K.poly(q); g.fillStyle = K.rgba(lit(color, f.nn, amb)); g.fill();
      if (stroke) { g.strokeStyle = stroke; g.lineWidth = 1; g.stroke(); }
      if (deco) deco(f.i, q, f.nn);
    }
    // dessus
    if (cam.visible([0, 0, 1], [ox, oy, z1])) {
      const q = B.map(([x, y]) => cam.p([x, y, z1]));
      K.poly(q); g.fillStyle = K.rgba(lit(top || color, [0, 0, 1], amb, 0.06)); g.fill();
      if (stroke) { g.strokeStyle = stroke; g.lineWidth = 1; g.stroke(); }
    }
    g.restore();
    return B;
  }
  const rectBase = (w, d) => [[-w / 2, -d / 2], [w / 2, -d / 2], [w / 2, d / 2], [-w / 2, d / 2]];
  const circleBase = (r, n = 16) => Array.from({ length: n }, (_, i) => [Math.cos(i / n * Math.PI * 2) * r, Math.sin(i / n * Math.PI * 2) * r]);

  // Boîte posée au sol : ombre + prisme. Retourne un objet pour la liste triée.
  function box(L, cam, { x, y, w, d, h, z = 0, rot = 0, color, top, deco, alpha = 1, shadow = 0.2, amb } = {}) {
    const depth = cam.p([x, y, z + h / 2])[2];
    L.add(depth, () => prism(cam, rectBase(w, d), z, z + h, { color, top, rot, ox: x, oy: y, deco, alpha, amb }));
    return { shadow: () => { if (shadow <= 0 || alpha <= 0) return; const c = Math.cos(rot), s = Math.sin(rot);
      const pts = []; for (const [bx, by] of rectBase(w, d)) for (const zz of [z, z + h]) pts.push([x + bx * c - by * s, y + bx * s + by * c, zz]);
      shadowOf(cam, pts, 0, shadow * alpha); } };
  }

  // Dôme (coupole blanche) : hémisphère éclairé, base elliptique selon la vue.
  function dome(cam, x, y, z, r, color = K.PAL.white) {
    if (r <= 0.001) return;
    const c = cam.p([x, y, z]), top = cam.p([x, y, z + r]);
    const fr = cam.p([x, y - r, z]), bk = cam.p([x, y + r, z]);
    const rx = r * c[3], ryB = Math.max(1, Math.abs(fr[1] - bk[1]) / 2), cyB = (fr[1] + bk[1]) / 2, ryT = Math.max(2, cyB - top[1]);
    g.save(); g.beginPath(); g.ellipse(c[0], cyB, rx, ryB, 0, 0, Math.PI); g.ellipse(c[0], cyB, rx, ryT, 0, Math.PI, 0, false); g.closePath();
    const gr = g.createRadialGradient(c[0] - rx * 0.35, cyB - ryT * 0.6, rx * 0.1, c[0], cyB - ryT * 0.2, rx * 1.25);
    gr.addColorStop(0, '#FFFFFF'); gr.addColorStop(0.55, K.rgba(color)); gr.addColorStop(1, K.rgba(lit(color, [0.7, 0.6, 0.1], 0.35)));
    g.fillStyle = gr; g.fill(); g.restore();
  }

  // Applique une image (texture plane) sur le plan z = z0 par transformation affine (focale longue :
  // l'erreur de perspective est négligeable). rect = [x0, y0, x1, y1] monde couvert par l'image.
  // Perspective correcte par subdivision : chaque cellule de la grille reçoit sa propre transformation affine.
  function planeImage(cam, img, rect, z0, clipPts3 = null, alpha = 1, nx = 10, ny = 14) {
    const [x0, y0, x1, y1] = rect;
    g.save(); g.globalAlpha = alpha;
    if (clipPts3) { K.poly(clipPts3.map(cam.p)); g.clip(); }
    const iw = img.width, ih = img.height;
    const P = []; for (let j = 0; j <= ny; j++) { P.push([]); for (let i = 0; i <= nx; i++) P[j].push(cam.p([K.lerp(x0, x1, i / nx), K.lerp(y1, y0, j / ny), z0])); }
    const cw = iw / nx, ch = ih / ny;
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const A = P[j][i], B = P[j][i + 1], C = P[j + 1][i], D = P[j + 1][i + 1];
      const minX = Math.min(A[0], B[0], C[0], D[0]), maxX = Math.max(A[0], B[0], C[0], D[0]), minY = Math.min(A[1], B[1], C[1], D[1]), maxY = Math.max(A[1], B[1], C[1], D[1]);
      if (maxX < -2000 || minX > 3000 || maxY < -2000 || minY > 4000) continue;
      const mx = (A[0] + B[0] + C[0] + D[0]) / 4, my = (A[1] + B[1] + C[1] + D[1]) / 4;
      const ex = (q) => { const dx = q[0] - mx, dy = q[1] - my, l = Math.hypot(dx, dy) || 1; return [q[0] + dx / l * 0.8, q[1] + dy / l * 0.8]; };
      g.save(); K.poly([ex(A), ex(B), ex(D), ex(C)]); g.clip();
      g.transform((B[0] - A[0]) / cw, (B[1] - A[1]) / cw, (C[0] - A[0]) / ch, (C[1] - A[1]) / ch, A[0], A[1]);
      g.drawImage(img, i * cw, j * ch, cw + 1, ch + 1, 0, 0, cw + 1, ch + 1);
      g.restore();
    }
    g.restore();
  }

  R.C3 = { camera, fillClip, lit, list, fill3, shadowOf, prism, box, dome, rectBase, circleBase, planeImage, LIGHT, norm, dot, cross, convexHull };
})(window);
