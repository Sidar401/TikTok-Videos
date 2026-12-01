const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(37);
// @modelle
// Neuer Look (30.11.): echte NASA-Erde, hartes Licht, ruhige Kamera, wenig Text
const loc = (lat, lon, r) => { const la = (lat * Math.PI) / 180, lo = (lon * Math.PI) / 180; return V(Math.cos(la) * Math.cos(lo) * r, Math.sin(la) * r, -Math.cos(la) * Math.sin(lo) * r); };
// ---------- Progress MS (Meter, Nase = +y) ----------
function progress() { const g = new THREE.Group(); const hull = MO.plain(0xd9dcdf, 0.25, 0.5), insul = MO.plain(0x6f7a6c, 0.1, 0.85, 0.2), dark = MO.plain(0x2b2e33, 0.6, 0.45), alu = MO.plain(0xb9bdc4, 0.85, 0.3, 1.0);
  const sm = new THREE.Mesh(new THREE.CylinderGeometry(1.36, 1.36, 2.3, 48), insul); sm.position.y = 1.15; g.add(sm);
  const smr = new THREE.Mesh(new THREE.CylinderGeometry(1.38, 1.38, 0.12, 48), alu); smr.position.y = 2.25; g.add(smr);
  const nz = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.42, 0.6, 24, 1, true), MO.plain(0x3a3c40, 0.7, 0.4, 0.4, { side: THREE.DoubleSide })); nz.position.y = -0.3; g.add(nz);
  const rm = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 1.25, 1.6, 48), insul); rm.position.y = 3.1; g.add(rm);
  for (let i = 0; i < 4; i++) { const a = (i / 4) * 6.283 + 0.4; const tk = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 1.4, 12), dark); tk.position.set(Math.cos(a) * 1.02, 3.1, Math.sin(a) * 1.02); g.add(tk); }
  const cm = new THREE.Mesh(new THREE.SphereGeometry(1.12, 48, 32), insul); cm.scale.y = 1.35; cm.position.y = 5.3; g.add(cm);
  const probe = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.45, 0.8, 24), alu); probe.position.y = 7.0; g.add(probe);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.48, 0.07, 12, 40), alu); ring.rotation.x = Math.PI / 2; ring.position.y = 6.75; g.add(ring);
  for (const s of [-1, 1]) { const ant = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 1.6, 6), alu); ant.position.set(s * 0.7, 6.3, 0.4); ant.rotation.z = s * 0.7; g.add(ant); }
  const wings = []; for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.set(s * 1.36, 1.3, 0); g.add(w); wings.push(w);
    const boom = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.6, 8), alu); boom.rotation.z = Math.PI / 2; boom.position.x = s * 0.3; w.add(boom);
    for (let k = 0; k < 4; k++) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.98, 1.1, 0.04), MO.cellM()); p.position.x = s * (1.1 + k * 1.02); w.add(p); } }
  return g; }
// ---------- Sojus-2 (Meter, Spitze = +y) ----------
function soyuz() { const g = new THREE.Group(); const body = MO.plain(0xd5d8db, 0.2, 0.55), white = MO.plain(0xeef0f2, 0.15, 0.5), dark = MO.plain(0x34373c, 0.6, 0.45);
  const lathe = (pts, mat) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(([r, y]) => new THREE.Vector2(r, y)), 48), mat);
  g.add(lathe([[0.01, 0], [1.0, 0], [1.2, 4], [1.47, 19], [1.4, 26], [0.01, 26]], body));
  const lat = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.38, 1.5, 24, 1, true), MO.plain(0x24262a, 0.6, 0.5, 0.3, { wireframe: true })); lat.position.y = 26.75; g.add(lat);
  g.add(lathe([[0.01, 27.5], [1.33, 27.5], [1.33, 34], [0.01, 34]], body));
  g.add(lathe([[0.01, 34], [1.6, 34], [1.6, 38.6], [1.1, 41.2], [0.3, 42.4], [0.01, 42.6]], white));
  const boosters = []; for (let i = 0; i < 4; i++) { const a = (i / 4) * 6.283 + 0.785; const b = new THREE.Group(); g.add(b); b.position.set(Math.cos(a) * 2.35, 0, Math.sin(a) * 2.35);
    const m = lathe([[0.01, 0], [1.34, 0], [1.2, 6], [0.6, 16], [0.08, 19.6], [0.01, 19.7]], body); b.add(m); b.rotation.z = Math.cos(a) * 0.055; b.rotation.x = -Math.sin(a) * 0.055;
    const n = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.9, 0.6, 24), dark); n.position.y = -0.3; b.add(n); boosters.push(b); }
  const core = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.85, 0.6, 24), dark); core.position.y = -0.3; g.add(core);
  return g; }
// ---------- Szene: Umlaufbahn (Erde unten) ----------
const sc = new THREE.Scene(); K.stars(sc, 1500, -1, 60000, 1.4).material.opacity = 0.2; sc.add(new THREE.AmbientLight(0x1a1d24, 0.12));
const SUN = V(-1, 0.45, 0.6).normalize(); const L = new THREE.DirectionalLight(0xfff4e6, 3.2); L.position.copy(SUN).multiplyScalar(1000); sc.add(L);
const ear = new THREE.DirectionalLight(0x8fb0ff, 0.35); ear.position.set(0, -1, 0.2); sc.add(ear);
const RE = 600; const EA = K.earth(sc, { day, night, topo }, RE); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = SUN.clone(); EA.group.position.set(0, -RE - 420, 0);
const STN = new THREE.Group(); sc.add(STN); const ISS = MO.iss().g; STN.add(ISS); const issO = new THREE.Object3D(); ISS.add(issO); issO.position.set(0, 10, 0);
const PR = progress(); sc.add(PR); const prO = new THREE.Object3D(); PR.add(prO); prO.position.set(0, 3.5, 0);
const prX = MO.exhaust(9, 0.35, [1, 0.92, 0.8], [1, 0.5, 0.2]); prX.position.y = -0.55; PR.add(prX);
const DOCK = V(0, -4, 15.4); // Heck des Hauptmoduls (Swesda)
const hatchGlow = K.sprite(sc, K.glowTex("rgba(255,240,210,1)"), 4, V(0, 0, 0), 0);
const bags = []; for (let i = 0; i < 9; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.5, 0.5), MO.plain(0xeeeeea, 0.05, 0.9, 0.2)); b.visible = false; sc.add(b); bags.push(b); }
// Wiedereintritt: Plasma-Hülle + Trümmer
const plas = MO.exhaust(46, 4.2, [1, 0.95, 0.8], [1, 0.42, 0.1]); sc.add(plas); const plG = K.sprite(sc, K.glowTex("rgba(255,170,80,1)"), 30, V(0, 0, 0), 0);
const parts = []; for (let i = 0; i < 4; i++) { const m = new THREE.Mesh(new THREE.DodecahedronGeometry(0.9 + 0.3 * i, 0), MO.plain(0x3a2a22, 0.3, 0.8, 0.2, { emissive: 0xff7a30, emissiveIntensity: 1.2 })); const x = MO.exhaust(24, 1.1, [1, 0.95, 0.8], [1, 0.45, 0.12]); sc.add(m); sc.add(x); parts.push({ m, x, g: K.sprite(sc, K.glowTex("rgba(255,180,90,1)"), 9, V(0, 0, 0), 0), d: V(-1, (i - 1.5) * 0.09, (i % 2 ? 1 : -1) * 0.07) }); }
// ---------- Szene: Start (Sojus über der Erde) ----------
const scL = new THREE.Scene(); K.stars(scL, 900, -1, 60000, 1.2).material.opacity = 0.12; scL.add(new THREE.AmbientLight(0x1a1d24, 0.15));
const SUNL = V(-0.5, 0.8, 0.4).normalize(); const LL = new THREE.DirectionalLight(0xfff4e6, 3.0); LL.position.copy(SUNL).multiplyScalar(1000); scL.add(LL);
const RL = 9000; const EL = K.earth(scL, { day, night, topo }, RL); EL.group.children[EL.group.children.length - 1].scale.setScalar(0.93); EL.U.sun.value = SUNL.clone(); EL.group.children[EL.group.children.length - 1].visible = false; EL.group.position.set(0, -RL - 1400, 0);
EL.group.quaternion.setFromUnitVectors(loc(45.96, 63.31, 1).normalize(), V(0, 1, 0));
const SJ = soyuz(); scL.add(SJ); const sjX = MO.exhaust(70, 3.6); sjX.position.y = -0.6; SJ.add(sjX); const sjG = K.sprite(scL, K.glowTex("rgba(255,200,140,1)"), 40, V(0, 0, 0), 0);
const trail = []; for (let i = 0; i < 46; i++) trail.push(K.sprite(scL, K.glowTex("rgba(235,235,240,.55)"), 10, V(0, 0, 0), 0));
// ---------- Szene: Globus (Baikonur, Point Nemo) ----------
const scG = new THREE.Scene(); K.stars(scG, 1800, -1, 50000, 1.4).material.opacity = 0.22; scG.add(new THREE.AmbientLight(0x1a1d24, 0.1));
const SUNG = V(-0.4, 0.3, 1).normalize(); const LG = new THREE.DirectionalLight(0xfff4e6, 3.0); LG.position.copy(SUNG).multiplyScalar(500); scG.add(LG);
const RG = 10; const EG = K.earth(scG, { day, night, topo }, RG); EG.group.children[EG.group.children.length - 1].scale.setScalar(0.93); EG.U.sun.value = SUNG.clone();
const qB = new THREE.Quaternion().setFromUnitVectors(loc(45.96, 63.31, 1).normalize(), V(0, 0.25, 1).normalize());
const qN = new THREE.Quaternion().setFromUnitVectors(loc(-48.88, -123.39, 1).normalize(), V(0, 0.15, 1).normalize());
const baiO = new THREE.Object3D(); baiO.position.copy(loc(45.96, 63.31, RG * 1.01)); EG.mesh.add(baiO);
const nemO = new THREE.Object3D(); nemO.position.copy(loc(-48.88, -123.39, RG * 1.01)); EG.mesh.add(nemO);
const pin = (o, col) => { const s = K.sprite(EG.mesh, K.glowTex(col), 0.9, o.position.clone(), 0); return s; };
const baiP = pin(baiO, "rgba(255,210,120,1)"), nemP = pin(nemO, "rgba(255,150,70,1)");
const ringM = new THREE.MeshBasicMaterial({ color: 0xffd36a, transparent: true, opacity: 0, toneMapped: false }); {
  const c = loc(-48.88, -123.39, 1).normalize(); const u = V(0, 1, 0).cross(c).normalize(), w = c.clone().cross(u).normalize(); const th = 2700 / 6371; const pts = [];
  for (let i = 0; i < 128; i++) { const p = (i / 128) * 6.2832; pts.push(c.clone().multiplyScalar(Math.cos(th)).add(u.clone().multiplyScalar(Math.cos(p) * Math.sin(th))).add(w.clone().multiplyScalar(Math.sin(p) * Math.sin(th))).multiplyScalar(RG * 1.006)); }
  const ring = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 256, 0.035, 8, true), ringM); EG.mesh.add(ring); }
const fall = []; for (let i = 0; i < 7; i++) { const tr = []; for (let k = 0; k < 7; k++) tr.push(K.sprite(scG, K.glowTex("rgba(255,170,80,1)"), 0.32 - k * 0.03, V(0, 0, 0), 0)); fall.push(tr); }
// ===== Zeiten =====
const tHeute = W("heute"), tEr = W("er", 8.5), tAn = W("an", 12.7), tEssen = W("essen"), tDas = W("das", 19.5), tMit = W("mit", 25), tDenn = W("denn", 29), tWas = W("was", 33.5), tNach = W("nach", 39), tDann = W("dann", 43), tFeuer = W("feuerball"), tWas2 = W("was", 46.9), tBis = W("bis", 51.5), tZu = W("zu", 56), END = 61.6, KARTE = tAn;
label("Baikonur", baiO, 0.3, { t0: tEr + 1.6, t1: tAn - 0.1, size: 56, gap: 14 }); label("Progress", prO, 2, { t0: tAn + 0.4, t1: tEssen - 0.1, size: 58, gap: 14 });
label("ISS", issO, 1, { t0: tDas + 0.4, t1: W("dockt") - 0.1, size: 58, gap: 16 }); label("Point Nemo", nemO, 0.3, { t0: W("einsamsten") - 0.1, t1: tZu - 0.1, size: 54, gap: 14 });
const WORDEL = document.getElementById("word");
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
const qPR = new THREE.Quaternion().setFromEuler(new THREE.Euler(-Math.PI / 2, 0, 0)); // Nase -> -z (zur ISS)
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.14, 0.95); E.grade.uniforms.flash.value = 0;
  EA.group.rotation.y = 2.2 + t * 0.012; EA.clouds.rotation.y = t * 0.006; STN.position.set(0, 0, 0); STN.visible = true; PR.visible = true; PR.scale.setScalar(1);
  prX.visible = false; plas.visible = false; plG.material.opacity = 0; hatchGlow.material.opacity = 0; bags.forEach((b) => (b.visible = false)); parts.forEach((p) => { p.m.visible = false; p.x.visible = false; p.g.material.opacity = 0; });
  baiP.material.opacity = 0; nemP.material.opacity = 0; ringM.opacity = 0; fall.forEach((tr) => tr.forEach((s) => (s.material.opacity = 0)));
  let scene = sc, pos, look, fov = 40;
  const docked = () => { PR.quaternion.copy(qPR); PR.position.copy(DOCK).add(V(0, 0, 7.3)); };
  const reentry = (f, tt, split) => { // Progress als Feuerball, fliegt nach -x
    STN.visible = false; const P = V(lerp(40, -40, f), -260 - 30 * f, 0); PR.position.copy(P); PR.rotation.set(0.3 + tt * 0.4, tt * 0.3, Math.PI / 2 + 0.2);
    plas.visible = true; plas.position.copy(P).add(V(-3, 0, 0)); plas.rotation.set(0, 0, Math.PI / 2); plas.userData.mat.uniforms.t.value = tt; plas.userData.mat.uniforms.power.value = 1 - 0.6 * split;
    plG.position.copy(P).add(V(-2, 0, 0)); plG.scale.setScalar(26 + 3 * Math.sin(tt * 9)); plG.material.opacity = 0.9;
    if (split > 0) { PR.scale.setScalar(1 - 0.7 * split); parts.forEach((p, i) => { const q = P.clone().add(p.d.clone().multiplyScalar(split * 26)).add(V(i * 2.5 * split, 0, 0)); p.m.visible = true; p.m.position.copy(q); p.m.rotation.set(tt * (1 + i), tt * 0.7, i);
      p.x.visible = true; p.x.position.copy(q); p.x.rotation.set(0, 0, Math.PI / 2); p.x.userData.mat.uniforms.t.value = tt + i; p.x.userData.mat.uniforms.power.value = split; p.g.position.copy(q); p.g.material.opacity = split; }); }
    return P; };
  if (t < tHeute - 0.05) { // Hook: Feuerball
    const f = prog(t, 0, tHeute); const P = reentry(0.35 + 0.15 * f, t, 0); pos = P.clone().add(V(lerp(-20, -16, f), 6, 30)); look = P.clone().add(V(-1, -5, 0)); fov = 46;
  } else if (t < tEr - 0.05) { // Start der Sojus
    scene = scL; const f = prog(t, tHeute, tEr - tHeute); const y = lerp(0, 70, K.eio(f) * 0.6 + f * 0.4); SJ.position.set(0, y, 0); SJ.rotation.set(0, 0.3, 0);
    sjX.userData.mat.uniforms.t.value = t; sjX.userData.mat.uniforms.power.value = 1; sjG.position.set(0, y - 3, 0); sjG.scale.setScalar(46); sjG.material.opacity = 0.85;
    trail.forEach((s, i) => { const k = i / trail.length; s.position.set(Math.sin(i * 2.1) * (1 + k * 6), y - 8 - k * 260, Math.cos(i * 1.7) * (1 + k * 6)); s.scale.setScalar(8 + k * 40); s.material.opacity = 0.42 * (1 - k); });
    pos = V(lerp(70, 62, f), y + 30, lerp(78, 70, f)); look = V(0, y + 8, 0); fov = 40;
  } else if (t < tAn - 0.05) { // Globus: Baikonur
    scene = scG; const f = K.eio(prog(t, tEr, tAn - tEr)); EG.group.quaternion.copy(qB); EG.clouds.rotation.y = t * 0.004; baiP.material.opacity = cl((t - tEr - 1.2) / 0.6) * (0.75 + 0.25 * Math.sin(t * 5));
    pos = V(0, lerp(6, 3.5, f), lerp(42, 24, f)); look = V(0, lerp(1.5, 2.3, f), 0); fov = 36;
  } else if (t < tDas - 0.05) { // Progress im Orbit
    const f = prog(t, tAn, tDas - tAn); STN.visible = false; PR.position.set(lerp(-6, 6, f), -40, 0); PR.rotation.set(0.25, 0.6 + f * 0.5, -1.35);
    const a = 0.3 + f * 0.5; pos = PR.position.clone().add(V(Math.sin(a) * 26, 7, Math.cos(a) * 26)); look = PR.position.clone().add(V(0, -2, 0)); fov = 38;
  } else if (t < tMit - 0.05) { // Anflug + automatisches Andocken
    const f = prog(t, tDas, tMit - tDas); const kd = K.eio(cl((t - tDas) / (W("an", 24) - tDas))); PR.quaternion.copy(qPR); PR.position.copy(DOCK).add(V(0, 0, lerp(70, 7.3, kd)));
    pos = V(lerp(62, 48, f), 16, lerp(100, 72, f)); look = V(0, -4, lerp(48, 24, f)); fov = 40;
  } else if (t < tDenn - 0.05) { // Triebwerk schiebt die Station hoch
    const f = prog(t, tMit, tDenn - tMit); docked(); const lift = 6 * K.eio(cl((t - tMit - 0.8) / 3.6)); STN.position.y = lift; PR.position.y += lift;
    prX.visible = true; prX.userData.mat.uniforms.t.value = t; prX.userData.mat.uniforms.power.value = cl((t - tMit - 0.4) / 0.4);
    const a = 0.9 + f * 0.25; pos = V(Math.sin(a) * 60, 6, Math.cos(a) * 60 + 10); look = V(0, -2 + lift * 0.5, 10); fov = 42;
  } else if (t < tWas - 0.05) { // ISS sinkt langsam
    const f = prog(t, tDenn, tWas - tDenn); docked(); STN.position.y = -8 * f; PR.position.y -= 8 * f; const a = 0.6 + f * 0.2; pos = V(Math.sin(a) * 240, 60, Math.cos(a) * 240); look = V(0, -70, 0); fov = 44;
  } else if (t < tNach - 0.05) { // Rate-Frage: Frachter löst sich
    const f = prog(t, tWas, tNach - tWas); docked(); PR.position.z += 14 * K.eio(f); const a = 1.0 + f * 0.25; pos = V(Math.sin(a) * 52, 18, Math.cos(a) * 52 + 10); look = V(0, -6, 16); fov = 40;
  } else if (t < tDann - 0.05) { // voll mit Müll
    const f = prog(t, tNach, tDann - tNach); docked(); hatchGlow.position.copy(DOCK).add(V(0, 0, 0.4)); hatchGlow.material.opacity = 0.55;
    bags.forEach((b, i) => { const k = cl((t - tNach - 0.4 - i * 0.32) / 1.1); b.visible = k > 0 && k < 1; b.position.copy(DOCK).add(V(lerp(-2.4 + (i % 3) * 2.4, 0, k), lerp(4 + (i % 2) * 1.5, 0, k), lerp(-9, 1.5, k))); b.rotation.set(i + t * 0.5, i * 0.7 + t * 0.3, 0); b.scale.setScalar(1 - 0.6 * k); });
    pos = DOCK.clone().add(V(13, 9, 15)); look = DOCK.clone().add(V(0, 0, 2)); fov = 40;
  } else if (t < tWas2 - 0.05) { // Wiedereintritt
    const f = prog(t, tDann, tWas2 - tDann); const split = K.eout(cl((t - tFeuer - 0.2) / 1.4)); const P = reentry(0.1 + f * 0.8, t, split); pos = P.clone().add(V(lerp(-30, -38, f), lerp(10, 14, f), lerp(40, 48, f))); look = P.clone().add(V(10, -6, 0)); fov = 46;
  } else { // Globus: Point Nemo
    scene = scG; EG.group.quaternion.copy(qN); EG.clouds.rotation.y = t * 0.004; const f = K.eio(prog(t, tWas2, END - tWas2));
    nemP.material.opacity = cl((t - tWas2 - 1.6) / 0.6) * (0.75 + 0.25 * Math.sin(t * 5));
    const nw = new THREE.Vector3(); nemO.getWorldPosition(nw);
    fall.forEach((tr, i) => { const k0 = (t - tWas2 - i * 0.35) / 2.2; tr.forEach((s, k) => { const kk = cl(k0 - k * 0.04); if (kk <= 0 || kk >= 1) return; const dir = nw.clone().normalize(); const side = V(1, 0.3, 0).cross(dir).normalize().multiplyScalar((i - 3) * 0.35 * (1 - kk));
      s.position.copy(dir.multiplyScalar(RG * lerp(1.5, 1.01, kk))).add(side).add(V(lerp(-3, 0, kk), 0, 0)); s.material.opacity = (1 - k / 7) * (1 - cl((kk - 0.85) / 0.15)); }); });
    ringM.opacity = 0.9 * cl((t - tBis - 0.2) / 0.8);
    if (t < tBis) { pos = V(0, 1.6, lerp(40, 34, cl((t - tWas2) / (tBis - tWas2)))); look = V(0, 1.5, 0); } else { const g = K.eio(prog(t, tBis, END - tBis)); pos = V(0, lerp(1.6, 1.2, g), lerp(34, 46, g)); look = V(0, lerp(1.5, 1.0, g), 0); }
    fov = 36;
  }
  pos.add(shake(t, 0.004 * pos.length())); cam.fov = fov; cam.near = 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(tEssen - 0.1, tDas - 0.1, "2,5 Tonnen" + sub("Essen · Wasser · Sauerstoff · Treibstoff")); seg(W("automatisch") - 0.2, tMit - 0.1, "Automatisch" + sub("ganz ohne Pilot"));
  seg(W("feuerball") - 0.2, tWas2 - 0.1, "Feuerball"); seg(W("zweitausendsiebenhundert") - 0.3, tZu - 0.1, "2.700 km" + sub("bis zum nächsten Land"));
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
