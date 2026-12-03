const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(404);
// @modelle
const sunT = await tex("sun.jpg"), mwT = await tex("stars_milky_way.jpg");
// ===== Sternschnuppen-Streifen (Kopf hell, Schweif verblasst) =====
const streakTex = (() => { const c = document.createElement("canvas"); c.width = 512; c.height = 64; const g = c.getContext("2d"); const id = g.createImageData(512, 64); const a = id.data;
  for (let x = 0; x < 512; x++) for (let y = 0; y < 64; y++) { const u = x / 511, v = (y - 31.5) / 31.5; const head = Math.exp(-Math.pow((1 - u) * 40, 2)); const w = 0.12 + 0.88 * u; const vv = Math.exp(-(v * v) / (w * w * 0.3));
    const al = Math.min(1, (Math.pow(u, 2.2) * 0.9 + head * 1.5) * vv); const i = (y * 512 + x) * 4; a[i] = 255; a[i + 1] = 245 - 25 * (1 - u); a[i + 2] = 225 - 60 * (1 - u); a[i + 3] = al * 255; }
  g.putImageData(id, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const mkStreak = (scene) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: streakTex, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, side: THREE.DoubleSide, color: new THREE.Color(2.2, 2.2, 2.2) })); m.matrixAutoUpdate = false; m.frustumCulled = false; scene.add(m); return m; };
const setStreak = (m, H, T, w, op) => { if (op <= 0.003) { m.visible = false; return; } m.visible = true; const c = H.clone().add(T).multiplyScalar(0.5); const x = H.clone().sub(T); const L = x.length(); x.normalize();
  const toC = cam.position.clone().sub(c).normalize(); const y = new THREE.Vector3().crossVectors(toC, x).normalize(); const z = new THREE.Vector3().crossVectors(x, y);
  m.matrix.makeBasis(x.multiplyScalar(L), y.multiplyScalar(w), z); m.matrix.setPosition(c); m.matrixWorldNeedsUpdate = true; m.material.opacity = op; };
const hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
// ================= Nachthimmel über Hügeln =================
const sg = new THREE.Scene(); sg.fog = new THREE.FogExp2(0x070a12, 0.0009);
{ const sk0 = K.sky(sg, 0x02040c, 0x081024, 0x22304a, 2700); sk0.renderOrder = -3;
  const sky = new THREE.Mesh(new THREE.SphereGeometry(2600, 64, 48), new THREE.MeshBasicMaterial({ map: mwT, side: THREE.BackSide, color: new THREE.Color(4.2, 4.2, 4.6), transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending })); sky.renderOrder = -1;
  const MWD = V(0.15, 0.5, -1).normalize(); sky.quaternion.setFromUnitVectors(V(1, 0, 0), MWD).premultiply(new THREE.Quaternion().setFromAxisAngle(MWD, 1.0)); sg.add(sky); }
{ const st = K.stars(sg, 14000, 0.0, 2400, 2.0); st.material.opacity = 0.9; st.renderOrder = -2; }
sg.add(new THREE.AmbientLight(0x1a2236, 0.9)); const moonL = new THREE.DirectionalLight(0x8fa6d6, 0.35); moonL.position.set(-1, 0.6, -0.4); sg.add(moonL);
{ const geo = new THREE.PlaneGeometry(6000, 6000, 220, 220); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); const d = Math.hypot(x, z); let h = Math.sin(x * 0.004 + 1.3) * 26 + Math.sin(z * 0.006 + x * 0.002) * 18 + Math.sin(x * 0.017 + z * 0.011) * 5; h *= Math.min(1, Math.max(0, (d - 60) / 400)); p.setY(i, h - 4); }
  geo.computeVertexNormals(); sg.add(new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x0c1018, roughness: 1 }))); }
{ K.reseed(12); const n = 900; const tg = new THREE.ConeGeometry(1, 3.2, 7); tg.translate(0, 1.6, 0); const im = new THREE.InstancedMesh(tg, new THREE.MeshStandardMaterial({ color: 0x06080c, roughness: 1 }), n); const M = new THREE.Matrix4();
  for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (K.rnd() - 0.5) * 2.6; const r = 320 + K.rnd() * 900; const x = Math.cos(a) * r, z = Math.sin(a) * r; const h = Math.sin(x * 0.004 + 1.3) * 26 + Math.sin(z * 0.006 + x * 0.002) * 18 + Math.sin(x * 0.017 + z * 0.011) * 5 - 4; const s = 3 + K.rnd() * 4;
    M.compose(V(x, h - 1, z), new THREE.Quaternion(), V(s * 0.8, s * (1.6 + K.rnd()), s * 0.8)); im.setMatrixAt(i, M); } sg.add(im); }
K.sprite(sg, K.glowTex("rgba(255,170,90,.35)"), 900, V(900, 10, -1700), 0.35); // ferne Stadt am Horizont
const RD = V(0.22, 0.72, -0.66).normalize(); const radO = new THREE.Object3D(); radO.position.copy(RD.clone().multiplyScalar(1500)); sg.add(radO);
const GM = []; for (let i = 0; i < 46; i++) GM.push(mkStreak(sg));
const upAx = V(0, 1, 0);
const skyMeteors = (t, rate, camP) => { const base = new THREE.Vector3().crossVectors(RD, upAx).normalize(), base2 = new THREE.Vector3().crossVectors(RD, base).normalize();
  GM.forEach((m, i) => { if (i >= Math.round(GM.length * rate)) { m.visible = false; return; } const per = 1.6 + hash(i) * 3.2, ph = hash(i + 50); const cyc = t / per + ph, k = Math.floor(cyc), loc = (cyc - k) * per; const dur = 0.45 + hash(i * 3 + k) * 0.7;
    if (loc > dur) { m.visible = false; return; } const p = loc / dur; const phi = hash(i * 7 + k * 13) * 6.283, a0 = 0.12 + hash(i * 11 + k) * 0.55, da = 0.22 + hash(i + k * 5) * 0.3;
    const u = base.clone().multiplyScalar(Math.cos(phi)).add(base2.clone().multiplyScalar(Math.sin(phi))); const dirAt = (a) => RD.clone().multiplyScalar(Math.cos(a)).add(u.clone().multiplyScalar(Math.sin(a)));
    const ah = a0 + da * p, at = Math.max(a0, ah - da * 0.55); const D = 1500; const H = camP.clone().add(dirAt(ah).multiplyScalar(D)), T = camP.clone().add(dirAt(at).multiplyScalar(D)); const big = hash(i * 17 + k) > 0.85 ? 2.2 : 1;
    setStreak(m, H, T, 16 * big, Math.min(1, Math.sin(Math.PI * p) * 1.4)); }); };
// ================= Erde im All =================
const se = new THREE.Scene(); K.stars(se, 9000, -1, 60000, 1.7).material.opacity = 0.75;
const EA = K.earth(se, { day, night, topo }, 60); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = V(-0.8, 0.3, 0.5).normalize();
const EM = []; for (let i = 0; i < 30; i++) EM.push(mkStreak(se));
const dustN = 26000, dustP = new Float32Array(dustN * 3); { K.reseed(77); for (let i = 0; i < dustN; i++) { const x = (K.rnd() - 0.5) * 3200; const g = () => (K.rnd() + K.rnd() + K.rnd() - 1.5) * 70; dustP[i * 3] = x; dustP[i * 3 + 1] = g() * 0.6 + x * 0.05; dustP[i * 3 + 2] = g() - 260; } }
const dG = new THREE.BufferGeometry(); dG.setAttribute("position", new THREE.BufferAttribute(dustP, 3)); const DUST = new THREE.Points(dG, new THREE.PointsMaterial({ color: 0xffd9a8, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); DUST.frustumCulled = false; se.add(DUST);
const eaO = new THREE.Object3D(); se.add(eaO);
// ================= Komet =================
const sc = new THREE.Scene(); K.stars(sc, 10000, -1, 60000, 1.7).material.opacity = 0.75; sc.add(new THREE.AmbientLight(0x30343e, 0.8)); const lc = new THREE.DirectionalLight(0xfff2e0, 2.4); lc.position.set(-1, 0.2, 0.3); sc.add(lc);
const COM = new THREE.Group(); sc.add(COM); const nuc = MO.asteroid({ r: 1, seed: 11, craters: 30 }); COM.add(nuc); const comO = new THREE.Object3D(); COM.add(comO);
K.sprite(COM, K.glowTex("rgba(170,225,255,.7)"), 7, V(0, 0, 0), 0.55); K.sprite(COM, K.glowTex("rgba(120,200,255,.35)"), 16, V(0, 0, 0), 0.4);
const tailN = 5000, tailP = new Float32Array(tailN * 3); { K.reseed(3001); const anti = V(1, -0.13, -0.3).normalize(); for (let i = 0; i < tailN; i++) { const k = K.rnd(), a = K.rnd() - 0.5, b = K.rnd() - 0.5; const L = 60 * Math.pow(k, 1.3); const sp = 0.2 + L * 0.1; tailP[i * 3] = anti.x * L + a * sp; tailP[i * 3 + 1] = anti.y * L + b * sp; tailP[i * 3 + 2] = anti.z * L + (a - b) * sp * 0.5; } }
{ const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(tailP, 3)); const p = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xa8dcff, size: 3, sizeAttenuation: false, transparent: true, opacity: 0.6, blending: THREE.AdditiveBlending, depthWrite: false })); p.frustumCulled = false; COM.add(p); }
K.sprite(sc, K.glowTex("rgba(255,230,180,1)"), 3000, V(-30000, 4000, 9000), 0.9);
const PROTO = [0, 1, 2, 3, 4].map((i) => MO.asteroid({ r: 1, seed: 200 + i * 37, craters: 5, stretch: V(1.2 - i * 0.05, 0.75 + i * 0.05, 1) }));
const rock = (r, i) => { const m = new THREE.Mesh(PROTO[i % 5].geometry, PROTO[i % 5].material); m.scale.setScalar(r); return m; };
// ================= Phaethon an der Sonne =================
const sp = new THREE.Scene(); K.stars(sp, 10000, -1, 60000, 1.7).material.opacity = 0.75; sp.add(new THREE.AmbientLight(0x2a2e3a, 0.25));
const SUNP = V(-420, 40, -160); const sunL = new THREE.DirectionalLight(0xfff0dc, 3.2); sunL.position.copy(SUNP); sp.add(sunL);
const SUN = new THREE.Mesh(new THREE.SphereGeometry(90, 64, 48), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.5, 1.1, 0.7), toneMapped: false })); SUN.position.copy(SUNP); sp.add(SUN);
const sunG = K.sprite(sp, K.glowTex("rgba(255,190,110,1)"), 520, SUNP, 0.85);
const PH = MO.asteroid({ r: 10, seed: 31, craters: 40, top: true }); sp.add(PH); const phO = new THREE.Object3D(); sp.add(phO); phO.position.set(0, 10, 0);
const heat = K.sprite(sp, K.glowTex("rgba(255,120,40,1)"), 34, V(0, 0, 0), 0); const heatL = new THREE.PointLight(0xff7a30, 0, 120, 1.5); sp.add(heatL);
const chips = []; { K.reseed(91); for (let i = 0; i < 26; i++) { const c = rock(0.35 + K.rnd() * 0.7, i); c.userData = { d: V(K.rnd() * 0.6 + 0.6, (K.rnd() - 0.5) * 0.8, (K.rnd() - 0.2) * 0.9).normalize(), v: 1 + K.rnd() * 2.5, o: K.rnd(), r: V(K.rnd(), K.rnd(), K.rnd()) }; sp.add(c); chips.push(c); } }
const pdN = 9000, pdP = new Float32Array(pdN * 3), pdS = []; { K.reseed(93); for (let i = 0; i < pdN; i++) pdS.push([K.rnd(), V(K.rnd() * 0.5 + 0.7, (K.rnd() - 0.5) * 0.7, (K.rnd() - 0.3) * 0.8).normalize(), K.rnd()]); }
const pdG = new THREE.BufferGeometry(); pdG.setAttribute("position", new THREE.BufferAttribute(pdP, 3)); const PD = new THREE.Points(pdG, new THREE.PointsMaterial({ color: 0xffc28a, size: 2, sizeAttenuation: false, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); PD.frustumCulled = false; sp.add(PD);
// ================= Körnchen =================
const sk = new THREE.Scene(); K.stars(sk, 9000, -1, 60000, 1.7).material.opacity = 0.7; sk.add(new THREE.AmbientLight(0x30343e, 0.6)); const lk = new THREE.DirectionalLight(0xfff0dc, 2.6); lk.position.set(-2, 1, 1); sk.add(lk);
const grains = []; { K.reseed(55); for (let i = 0; i < 70; i++) { const g = rock(0.12 + K.rnd() * 0.22, i); g.position.set((K.rnd() - 0.5) * 9, (K.rnd() - 0.5) * 16, -K.rnd() * 14); g.userData = { r: V(K.rnd(), K.rnd(), K.rnd()), v: 0.2 + K.rnd() * 0.4 }; sk.add(g); grains.push(g); } }
const grO = new THREE.Object3D(); sk.add(grO); grO.position.set(0, 0.2, 2);
const hero = MO.asteroid({ r: 0.55, seed: 333, craters: 6, stretch: V(1.3, 0.8, 1) }); hero.position.set(0, -0.2, 2); sk.add(hero);
// ===== Zeiten =====
const tAb2 = W("ab", 1.5), tDas = W("das", 6), tAm = W("am", 10), tUnter = W("unter"), tBes = W("das", 20.5), tDiese = W("diese"), tWas = W("was", 26), tAnt = W("die", 31), tEr = W("er", 36.5), tErde = W("die", 43), tKorn = W("die", 46.5), tAber = W("aber", 49.5), tBest = W("am", 55), tZu = W("zu", 59), END = 64.4, KARTE = 10.45;
label("Komet", comO, 2, { t0: tBes + 1, t1: tWas - 0.1, size: 54, gap: 18 });
label("Phaethon", phO, 4, { t0: W("phaethon") - 0.2, t1: tEr - 0.1, size: 58, gap: 18 }); label("Sonne", SUN, 90, { t0: tEr + 0.6, t1: tErde - 0.1, size: 50, gap: 14 }); label("Erde", eaO, 60, { t0: tErde + 0.4, t1: tKorn - 0.1, size: 52, gap: 16 });
label("Sandkorn-groß", grO, 0.6, { t0: tKorn + 0.6, t1: tAber - 0.1, size: 50, gap: 14 });
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.32, 0.86);
  let scene = sg, pos = V(0, 6, 0), look = V(0, 6, 0).add(V(0.25, 0.55, -1).multiplyScalar(100)), fov = 56, rate = 0.5;
  const ground = (f, a, b, up, r) => { up = up * 0.6; pos = V(0, 6, 0); const yaw = lerp(a, b, f); look = V(0, 6, 0).add(V(Math.sin(yaw), up, -Math.cos(yaw)).multiplyScalar(100)); rate = r; };
  DUST.material.opacity = 0;
  if (t < tAb2) { ground(prog(t, 0, tAb2), 0.1, 0.16, 0.62, 1); }
  else if (t < tDas) { ground(K.eio(prog(t, tAb2, tDas - tAb2)), 0.16, 0.3, 0.75, 0.75); fov = 60; }
  else if (t < tAm) { const f = prog(t, tDas, tAm - tDas); ground(f, -0.25, 0.1, 0.38, 0.85); fov = 64; }
  else if (t < tUnter) { const f = prog(t, tAm, tUnter - tAm); ground(f, 0.4, 0.55, 0.5, 0.6); }
  else if (t < tBes) { const f = prog(t, tUnter, tBes - tUnter); ground(f, 0.2, 0.32, 0.7, 0.5 + 0.5 * f); fov = lerp(56, 66, f); }
  else if (t < tWas) { scene = sc; const f = prog(t, tBes, tWas - tBes); COM.position.set(lerp(-3, 3, f), 0, 0); comO.position.set(0, 1, 0); nuc.rotation.y = t * 0.3; pos = V(lerp(-6, 0, f), 5, 30); look = COM.position.clone().add(V(4, -2, 0)); fov = 44;
    if (t > tDiese) E.grade.uniforms.flash.value = 0; }
  else if (t < tAnt) { const f = prog(t, tWas, tAnt - tWas); ground(f, -0.1, 0.12, 0.6, 0.7); }
  else if (t < tEr) { scene = sp; const f = K.eio(prog(t, tAnt, tEr - tAnt)); PH.rotation.set(0.3, t * 0.25, 0.1); PH.position.set(0, 0, 0); phO.position.set(0, 10, 0); pos = V(lerp(-30, -24, f), lerp(8, 5, f), lerp(34, 26, f)); look = V(0, 2, 0); fov = 44; }
  else if (t < tErde) { scene = sp; const f = prog(t, tEr, tErde - tEr); PH.rotation.set(0.3, t * 0.25, 0.1); PH.position.set(lerp(-20, 30, f) - 120, 0, lerp(20, 0, f)); phO.position.copy(PH.position).add(V(0, 10, 0)); pos = PH.position.clone().add(V(lerp(70, 60, f), 14, 70)); look = PH.position.clone().lerp(SUNP, 0.4); fov = 50; }
  else if (t < tKorn) { scene = se; const f = prog(t, tErde, tKorn - tErde); EA.group.position.set(0, 0, lerp(260, -620, f)); EA.group.rotation.y = t * 0.03; eaO.position.copy(EA.group.position); DUST.material.opacity = 0.85; pos = V(-820, 260, -120); look = V(0, -10, -170); fov = 42; }
  else if (t < tAber) { scene = sk; const f = prog(t, tKorn, tAber - tKorn); pos = V(lerp(0.6, 0, f), 0.4, lerp(5.6, 4.6, f)); look = V(0, -0.1, 1); fov = 48; }
  else if (t < tBest) { scene = se; const f = prog(t, tAber, tBest - tAber); EA.group.position.set(0, 0, 0); EA.group.rotation.y = 2.2 + t * 0.01; pos = V(0, lerp(22, 20, f), 132); look = V(0, 46, 0); fov = 40; }
  else { const f = prog(t, tBest, END - tBest); ground(f, 0.0, 0.2, lerp(0.42, 0.62, f), 1); fov = 60; }
  // Phaethon glüht + bröselt
  if (scene === sp) { const hot = t > tEr ? cl((t - tEr - 0.6) / 3) : 0; heat.position.copy(PH.position).add(SUNP.clone().sub(PH.position).normalize().multiplyScalar(6)); heat.material.opacity = 0.75 * hot; heatL.position.copy(heat.position); heatL.intensity = 900 * hot;
    PH.material.emissive = new THREE.Color(0.55, 0.12, 0.02); PH.material.emissiveIntensity = 0.32 * hot;
    chips.forEach((c) => { const k = ((t - tEr) * 0.12 * c.userData.v + c.userData.o) % 1; c.visible = hot > 0.05; c.position.copy(PH.position).add(c.userData.d.clone().multiplyScalar(9 + k * 70)); c.rotation.set(t * c.userData.r.x, t * c.userData.r.y, 0); });
    for (let i = 0; i < pdN; i++) { const [o, d, w] = pdS[i]; const k = ((t - tEr) * 0.08 * (0.5 + w) + o) % 1; const q = PH.position.clone().add(d.clone().multiplyScalar(8 + k * 160)); pdP[i * 3] = q.x; pdP[i * 3 + 1] = q.y; pdP[i * 3 + 2] = q.z; }
    pdG.attributes.position.needsUpdate = true; PD.material.opacity = 0.55 * hot; }
  if (scene === sk) grains.forEach((g) => { g.rotation.set(t * g.userData.r.x, t * g.userData.r.y, 0); }), (hero.rotation.y = t * 0.6, hero.rotation.x = t * 0.25);
  cam.fov = fov; cam.near = 0.05; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look); cam.updateMatrixWorld();
  if (scene === sg) skyMeteors(t, rate, pos); else GM.forEach((m) => (m.visible = false));
  // Sternschnuppen in der Lufthülle (Erde von oben)
  EM.forEach((m, i) => { if (scene !== se || t < tAber) { m.visible = false; return; } const per = 1.6 + hash(i + 3) * 2.4, ph = hash(i + 9); const cyc = (t - tAber) / per + ph, k = Math.floor(cyc), loc = (cyc - k) * per, dur = 0.7 + hash(i * 5 + k) * 0.6; if (loc > dur) { m.visible = false; return; }
    const p = loc / dur; const lon = -0.6 + hash(i * 3 + k * 7) * 1.2, lat = 0.55 + hash(i * 13 + k) * 0.35; const n = V(Math.sin(lon) * Math.cos(lat), Math.sin(lat), Math.cos(lon) * Math.cos(lat)).normalize(); const d = V(0.6, -0.5, -0.4).normalize();
    const H = n.clone().multiplyScalar(lerp(67, 61.5, p)).add(d.clone().multiplyScalar(p * 3)); const T = H.clone().sub(d.clone().multiplyScalar(2 + 5 * p)).add(n.clone().multiplyScalar(2.5)); setStreak(m, H, T, 0.9, Math.min(1, 1.5 * Math.sin(Math.PI * p))); });
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(tAb2 + 0.6, tDas - 0.1, "Geminiden ☄️" + sub("4. bis 20. Dezember"));
  seg(W("dreizehnten") - 0.1, tUnter - 0.1, "13./14. Dezember" + sub("die stärkste Nacht"));
  seg(W("hundertfünfzig") - 0.1, tBes - 0.1, "bis zu 150 ☄️" + sub("pro Stunde"));
  seg(tDiese - 0.05, tWas - 0.1, "❌ kein Komet");
  seg(W("fünf", 34) - 0.1, tEr - 0.1, "5 km" + sub("Asteroid Phaethon"));
  seg(W("siebenhundert") - 0.1, tErde - 0.1, "über 700 °C 🔥");
  seg(W("hunderttausend") - 0.1, tBest - 0.1, "über 100.000 km/h");
  seg(W("mitternacht") - 0.1, tZu - 0.1, "nach Mitternacht 🌙" + sub("weit weg von Stadtlicht"));
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
