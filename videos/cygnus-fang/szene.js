const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(9);
// @modelle
// Neuer Look (30.11.): echte NASA-Erde, hartes Licht, ruhige Kamera, wenig Text
function cygnus() { const g = new THREE.Group(); const pcm = new THREE.Mesh(new THREE.CylinderGeometry(2, 2, 7.6, 48), MO.plain(0xe2e4e7, 0.35, 0.45)); pcm.position.y = 3.8; g.add(pcm);
  for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.CylinderGeometry(2.03, 2.03, 0.12, 48), MO.plain(0xa9adb3, 0.5, 0.4)); r.position.y = 0.6 + i * 1.6; g.add(r); }
  const cap = new THREE.Mesh(new THREE.SphereGeometry(2, 48, 16, 0, Math.PI * 2, 0, Math.PI / 2), MO.plain(0xe2e4e7, 0.35, 0.45)); cap.scale.y = 0.35; cap.position.y = 7.6; g.add(cap);
  const hatch = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 0.8, 0.5, 32), MO.plain(0x8a8f96, 0.6, 0.4)); hatch.position.y = 8.3; g.add(hatch);
  const sm = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.1, 1.8, 48), MO.mliM()); sm.position.y = -0.9; g.add(sm);
  const noz = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.55, 0.8, 24, 1, true), MO.plain(0x2a2c31, 0.7, 0.4, 0.4, { side: THREE.DoubleSide })); noz.position.y = -2.2; g.add(noz);
  for (const s of [-1, 1]) { const boom = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 2.6, 8), MO.plain(0x9aa0a8, 0.7, 0.3)); boom.rotation.z = Math.PI / 2; boom.position.set(s * 3.3, -0.9, 0); g.add(boom);
    const arr = new THREE.Mesh(new THREE.CircleGeometry(3.4, 10), MO.cellM()); arr.material.side = THREE.DoubleSide; arr.position.set(s * 8, -0.9, 0); arr.rotation.y = Math.PI / 2 * 0; g.add(arr); arr.rotation.x = 0; arr.lookAt(arr.position.clone().add(V(0, 0, 1))); }
  return g; }
const sc = new THREE.Scene(); K.stars(sc, 1500, -1, 60000, 1.4).material.opacity = 0.2; sc.add(new THREE.AmbientLight(0x1a1d24, 0.12));
const SUN = V(-1, 0.45, 0.6).normalize(); const L = new THREE.DirectionalLight(0xfff4e6, 3.2); L.position.copy(SUN).multiplyScalar(1000); sc.add(L);
const ear = new THREE.DirectionalLight(0x8fb0ff, 0.35); ear.position.set(0, -1, 0.2); sc.add(ear);
const RE = 600; const EA = K.earth(sc, { day, night, topo }, RE); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = SUN.clone(); EA.group.position.set(0, -RE - 420, 0);
const ISS = MO.iss().g; sc.add(ISS); const issO = new THREE.Object3D(); ISS.add(issO); issO.position.set(0, 14, 0);
const CY = cygnus(); sc.add(CY); const cyO = new THREE.Object3D(); CY.add(cyO); cyO.position.set(0, -4, 0);
const grap = new THREE.Mesh(new THREE.CylinderGeometry(0.25, 0.25, 0.6, 16), MO.plain(0x30333a, 0.6, 0.4)); grap.rotation.z = Math.PI / 2; grap.position.set(2.3, 4.5, 0); CY.add(grap);
// Canadarm2 (2 Ausleger à 7,5 m)
const armM = MO.plain(0xe8e8ea, 0.35, 0.45), jointM = MO.plain(0x9aa0a8, 0.6, 0.35);
const B = V(9, -1.5, 0); const base = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 1.2, 24), jointM); base.position.copy(B); sc.add(base);
const boom = (len) => { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, len, 24), armM); m.rotation.z = Math.PI / 2; m.position.x = len / 2; g.add(m); const j = new THREE.Mesh(new THREE.SphereGeometry(0.5, 24, 16), jointM); j.position.x = len; g.add(j); return g; };
const L1 = 7.6, L2 = 7.6; const b1 = boom(L1), b2 = boom(L2); sc.add(b1); sc.add(b2); const eff = new THREE.Mesh(new THREE.CylinderGeometry(0.4, 0.4, 1.0, 20), jointM); sc.add(eff); const armO = new THREE.Object3D(); sc.add(armO);
const ik = (T) => { const dx = T.x - B.x, dy = T.y - B.y; const d = Math.min(L1 + L2 - 0.02, Math.max(1, Math.hypot(dx, dy))); const a2 = Math.acos((d * d - L1 * L1 - L2 * L2) / (2 * L1 * L2)); const a1 = Math.atan2(dy, dx) - Math.atan2(L2 * Math.sin(a2), L1 + L2 * Math.cos(a2));
  b1.position.copy(B); b1.rotation.z = a1; const el = B.clone().add(V(Math.cos(a1) * L1, Math.sin(a1) * L1, 0)); b2.position.copy(el); b2.rotation.z = a1 + a2; const tip = el.clone().add(V(Math.cos(a1 + a2) * L2, Math.sin(a1 + a2) * L2, 0)); eff.position.copy(tip); eff.rotation.z = a1 + a2 + Math.PI / 2; armO.position.copy(el); };
const hatchGlow = K.sprite(sc, K.glowTex("rgba(255,240,210,1)"), 3, V(0, -3, 0), 0);
// ===== Zeiten =====
const tDer = W("der", 3.6), tJetzt = W("jetzt", 7.7), tDabei = W("dabei"), tDas = W("das", 16.4), tNah = W("der", 19.6), tDann = W("dann", 24.7), tArm = W("jetzt", 27.8), tZwei = W("zwei", 32.9), tGreift = W("der", 37.6), tEin = W("ein", 42.1), tDesh = W("deshalb"), tDanach = W("danach", 50), tBleibt = W("der", 54.7), tWas = W("was", 57.9), END = 63.1, KARTE = 10.9;
label("ISS", issO, 1, { t0: tJetzt + 0.3, t1: tDabei - 0.1, size: 60, gap: 16 }); label("Cygnus", cyO, 1, { t0: tNah + 0.3, t1: tDann + 1.5, size: 52, gap: 12 }); label("Canadarm2", armO, 0.6, { t0: tArm + 0.6, t1: tZwei - 0.1, size: 52, gap: 14 });
const WORDEL = document.getElementById("word");
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.14, 0.95); E.grade.uniforms.flash.value = 0;
  EA.group.rotation.y = 2.2 + t * 0.012; EA.clouds.rotation.y = t * 0.006; CY.rotation.set(0, 0.3, 0); hatchGlow.material.opacity = 0;
  const capY = -21, berthY = -11.3; let cyY = capY; let T = V(13, 4, 0); let pos, look, fov = 40;
  const grapW = () => CY.position.clone().add(V(2.3 + 0.5, 4.5, 0));
  if (t < tDer - 0.05) { const f = prog(t, 0, tDer); cyY = capY; CY.position.set(0, cyY, 0); T = grapW().lerp(V(13, 0, 0), 0.25 * (1 - f)); pos = V(16, 2, 22); look = V(2, -22, 0); fov = 38; }
  else if (t < tJetzt - 0.05) { const f = prog(t, tDer, tJetzt - tDer); CY.position.set(lerp(-60, -40, f), -120, -40); CY.rotation.set(0.3, t * 0.1, 1.1); pos = CY.position.clone().add(V(14, 20, 22)); look = CY.position.clone().add(V(0, -10, 0)); }
  else if (t < tDas - 0.05) { const f = prog(t, tJetzt, tDas - tJetzt); CY.position.set(lerp(-30, -18, f), lerp(-90, -70, f), 0); const a = 0.4 + f * 0.25; pos = V(Math.sin(a) * 150, 110, Math.cos(a) * 150); look = V(0, -60, 0); fov = 42; EA.group.rotation.y = 2.2 + t * (t > tDabei ? 0.03 : 0.012); }
  else if (t < tNah - 0.05) { const f = prog(t, tDas, tNah - tDas); CY.position.set(-12, -60, 0); EA.group.rotation.y = 2.2 + t * 0.03; pos = V(70, 70, 100); look = V(0, -80, 0); fov = 44; }
  else if (t < tArm - 0.05) { const f = K.eio(prog(t, tNah, tDann - tNah)); cyY = lerp(-60, capY, f); CY.position.set(lerp(-12, 0, f), cyY, 0); pos = V(lerp(46, 40, f), 22, lerp(60, 50, f)); look = V(0, lerp(-45, -25, f), 0); }
  else if (t < tGreift - 0.05) { const f = prog(t, tArm, tGreift - tArm); CY.position.set(0, capY, 0); const k = K.eio(cl(f * 1.1)); T = V(13, 0, 0).lerp(grapW(), k * 0.92); pos = V(34, 12, 40); look = V(4, -16, 0); fov = 40; }
  else if (t < tDanach - 0.05) { const f = prog(t, tGreift, tDanach - tGreift); const kg = K.eio(cl((t - tGreift) / 1.6)); const kp = K.eio(cl((t - tGreift - 2.2) / 6)); cyY = lerp(capY, berthY, kp); CY.position.set(0, cyY, 0); T = V(13, 0, 0).lerp(grapW(), 0.92 + 0.08 * kg); if (kg >= 1) T = grapW(); pos = V(lerp(28, 24, f), 10, lerp(32, 28, f)); look = V(2, lerp(-20, -15, f), 0); fov = 40; }
  else if (t < tWas - 0.05) { const f = prog(t, tDanach, tWas - tDanach); CY.position.set(0, berthY, 0); T = grapW(); hatchGlow.material.opacity = 0.5 * cl((t - tDanach - 1) / 1); hatchGlow.position.set(0, -2.6, 0); const a = 0.5 + f * 0.3; pos = V(Math.sin(a) * 42, 14, Math.cos(a) * 42); look = V(0, -16, 0); }
  else { const f = prog(t, tWas, END - tWas); CY.position.set(0, berthY, 0); T = grapW(); const a = 0.8 + f * 0.3; pos = V(Math.sin(a) * 120, 80, Math.cos(a) * 120); look = V(0, -45, 0); fov = 42; }
  ik(T);
  pos.add(shake(t, 0.004 * pos.length())); cam.fov = fov; cam.near = 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(sc, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("achtundzwanzigtausend") - 0.2, tNah - 0.1, "28.000 km/h" + sub("fast 8 km pro Sekunde")); seg(W("zehn") - 0.2, tArm - 0.1, "10 Meter");
  seg(W("achtzehn") - 0.2, tZwei - 0.1, "fast 18 Meter lang"); seg(W("jessica") - 0.2, tGreift - 0.1, "Jessica Watkins" + sub("& Luke Delaney")); seg(W("fünf", 50) - 0.2, tBleibt - 0.1, "5 Tonnen Nachschub");
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
