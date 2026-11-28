const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
const lerpLog = (a, b, f) => Math.exp(lerp(Math.log(a), Math.log(b), f));
K.reseed(551);
// @modelle
const moonT = await tex("moon.jpg");
// ===== Cygnus XL =====
function cygnus() { const g = new THREE.Group(); const pcm = new THREE.Mesh(new THREE.CylinderGeometry(2, 2, 7.6, 48), MO.plain(0xe2e4e7, 0.35, 0.45)); pcm.position.y = 3.8; g.add(pcm);
  for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(2.03, 2.03, 0.12, 48), MO.plain(0xa9adb3, 0.5, 0.4)); r.position.y = 0.6 + i * 1.6; g.add(r); }
  const cap = new THREE.Mesh(new THREE.SphereGeometry(2, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), MO.plain(0xe2e4e7, 0.35, 0.45)); cap.scale.y = 0.35; cap.position.y = 7.6; g.add(cap);
  const hatch = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 0.8, 0.5, 32), MO.plain(0x8a8f96, 0.6, 0.4)); hatch.position.y = 8.3; g.add(hatch);
  const sm = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.1, 1.8, 48), MO.mliM()); sm.position.y = -0.9; g.add(sm);
  const noz = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.55, 0.8, 24, 1, true), MO.plain(0x2a2c31, 0.7, 0.4, 0.4, { side: THREE.DoubleSide })); noz.position.y = -2.2; g.add(noz);
  for (const s of [-1, 1]) { const boom = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 2.6, 8), MO.plain(0x9aa0a8, 0.7, 0.3)); boom.rotation.z = Math.PI / 2; boom.position.set(s * 3.3, -0.9, 0); g.add(boom);
    const arr = new THREE.Mesh(new THREE.CircleGeometry(3.4, 10), MO.cellM()); arr.material.side = THREE.DoubleSide; arr.position.set(s * 8, -0.9, 0); arr.rotation.y = Math.PI / 2 * 0; g.add(arr); arr.rotation.x = 0; arr.lookAt(arr.position.clone().add(V(0, 0, 1))); }
  return g; }
// ================= Startplatz Florida (Vormittag) =================
const sp = new THREE.Scene(); const SKY = K.sky(sp, 0x2a5a9a, 0x6a9ad0, 0xd8e4ee, 15000); sp.add(new THREE.HemisphereLight(0xcfe0ff, 0x6a5a48, 0.9)); const sunP = new THREE.DirectionalLight(0xfff4e0, 2.2); sunP.position.set(300, 400, 300); sp.add(sunP);
const gr = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), new THREE.MeshStandardMaterial({ color: 0x7a8a62, roughness: 1 })); gr.rotation.x = -Math.PI / 2; sp.add(gr);
const sea = new THREE.Mesh(new THREE.PlaneGeometry(12000, 6000), new THREE.MeshStandardMaterial({ color: 0x2c5a80, roughness: 0.3, metalness: 0.2 })); sea.rotation.x = -Math.PI / 2; sea.position.set(0, 0.2, -3600); sp.add(sea);
const padB = new THREE.Mesh(new THREE.CylinderGeometry(30, 34, 4, 48), MO.plain(0x9a9ca0, 0.2, 0.8)); padB.position.y = 2; sp.add(padB);
const tw = new THREE.Group(); sp.add(tw); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.8, 80, 0.8), MO.plain(0x3a3d44, 0.6, 0.5)); p.position.set(14 + a * 3, 40, b * 3); tw.add(p); } for (let y = 4; y < 80; y += 6) { const h = new THREE.Mesh(new THREE.BoxGeometry(6.6, 0.5, 6.6), MO.plain(0x3a3d44, 0.6, 0.5)); h.position.set(14, y, 0); tw.add(h); }
const F9 = MO.falcon9().g; F9.position.y = 4; sp.add(F9); const f9O = new THREE.Object3D(); F9.add(f9O); f9O.position.set(0, 72, 0);
const f9x = MO.exhaust(34, 1.6); f9x.position.y = -1.1; F9.add(f9x); const f9g = K.sprite(sp, K.glowTex("rgba(255,200,140,1)"), 30, V(0, 0, 0), 0); const smoke = MO.smoke(sp, 60);
const CL = K.clouds(sp, [[-200, 160, -600, 900, 220, 0], [300, 200, -900, 1200, 260, 0], [0, 260, -1400, 1600, 300, 0], [-500, 120, -400, 700, 160, 0]], 0x8a8e96);
// ================= Orbit über der Erde =================
const so = new THREE.Scene(); K.stars(so, 9000, -1, 60000, 1.7).material.opacity = 0.7; so.add(new THREE.AmbientLight(0x30343e, 0.6)); const sl = new THREE.DirectionalLight(0xfff2e0, 1.4); sl.position.set(-1, 0.4, 0.5); so.add(sl);
const RE = 600; const EA = K.earth(so, { day, night, topo }, RE); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = V(-1, 0.4, 0.5).normalize(); EA.group.position.set(0, -RE * 1.45, 0);
const CY = cygnus(); so.add(CY); const cyO = new THREE.Object3D(); CY.add(cyO); cyO.position.set(0, 9, 0);
const ISS = MO.iss().g; so.add(ISS); ISS.position.set(0, 20, -160); const issO = new THREE.Object3D(); ISS.add(issO); issO.position.set(0, 12, 0);
const bags = []; K.reseed(21); for (let i = 0; i < 14; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(1 + K.rnd() * 0.6, 0.7 + K.rnd() * 0.5, 0.8 + K.rnd() * 0.5), MO.plain(i % 4 ? 0xb8b2a4 : 0x5a6f88, 0.1, 0.85)); b.userData.d = V(K.rnd() - 0.5, K.rnd() - 0.2, K.rnd() - 0.5).normalize(); b.userData.r = V(K.rnd(), K.rnd(), K.rnd()); so.add(b); bags.push(b); }
const plasma = []; for (let i = 0; i < 22; i++) plasma.push(K.sprite(so, K.glowTex(i % 2 ? "rgba(255,140,60,.9)" : "rgba(255,220,150,.9)"), 3, V(0, 0, 0), 0));
// ================= Mond + Apollo 13 =================
const sm = new THREE.Scene(); K.stars(sm, 9000, -1, 60000, 1.7).material.opacity = 0.75; sm.add(new THREE.AmbientLight(0x30343e, 0.4)); const lm = new THREE.DirectionalLight(0xfff2e0, 2.4); lm.position.set(-1, 0.3, 0.6); sm.add(lm);
const MOON = new THREE.Mesh(new THREE.SphereGeometry(10, 96, 64), new THREE.MeshStandardMaterial({ map: moonT, roughness: 1 })); MOON.position.set(0, 60, 0); sm.add(MOON);
const EAR = K.earth(sm, { day, night, topo }, 14); EAR.group.position.set(0, -60, 0); EAR.U.sun.value = V(-1, 0.3, 0.6).normalize();
const pathP = []; for (let i = 0; i <= 300; i++) { const u = i / 300; let p; if (u < 0.45) { const k = u / 0.45; p = V(lerp(16, 13, k) * Math.cos(k * 0.3), lerp(-46, 60, k), lerp(4, 12, k)); } else if (u < 0.6) { const k = (u - 0.45) / 0.15; const a = k * Math.PI * 1.3; p = V(Math.cos(a) * 13 * (1 - 0.0 * k), 60 + Math.sin(a) * 13, 12 * Math.cos(a)); } else { const k = (u - 0.6) / 0.4; p = V(lerp(-6, -16, k), lerp(70, -46, k), lerp(-8, 4, k)); } pathP.push(p); }
const PL = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pathP), new THREE.LineDashedMaterial({ color: 0xffd23f, dashSize: 2, gapSize: 1.4, transparent: true, opacity: 0.9, toneMapped: false })); PL.computeLineDistances(); sm.add(PL);
const capsule = K.sprite(sm, K.glowTex("rgba(255,240,200,1)"), 3, V(0, 0, 0), 1); const moonO = new THREE.Object3D(); moonO.position.set(0, 60, 0); sm.add(moonO);
// ===== Zeiten =====
const tUm = W("um", 4.5), tAn = W("an", 10.7), tDabei = W("dabei"), tZum = W("zum", 24), tUndV = W("und", 30.1), tDer = W("der", 35.1), tNach = W("nach", 45.1), tDort = W("dort", 48.5), tUndA = W("und", 53), tAber = W("aber", 58), tWuer = W("würdest"), END = 68.2, KARTE = 10.85;
label("Falcon 9", f9O, 2, { t0: W("falcon") - 0.1, t1: tAn - 0.1, size: 54, gap: 18 }); label("Cygnus XL", cyO, 1, { t0: tAn + 0.4, t1: tDabei - 0.1, size: 60, gap: 20 }); label("ISS", issO, 1, { t0: tNach + 0.5, t1: tUndA - 0.1, size: 60, gap: 20 }); label("Mond", moonO, 10, { t0: W("mondmission") - 0.2, t1: tNach - 0.1, size: 48, gap: 12 });
const logo = (f, h = 110) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:14px 28px;margin-bottom:16px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.3, 0.86);
  let scene = sp, pos = V(80, 30, 160), look = V(0, 40, 0), fov = 42; F9.position.y = 4; f9x.visible = false; f9g.material.opacity = 0; smoke.forEach((s) => (s.material.opacity = 0)); CL.forEach((c) => (c.material.opacity = 0));
  EA.group.rotation.y = 2.0 + t * 0.006; EA.clouds.rotation.y = t * 0.003; CY.visible = true; ISS.visible = false; bags.forEach((b) => (b.visible = false)); plasma.forEach((p) => (p.material.opacity = 0)); CY.position.set(0, 0, 0);
  const fire = (y) => { f9x.visible = true; f9x.userData.mat.uniforms.t.value = t; f9x.userData.mat.uniforms.power.value = 1; f9g.material.opacity = 0.8; f9g.position.set(0, y - 2, 0); f9g.scale.setScalar(40);
    smoke.forEach((s, i) => { const k = ((i / smoke.length) + t * 0.25) % 1; s.position.set(Math.sin(i * 7.3) * (6 + k * 120), 4 + k * 30, Math.cos(i * 3.1) * (6 + k * 120)); s.scale.setScalar(20 + k * 90); s.material.opacity = 0.5 * (1 - k) * cl(k * 6); }); };
  if (t < tUm - 0.05) { const f = prog(t, 0, tUm); const a = 0.6 + f * 0.25; pos = V(Math.sin(a) * 150, lerp(10, 25, f), Math.cos(a) * 150); look = V(0, 42, 0); fov = 40; }
  else if (t < tAn - 0.05) { const f = prog(t, tUm, tAn - tUm); const k = cl((t - tUm - 1.0) / 5); const y = 4 + 260 * k * k; F9.position.y = y; fire(y); pos = V(170, lerp(20, 120, k), 230); look = V(0, y + 40, 0); fov = 44; }
  else if (t < tDabei - 0.05) { scene = so; const f = prog(t, tAn, tDabei - tAn); CY.rotation.set(0.3, t * 0.12, 1.3); const a = 0.4 + f * 0.6; const d = lerp(48, 42, f); pos = V(Math.sin(a) * d, 6, Math.cos(a) * d); look = V(0, 1, 0); fov = 44; }
  else if (t < tDer - 0.05) { scene = so; const f = prog(t, tDabei, tDer - tDabei); CY.rotation.set(0.2, 0.5 + t * 0.05, 1.4); bags.forEach((b, i) => { b.visible = true; const k = 7 + (f * 14 + i * 0.7) % 12; b.position.copy(b.userData.d).multiplyScalar(k).add(V(0, 0, 0)); b.rotation.set(b.userData.r.x * t, b.userData.r.y * t, 0); }); pos = V(Math.sin(f * 0.8) * 50, 8, Math.cos(f * 0.8) * 50); look = V(0, 2, 0); fov = 44; }
  else if (t < tNach - 0.05) { scene = sm; const f = prog(t, tDer, tNach - tDer); const k = cl((t - W("kommandant") + 0.3) / 6); capsule.position.copy(pathP[Math.min(300, Math.floor(k * 300))]); capsule.material.opacity = k > 0 ? 1 : 0; EAR.group.rotation.y = t * 0.05; const a = -0.3 + f * 0.5; pos = V(Math.sin(a) * 235, 10, Math.cos(a) * 235); look = V(0, -2, 0); fov = 46; }
  else if (t < tUndA - 0.05) { scene = so; const f = prog(t, tNach, tUndA - tNach); ISS.visible = true; ISS.rotation.y = 0.2; const k = K.eio(cl(f * 1.1)); CY.position.set(lerp(30, 6, k), lerp(-10, 8, k), lerp(-40, -150, k)); CY.rotation.set(Math.PI / 2, 0, 0); pos = V(lerp(70, 50, f), 40, lerp(40, -40, f)); look = V(0, 12, -150); fov = 46; }
  else if (t < tAber - 0.05) { scene = so; const f = prog(t, tUndA, tAber - tUndA); const k = cl((t - W("verglüht") + 0.4) / 3); CY.position.set(lerp(20, -20, f), lerp(20, -40, f), 0); CY.rotation.set(0.5 + t * 0.3, t * 0.4, 1); CY.visible = k < 0.85;
    plasma.forEach((p, i) => { p.material.opacity = k * (0.5 + 0.5 * Math.sin(t * 20 + i)); p.position.copy(CY.position).add(V(Math.sin(i * 2.1) * 3 * k, Math.cos(i * 1.7) * 3 + i * 0.8 * k, Math.sin(i) * 2)); p.scale.setScalar(3 + 6 * k); }); pos = V(-10, 10, 70); look = V(0, -10, 0); fov = 46; }
  else if (t < tWuer - 0.05) { const f = prog(t, tAber, tWuer - tAber); CL.forEach((c, i) => (c.material.opacity = 0.75 * cl((t - tAber - 0.3 - i * 0.3) / 1))); SKY.material.uniforms.t.value.setRGB(0.25, 0.3, 0.38); SKY.material.uniforms.m.value.setRGB(0.45, 0.5, 0.56); const a = 0.3 + f * 0.3; pos = V(Math.sin(a) * 200, 20, Math.cos(a) * 200); look = V(0, 60, 0); fov = 44; }
  else { scene = so; const f = prog(t, tWuer, END - tWuer); ISS.visible = true; CY.visible = false; ISS.rotation.y = 0.2 + f * 0.2; pos = V(lerp(-10, 10, f), 50, lerp(10, -5, f)); look = V(0, 0, -150); fov = 50; }
  if (!(t >= tAber - 0.05 && t < tWuer - 0.05)) { SKY.material.uniforms.t.value.set(0x2a5a9a); SKY.material.uniforms.m.value.set(0x6a9ad0); }
  cam.fov = fov; cam.near = 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("sechzehn") - 0.2, W("falcon") - 0.1, logo("spacex.svg", 50) + "🕓 16:47 Uhr" + sub("deutsche Zeit")); seg(W("fünf", 13.8) - 0.1, W("das", 17) - 0.1, "📦 ~ 5 Tonnen"); seg(W("elefant") - 0.4, tDabei - 0.1, "🐘 = 1 Elefant");
  seg(W("apollo") - 0.1, tNach - 0.1, "🌙 Apollo 13"); seg(W("sechzig") - 0.2, tWuer - 0.1, "☁️ Wetter: 60 %");
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
