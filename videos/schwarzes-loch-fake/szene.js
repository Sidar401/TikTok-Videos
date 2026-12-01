const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(18);
// @modelle
// Neuer Look (30.11.): ruhige Kamera, wenig Text, echte Sonnen-Oberfläche als Stern-Textur
const sunT = await tex("sun.jpg");
const greyT = (() => { const im = sunT.image; const c = document.createElement("canvas"); c.width = im.width; c.height = im.height; const x = c.getContext("2d"); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height); const a = d.data;
  for (let i = 0; i < a.length; i += 4) { const l = Math.min(255, (a[i] * 0.5 + a[i + 1] * 0.4 + a[i + 2] * 0.1) * 1.15); a[i] = a[i + 1] = a[i + 2] = l; } x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const starMat = (col, b = 1.4) => new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(...col).multiplyScalar(b), toneMapped: false });
// ---------- Schwarzes Loch (aus schwarzes-loch-reise) ----------
const diskMat = (hot) => new THREE.ShaderMaterial({ uniforms: { time: { value: 0 }, bright: { value: 1 }, hot: { value: hot } }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
  vertexShader: `varying vec2 vP;void main(){vP=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `uniform float time,bright,hot;varying vec2 vP;void main(){float r=length(vP);float a=atan(vP.y,vP.x);float k=(r-4.2)/12.;
    float sw=.55+.45*sin(a*7.-r*1.4+time*2.2)*sin(a*3.+r*.8-time*1.3);float st=.9+.1*sin(r*5.+sin(a*5.+time)*1.5);vec3 c=mix(vec3(1.,.97,.92),mix(vec3(1.,.58,.22),vec3(.6,.75,1.),hot),smoothstep(0.,.4,k));c=mix(c,mix(vec3(.55,.12,.04),vec3(.25,.3,.8),hot),smoothstep(.4,1.,k));
    float al=(1.-smoothstep(.0,1.,k))*(.5+.5*sw)*st*smoothstep(0.,.05,k);gl_FragColor=vec4(c*al*bright*1.15,al*bright);}` });
const blackM = new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 1 });
const ringM = new THREE.MeshBasicMaterial({ color: 0xffd9a8, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
const sc = new THREE.Scene(); K.stars(sc, 2200, -1, 50000, 1.4).material.opacity = 0.25;
const BH = new THREE.Group(); sc.add(BH); const bhCore = new THREE.Mesh(new THREE.SphereGeometry(3, 64, 48), blackM); BH.add(bhCore);
const DM = diskMat(0.3); const bhDisk = new THREE.Mesh(new THREE.RingGeometry(4.2, 16, 160, 4), DM); bhDisk.rotation.x = -1.35; BH.add(bhDisk);
const bhRing = new THREE.Mesh(new THREE.TorusGeometry(3.25, 0.12, 12, 128), ringM); BH.add(bhRing); BH.scale.setScalar(0.33);
// ---------- Die zwei Sterne ----------
const DON = new THREE.Mesh(new THREE.SphereGeometry(1.6, 96, 64), starMat([1.0, 0.55, 0.3], 1.35)); sc.add(DON); const donG = K.sprite(sc, K.glowTex("rgba(255,150,80,1)"), 9, V(0, 0, 0), 0.55);
const ACC = new THREE.Mesh(new THREE.SphereGeometry(1.2, 128, 96), new THREE.MeshBasicMaterial({ map: greyT, color: new THREE.Color(0.5, 0.7, 1.0).multiplyScalar(1.55), toneMapped: false })); sc.add(ACC); const accG = K.sprite(sc, K.glowTex("rgba(160,200,255,1)"), 8, V(0, 0, 0), 0);
const accO = new THREE.Object3D(); sc.add(accO); const donO = new THREE.Object3D(); sc.add(donO);
const orbitM = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, toneMapped: false }); const ORB = new THREE.Mesh(new THREE.TorusGeometry(5.2, 0.025, 8, 256), orbitM); ORB.rotation.x = Math.PI / 2; sc.add(ORB);
const gas = []; for (let i = 0; i < 70; i++) gas.push(K.sprite(sc, K.glowTex(i % 2 ? "rgba(255,170,110,1)" : "rgba(255,210,170,1)"), 0.5, V(0, 0, 0), 0));
const sparks = []; for (let i = 0; i < 40; i++) sparks.push(K.sprite(sc, K.glowTex("rgba(255,255,255,1)"), 0.25, V(0, 0, 0), 0));
// ---------- Sternhaufen in der Nachbar-Galaxie ----------
const scC = new THREE.Scene(); K.stars(scC, 2200, -1, 50000, 1.4).material.opacity = 0.25;
const mkPts = (n, fn, size) => { const p = new Float32Array(n * 3), c = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const [x, y, z, r, g, b] = fn(i); p.set([x, y, z], i * 3); c.set([r, g, b], i * 3); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(p, 3)); geo.setAttribute("color", new THREE.BufferAttribute(c, 3));
  const m = new THREE.PointsMaterial({ size, vertexColors: true, transparent: true, opacity: 1, blending: THREE.AdditiveBlending, depthWrite: false, map: K.glowTex("rgba(255,255,255,1)"), toneMapped: false }); const pts = new THREE.Points(geo, m); scC.add(pts); return pts; };
const gauss = () => { let s = 0; for (let i = 0; i < 6; i++) s += K.rnd(); return (s - 3) / 1.5; };
const CPOS = V(18, 4, 6);
const LMC = mkPts(26000, () => { const bar = K.rnd() < 0.45; const x = bar ? gauss() * 40 : gauss() * 75, y = bar ? gauss() * 12 : gauss() * 55, z = gauss() * 9; const w = 0.5 + K.rnd() * 0.5; const blue = K.rnd() < 0.3;
  return [x, y, z, w * (blue ? 0.65 : 1), w * (blue ? 0.78 : 0.86), w * (blue ? 1 : 0.7)]; }, 1.6);
const CLU = mkPts(2600, () => { const r = Math.pow(K.rnd(), 2.2) * 3.2; const a = K.rnd() * 6.283, b = Math.acos(2 * K.rnd() - 1); const w = 0.7 + K.rnd() * 0.3;
  return [CPOS.x + r * Math.sin(b) * Math.cos(a), CPOS.y + r * Math.cos(b), CPOS.z + r * Math.sin(b) * Math.sin(a), w * 0.8, w * 0.88, w]; }, 0.5);
const cluG = K.sprite(scC, K.glowTex("rgba(190,215,255,1)"), 9, CPOS.clone(), 0.45); const cluO = new THREE.Object3D(); cluO.position.copy(CPOS); scC.add(cluO);
// ---------- Licht zerlegen (Prisma + Regenbogen) ----------
const scS = new THREE.Scene(); K.stars(scS, 1200, -1, 50000, 1.2).material.opacity = 0.18; scS.add(new THREE.AmbientLight(0x404858, 0.6)); const pl = new THREE.DirectionalLight(0xffffff, 1.4); pl.position.set(-2, 3, 4); scS.add(pl);
const specTex = (blur) => { const c = document.createElement("canvas"); c.width = 1024; c.height = 128; const x = c.getContext("2d"); const g = x.createLinearGradient(0, 0, 1024, 0);
  ["#5a00a8", "#2a3cff", "#00b4ff", "#00e07a", "#d8f000", "#ffb000", "#ff4a00", "#b80000"].forEach((col, i, a) => g.addColorStop(i / (a.length - 1), col)); x.fillStyle = g; x.fillRect(0, 0, 1024, 128);
  x.filter = blur ? "blur(14px)" : "none"; x.fillStyle = "rgba(0,0,0,0.92)"; [130, 205, 300, 352, 470, 560, 640, 760, 845].forEach((p, i) => x.fillRect(p, 0, blur ? 9 : 5 + (i % 3) * 2, 128));
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
const SG = new THREE.Group(); SG.rotation.z = -Math.PI / 2; scS.add(SG); const SPEC = new THREE.Mesh(new THREE.PlaneGeometry(12, 2.4), new THREE.MeshBasicMaterial({ map: specTex(false), toneMapped: false, transparent: true, opacity: 1 })); SPEC.position.set(6, 0, 0); SG.add(SPEC);
const specB = specTex(true), specA = SPEC.material.map;
const PRI = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 2.4, 3), new THREE.MeshStandardMaterial({ color: 0xcfe0ff, emissive: 0x2a3a55, roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.7 })); PRI.rotation.x = Math.PI / 2; PRI.position.set(-4, 0, 0); SG.add(PRI);
const beamM = new THREE.MeshBasicMaterial({ color: 0xfff4e0, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
const BEAM = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 5.6, 16), beamM); BEAM.rotation.z = Math.PI / 2; BEAM.position.set(-6.8, 0, 0); SG.add(BEAM);
const fanGeo = new THREE.BufferGeometry(); fanGeo.setAttribute("position", new THREE.BufferAttribute(new Float32Array([-4, 0, 0, 0, 1.2, 0, 0, -1.2, 0]), 3)); fanGeo.setAttribute("uv", new THREE.BufferAttribute(new Float32Array([0.5, 0.5, 0, 1, 0, 0]), 2));
const FAN = new THREE.Mesh(fanGeo, new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.1, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, toneMapped: false })); SG.add(FAN);
const SRC = new THREE.Mesh(new THREE.SphereGeometry(1.2, 64, 48), starMat([1.0, 0.6, 0.35], 1.4)); SRC.position.set(-11, 0, 0); SG.add(SRC); const srcG = K.sprite(SG, K.glowTex("rgba(255,170,100,1)"), 7, SRC.position.clone(), 0.6);
// ===== Zeiten =====
const tVor = W("vor"), tEr = W("er", 7.5), tDas = W("das", 14), tUns = W("unsichtbar", 18), tDoch = W("doch"), tUnd = W("und", 26.5), tSond = W("sondern"), tSein = W("sein", 34.5), tWeil = W("weil"), tSein2 = W("sein", 43.3), tGanz = W("ganz", 47.9), tWas = W("was", 53), END = 59.4, KARTE = tDas;
label("?", accO, 0.6, { t0: tVor + 1.4, t1: tEr - 0.1, size: 96, gap: 6 }); label("NGC 1850", cluO, 3, { t0: W("sternhaufen") + 0.1, t1: tDas - 0.1, size: 56, gap: 12 });
label("Schwarzes Loch?", accO, 1.2, { t0: W("schwarzen", 20) - 0.2, t1: tDoch - 0.1, size: 54, gap: 12 }); label("zweiter Stern", accO, 1.4, { t0: W("stern", 31) + 0.1, t1: tSein - 0.1, size: 54, gap: 12 });
label("Nachbar", donO, 1.7, { t0: tSein2 + 0.3, t1: tGanz - 0.1, size: 52, gap: 12 });
const WORDEL = document.getElementById("word");
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.14, 0.95); E.grade.uniforms.flash.value = 0;
  const ang = 0.6 + t * 0.22; const dP = V(Math.cos(ang) * 5.2, 0, Math.sin(ang) * 5.2), aP = V(-Math.cos(ang) * 1.7, 0, -Math.sin(ang) * 1.7);
  DON.position.copy(dP); donG.position.copy(dP); DON.rotation.y = t * 0.08; donO.position.copy(dP); accO.position.copy(aP); ACC.position.copy(aP); accG.position.copy(aP); BH.position.copy(aP);
  ACC.rotation.y = t * 2.6; ACC.scale.set(1.18, 0.86, 1.18); BH.lookAt(BH.position.clone().add(V(0, 0.2, 1))); DM.uniforms.time.value = t;
  let star = 0, bh = 0; orbitM.opacity = 0; gas.forEach((s) => (s.material.opacity = 0)); sparks.forEach((s) => (s.material.opacity = 0));
  let scene = sc, pos, look = V(0, 0, 0), fov = 38;
  const orbit = (a, d, y) => V(Math.sin(a) * d, y, Math.cos(a) * d);
  if (t < tVor - 0.05) { const f = K.eio(prog(t, 0, tVor)); bh = 1; pos = aP.clone().add(orbit(-0.2, lerp(13, 11, f), 2.6)); look = aP.clone().add(V(0, -0.8, 0)); }
  else if (t < tEr - 0.05) { const f = K.eio(prog(t, tVor, tEr - tVor)); orbitM.opacity = 0.25 * cl((t - tVor - 0.6) / 0.8); ORB.position.copy(aP); pos = orbit(0.3 + f * 0.2, lerp(16, 15, f), lerp(8, 9, f)); look = aP.clone(); }
  else if (t < tDas - 0.05) { scene = scC; const f = K.eio(prog(t, tEr, tDas - tEr)); pos = CPOS.clone().add(V(lerp(30, 4, f), lerp(120, 6, f), lerp(220, 20, f))); look = CPOS.clone().multiplyScalar(lerp(0.2, 1, f)); fov = 42; LMC.rotation.z = 0; }
  else if (t < tUns - 0.05) { const f = K.eio(prog(t, tDas, tUns - tDas)); orbitM.opacity = 0.2; ORB.position.copy(aP); pos = dP.clone().add(orbit(ang + 1.9, lerp(9, 8, f), 2.2)); look = dP.clone().lerp(aP, 0.55); }
  else if (t < tDoch - 0.05) { const f = K.eio(prog(t, tUns, tDoch - tUns)); bh = cl((t - tUns - 0.3) / 1.0); pos = aP.clone().add(orbit(-0.1 + f * 0.15, lerp(14, 12, f), 3)); look = aP.clone().lerp(dP, 0.15); }
  else if (t < tUnd - 0.05) { scene = scS; const f = K.eio(prog(t, tDoch, tUnd - tDoch)); SPEC.material.map = specA; SRC.material.map = sunT; SRC.material.color.setRGB(1.0 * 1.4, 0.6 * 1.4, 0.35 * 1.4); srcG.material.color.setRGB(1, 0.75, 0.6);
    pos = V(lerp(3, 1.5, f), lerp(0.5, -1.5, f), lerp(34, 29, f)); look = V(0, lerp(-0.5, -1.5, f), 0); fov = 44; }
  else if (t < tSond - 0.05) { const f = K.eio(prog(t, tUnd, tSond - tUnd)); bh = 1 - K.eio(cl((t - W("gar", 28.8) + 0.2) / 1.2)); BH.scale.setScalar(0.33 * (0.4 + 0.6 * bh));
    sparks.forEach((s, i) => { const k = cl((t - W("gar", 28.8)) / 1.4); if (k <= 0 || k >= 1) return; const d = V(Math.sin(i * 2.3), Math.cos(i * 1.7) * 0.6, Math.cos(i * 2.9)).normalize(); s.position.copy(aP).add(d.multiplyScalar(1 + k * 4)); s.material.opacity = 0.9 * (1 - k); });
    pos = aP.clone().add(orbit(0.5 + f * 0.15, lerp(10, 9, f), 2.5)); look = aP.clone(); }
  else if (t < tSein - 0.05) { const f = K.eio(prog(t, tSond, tSein - tSond)); star = K.eio(cl((t - tSond - 0.3) / 1.2)); pos = aP.clone().add(orbit(0.6 + f * 0.25, lerp(9, 8, f), 2.2)); look = aP.clone().lerp(dP, 0.2); }
  else if (t < tWeil - 0.05) { const f = K.eio(prog(t, tSein, tWeil - tSein)); star = 1; pos = aP.clone().add(orbit(0.9 + f * 0.2, lerp(4.6, 4.0, f), 0.4)); look = aP.clone().add(V(0, 0.15, 0)); fov = 36; }
  else if (t < tSein2 - 0.05) { scene = scS; const f = K.eio(prog(t, tWeil, tSein2 - tWeil)); SPEC.material.map = specB; SRC.material.map = greyT; SRC.material.color.setRGB(0.62 * 1.5, 0.78 * 1.5, 1.5); srcG.material.color.setRGB(0.6, 0.78, 1);
    pos = V(lerp(2, 1, f), lerp(-4, -5.5, f), lerp(18, 15, f)); look = V(0, lerp(-5, -6, f), 0); fov = 44; }
  else if (t < tGanz - 0.05) { const f = K.eio(prog(t, tSein2, tGanz - tSein2)); star = 1;
    const s0 = dP.clone().add(aP.clone().sub(dP).normalize().multiplyScalar(1.5)); const side = V(0, 1, 0).cross(aP.clone().sub(dP)).normalize();
    gas.forEach((s, i) => { const k = ((i / gas.length) + t * 0.32) % 1; const mid = s0.clone().lerp(aP, 0.5).add(side.clone().multiplyScalar(1.6)); const a = s0.clone().lerp(mid, k), b = mid.clone().lerp(aP, k); const p = a.lerp(b, k);
      const sw = side.clone().multiplyScalar(Math.sin(k * 9 + i) * 0.12 * (1 - k)); s.position.copy(p.add(sw)); s.scale.setScalar(0.55 - 0.3 * k); s.material.opacity = 0.75 * cl(k * 8) * (1 - cl((k - 0.85) / 0.15)) * cl((t - tSein2) / 0.8); });
    const mid = dP.clone().lerp(aP, 0.5); pos = mid.clone().add(orbit(ang + 1.75, lerp(12, 11, f), 4.5)); look = mid; }
  else { const f = K.eio(prog(t, tGanz, END - tGanz)); star = 1; orbitM.opacity = 0.12 * cl((t - tGanz) / 1); ORB.position.copy(aP); pos = orbit(0.4 + f * 0.3, lerp(16, 22, f), lerp(6, 9, f)); look = V(0, lerp(0, -1.5, f), 0); }
  BH.visible = bh > 0.01; blackM.opacity = bh; blackM.transparent = bh < 0.999; DM.uniforms.bright.value = bh; ringM.opacity = 0.85 * bh;
  ACC.visible = star > 0.01; ACC.material.opacity = star; ACC.material.transparent = star < 1; accG.material.opacity = 0.6 * star * cl((pos.distanceTo(aP) - 4) / 6);
  pos.add(shake(t, 0.004 * pos.length())); cam.fov = fov; cam.near = 0.05; cam.far = 100000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("hundertsechzigtausend") - 0.2, tDas - 0.1, "160.000 Lichtjahre" + sub("in einer Nachbar-Galaxie")); seg(W("elfmal") - 0.2, tUns - 0.1, "11× Sonne" + sub("so schwer – aber unsichtbar"));
  seg(W("million") - 0.3, tWeil - 0.1, "fast 1 Mio. km/h" + sub("am Rand des Sterns")); seg(W("unwahrscheinlich") - 0.6, tWas - 0.1, "Betrüger" + sub("kein schwarzes Loch – sehr wahrscheinlich"));
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
