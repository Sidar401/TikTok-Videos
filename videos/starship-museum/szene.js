const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(5);
// @modelle
// ===== Welt: Starbase am Meer bei Abenddämmerung =====
const sc = new THREE.Scene();
K.sky(sc, 0x1a2140, 0x6a6a88, 0xf0a070, 4000); K.stars(sc, 300, 0.45, 3800, 2);
sc.fog = new THREE.FogExp2(0x9a8a98, 0.0011);
const sunP = V(-900, 120, -2200);
const sun = new THREE.DirectionalLight(0xffc89a, 2.6); sun.position.copy(sunP); sc.add(sun); sc.add(new THREE.HemisphereLight(0xc8d4ff, 0x40302a, 0.9));
K.sprite(sc, K.glowTex("rgba(255,190,130,.7)"), 900, sunP.clone().multiplyScalar(0.8), 0.9);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(1400, 1400), new THREE.MeshStandardMaterial({ color: 0x6a5a48, roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.position.set(0, 0, 300); sc.add(ground);
const wat = K.water(sc, -0.5, 0x0a1424, 0x8a7a90, 0xffc49a, sunP.clone().normalize()); wat.mesh.position.z = -900; wat.u.fogD.value = 0.0015;
const steel = new THREE.MeshStandardMaterial({ color: 0xd8dce2, metalness: 0.35, roughness: 0.38 });
const dark = new THREE.MeshStandardMaterial({ color: 0x1b1d22, metalness: 0.4, roughness: 0.7 });
const beam = new THREE.MeshStandardMaterial({ color: 0x2a2d33, metalness: 0.6, roughness: 0.6 });
// Startturm (Gitter)
const tower = new THREE.Group(); sc.add(tower);
const TH = 146, TW = 12;
[[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([a, b]) => { const p = new THREE.Mesh(new THREE.BoxGeometry(1.6, TH, 1.6), beam); p.position.set(a * TW / 2, TH / 2, b * TW / 2); tower.add(p); });
for (let y = 6; y < TH; y += 9) { [[0, -1, 0], [0, 1, 0]].forEach(([, b]) => { const h = new THREE.Mesh(new THREE.BoxGeometry(TW, 0.8, 0.8), beam); h.position.set(0, y, b * TW / 2); tower.add(h); }); [[-1], [1]].forEach(([a]) => { const h = new THREE.Mesh(new THREE.BoxGeometry(0.8, 0.8, TW), beam); h.position.set(a * TW / 2, y, 0); tower.add(h); });
  const d = new THREE.Mesh(new THREE.BoxGeometry(0.5, Math.hypot(TW, 9), 0.5), beam); d.position.set(0, y + 4.5, TW / 2); d.rotation.z = Math.atan2(TW, 9); tower.add(d); }
const topLight = new THREE.Mesh(new THREE.SphereGeometry(1, 8, 8), new THREE.MeshBasicMaterial({ color: 0xff3030 })); topLight.position.set(0, TH + 1, 0); tower.add(topLight);
// Fangarme ("Stäbchen")
const ARMH = 118, RX = 24;
const arms = [-1, 1].map((s) => { const g = new THREE.Group(); g.position.set(TW / 2, ARMH, s * 5.5); const a = new THREE.Mesh(new THREE.BoxGeometry(34, 3.2, 2.4), steel); a.position.x = 17; g.add(a);
  const r = new THREE.Mesh(new THREE.BoxGeometry(34, 0.6, 2.6), new THREE.MeshBasicMaterial({ color: 0xffd23f })); r.position.set(17, 1.9, 0); g.add(r); tower.add(g); return { g, s }; });
function setArms(close) { arms.forEach(({ g, s }) => (g.rotation.y = -s * K.lerp(0.62, 0.13, close))); }
// Startrampe
const mount = new THREE.Mesh(new THREE.CylinderGeometry(9, 10, 20, 24, 1, true), dark); mount.position.set(RX, 10, 0); sc.add(mount);
// Rakete: Booster (72 m) + Raumschiff (52 m), Radius 4.5
function makeBooster() { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.CylinderGeometry(4.5, 4.5, 72, 48), steel); c.position.y = 36; g.add(c);
  const e = new THREE.Mesh(new THREE.CylinderGeometry(4.6, 4.2, 2.5, 48), dark); e.position.y = 1; g.add(e);
  for (let i = 0; i < 4; i++) { const f = new THREE.Mesh(new THREE.BoxGeometry(3.5, 4, 0.5), dark); const a = i * Math.PI / 2 + 0.4; f.position.set(Math.cos(a) * 5.2, 68, Math.sin(a) * 5.2); f.rotation.y = -a; g.add(f); }
  const ring = new THREE.Mesh(new THREE.CylinderGeometry(4.55, 4.55, 1.2, 48), dark); ring.position.y = 70; g.add(ring); return g; }
function makeShip() { const g = new THREE.Group(); const tc = document.createElement("canvas"); tc.width = 256; tc.height = 64; const q = tc.getContext("2d"); q.fillStyle = "#c9ced6"; q.fillRect(0, 0, 256, 64); q.fillStyle = "#16181c"; q.fillRect(0, 0, 128, 64);
  for (let x = 0; x < 128; x += 8) for (let y = 0; y < 64; y += 6) { q.fillStyle = `rgba(255,255,255,${0.02 + (x * 7 + y * 3) % 5 * 0.01})`; q.fillRect(x, y, 7, 5); }
  const tm = new THREE.MeshStandardMaterial({ map: new THREE.CanvasTexture(tc), metalness: 0.3, roughness: 0.42 });
  const pts = []; for (let i = 0; i <= 20; i++) { const y = i / 20; pts.push(new THREE.Vector2(4.5 * Math.sqrt(1 - Math.pow(y, 2.2)), 38 + y * 14)); }
  const nose = new THREE.Mesh(new THREE.LatheGeometry(pts, 48), tm); g.add(nose);
  const body = new THREE.Mesh(new THREE.CylinderGeometry(4.5, 4.5, 38, 48), tm); body.position.y = 19; g.add(body);
  [[-1, 6], [1, 6], [-1, 42], [1, 42]].forEach(([s, y]) => { const f = new THREE.Mesh(new THREE.BoxGeometry(0.5, y > 20 ? 6 : 9, 4), dark); f.position.set(s * 5, y, 0); g.add(f); }); return g; }
const booster = makeBooster(), ship = makeShip(); sc.add(booster); sc.add(ship);
// Feuer
const fireTex = K.glowTex("rgba(255,230,180,1)"), smokeTex = K.glowTex("rgba(160,150,150,.55)");
const flames = []; for (let i = 0; i < 18; i++) flames.push(K.sprite(sc, fireTex, 10, V(0, 0, 0), 0));
const smoke = []; for (let i = 0; i < 40; i++) smoke.push(new THREE.Sprite(new THREE.SpriteMaterial({ map: smokeTex, transparent: true, depthWrite: false, opacity: 0 }))), sc.add(smoke[i]);
const flameLight = new THREE.PointLight(0xffaa55, 0, 400); sc.add(flameLight);
function fire(base, power, t, down = true) { flames.forEach((s, i) => { const k = i / flames.length; s.position.set(base.x + Math.sin(t * 40 + i) * 0.6, base.y - (down ? 1 : -1) * (2 + k * 30 * power), base.z); s.scale.setScalar((14 - k * 9) * (0.6 + power * 0.6)); s.material.opacity = power * (1 - k) * 0.95; });
  flameLight.position.copy(base).add(V(0, -6, 0)); flameLight.intensity = power * 4000; }
function puff(base, amount, t) { smoke.forEach((s, i) => { K.reseed(700 + i); const a = K.rnd() * 6.28, life = (t * 0.6 + K.rnd()) % 1; s.position.set(base.x + Math.cos(a) * life * 60, 4 + life * 20 + K.rnd() * 6, base.z + Math.sin(a) * life * 60); s.scale.setScalar(18 + life * 60); s.material.opacity = amount * (1 - life) * 0.6; }); }
// ================= Museum =================
const sm = new THREE.Scene(); sm.add(new THREE.AmbientLight(0x30343e, 0.5));
const fl = new THREE.Mesh(new THREE.PlaneGeometry(800, 800), new THREE.MeshStandardMaterial({ color: 0x15171c, roughness: 0.25, metalness: 0.4 })); fl.rotation.x = -Math.PI / 2; sm.add(fl);
const wall = new THREE.Mesh(new THREE.PlaneGeometry(800, 300), new THREE.MeshStandardMaterial({ color: 0x1c1f26, roughness: 0.9 })); wall.position.set(0, 150, -60); sm.add(wall);
const plinth = new THREE.Mesh(new THREE.CylinderGeometry(9, 10, 3, 48), MO.plain(0x2a2d34, 0.4, 0.4)); plinth.position.y = 1.5; sm.add(plinth);
const MS = makeShip(); MS.position.y = 3; sm.add(MS); const msO = new THREE.Object3D(); MS.add(msO); msO.position.set(0, 54, 0);
for (const [x, z, c] of [[-30, 30, 0xfff0d8], [30, 30, 0xd8e4ff], [0, 40, 0xffffff]]) { const s = new THREE.SpotLight(c, 1400, 300, 0.5, 0.6, 1.6); s.position.set(x, 90, z); s.target.position.set(0, 26, 0); sm.add(s); sm.add(s.target); }
const posts = []; for (let i = 0; i < 10; i++) { const a = i / 10 * Math.PI * 2; const p = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.4, 3.2, 16), MO.plain(0xc9a24a, 0.8, 0.3)); p.position.set(Math.cos(a) * 16, 1.6, Math.sin(a) * 16); sm.add(p); posts.push(p); }
const rope = new THREE.Mesh(new THREE.TorusGeometry(16, 0.15, 8, 96), MO.plain(0x8a1c2a, 0.1, 0.8)); rope.rotation.x = Math.PI / 2; rope.position.y = 2.8; sm.add(rope);
const tag42 = document.createElement("canvas"); tag42.width = 256; tag42.height = 128; { const q = tag42.getContext("2d"); q.fillStyle = "#16181c"; q.font = "900 110px Inter, sans-serif"; q.textAlign = "center"; q.fillText("42", 128, 105); }
const t42 = new THREE.Mesh(new THREE.PlaneGeometry(4, 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(tag42), transparent: true })); t42.position.set(0, 30, 4.56); MS.add(t42); const t42b = t42.clone(); ship.add(t42b);
// ================= Falcon-9-Denkmal =================
const sd = new THREE.Scene(); K.sky(sd, 0x2a5a9a, 0x7aa6d6, 0xe0e8ef, 4000); sd.add(new THREE.HemisphereLight(0xcfe0ff, 0x6a5a48, 0.5)); const ldd = new THREE.DirectionalLight(0xfff4e0, 1.1); ldd.position.set(200, 300, 200); sd.add(ldd);
const g2 = new THREE.Mesh(new THREE.PlaneGeometry(3000, 3000), new THREE.MeshStandardMaterial({ color: 0x5a5a56, roughness: 1 })); g2.rotation.x = -Math.PI / 2; sd.add(g2);
const hq = new THREE.Mesh(new THREE.BoxGeometry(260, 22, 90), MO.plain(0xa8aaae, 0.1, 0.7)); hq.position.set(0, 11, -90); sd.add(hq); const hqW = new THREE.Mesh(new THREE.BoxGeometry(262, 6, 91), MO.plain(0x2a3a4a, 0.3, 0.3)); hqW.position.set(0, 13, -90); sd.add(hqW);
const F9 = MO.falcon9().g; const F9s = new THREE.Group(); sd.add(F9s); F9s.add(F9); F9.position.y = 4; const f9O = new THREE.Object3D(); F9s.add(f9O); f9O.position.set(0, 48, 0); const base = new THREE.Mesh(new THREE.BoxGeometry(12, 4, 12), MO.plain(0x6a6d72, 0.2, 0.7)); base.position.y = 2; sd.add(base);
// Nur die erste Stufe zeigen
F9.traverse((o) => { if (o.isMesh) { o.geometry.computeBoundingBox(); const c = new THREE.Vector3(); o.geometry.boundingBox.getCenter(c); o.localToWorld(c); if (c.y > 46) o.visible = false; } });
// ===== Zeiten =====
const tUnd = W("und", 2.7), tEs = W("es", 6.3), tMitte = W("mitte"), tDanach = W("danach"), tDas = W("das", 20.7), tBeim = W("beim"), tAber = W("aber", 26.4), tRaum = W("das", 29.6), tLaut = W("laut"), tFuer = W("für", 38.5), tWo = W("wo", 42.8), tZus = W("zusammen"), tUndE = W("und", 54.6), tWuer = W("würdest"), END = 65.3, KARTE = 11.77;
label("Ship 42", msO, 1, { t0: 0, t1: tUnd - 0.1, size: 1, gap: 0 }); label("Falcon 9 · 2015", f9O, 2, { t0: W("falcon") - 0.1, t1: tWuer - 0.1, size: 50, gap: 16 });
const logo = (f, h = 110) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:14px 28px;margin-bottom:16px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const WORDEL = document.getElementById("word");
const hideFire = () => { flames.forEach((s) => (s.material.opacity = 0)); smoke.forEach((s) => (s.material.opacity = 0)); flameLight.intensity = 0; };
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.3, 0.86);
  let scene = sc, pos = V(120, 60, 220), look = V(RX, 80, 0), fov = 44; hideFire(); booster.visible = true; ship.visible = true; booster.position.set(RX, 20, 0); ship.position.set(RX, 92, 0); ship.rotation.set(0, 0, 0); booster.rotation.set(0, 0, 0); setArms(0);
  const museum = (a, d, y) => { scene = sm; pos = V(Math.sin(a) * d, y, Math.cos(a) * d); look = V(0, 30, 0); fov = 46; };
  if (t < tUnd - 0.05) { const f = prog(t, 0, tUnd); museum(0.3 + f * 0.3, lerp(120, 105, f), 10); }
  else if (t < tEs - 0.05) { const f = prog(t, tUnd, tEs - tUnd); museum(0.6 + f * 0.4, 100, lerp(10, 30, f)); }
  else if (t < tMitte - 0.05) { const f = prog(t, tEs, tMitte - tEs); booster.visible = false; const a = 0.5 + f * 0.4; ship.position.set(RX, ARMH - 30, 0); setArms(1); pos = V(RX + Math.sin(a) * 140, 70, Math.cos(a) * 140); look = V(RX, 105, 0); fov = 40; }
  else if (t < tDanach - 0.05) { const f = prog(t, tMitte, tDanach - tMitte); const k = cl((t - tMitte - 0.4) / 3.2); const y = 20 + 260 * k * k; booster.position.y = y; ship.position.y = y + 72; fire(V(RX, y, 0), 1, t); puff(V(RX, 0, 0), 1 - k * 0.5, t); pos = V(RX + 160, 30 + y * 0.5, 260); look = V(RX, y + 60, 0); fov = 44; }
  else if (t < tBeim - 0.05) { const f = prog(t, tDanach, tBeim - tDanach); booster.visible = false; const k = K.eout(cl((t - tDanach) / 4.2)); const y = lerp(320, ARMH - 30, k); ship.position.y = y; ship.rotation.z = lerp(-1.3, 0, cl(k * 1.6)); fire(V(RX, y, 0), k < 0.98 ? 0.55 : 0, t); setArms(cl((k - 0.75) * 4)); pos = V(RX + 150, 80, 200); look = V(RX, y + 20, 0); fov = 44; }
  else if (t < tAber - 0.05) { const f = prog(t, tBeim, tAber - tBeim); ship.visible = false; const k = K.eout(cl(f * 1.1)); const y = lerp(300, ARMH - 70, k); booster.position.y = y; fire(V(RX, y, 0), k < 0.98 ? 0.5 : 0, t); setArms(cl((k - 0.7) * 4)); pos = V(RX + 140, 70, 190); look = V(RX, y + 30, 0); fov = 44; }
  else if (t < tRaum - 0.05) { const f = prog(t, tAber, tRaum - tAber); booster.visible = false; ship.position.y = ARMH - 30; setArms(1); const a = 0.2 + f * 0.4; pos = V(RX + Math.sin(a) * 90, ARMH + 10, Math.cos(a) * 90); look = V(RX, ARMH, 0); fov = 40; }
  else if (t < tLaut - 0.05) { const f = prog(t, tRaum, tLaut - tRaum); museum(lerp(-0.1, 0.1, f), lerp(60, 52, f), 30); look = V(0, 31, 0); fov = 40; }
  else if (t < tFuer - 0.05) { const f = prog(t, tLaut, tFuer - tLaut); museum(-0.4 + f * 0.5, 95, 14); look = V(0, 30, 0); }
  else if (t < tZus - 0.05) { const f = prog(t, tFuer, tZus - tFuer); museum(0.1 + f * 0.6, lerp(110, 90, f), lerp(8, 20, f)); }
  else if (t < tUndE - 0.05) { const f = prog(t, tZus, tUndE - tZus); booster.position.y = 20; ship.position.y = 92; const k = K.eio(f); pos = V(RX + 170, lerp(10, 80, k), 220); look = V(RX, lerp(30, 120, k), 0); fov = 46; }
  else if (t < tWuer - 0.05) { scene = sd; const f = prog(t, tUndE, tWuer - tUndE); const a = 0.4 + f * 0.4; pos = V(Math.sin(a) * 110, lerp(8, 20, f), Math.cos(a) * 110); look = V(0, 26, 0); fov = 44; }
  else { const f = prog(t, tWuer, END - tWuer); museum(1.0 + f * 0.3, lerp(100, 85, f), 12); }
  cam.fov = fov; cam.near = 0.1; cam.far = 20000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(tUnd + 0.1, tEs - 0.1, logo("spacex.svg", 50) + "🏛️ ab ins Museum"); seg(W("noch", 20.7) - 0.2, tBeim - 0.1, "🥢 zum ersten Mal");
  seg(W("zweiundvierzig") - 0.2, tLaut - 0.1, "Ship 42"); seg(W("starbase") - 0.3, tZus - 0.1, "📍 Starbase, Texas?"); seg(W("hundertzwanzig") - 0.2, tUndE - 0.1, "📏 über 120 m");
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
