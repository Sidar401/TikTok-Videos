const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(771);
// @modelle
const satT = await tex("saturn.jpg"), ringT = await tex("saturn_ring.png"), uraT = await tex("uranus.jpg"), jupT = await tex("jupiter.jpg"), marsT = await tex("mars.jpg");
// ---- Rausch-Texturen ----
const hash = (x, y, s) => { const h = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return h - Math.floor(h); };
const vnoise = (x, y, s) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi; const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const a = hash(xi, yi, s), b = hash(xi + 1, yi, s), c = hash(xi, yi + 1, s), d = hash(xi + 1, yi + 1, s); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; };
const fbm = (x, y, s) => { let t = 0, a = 0.5, f = 1; for (let i = 0; i < 5; i++) { t += a * vnoise(x * f, y * f, s + i); a *= 0.5; f *= 2; } return t; };
const canvasTex = (fn, w = 512, h = 256) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); const im = g.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const [r, gg, b] = fn(x / w, y / h); const i = (y * w + x) * 4; im.data[i] = r; im.data[i + 1] = gg; im.data[i + 2] = b; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; return t; };
const greyT = (s, base, amp) => canvasTex((u, v) => { const n = fbm(u * 16, v * 8, s); const g = base + amp * (n - 0.5); return [g, g, g * 0.98]; });
const ioT = canvasTex((u, v) => { const n = fbm(u * 10, v * 5, 3), m = fbm(u * 30, v * 15, 9); let c = [222, 196, 120].map((k, i) => k * (0.8 + 0.4 * n) - (i === 2 ? 30 : 0));
  const k1 = Math.min(1, Math.max(0, (m - 0.62) / 0.06)), k2 = Math.min(1, Math.max(0, (m - 0.68) / 0.04)); c = c.map((x, i) => x * (1 - k1) + [190, 95, 60][i] * k1); c = c.map((x, i) => x * (1 - k2) + [60, 40, 28][i] * k2); return c; }, 1024, 512);
const iapT = canvasTex((u, v) => { const lead = Math.cos((u - 0.25) * 6.283) * Math.sin(v * 3.1416); const n = fbm(u * 18, v * 9, 5); const k = lead + 0.35 * (n - 0.5) > 0.15 ? 0 : 1; const g = k ? 220 + 25 * (n - 0.5) : 38 + 20 * n; return [g, g * 0.97, g * (k ? 0.93 : 0.8)]; });
const mirT = canvasTex((u, v) => { const n = fbm(u * 14, v * 7, 11); const band = Math.sin((u * 3 + v * 1.5) * 40 + n * 6) > 0.8 && fbm(u * 3, v * 3, 2) > 0.5; const g = 150 + 70 * (n - 0.5) + (band ? -22 : 0); return [g, g, g]; });
// ---- Formen ----
const lathe = (pts, mat) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 96), mat);
const bumpy = (geo, amp, s, freq = 3) => { const p = geo.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = fbm(v.x * freq + 10, v.y * freq + v.z * freq * 0.7, s); v.multiplyScalar(1 + amp * (n - 0.5)); p.setXYZ(i, v.x, v.y, v.z); } geo.computeVertexNormals(); return geo; };
const crater = (geo, dir, ang, depth, peak = 0) => { const p = geo.attributes.position, v = new THREE.Vector3(); dir.normalize(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const l = v.length(); const a = v.clone().normalize().angleTo(dir); if (a < ang * 1.15) { const k = a / ang; let d = k < 1 ? -depth * (1 - k * k) + (k > 0.85 ? depth * 0.5 * (k - 0.85) / 0.15 : 0) : depth * 0.5 * (1 - (k - 1) / 0.15); if (peak && k < 0.15) d += peak * (1 - k / 0.15); v.setLength(l + d); p.setXYZ(i, v.x, v.y, v.z); } } geo.computeVertexNormals(); return geo; };
const mat = (map, rough = 1, col = 0xffffff) => new THREE.MeshStandardMaterial({ map, roughness: rough, color: col });
const sc = new THREE.Scene(); K.stars(sc, 12000, -1, 60000, 1.7).material.opacity = 0.75; sc.add(new THREE.AmbientLight(0x30343e, 0.35)); const L = new THREE.DirectionalLight(0xfff4e6, 2.6); L.position.set(-1, 0.35, 0.7); sc.add(L);
const spots = []; const at = (i) => V(i * 400, 0, 0);
// Pan (Ufo) + Saturn dahinter
const PAN = lathe([[0, 0.62], [0.45, 0.6], [0.8, 0.42], [0.92, 0.16], [1.3, 0.04], [1.32, 0], [1.3, -0.04], [0.92, -0.16], [0.8, -0.42], [0.45, -0.6], [0, -0.62]], mat(greyT(1, 190, 60))); bumpy(PAN.geometry, 0.08, 4, 4); PAN.position.copy(at(0)); sc.add(PAN);
const SAT = new THREE.Mesh(new THREE.SphereGeometry(60, 96, 64), mat(satT, 0.9)); SAT.position.copy(at(0)).add(V(70, -30, -260)); sc.add(SAT);
const SR = new THREE.Mesh(new THREE.RingGeometry(70, 140, 256), new THREE.MeshBasicMaterial({ map: ringT, transparent: true, side: THREE.DoubleSide, opacity: 0.9 })); { const p = SR.geometry.attributes.position, uv = SR.geometry.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (Math.hypot(p.getX(i), p.getY(i)) - 70) / 70, 0.5); } SR.position.copy(SAT.position); SR.rotation.x = -Math.PI / 2 + 0.18; sc.add(SR);
// Atlas (Ravioli)
const ATL = lathe([[0, 0.7], [0.55, 0.66], [0.95, 0.4], [1.12, 0.12], [1.22, 0], [1.12, -0.12], [0.95, -0.4], [0.55, -0.66], [0, -0.7]], mat(greyT(2, 205, 40))); bumpy(ATL.geometry, 0.05, 6, 3); ATL.scale.set(1, 1, 0.85); ATL.position.copy(at(1)); sc.add(ATL);
const SAT2 = SAT.clone(); SAT2.position.copy(at(1)).add(V(-60, -20, -280)); sc.add(SAT2); const SR2 = SR.clone(); SR2.position.copy(SAT2.position); sc.add(SR2);
// Hyperion (Schwamm)
const HYP = MO.asteroid({ r: 1, seed: 17, craters: 160 }); HYP.scale.set(1.35, 1, 1.1); HYP.position.copy(at(2)); HYP.material.color = new THREE.Color(0xc8b8a0); sc.add(HYP);
// Mimas (Todesstern)
const mg = new THREE.SphereGeometry(1, 192, 128); bumpy(mg, 0.02, 7, 6); crater(mg, V(-0.45, 0.25, 0.85), 0.55, 0.16, 0.06); const MIM = new THREE.Mesh(mg, mat(greyT(3, 175, 70))); MIM.position.copy(at(3)); sc.add(MIM);
// Miranda (Narben) + Uranus
const mrg = new THREE.SphereGeometry(1, 192, 128); bumpy(mrg, 0.06, 8, 4); const MIR = new THREE.Mesh(mrg, mat(mirT)); MIR.position.copy(at(4)); sc.add(MIR);
const URA = new THREE.Mesh(new THREE.SphereGeometry(40, 96, 64), mat(uraT, 0.9)); URA.position.copy(at(4)).add(V(-50, 20, -220)); sc.add(URA);
// Iapetus (zwei Gesichter) + Äquator-Grat
const IAP = new THREE.Mesh(bumpy(new THREE.SphereGeometry(1, 160, 96), 0.02, 9, 5), mat(iapT)); IAP.position.copy(at(5)); sc.add(IAP); const ridge = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.025, 8, 160), mat(null, 1, 0x3a352c)); ridge.rotation.x = Math.PI / 2; IAP.add(ridge);
// Io (Vulkane) + Jupiter
const IO = new THREE.Mesh(bumpy(new THREE.SphereGeometry(1, 160, 96), 0.015, 12, 5), mat(ioT, 0.9)); IO.position.copy(at(6)); sc.add(IO);
const JUP = new THREE.Mesh(new THREE.SphereGeometry(70, 96, 64), mat(jupT, 0.9)); JUP.position.copy(at(6)).add(V(60, -10, -300)); sc.add(JUP);
const plumes = []; K.reseed(41); for (let i = 0; i < 7; i++) { const d = V(K.rnd() - 0.5, K.rnd() - 0.3, K.rnd() * 0.8 + 0.2).normalize(); const s = K.sprite(sc, K.glowTex(i % 2 ? "rgba(255,170,90,.9)" : "rgba(200,210,255,.7)"), 0.4, IO.position.clone().add(d.clone().multiplyScalar(1.08)), 0); plumes.push({ s, d }); }
// Phobos (Kartoffel) + Mars
const PHO = MO.asteroid({ r: 1, seed: 23, craters: 40 }); PHO.scale.set(1.35, 1, 1.1); PHO.position.copy(at(7)); PHO.material.color = new THREE.Color(0x8a7f74); sc.add(PHO);
const MAR = new THREE.Mesh(new THREE.SphereGeometry(30, 96, 64), mat(marsT, 0.9)); MAR.position.copy(at(7)).add(V(-25, -18, -60)); sc.add(MAR);
const ALL = [PAN, ATL, HYP, MIM, MIR, IAP, IO, PHO];
// ===== Zeiten =====
const tRaum = W("raumsonden"), tHier = W("hier"), tPan = W("pan"), tDiesen = W("diesen"), tSein = W("sein", 20.9), tHyp = W("hyperion"), tUndE = W("und", 29.3), tMim = W("mimas"), tDamit = W("damit"), tMir = W("miranda"), tDort = W("dort", 44), tIap = W("iapetus"), tIo = W("io"), tUeber = W("über", 59.8), tUndP = W("und", 62.2), tEr = W("er", 66.7), tWel = W("welcher"), END = 74.4, KARTE = 11.15;
const names = [["Pan", 0, tPan, tSein], ["Atlas", 1, tSein, tHyp], ["Hyperion", 2, tHyp, tMim], ["Mimas", 3, tMim, tMir], ["Miranda", 4, tMir, tIap], ["Iapetus", 5, tIap, tIo], ["Io", 6, tIo, tUndP], ["Phobos", 7, tUndP, tWel]];
names.forEach(([n, i, a, b]) => { const o = new THREE.Object3D(); o.position.copy(at(i)); sc.add(o); label(n, o, 1.25, { t0: a + 0.1, t1: b - 0.15, size: 72, gap: 30 }); });
const logo = (f, h = 110) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:14px 28px;margin-bottom:16px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.3, 0.86);
  let pos = V(0, 0, 6), look = V(0, 0, 0), fov = 40;
  ALL.forEach((m, i) => (m.rotation.y = t * 0.12 + i)); PAN.rotation.set(0.35, t * 0.15, 0.1); ATL.rotation.set(0.3, t * 0.12, -0.1); HYP.rotation.set(t * 0.3, t * 0.45, t * 0.2); IAP.rotation.set(0.1, t * 0.18 + 2.2, 0); MIM.rotation.set(0.1, -0.35 + (t - tMim) * 0.04, 0);
  plumes.forEach((p, i) => { const k = (t * 0.4 + i * 0.37) % 1; p.s.position.copy(IO.position).add(p.d.clone().applyAxisAngle(V(0, 1, 0), IO.rotation.y - 0.0).multiplyScalar(1.04 + k * 0.25)); p.s.scale.setScalar(0.15 + k * 0.35); p.s.material.opacity = t > tIo - 0.3 ? 0.8 * (1 - k) : 0; });
  const show = (i, a, d, y = 0.3) => { const c = at(i); d *= 1.45; pos = c.clone().add(V(Math.sin(a) * d, y * 1.4, Math.cos(a) * d)); look = c.clone().add(V(0, -0.15, 0)); };
  if (t < tRaum - 0.05) { const f = prog(t, 0, tRaum); show(0, 0.2 + f * 0.4, 4.6 - f * 0.6, 0.6); }
  else if (t < tHier - 0.05) { const f = prog(t, tRaum, tHier - tRaum); show(2, -0.4 + f * 0.6, 5.2, 0.4); }
  else if (t < tPan - 0.05) { const f = prog(t, tHier, tPan - tHier); show(6, 0.3 + f * 0.4, 5.5, 0.3); }
  else if (t < tSein - 0.05) { const f = prog(t, tPan, tSein - tPan); show(0, -0.3 + f * 0.9, lerp(5.6, 4.2, f), lerp(1.4, 0.5, f)); }
  else if (t < tHyp - 0.05) { const f = prog(t, tSein, tHyp - tSein); show(1, 0.1 + f * 0.5, 4.8, 0.7); }
  else if (t < tMim - 0.05) { const f = prog(t, tHyp, tMim - tHyp); show(2, -0.2 + f * 0.5, lerp(5.4, 4.6, f), 0.3); }
  else if (t < tMir - 0.05) { const f = prog(t, tMim, tMir - tMim); show(3, -0.15 + f * 0.25, lerp(5.0, 4.4, f), 0.4); }
  else if (t < tIap - 0.05) { const f = prog(t, tMir, tIap - tMir); show(4, 0.2 + f * 0.4, t > tDort ? 4.2 : 4.8, 0.3); }
  else if (t < tIo - 0.05) { const f = prog(t, tIap, tIo - tIap); show(5, -0.2 + f * 0.3, 4.6, 0.3); }
  else if (t < tUndP - 0.05) { const f = prog(t, tIo, tUndP - tIo); show(6, -0.25 + f * 0.4, lerp(5, 4.2, f), 0.3); }
  else if (t < tWel - 0.05) { const f = prog(t, tUndP, tWel - tUndP); const mv = t > tEr ? (t - tEr) * 0.6 : 0; PHO.position.copy(at(7)).add(V(-mv, -mv * 0.5, -mv * 1.2)); show(7, 0.3 + f * 0.3, 5.4, 0.6); look = PHO.position.clone(); }
  else { const f = prog(t, tWel, END - tWel); show(2, 0.1 + f * 0.3, 5.8, 0.3); look = at(2).add(V(0.6, -0.4, 0)); }
  cam.fov = fov; cam.near = 0.05; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(sc, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  seg(tRaum, tHier - 0.1, logo("nasa.svg", 80)); seg(W("drittel") - 0.2, tDamit - 0.1, "⅓ so breit wie der Mond"); seg(W("zwanzig") - 0.2, tIap - 0.1, "⬇️ bis 20 km Klippe"); seg(W("vierhundert") - 0.2, tUndP - 0.1, "🌋 über 400 Vulkane");
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
