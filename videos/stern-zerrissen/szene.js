const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
const lerpLog = (a, b, f) => Math.exp(lerp(Math.log(a), Math.log(b), f));
K.reseed(83);
// @modelle
// Bunter Look (wie „Stern frisst Stern“): viele Sterne, Glühen, mehr Tempo
const sunT = await tex("sun.jpg");
const greyT = (() => { const im = sunT.image; const c = document.createElement("canvas"); c.width = im.width; c.height = im.height; const x = c.getContext("2d"); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height); const a = d.data;
  for (let i = 0; i < a.length; i += 4) { const l = Math.min(255, (a[i] * 0.5 + a[i + 1] * 0.4 + a[i + 2] * 0.1) * 1.15); a[i] = a[i + 1] = a[i + 2] = l; } x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const diskMat = (hot) => new THREE.ShaderMaterial({ uniforms: { time: { value: 0 }, bright: { value: 1 }, hot: { value: hot } }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
  vertexShader: `varying vec2 vP;void main(){vP=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `uniform float time,bright,hot;varying vec2 vP;void main(){float r=length(vP);float a=atan(vP.y,vP.x);float k=(r-4.2)/12.;
    float sw=.55+.45*sin(a*7.-r*1.4+time*2.2)*sin(a*3.+r*.8-time*1.3);float st=.9+.1*sin(r*5.+sin(a*5.+time)*1.5);vec3 c=mix(vec3(1.,.97,.92),mix(vec3(1.,.58,.22),vec3(.6,.75,1.),hot),smoothstep(0.,.4,k));c=mix(c,mix(vec3(.55,.12,.04),vec3(.25,.3,.8),hot),smoothstep(.4,1.,k));
    float al=(1.-smoothstep(.0,1.,k))*(.5+.5*sw)*st*smoothstep(0.,.05,k);gl_FragColor=vec4(c*al*bright*1.15,al*bright);}` });
// ================= Szene =================
const sc = new THREE.Scene(); K.stars(sc, 9000, -1, 60000, 1.7).material.opacity = 0.7;
const BH = new THREE.Group(); sc.add(BH); BH.add(new THREE.Mesh(new THREE.SphereGeometry(3, 64, 48), new THREE.MeshBasicMaterial({ color: 0x000000 })));
const DM = diskMat(0.25); const DISK = new THREE.Mesh(new THREE.RingGeometry(4.2, 16, 200, 6), DM); DISK.rotation.x = -Math.PI / 2 + 0.18; BH.add(DISK);
const ringMat = new THREE.MeshBasicMaterial({ color: 0xffd9a8, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
const PR = new THREE.Mesh(new THREE.TorusGeometry(3.25, 0.12, 12, 128), ringMat); BH.add(PR); const bhO = new THREE.Object3D(); BH.add(bhO);
const halo = K.sprite(BH, K.glowTex("rgba(255,170,90,.5)"), 40, V(0, 0, 0), 0);
const STAR = new THREE.Mesh(new THREE.SphereGeometry(6, 128, 96), new THREE.MeshBasicMaterial({ map: greyT, color: new THREE.Color(0.75, 0.88, 1.45), toneMapped: false, transparent: true })); sc.add(STAR);
const starG = K.sprite(sc, K.glowTex("rgba(160,200,255,1)"), 26, V(0, 0, 0), 0.6); const starO = new THREE.Object3D(); sc.add(starO);
const SUN = new THREE.Mesh(new THREE.SphereGeometry(0.45, 48, 32), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.3, 1.0, 0.7), toneMapped: false })); sc.add(SUN); const sunG = K.sprite(sc, K.glowTex("rgba(255,200,120,1)"), 2.4, V(0, 0, 0), 0.6); const sunO = new THREE.Object3D(); sc.add(sunO);
const SP = V(70, 6, -20); // Startort des Sterns
const stream = []; for (let i = 0; i < 1300; i++) stream.push(K.sprite(sc, K.glowTex(i % 4 ? "rgba(170,205,255,1)" : "rgba(255,200,150,1)"), 1, V(0, 0, 0), 0));
const debris = []; K.reseed(5); for (let i = 0; i < 160; i++) { const s = K.sprite(sc, K.glowTex(i % 3 ? "rgba(255,210,160,1)" : "rgba(160,200,255,1)"), 0.9, V(0, 0, 0), 0); s.userData = { d: V(K.rnd() - 0.5, (K.rnd() - 0.5) * 0.7, K.rnd() - 0.5).normalize(), v: 0.5 + K.rnd() * 0.5, o: K.rnd() }; debris.push(s); }
const flash = K.sprite(sc, K.glowTex("rgba(255,250,240,1)"), 200, V(0, 0, 0), 0);
const CL = K.sprite(sc, K.glowTex("rgba(255,240,200,1)"), 2.2, V(0, 0, 0), 0); const clO = new THREE.Object3D(); sc.add(clO);
// Galaxie (weit weg)
const GAL = new THREE.Group(); sc.add(GAL); { K.reseed(33); const p = [], c = []; for (let i = 0; i < 60000; i++) { const core = K.rnd() < 0.2; let r, a, y; if (core) { r = Math.pow(K.rnd(), 2) * 120; a = K.rnd() * 6.283; y = (K.rnd() - 0.5) * 40; } else { const arm = i % 2; r = Math.pow(K.rnd(), 0.7) * 900; a = arm * Math.PI + Math.log(r / 900 * 12 + 1) * 2.4 + (K.rnd() - 0.5) * 0.9; y = (K.rnd() - 0.5) * 18; }
    p.push(Math.cos(a) * r, y, Math.sin(a) * r); const col = new THREE.Color(1, 0.9, 0.78).lerp(new THREE.Color(0.65, 0.75, 1), core ? 0 : Math.min(1, r / 900 + 0.2)); c.push(col.r, col.g, col.b); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  GAL.add(new THREE.Points(g, new THREE.PointsMaterial({ size: 1.6, sizeAttenuation: false, vertexColors: true, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false }))); K.sprite(GAL, K.glowTex("rgba(255,225,180,.7)"), 360, V(0, 0, 0), 0.4); }
GAL.rotation.set(0.35, 0, 0.25); GAL.visible = false; const galO = new THREE.Object3D(); GAL.add(galO);
// ===== Zeiten =====
const tDer = W("der", 3.5), tDoch = W("doch"), tFor = W("forscher", 12.5), tDabei = W("dabei"), tDas = W("das", 20.5), tTeile = W("teile"), tDas2 = W("das", 28), tWas = W("was", 32), tVer = W("das", 37.6), tMog = W("möglicherweise"), tZum = W("zum"), tZu = W("zu", 52), END = 57.6, KARTE = tFor;
label("Riesen-Stern", starO, 6, { t0: tDer + 0.4, t1: tDoch - 0.1, size: 56, gap: 16 }); label("Sonne", sunO, 0.45, { t0: W("sonne") - 0.3, t1: tDoch - 0.1, size: 46, gap: 12 });
label("Schwarzes Loch", bhO, 3.4, { t0: tDoch + 0.6, t1: tFor - 0.1, size: 52, gap: 14 }); label("überlebt?", clO, 1, { t0: W("überlebt") - 0.3, t1: tZum - 0.1, size: 52, gap: 14 });
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.32, 0.86);
  let pos = V(0, 30, 120), look = V(0, 0, 0), fov = 44; DM.uniforms.time.value = t; BH.lookAt(V(0, 0, 0).add(V(0, 0, 1))); BH.rotation.set(0, 0, 0);
  let disk = 0, eat = 0, starK = 1, deb = 0; flash.material.opacity = 0; CL.material.opacity = 0; GAL.visible = false; SUN.visible = false; sunG.material.opacity = 0;
  STAR.visible = true; STAR.scale.set(1, 1, 1); STAR.rotation.set(0, t * 0.1, 0); STAR.position.copy(SP);
  // Spaghetti: Stern läuft auf Spirale ins Loch, Strom wächst mit eat (0..1)
  const spiral = (k, a0) => { const a = a0 + k * 9.5; const r = lerp(Math.hypot(SP.x, SP.z), 4.6, Math.pow(k, 0.7)); return V(Math.cos(a) * r, lerp(SP.y, 0, k) + Math.sin(k * 20) * 0.3 * (1 - k), Math.sin(a) * r); };
  const a0 = Math.atan2(SP.z, SP.x);
  const setStream = (e, tt) => { stream.forEach((s, i) => { const k = (i / stream.length) * e; if (e <= 0) { s.material.opacity = 0; return; } const kk = (k + tt * 0.02 * e) % Math.max(e, 0.001); const p = spiral(kk, a0); const w = 1 - kk; s.position.copy(p).add(V(Math.sin(i * 7.1), Math.cos(i * 3.3), Math.sin(i * 5.7)).multiplyScalar(0.9 * w)); s.scale.setScalar(1.8 + 2.6 * w); s.material.opacity = 0.32 * cl((e - kk) * 8); }); };
  if (t < tDer - 0.05) { const f = prog(t, 0, tDer); eat = 0.45 + 0.25 * f; starK = 0.6; disk = 0.4; pos = V(lerp(40, 34, f), 70, lerp(170, 150, f)); look = V(32, 22, -6); fov = 46; }
  else if (t < tDoch - 0.05) { const f = K.eio(prog(t, tDer, tDoch - tDer)); SUN.visible = true; SUN.position.copy(SP).add(V(-9, -1, 8)); sunG.position.copy(SUN.position); sunG.material.opacity = 0.7; sunO.position.copy(SUN.position);
    pos = SP.clone().add(V(lerp(-6, -10, f), 3, lerp(26, 30, f))); look = SP.clone().add(V(-4, -0.5, 2)); fov = 42; }
  else if (t < tFor - 0.05) { const f = prog(t, tDoch, tFor - tDoch); eat = 0.35 * Math.pow(cl((t - W("länge") + 0.3) / 3), 1.2); starK = 1 - 0.3 * eat; pos = SP.clone().normalize().multiplyScalar(lerp(-34, -26, K.eio(f))).add(V(7, 9, 7)); look = SP.clone().multiplyScalar(0.45).add(V(0, -6, 0)); }
  else if (t < tDabei - 0.05) { const f = prog(t, tFor, tDabei - tFor); eat = 0.35 + 0.6 * f; starK = 1 - eat; disk = 0.3 * f; const a = 0.5 + f * 0.5; pos = V(Math.sin(a) * 95, 55, Math.cos(a) * 95); look = V(8, 0, 0); }
  else if (t < tDas - 0.05) { const f = prog(t, tDabei, tDas - tDabei); eat = 1; starK = 0; disk = 0.3 + 0.7 * cl(f * 3); const k = cl((t - W("energie") + 0.3) / 2.5); flash.material.opacity = 0.8 * Math.sin(Math.PI * cl(k)); flash.scale.setScalar(40 + 120 * k);
    pos = V(0, lerp(40, 55, f), lerp(90, 150, K.eio(f))); look = V(0, 0, 0); fov = 46; }
  else if (t < tTeile - 0.05) { const f = prog(t, tDas, tTeile - tDas); eat = 1; starK = 0; disk = 1; const a = 0.2 + f * 0.4; pos = V(Math.sin(a) * 60, 16, Math.cos(a) * 60); look = V(0, 0, 0); }
  else if (t < tWas - 0.05) { const f = prog(t, tTeile, tWas - tTeile); eat = 1; starK = 0; disk = 1; deb = cl((t - tTeile) / 6); const a = 0.6 + f * 0.6; pos = V(Math.sin(a) * lerp(70, 120, f), 30, Math.cos(a) * lerp(70, 120, f)); look = V(0, 0, 0); fov = 46; }
  else if (t < tVer - 0.05) { const f = prog(t, tWas, tVer - tWas); eat = 1; starK = 0; disk = 1; deb = 1; const a = 1.2 + f * 0.4; pos = V(Math.sin(a) * 75, 24, Math.cos(a) * 75); look = V(0, -4, 0); }
  else if (t < tZum - 0.05) { const f = prog(t, tVer, tZum - tVer); eat = 0; starK = 0; disk = 1; const ca = t * 0.5; const cp = V(Math.cos(ca) * 22, Math.sin(ca * 0.7) * 1.5, Math.sin(ca) * 22); CL.position.copy(cp); clO.position.copy(cp); CL.material.opacity = 0.8 + 0.2 * Math.sin(t * 6); CL.scale.setScalar(2.2 + 0.3 * Math.sin(t * 6));
    pos = cp.clone().multiplyScalar(2.6).add(V(0, 26, 0)); look = cp.clone().multiplyScalar(0.5); fov = 46; }
  else { const f = K.eio(prog(t, tZum, END - tZum)); eat = 0; starK = 0; disk = 1; GAL.visible = true; const d = lerpLog(300, 3200, cl(f * 2.2)); pos = V(0, d * 0.45, d); look = V(0, 0, 0); fov = 46; }
  STAR.visible = starK > 0.02; starG.material.opacity = 0.6 * starK; if (STAR.visible) { const p = eat > 0 ? spiral(Math.min(eat * 0.08, 0.1), a0) : SP.clone(); STAR.position.copy(p); const dir = p.clone().negate().normalize(); STAR.scale.set(1, 1, 1); STAR.lookAt(V(0, 0, 0)); STAR.scale.set(starK, starK, starK * (1 + 2.5 * eat)); }
  starG.position.copy(STAR.position); starO.position.copy(STAR.position);
  setStream(eat, t); DM.uniforms.bright.value = disk; DISK.visible = disk > 0.01; halo.material.opacity = 0.5 * disk;
  debris.forEach((s) => { if (deb <= 0) { s.material.opacity = 0; return; } const k = (s.userData.o + (t - tTeile) * 0.18 * s.userData.v) % 1; s.position.copy(s.userData.d).multiplyScalar(6 + k * 90); s.scale.setScalar(0.8 + k * 1.5); s.material.opacity = 0.8 * (1 - k) * deb; });
  cam.fov = fov; cam.near = 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(sc, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("spaghettifizierung") - 0.1, tDabei - 0.1, "🍝 Spaghettifizierung");
  seg(W("vierhundert") - 0.1, tDas - 0.1, "400 Mrd. Sonnen");
  seg(W("heller") - 0.1, tTeile - 0.1, "Heller als jede" + sub("bekannte Sternexplosion"));
  seg(W("fünftel") - 0.1, tDas2 - 0.1, "1/5" + sub("der Lichtgeschwindigkeit"));
  seg(W("zweihundert") - 0.1, tWas - 0.1, "200 Mio. km/h");
  seg(W("milliarde", 48) - 0.1, tZu - 0.1, "1 Mrd. Lichtjahre" + sub("zum Glück weit weg"));
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
