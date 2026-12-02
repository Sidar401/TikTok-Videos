const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
const lerpLog = (a, b, f) => Math.exp(lerp(Math.log(a), Math.log(b), f));
K.reseed(71);
// @modelle
// Bunter Look (wie „Stern frisst Stern“): viele Sterne, Glühen, mehr Tempo
const sunT = await tex("sun.jpg");
const greyT = (() => { const im = sunT.image; const c = document.createElement("canvas"); c.width = im.width; c.height = im.height; const x = c.getContext("2d"); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height); const a = d.data;
  for (let i = 0; i < a.length; i += 4) { const l = Math.min(255, (a[i] * 0.5 + a[i + 1] * 0.4 + a[i + 2] * 0.1) * 1.15); a[i] = a[i + 1] = a[i + 2] = l; } x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const star = (sc, r, col, glow, gs = 3) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(...col), toneMapped: false, transparent: true })); sc.add(m); m.userData.glow = K.sprite(sc, K.glowTex(glow), r * gs, V(0, 0, 0), 0.6); return m; };
// ================= Galaxie NGC 1433 (Balkenspirale) =================
const sg = new THREE.Scene(); K.stars(sg, 6000, -1, 60000, 1.5).material.opacity = 0.55;
const GAL = new THREE.Group(); sg.add(GAL); { K.reseed(33); const p = [], c = []; for (let i = 0; i < 90000; i++) { const u = K.rnd(); let x, y, z;
    if (u < 0.16) { const r = Math.pow(K.rnd(), 2) * 10; const a = K.rnd() * 6.283; x = Math.cos(a) * r; z = Math.sin(a) * r; y = (K.rnd() - 0.5) * 3; }
    else if (u < 0.25) { x = (K.rnd() - 0.5) * 46; z = (K.rnd() - 0.5) * 7 * (1 - Math.abs(x) / 30); y = (K.rnd() - 0.5) * 2; }
    else if (u < 0.5) { const a = K.rnd() * 6.283, r = 30 + (K.rnd() - 0.5) * 5; x = Math.cos(a) * r * 1.1; z = Math.sin(a) * r * 0.8; y = (K.rnd() - 0.5) * 1.4; }
    else { const arm = i % 2; const r = 24 + Math.pow(K.rnd(), 0.8) * 60; const a = arm * Math.PI + Math.log(r / 24) * 2.2 + (K.rnd() - 0.5) * 1.1; const rr = r * (0.9 + K.rnd() * 0.2); x = Math.cos(a) * rr; z = Math.sin(a) * rr; y = (K.rnd() - 0.5) * 1.5; }
    p.push(x, y, z); const r = Math.hypot(x, z); const col = new THREE.Color(1, 0.88, 0.72).lerp(new THREE.Color(0.6, 0.74, 1), Math.min(1, r / 70)); if (u >= 0.34 && K.rnd() < 0.05) col.setRGB(1, 0.5, 0.7); c.push(col.r, col.g, col.b); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  GAL.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 1.6, sizeAttenuation: false, vertexColors: true, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false }))); K.sprite(GAL, K.glowTex("rgba(255,225,180,.75)"), 34, V(0, 0, 0), 0.45); }
GAL.rotation.set(1.05, 0, 0.5);
const SNP = V(38, 0, -16); const snO = new THREE.Object3D(); snO.position.copy(SNP); GAL.add(snO);
const snG = K.sprite(GAL, K.glowTex("rgba(210,230,255,1)"), 6, SNP.clone(), 0); const snG2 = K.sprite(GAL, K.glowTex("rgba(255,255,255,1)"), 2, SNP.clone(), 0);
const ringM = new THREE.Mesh(new THREE.TorusGeometry(6, 0.3, 8, 64), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0, toneMapped: false })); sg.add(ringM);
const galO = new THREE.Object3D(); GAL.add(galO);
// Milchstraße (für den Lichtweg)
const MW = new THREE.Group(); sg.add(MW); { K.reseed(44); const p = [], c = []; for (let i = 0; i < 30000; i++) { const arm = i % 2; const r = Math.pow(K.rnd(), 0.7) * 60; const a = arm * Math.PI + Math.log(r / 60 * 10 + 1) * 2.5 + (K.rnd() - 0.5) * 0.7; p.push(Math.cos(a) * r, (K.rnd() - 0.5) * 1.5, Math.sin(a) * r);
    const col = new THREE.Color(1, 0.9, 0.78).lerp(new THREE.Color(0.65, 0.75, 1), Math.min(1, r / 60 + 0.2)); c.push(col.r, col.g, col.b); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  MW.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 1.4, sizeAttenuation: false, vertexColors: true, transparent: true, opacity: 0.8, blending: THREE.AdditiveBlending, depthWrite: false }))); K.sprite(MW, K.glowTex("rgba(255,225,180,.7)"), 26, V(0, 0, 0), 0.4); }
MW.position.set(60, -950, 200); MW.rotation.set(0.9, 0, -0.3); const mwO = new THREE.Object3D(); MW.add(mwO);
const beam = []; for (let i = 0; i < 26; i++) beam.push(K.sprite(sg, K.glowTex("rgba(220,235,255,1)"), 14 - i * 0.4, V(0, 0, 0), 0));
// ================= Weißer Zwerg + Nachbar + Erde =================
const sw = new THREE.Scene(); K.stars(sw, 9000, -1, 60000, 1.7).material.opacity = 0.7;
const WD = star(sw, 1, [1.05, 1.2, 1.5], "rgba(170,205,255,1)", 5); WD.material.map = greyT; WD.material.color.setRGB(0.75, 0.9, 1.4);
const COMP = star(sw, 7, [1.35, 0.62, 0.38], "rgba(255,120,60,.6)", 3); COMP.position.set(-16, 0, -4); COMP.userData.glow.position.copy(COMP.position);
const wdO = new THREE.Object3D(); sw.add(wdO); const compO = new THREE.Object3D(); compO.position.copy(COMP.position); sw.add(compO);
sw.add(new THREE.AmbientLight(0x303644, 0.4)); const lE = new THREE.DirectionalLight(0xbfd8ff, 2.6); lE.position.set(-5, 2, 3); sw.add(lE);
const EA = K.earth(sw, { day, night, topo }, 1.04); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.group.position.set(3.4, 0, 0); EA.U.sun.value = V(-1, 0.3, 0.6).normalize(); const eaO = new THREE.Object3D(); eaO.position.set(3.4, 0, 0); sw.add(eaO);
const disk = []; for (let i = 0; i < 90; i++) disk.push(K.sprite(sw, K.glowTex(i % 3 ? "rgba(255,170,110,1)" : "rgba(255,225,180,1)"), 0.6, V(0, 0, 0), 0));
const gas = []; K.reseed(9); for (let i = 0; i < 900; i++) { const m = new THREE.SpriteMaterial({ map: K.glowTex(i % 3 ? "rgba(140,190,255,1)" : i % 2 ? "rgba(255,200,140,1)" : "rgba(255,120,170,1)"), transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }); const s = new THREE.Sprite(m); const d = V(K.rnd() - 0.5, (K.rnd() - 0.5), K.rnd() - 0.5).normalize(); s.userData = { d, v: 0.85 + K.rnd() * 0.15, sz: 0.18 + K.rnd() * 0.4 }; sw.add(s); gas.push(s); }
const neb = K.sprite(sw, K.glowTex("rgba(150,120,255,.5)"), 30, V(0, 0, 0), 0); const flash = K.sprite(sw, K.glowTex("rgba(255,250,240,1)"), 60, V(0, 0, 0), 0);
// ===== Zeiten =====
const tAnf = W("anfang"), tDie = W("die", 9), tInn = W("innerhalb"), tAm = W("am", 18), tExp = W("explodiert", 22), tFor = W("forscher", 28.5), tDann = W("dann", 33.5), tWas = W("was", 37), tAnt = W("die", 41.6), tUnd = W("und", 46), tDieE = W("die", 51.2), tZu = W("zu", 54.5), END = 60.2, KARTE = tInn;
label("NGC 1433", galO, 30, { t0: tAnf + 2.4, t1: tInn - 0.1, size: 54, gap: 16 }); label("Supernova", snO, 6, { t0: tInn + 0.3, t1: tExp - 0.1, size: 52, gap: 14 });
label("Weißer Zwerg", wdO, 1.1, { t0: W("weißer") + 0.2, t1: tFor - 0.1, size: 50, gap: 14 }); label("Erde", eaO, 1.1, { t0: W("erde", 28) - 0.2, t1: tFor - 0.1, size: 50, gap: 14 });
label("Nachbar", compO, 7, { t0: W("nachbarn") - 0.1, t1: tDann - 0.1, size: 52, gap: 14 }); label("Milchstraße", mwO, 25, { t0: tUnd + 1.4, t1: tDieE - 0.1, size: 52, gap: 14 });
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.32, 0.86);
  let scene = sg, pos = V(0, 60, 220), look = V(0, 0, 0), fov = 42;
  GAL.rotation.y = t * 0.01; snG.material.opacity = 0; snG2.material.opacity = 0; ringM.material.opacity = 0; beam.forEach((b) => (b.material.opacity = 0));
  WD.visible = true; WD.userData.glow.visible = true; WD.scale.setScalar(1); WD.rotation.y = t * 0.4; COMP.visible = false; COMP.userData.glow.visible = false; COMP.rotation.y = t * 0.05; EA.group.visible = false; EA.group.rotation.y = t * 0.1;
  neb.material.opacity = 0; disk.forEach((s) => (s.material.opacity = 0)); gas.forEach((s) => (s.material.opacity = 0)); flash.material.opacity = 0;
  const snWorld = () => { GAL.updateMatrixWorld(true); return snO.getWorldPosition(new THREE.Vector3()); };
  const bright = (k) => { snG.material.opacity = cl(k); snG.scale.setScalar(4 + 16 * k); snG2.material.opacity = cl(k * 1.5); snG2.scale.setScalar(1.5 + 4 * k); };
  const boom = (k, base = 1) => { WD.visible = false; WD.userData.glow.visible = false; flash.material.opacity = 0.55 * Math.max(0, 1 - k * 2.5) * base; flash.scale.setScalar(4 + k * 26); 
    gas.forEach((s) => { const r = 0.5 + k * 26 * s.userData.v; s.position.copy(s.userData.d).multiplyScalar(r); s.scale.setScalar(s.userData.sz * (1 + k * 1.5)); s.material.opacity = 0.7 * (1 - k * 0.3); }); neb.material.opacity = 0.35 * cl(k * 3); neb.scale.setScalar(10 + k * 50); };
  const feed = (t) => { const s0 = COMP.position.clone().add(V(6.6, 0, 1.6)); disk.forEach((s, i) => { if (i < 40) { const k = ((i / 40) + t * 0.35) % 1; const mid = s0.clone().lerp(V(0, 0, 0), 0.5).add(V(0, 0.6, 3)); const a = s0.clone().lerp(mid, k), b = mid.clone().lerp(V(2.2, 0, 0), k); s.position.copy(a.lerp(b, k)); s.scale.setScalar(0.9 - 0.4 * k); s.material.opacity = 0.8 * cl(k * 6); }
      else { const j = i - 40; const a = j / 50 * 6.283 + t * 1.6; const r = 1.6 + (j % 5) * 0.35; s.position.set(Math.cos(a) * r, Math.sin(a) * r * 0.12, Math.sin(a) * r); s.scale.setScalar(0.5); s.material.opacity = 0.6; } }); };
  if (t < tAnf - 0.05) { scene = sw; const f = prog(t, 0, tAnf); const k = cl((t - 0.15) / 3.2); boom(k); COMP.visible = true; COMP.userData.glow.visible = true; pos = V(0, 8, lerp(60, 72, f)); look = V(-4, 0, 0); fov = 46; }
  else if (t < tDie - 0.05) { const f = K.eio(prog(t, tAnf, tDie - tAnf)); const sw0 = snWorld(); const d = lerpLog(260, 70, f); const tgt = sw0.clone().multiplyScalar(f); pos = tgt.clone().add(V(0, d * 0.5, d)); look = tgt; bright(cl((t - W("hellen") + 0.2) / 0.6) * 0.45);
    ringM.position.copy(sw0); ringM.lookAt(pos); ringM.material.opacity = cl((t - W("punkt") - 0.1) / 0.4); }
  else if (t < tInn - 0.05) { const f = K.eio(prog(t, tDie, tInn - tDie)); bright(0.45); const d = lerpLog(150, 420, f); pos = V(0, d * 0.5, d); look = V(0, 0, 0); MW.rotation.y = t * 0.01; fov = 46; }
  else if (t < tAm - 0.05) { const f = prog(t, tInn, tAm - tInn); const sw0 = snWorld(); bright(0.45 + 0.4 * f); pos = sw0.clone().add(V(10, 26, 58)); look = sw0.clone().add(V(-4, 0, 0)); }
  else if (t < tExp - 0.05) { const f = prog(t, tAm, tExp - tAm); const sw0 = snWorld(); bright(0.9 + 0.5 * Math.sin(f * 3.14));  const d = lerp(90, 160, K.eio(f)); pos = sw0.clone().add(V(0, d * 0.5, d)); look = sw0.clone().lerp(V(0, 0, 0), 0.4); }
  else if (t < tFor - 0.05) { scene = sw; const f = K.eio(prog(t, tExp, tFor - tExp)); const showE = t > W("erde", 28) - 0.6; EA.group.visible = showE; pos = V(showE ? 1.7 : 0, 0.5, showE ? 12 : lerp(6, 8, f)); look = V(showE ? 1.7 : 0, 0, 0); fov = 40; }
  else if (t < tDann - 0.05) { scene = sw; const f = prog(t, tFor, tDann - tFor); COMP.visible = true; COMP.userData.glow.visible = true; feed(t); const a = -0.35 + f * 0.25; pos = V(-6 + Math.sin(a) * 30, 9, Math.cos(a) * 30); look = V(-6, 0, 0); fov = 44; }
  else if (t < tWas - 0.05) { scene = sw; const f = prog(t, tDann, tWas - tDann); COMP.visible = true; COMP.userData.glow.visible = true; if (t < W("schlag") + 0.3) { feed(t); WD.scale.setScalar(1 + 0.25 * cl((t - tDann) / 1.2)); pos = V(3, 3, 12); look = V(0, 0, 0); }
    else { const k = cl((t - W("schlag") - 0.3) / 4); boom(k); pos = V(lerp(3, 6, k), lerp(3, 10, k), lerp(14, 70, K.eout(cl(k * 1.6)))); look = V(-2, 0, 0); } fov = 46; }
  else if (t < tUnd - 0.05) { scene = sw; COMP.visible = true; COMP.userData.glow.visible = true; const k = cl(0.95 + (t - tWas) / 20); boom(k, 0); flash.material.opacity = 0; const f = prog(t, tWas, tUnd - tWas); const a = 0.2 + f * 0.5; pos = V(Math.sin(a) * 78, 16, Math.cos(a) * 78); look = V(-3, 0, 0); fov = 46; }
  else if (t < tDieE - 0.05) { const f = prog(t, tUnd, tDieE - tUnd); const sw0 = snWorld(); bright(0.8); MW.updateMatrixWorld(true); const tgt = mwO.getWorldPosition(new THREE.Vector3());
    beam.forEach((b, i) => { const k = cl(f * 1.1 - i * 0.012); b.position.copy(sw0.clone().lerp(tgt, k)); b.material.opacity = k > 0 && k < 1 ? 0.9 * (1 - i / 26) : 0; });
    const mid = sw0.clone().lerp(tgt, 0.5); pos = mid.clone().add(V(900, 80, 650)); look = mid; fov = 48; }
  else { const f = K.eio(prog(t, tDieE, END - tDieE)); const sw0 = snWorld(); bright(0.12 * (1 - f)); const d = lerp(130, 240, f); pos = V(0, d * 0.55, d); look = V(0, 0, 0); }
  cam.fov = fov; cam.near = 0.05; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("fünfzig") - 0.1, tInn - 0.1, "50 Mio. Lichtjahre" + sub("für Forscher ganz nah"));
  seg(W("milliarden") - 0.1, tExp - 0.1, "💥 Milliarden Sonnen");
  seg(W("nichts") - 0.1, tUnd - 0.1, "Nichts bleibt übrig");
  seg(W("fünfzig", 47) - 0.1, tDieE - 0.1, "50 Mio. Jahre" + sub("war das Licht unterwegs"));
  seg(W("längst") - 0.2, tZu - 0.1, "Längst vorbei!");
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
