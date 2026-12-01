const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(21);
// @modelle
// Longform „Die gefährlichsten Orte im Universum“ – neuer Look (hartes Licht, ruhige Kamera, wenig Text)
const LAND = FMT.W > FMT.H; const FV = (f) => (LAND ? f * 0.82 : f * 1.22);
const sunT = await tex("sun.jpg"), moonT = await tex("moon.jpg");
// ---------- Rausch-Texturen ----------
const hash = (x, y, s) => { const h = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return h - Math.floor(h); };
const vn = (x, y, s) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi; const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); const a = hash(xi, yi, s), b = hash(xi + 1, yi, s), c = hash(xi, yi + 1, s), d = hash(xi + 1, yi + 1, s); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; };
const fbm = (x, y, s, o = 5) => { let t = 0, a = 0.5, f = 1; for (let i = 0; i < o; i++) { t += a * vn(x * f, y * f, s + i * 7); a *= 0.5; f *= 2; } return t; };
const cTex = (fn, w = 1024, h = 512) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); const im = g.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const [r, gg, b] = fn(x / w, y / h); const i = (y * w + x) * 4; im.data[i] = r; im.data[i + 1] = gg; im.data[i + 2] = b; im.data[i + 3] = 255; }
  g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
// blauer Gasriese (HD 189733 b)
const hdT = cTex((u, v) => { const w = fbm(u * 6, v * 40, 3) * 0.6 + fbm(u * 24, v * 12, 9) * 0.4; const band = 0.5 + 0.5 * Math.sin(v * 38 + w * 5); const k = 0.55 + 0.45 * band;
  return [18 + 50 * k * w, 55 + 90 * k, 140 + 100 * k * (0.7 + 0.3 * w)]; });
// Lava-Welt (55 Cancri e)
const lavaF = (u, v) => { const n = fbm(u * 14, v * 7, 4), m = fbm(u * 40, v * 20, 11); const crack = Math.max(0, 1 - Math.abs(m - 0.5) * 9); const pool = Math.max(0, (n - 0.58) * 4); return Math.min(1, crack * 0.8 + pool); };
const lavaT = cTex((u, v) => { const k = lavaF(u, v), n = fbm(u * 30, v * 15, 2); return [28 + 30 * n + 227 * k, 22 + 20 * n + 120 * k * k, 20 + 15 * n + 20 * k * k * k]; });
const lavaE = cTex((u, v) => { const k = lavaF(u, v); return [255 * k, 110 * k * k, 20 * k * k * k]; });
// ---------- Helfer ----------
const add = (s, ...o) => o.forEach((x) => s.add(x));
const starMat = (col, b = 1.4) => new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(...col).multiplyScalar(b), toneMapped: false });
const galaxy = (parent, R, n, seed, tilt) => { K.reseed(seed); const p = [], c = []; const gauss = () => (K.rnd() + K.rnd() + K.rnd() - 1.5) / 1.5;
  for (let i = 0; i < n; i++) { const u = K.rnd(); let r, a, y; if (u < 0.18) { r = Math.abs(gauss()) * R * 0.12; a = K.rnd() * 6.283; y = gauss() * R * 0.05; } else if (u < 0.45) { r = Math.min(R, -Math.log(1 - K.rnd() * 0.98) * R * 0.28); a = K.rnd() * 6.283; y = gauss() * R * 0.015; }
    else { r = R * (0.1 + 0.9 * Math.pow(K.rnd(), 0.8)); const arm = i % 2; a = arm * Math.PI + Math.log(r / R * 12 + 1) * 2.4 + gauss() * 0.35 * (0.6 + r / R); y = gauss() * R * 0.012; }
    p.push(Math.cos(a) * r, y, Math.sin(a) * r); const col = new THREE.Color(1, 0.88, 0.72).lerp(new THREE.Color(0.62, 0.74, 1), Math.min(1, r / (R * 0.5))); const b = 0.6 + 0.4 * K.rnd(); c.push(col.r * b, col.g * b, col.b * b); }
  const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(c, 3));
  const m = new THREE.PointsMaterial({ size: 1.1, sizeAttenuation: false, vertexColors: true, transparent: true, opacity: 0.32, blending: THREE.AdditiveBlending, depthWrite: false }); const G = new THREE.Group(); G.add(new THREE.Points(g, m));
  const bulge = K.sprite(G, K.glowTex("rgba(255,225,180,.9)"), R * 0.5, V(0, 0, 0), 0.5); G.rotation.set(tilt, 0, 0.4); parent.add(G); G.userData.m = m; G.userData.b = bulge; return G; };
const jetMat = () => new THREE.ShaderMaterial({ uniforms: { op: { value: 1 }, time: { value: 0 }, col: { value: new THREE.Color(0.75, 0.85, 1) } }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
  vertexShader: `varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `uniform float op,time;uniform vec3 col;varying vec2 vU;void main(){float e=sin(vU.x*3.1416);float fl=.75+.25*sin(vU.y*50.-time*14.);float a=pow(e,3.)*pow(vU.y,1.3)*fl*op;gl_FragColor=vec4(col*a*2.2,a);}` });
const ozoneMat = () => new THREE.ShaderMaterial({ uniforms: { dmg: { value: 0 }, op: { value: 0.0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.FrontSide,
  vertexShader: `varying vec3 vP;varying vec3 vN;varying vec3 vV;void main(){vP=position;vec4 w=modelViewMatrix*vec4(position,1.);vN=normalize(normalMatrix*normal);vV=normalize(-w.xyz);gl_Position=projectionMatrix*w;}`,
  fragmentShader: `uniform float dmg,op;varying vec3 vP;varying vec3 vN;varying vec3 vV;float h(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}float n(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
    void main(){float fr=pow(1.-clamp(dot(vN,vV),0.,1.),2.);float k=n(normalize(vP)*4.)*.6+n(normalize(vP)*9.)*.4;float keep=smoothstep(dmg-.08,dmg+.08,k);gl_FragColor=vec4(vec3(.35,.6,1.)*(.25+fr*1.2)*keep*op,1.);}` });
// Erde + Ozonschicht
const earthScene = () => { const s = new THREE.Scene(); K.stars(s, 1500, -1, 60000, 1.4).material.opacity = 0.22; s.add(new THREE.AmbientLight(0x1a1d24, 0.1)); const L = new THREE.DirectionalLight(0xfff4e6, 3.0); L.position.set(-1, 0.3, 0.6).multiplyScalar(1000); s.add(L);
  const EA = K.earth(s, { day, night, topo }, 10); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = V(-1, 0.3, 0.6).normalize(); const OZ = new THREE.Mesh(new THREE.SphereGeometry(10.5, 128, 96), ozoneMat()); s.add(OZ); return { s, EA, OZ, L }; };
// ================= Szenen =================
// Intro / Outro / Erde
const SE = earthScene();
const rays = []; const rayM = new THREE.LineBasicMaterial({ color: 0xbfd2ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, toneMapped: false }); K.reseed(3); for (let i = 0; i < 70; i++) { const y = (K.rnd() - 0.5) * 18, z = (K.rnd() - 0.5) * 18; const g = new THREE.BufferGeometry().setFromPoints([V(60, y, z), V(40, y, z)]); const l = new THREE.Line(g, rayM); l.userData = { y, z, ph: K.rnd() }; SE.s.add(l); rays.push(l); }
const beamE = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.5, 160, 32, 1, true), jetMat()); beamE.rotation.z = Math.PI / 2; beamE.position.set(80, 0, 0); beamE.material.uniforms.op.value = 0; SE.s.add(beamE);
// Galaxie (Milchstraße) mit Pop-Blitzen
const SG = new THREE.Scene(); K.stars(SG, 6000, -1, 60000, 1.5).material.opacity = 0.4; const MW = galaxy(SG, 300, 220000, 41, 0.95); MW.userData.m.opacity = 0.3;
const pops = []; K.reseed(8); for (let i = 0; i < 14; i++) pops.push({ s: K.sprite(SG, K.glowTex("rgba(200,220,255,1)"), 40, V((K.rnd() - 0.5) * 3000, (K.rnd() - 0.5) * 1800, -1200 - K.rnd() * 2000), 0), t0: K.rnd() * 8 });
const youO = new THREE.Object3D(); youO.position.set(140, 0, 60); MW.add(youO); const youD = K.sprite(MW, K.glowTex("rgba(255,215,90,1)"), 8, youO.position.clone(), 0);
// Platz 5: HD 189733 b
const S5 = new THREE.Scene(); K.stars(S5, 2500, -1, 60000, 1.5).material.opacity = 0.3; S5.add(new THREE.AmbientLight(0x1a1d24, 0.06));
const ST5 = new THREE.Mesh(new THREE.SphereGeometry(9, 96, 64), starMat([1.0, 0.62, 0.32], 1.5)); S5.add(ST5); const st5G = K.sprite(S5, K.glowTex("rgba(255,170,90,1)"), 30, V(0, 0, 0), 0.6);
const L5 = new THREE.PointLight(0xffd0a0, 6, 0, 0); S5.add(L5);
const HD = new THREE.Group(); S5.add(HD); const HDM = new THREE.Mesh(new THREE.SphereGeometry(1.4, 192, 128), new THREE.MeshStandardMaterial({ map: hdT, roughness: 0.85 })); HD.add(HDM);

const hdO = new THREE.Object3D(); HD.add(hdO); hdO.position.set(0, 1.4, 0);
const NG = 1600, gPos = new Float32Array(NG * 6), gSeed = []; K.reseed(15); for (let i = 0; i < NG; i++) gSeed.push([K.rnd(), (K.rnd() - 0.5) * 2, (K.rnd() - 0.5) * 2, 0.4 + K.rnd()]);
const gGeo = new THREE.BufferGeometry(); gGeo.setAttribute("position", new THREE.BufferAttribute(gPos, 3)); const GL = new THREE.LineSegments(gGeo, new THREE.LineBasicMaterial({ color: 0xe6f2ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); S5.add(GL);
const orbit5 = (() => { const pts = []; for (let i = 0; i <= 256; i++) { const a = i / 256 * 6.283; pts.push(V(Math.cos(a) * 30, 0, Math.sin(a) * 30)); } const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0 })); S5.add(l); return l; })();
// Platz 4: 55 Cancri e
const S4 = new THREE.Scene(); K.stars(S4, 2500, -1, 60000, 1.5).material.opacity = 0.3; S4.add(new THREE.AmbientLight(0x1a1d24, 0.05));
const ST4 = new THREE.Mesh(new THREE.SphereGeometry(10, 96, 64), starMat([1.0, 0.8, 0.5], 1.6)); ST4.position.set(-34, 4, -20); S4.add(ST4); const st4G = K.sprite(S4, K.glowTex("rgba(255,210,140,1)"), 34, ST4.position.clone(), 0.55);
const L4 = new THREE.PointLight(0xfff0d8, 7, 0, 0); L4.position.copy(ST4.position); S4.add(L4);
const LV = new THREE.Mesh(new THREE.SphereGeometry(1.6, 192, 128), new THREE.MeshStandardMaterial({ map: lavaT, emissiveMap: lavaE, emissive: 0xffffff, emissiveIntensity: 1.6, roughness: 0.9 })); S4.add(LV); const lvO = new THREE.Object3D(); LV.add(lvO); lvO.position.set(0, 1.6, 0);
const lvGlow = K.sprite(S4, K.glowTex("rgba(255,120,40,.6)"), 6, V(0, 0, 0), 0.35);
const EAR4 = K.earth(S4, { day, night, topo }, 0.8); EAR4.group.position.set(-4.2, 0, 0); EAR4.U.sun.value = ST4.position.clone().normalize(); EAR4.group.visible = false; const ear4O = new THREE.Object3D(); EAR4.group.add(ear4O); ear4O.position.set(0, 0.8, 0);
const sparkles = []; K.reseed(31); for (let i = 0; i < 40; i++) { const d = V(K.rnd() - 0.5, K.rnd() - 0.5, K.rnd() - 0.5).normalize(); const s = K.sprite(LV, K.glowTex("rgba(255,255,255,1)"), 0.08, d.multiplyScalar(1.61), 0); sparkles.push({ s, ph: K.rnd() * 6 }); }
const PROBE = new THREE.Group(); S4.add(PROBE); { const b = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.16, 0.2), MO.mliM()); PROBE.add(b); PROBE.scale.setScalar(2); for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.005, 0.12), MO.cellM()); p.position.x = s * 0.24; PROBE.add(p); } } const probeG = K.sprite(S4, K.glowTex("rgba(255,140,60,1)"), 0.6, V(0, 0, 0), 0);
const SJ = new THREE.Scene(); K.stars(SJ, 3000, -1, 60000, 1.5).material.opacity = 0.35; SJ.add(new THREE.AmbientLight(0x2a2e38, 0.5)); const LJ = new THREE.DirectionalLight(0xfff2e0, 2.4); LJ.position.set(-3, 4, 5); SJ.add(LJ); const JW = MO.jwst(); SJ.add(JW.g); const jwO = new THREE.Object3D(); JW.g.add(jwO); jwO.position.set(0, 7, 0);
// Platz 3: Magnetar
const S3 = new THREE.Scene(); K.stars(S3, 3000, -1, 60000, 1.5).material.opacity = 0.32;
const MAG = new THREE.Group(); S3.add(MAG); MAG.rotation.z = 0.35;
const MC = new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64), new THREE.MeshBasicMaterial({ color: new THREE.Color(1.0, 1.15, 1.5), toneMapped: false })); MAG.add(MC);
const magG = K.sprite(S3, K.glowTex("rgba(170,190,255,1)"), 5, V(0, 0, 0), 0.7), magG2 = K.sprite(S3, K.glowTex("rgba(140,120,255,.6)"), 18, V(0, 0, 0), 0.18);
const FL = new THREE.Group(); MAG.add(FL); const flM = new THREE.LineBasicMaterial({ color: 0x9fb4ff, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false });
for (const Lr of [2.2, 3.2, 4.6, 6.5, 9]) for (let k = 0; k < 10; k++) { const ph = k / 10 * Math.PI * 2; const pts = []; for (let i = 1; i < 99; i++) { const th = i / 100 * Math.PI; const r = Lr * Math.sin(th) ** 2; if (r < 1.02) continue; pts.push(V(r * Math.sin(th) * Math.cos(ph), r * Math.cos(th), r * Math.sin(th) * Math.sin(ph))); } if (pts.length > 2) FL.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), flM)); }
const beams3 = [1, -1].map((s) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 1.4, 22, 32, 1, true), jetMat()); m.geometry.translate(0, -11, 0); m.rotation.x = s > 0 ? Math.PI : 0; MAG.add(m); m.material.uniforms.op.value = 0.35; return m; });
const big3 = new THREE.Mesh(new THREE.SphereGeometry(14, 96, 64), starMat([0.75, 0.85, 1.0], 1.2)); S3.add(big3);
const flare = K.sprite(S3, K.glowTex("rgba(230,235,255,1)"), 10, V(0, 0, 0), 0);
const ring3 = new THREE.Mesh(new THREE.RingGeometry(0.98, 1.0, 128), new THREE.MeshBasicMaterial({ color: 0xbfd0ff, transparent: true, opacity: 0, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, toneMapped: false })); S3.add(ring3);
// Erde + Mond (Bankkarten-Distanz)
const SM = new THREE.Scene(); K.stars(SM, 2500, -1, 60000, 1.4).material.opacity = 0.25; SM.add(new THREE.AmbientLight(0x1a1d24, 0.1)); const LM = new THREE.DirectionalLight(0xfff4e6, 3); LM.position.set(-1, 0.3, 0.6).multiplyScalar(1000); SM.add(LM);
const EM = K.earth(SM, { day, night, topo }, 2); EM.group.children[EM.group.children.length - 1].scale.setScalar(0.93); EM.U.sun.value = V(-1, 0.3, 0.6).normalize(); const MOO = new THREE.Mesh(new THREE.SphereGeometry(0.55, 96, 64), new THREE.MeshStandardMaterial({ map: moonT, roughness: 1 })); MOO.position.set(60, 0, 0); SM.add(MOO);
const dash = new THREE.Line(new THREE.BufferGeometry().setFromPoints([V(2.2, 0, 0), V(30, 0, 0)]), new THREE.LineDashedMaterial({ color: 0xffd23f, dashSize: 0.8, gapSize: 0.6, transparent: true, opacity: 0, toneMapped: false })); dash.computeLineDistances(); SM.add(dash);
const halfO = new THREE.Object3D(); halfO.position.set(30, 0, 0); SM.add(halfO); const magM = K.sprite(SM, K.glowTex("rgba(190,200,255,1)"), 1.4, V(30, 0, 0), 0);
// Platz 2: Supernova
const S2 = new THREE.Scene(); K.stars(S2, 3000, -1, 60000, 1.5).material.opacity = 0.32; S2.add(new THREE.AmbientLight(0x1a1d24, 0.1));
const RSG = new THREE.Mesh(new THREE.SphereGeometry(6, 128, 96), starMat([1.0, 0.42, 0.2], 1.3)); S2.add(RSG); const rsgG = K.sprite(S2, K.glowTex("rgba(255,110,60,1)"), 30, V(0, 0, 0), 0.7);
const snF = K.sprite(S2, K.glowTex("rgba(255,250,235,1)"), 10, V(0, 0, 0), 0), snF2 = K.sprite(S2, K.glowTex("rgba(150,190,255,.8)"), 10, V(0, 0, 0), 0);
const NS = 26000, shP = new Float32Array(NS * 3), shC = new Float32Array(NS * 3), shD = []; K.reseed(44); for (let i = 0; i < NS; i++) { const d = V(K.rnd() - 0.5, K.rnd() - 0.5, K.rnd() - 0.5).normalize(); const f = 0.55 + 0.45 * fbm(d.x * 3 + 5, d.y * 3 + d.z * 2, 7) + (K.rnd() - 0.5) * 0.12; shD.push([d, f]);
  const c = new THREE.Color().setHSL(K.rnd() < 0.5 ? 0.02 + K.rnd() * 0.06 : 0.55 + K.rnd() * 0.1, 0.8, 0.55); shC[i * 3] = c.r; shC[i * 3 + 1] = c.g; shC[i * 3 + 2] = c.b; }
const shG = new THREE.BufferGeometry(); shG.setAttribute("position", new THREE.BufferAttribute(shP, 3)); shG.setAttribute("color", new THREE.BufferAttribute(shC, 3)); const SHELL = new THREE.Points(shG, new THREE.PointsMaterial({ size: 2.6, sizeAttenuation: false, vertexColors: true, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); S2.add(SHELL);
const setShell = (R) => { if (typeof setNeb === "function") setNeb(R, cl((R - 20) / 30) * 0.5); for (let i = 0; i < NS; i++) { const [d, f] = shD[i]; const r = R * f; shP[i * 3] = d.x * r; shP[i * 3 + 1] = d.y * r; shP[i * 3 + 2] = d.z * r; } shG.attributes.position.needsUpdate = true; };
const neb = []; K.reseed(71); for (let i = 0; i < 26; i++) { const d = V(K.rnd() - 0.5, K.rnd() - 0.5, K.rnd() - 0.5).normalize(); const s2 = K.sprite(S2, K.glowTex(i % 3 ? "rgba(255,90,70,.55)" : "rgba(90,200,220,.5)"), 1, V(0, 0, 0), 0); neb.push({ s: s2, d, f: 0.6 + K.rnd() * 0.4, sz: 0.4 + K.rnd() * 0.5 }); }
const setNeb = (R, op) => neb.forEach((n) => { n.s.position.copy(n.d).multiplyScalar(R * n.f); n.s.scale.setScalar(R * n.sz); n.s.material.opacity = op; });
const pulsar = K.sprite(S2, K.glowTex("rgba(200,220,255,1)"), 3, V(0, 0, 0), 0);
// Platz 1: Gammablitz
const S1 = new THREE.Scene(); K.stars(S1, 3000, -1, 60000, 1.5).material.opacity = 0.3; S1.add(new THREE.AmbientLight(0x1a1d24, 0.1));
const GS = new THREE.Mesh(new THREE.SphereGeometry(5, 128, 96), starMat([0.8, 0.88, 1.0], 1.4)); S1.add(GS); const gsG = K.sprite(S1, K.glowTex("rgba(170,200,255,1)"), 26, V(0, 0, 0), 0.7);
const GR = new THREE.Group(); S1.add(GR); GR.rotation.z = 0.5; const jets = [1, -1].map((s) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 5, 160, 48, 1, true), jetMat()); m.geometry.translate(0, -80, 0); m.rotation.x = s > 0 ? Math.PI : 0; GR.add(m); m.material.uniforms.op.value = 0; return m; });
const core1 = K.sprite(S1, K.glowTex("rgba(255,255,255,1)"), 6, V(0, 0, 0), 0); const disk1 = new THREE.Mesh(new THREE.CircleGeometry(7, 96), new THREE.MeshBasicMaterial({ map: K.glowTex("rgba(255,170,90,1)"), transparent: true, opacity: 0, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); GR.add(disk1); disk1.rotation.x = Math.PI / 2;
const gals1 = []; K.reseed(61); for (let i = 0; i < 26; i++) { const G = galaxy(S1, 30 + K.rnd() * 40, 5000, 300 + i, K.rnd() * 3); G.userData.m.opacity = 0.35; G.position.set((K.rnd() - 0.5) * 800, (K.rnd() - 0.5) * 900, -300 - i * 600); gals1.push(G); }
const lightP = K.sprite(S1, K.glowTex("rgba(210,225,255,1)"), 20, V(0, 0, 0), 0);
// ===== Zeiten =====
const T = { heute: W("heute"), wir: W("wir", 8), sterne: W("sternen", 8), expl: W("explosionen", 8), bevor: W("bevor"), platz1t: W("und", 22.8), start5: W("wir", 28.3), sorge: W("und", 30.3),
  p5: W("platz", 36.8), name5: W("er", 40.7), weit5: W("von", 48.9), falle: W("doch", 53.8), gas: W("der", 56.2), jahr5: W("ein", 63.1), luft: W("in", 66), dreht: W("der", 68.8), wind: W("dieser"), glas: W("dabei", 81.5), sturm: W("und", 84.6), schall: W("das", 90.8), kein: W("kein"), wer: W("wer"), seltsam: W("und", 101.7), forscherF: W("forscher", 107.7),
  p4: W("platz", 115.7), name4: W("ihr"), gross4: W("sie", 124), jahr4: W("ein", 128.1), geb: W("du", 132.7), seite4: W("eine", 137.7), heiss: W("heiß", 143.4), vgl: W("zum", 145.7), ozean4: W("forscher", 153.8), webb: W("das", 158.4), diam: W("lange"), sicher: W("sicher"), sonde: W("jede"), nacht4: W("und", 182.4),
  frage: W("bevor", 188.7), p3: W("platz", 197.3), rest: W("ein", 199.8), kugel: W("was", 204.4), beben: W("ihre"), tee: W("ein", 217), feld: W("und", 225.7), billi: W("es", 230.6), atome: W("wärst"), karte: W("selbst"), dez: W("im", 247), zehntel: W("in", 251.8), obwohl: W("obwohl"), glueck3: W("zum", 264.6),
  p2: W("platz", 270.9), stirbt: W("wenn", 274.9), hell2: W("für", 278.2), gas2: W("dabei", 284.1), koerper: W("und", 288.7), staub: W("du", 295.8), schoen: W("das", 298.9), nah2: W("doch", 302.5), ozon: W("die", 308.8), creme: W("die", 312.9), strahl2: W("dann", 317.4), gut2: W("die", 323), beteig: W("der", 329), schau: W("für", 336.1), wann: W("wann"),
  p1: W("und", 346.7), blitz: W("der", 348.9), entsteht: W("er", 353.7), strahlen: W("dabei", 360.1), lampe: W("diese", 365.1), energie: W("in", 371.9), hellste: W("es", 380.1), glueck1: W("zum", 383.3), sat: W("satelliten"), okt: W("im", 391.3), weit1: W("er", 397.3), spitz: W("forscher", 400.8), licht1: W("sein", 405.2), trotz: W("und", 411.5), vorstell: W("jetzt", 415.8), ozon1: W("er", 422), vermut: W("manche"), gut1: W("die", 436.5), treffen: W("und", 444), deshalb: W("aber", 448.3),
  ende: W("hattest"), schoen2: W("das", 455.4), wirsitzen: W("und", 460.2), thema: W("zu", 465.3) };
const END = 470.0, KARTE = 16.5;
label("HD 189733 b", hdO, 0.05, { t0: T.name5 + 0.3, t1: T.weit5 - 0.1, size: 52, gap: 14 }); label("55 Cancri e", lvO, 0.05, { t0: T.name4 + 0.3, t1: T.gross4 + 2.5, size: 52, gap: 14 }); label("Erde", ear4O, 0.05, { t0: T.gross4 + 0.4, t1: T.jahr4 - 0.1, size: 44, gap: 10 });
label("James Webb", jwO, 1, { t0: T.webb + 0.4, t1: T.diam - 0.1, size: 52, gap: 14 }); label("halbe Strecke zum Mond", halfO, 1.4, { t0: T.karte + 0.6, t1: T.dez - 0.1, size: 42, gap: 12 }); label("Du bist hier", youO, 8, { t0: T.vorstell + 0.3, t1: T.ozon1 - 0.1, size: 40, gap: 10 });
const WORDEL = document.getElementById("word");
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
const SHOTS = []; const shot = (t0, fn) => SHOTS.push([t0, fn]);
let ctx;
// --- Intro ---
shot(0, (f, t) => { ctx.scene = SE.s; ctx.pos = V(-6, 3, lerp(34, 30, f)); ctx.look = V(1, 0, 0); });
shot(T.heute, (f, t) => { ctx.scene = SG; ctx.pos = V(0, lerp(600, 900, f), lerp(900, 1300, f)); ctx.look = V(0, 0, 0); ctx.fov = 40; });
shot(T.wir, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 - 4.8, 1.2, 3.2); ctx.look = V(30, 0, 0); GL.material.opacity = 0.6; glassUpd(t, 1); });
shot(T.sterne, (f, t) => { ctx.scene = S3; ctx.pos = V(lerp(9, 7, f), 3, lerp(16, 14, f)); ctx.look = V(0, 0, 0); });
shot(T.expl, (f, t) => { ctx.scene = S2; RSG.visible = false; rsgG.material.opacity = 0; const k = cl(f * 1.4); setShell(4 + 26 * K.eout(k)); SHELL.material.opacity = 0.9; snF.material.opacity = 1 - k; snF.scale.setScalar(20 + 140 * k); ctx.pos = V(0, 10, 150); ctx.look = V(0, 0, 0); });
shot(T.bevor, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(f * 0.4) * 700, 420, Math.cos(f * 0.4) * 700); ctx.look = V(0, -60, 0); ctx.fov = 40; });
shot(T.platz1t, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; jets.forEach((j) => (j.material.uniforms.op.value = 0.9)); core1.material.opacity = 0.9; jets.forEach((j) => (j.material.uniforms.time.value = t)); ctx.pos = V(150, 30, 260); ctx.look = V(0, 0, 0); });
shot(T.start5, (f, t) => { ctx.scene = SE.s; ctx.pos = V(lerp(-6, -20, K.eio(f)), lerp(3, 10, f), lerp(30, 70, K.eio(f))); ctx.look = V(0, 0, 0); });
shot(T.sorge, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(1 + f * 0.3) * 650, 300, Math.cos(1 + f * 0.3) * 650); ctx.look = V(0, -30, 0); ctx.fov = 40; });
// --- Platz 5 ---
const glassUpd = (t, power) => { const c = HD.position; for (let i = 0; i < NG; i++) { const [ph, y, z, sp] = gSeed[i]; const k = (ph + t * 0.6 * sp) % 1; const x = lerp(-3, 3, k); const r = 1.55 + Math.abs(z) * 0.4; const yy = y * 1.5, zz = 1.6 + Math.abs(z) * 0.8; const len = 0.25 * power;
    gPos[i * 6] = c.x + x; gPos[i * 6 + 1] = c.y + yy; gPos[i * 6 + 2] = c.z + zz; gPos[i * 6 + 3] = c.x + x - len; gPos[i * 6 + 4] = c.y + yy; gPos[i * 6 + 5] = c.z + zz; } gGeo.attributes.position.needsUpdate = true; };
shot(T.p5, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 + lerp(-14, -6, K.eio(f)), lerp(3, 1.2, f), lerp(14, 6, K.eio(f))); ctx.look = V(30, 0, 0); });
shot(T.name5, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 - 4.6 + f * 0.6, 0.9, 3.4); ctx.look = V(30, 0, 0); });
shot(T.weit5, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 - 3.4, 0.6, lerp(2.4, 2.1, f)); ctx.look = V(30, 0.1, 0); });
shot(T.falle, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 - lerp(3.0, 2.2, K.eio(f)), 0.5, lerp(2.0, 1.4, K.eio(f))); ctx.look = V(30, 0, 0); });
shot(T.gas, (f, t) => { ctx.scene = S5; const a = -0.3 + f * 0.15; HD.position.set(Math.cos(a) * 30, 0, Math.sin(a) * 30); ctx.pos = HD.position.clone().add(V(8, 2.5, 13)); ctx.look = HD.position.clone().lerp(V(0, 0, 0), 0.15); });
shot(T.jahr5, (f, t) => { ctx.scene = S5; orbit5.material.opacity = 0.35; const a = f * 6.283 * 0.9; HD.position.set(Math.cos(a) * 30, 0, Math.sin(a) * 30); ctx.pos = V(0, 60, 58); ctx.look = V(0, -4, 0); ctx.fov = 40; });
shot(T.luft, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 - 3.2, 1.2, 1.4); ctx.look = V(30, 0, 0); });
shot(T.dreht, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); ctx.pos = V(30 + lerp(-0.6, 0.4, f), 0.4, 3.6); ctx.look = V(30, 0, 0); });
shot(T.wind, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); hdT.offset.x = (t - T.wind) * 0.03; ctx.pos = V(30 - 2.6, 1.6, 2.4); ctx.look = V(30, 0.2, 0); });
shot(T.glas, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); GL.material.opacity = 0.35 + 0.4 * f; glassUpd(t, 0.6); const px = 0; ctx.pos = V(30 - 0.6 + px, 0.3, 4.4); ctx.look = V(30 + px, 0, 1.8); });
shot(T.sturm, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); GL.material.opacity = 0.85; glassUpd(t * 2.2, 1.6); hdT.offset.x = (t - T.wind) * 0.05; const px = LAND ? 0 : 1.3; ctx.pos = V(30 + 0.4 + px, 0.2, 5.2); ctx.look = V(30 + px, 0, 1.8); });
shot(T.wer, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); GL.material.opacity = 0.95; glassUpd(t * 2.6, 2); const px = LAND ? 0 : 1.0; ctx.pos = V(30 + 0.2 + px, 0.1, 3.4); ctx.look = V(30 - 1 + px, 0, 1.8); });
shot(T.seltsam, (f, t) => { ctx.scene = S5; HD.position.set(30, 0, 0); const d = lerp(10, 160, K.eio(f)); ctx.pos = V(30 - d * 0.3, d * 0.15, d); ctx.look = V(15, 0, 0); });
shot(T.forscherF, (f, t) => { ctx.scene = S5; const a = lerp(1.0, 1.9, f); HD.position.set(Math.cos(a) * 30, 0, Math.sin(a) * 30 - 0); ctx.pos = V(0, 6, -90); ctx.look = V(0, 0, 0); ST5.material.color.setRGB(1.5, 0.93, 0.48).multiplyScalar(1 - 0.02 * cl(1 - Math.abs(f - 0.5) * 6)); });
// --- Platz 4 ---
shot(T.p4, (f, t) => { ctx.scene = S4; ctx.pos = V(lerp(6, 4.4, K.eio(f)), lerp(2, 1, f), lerp(8, 5.5, K.eio(f))); ctx.look = V(0, 0, 0); });
shot(T.name4, (f, t) => { ctx.scene = S4; ctx.pos = V(4.6, 1.2, 5.6); ctx.look = V(-0.6, 0, 0); });
shot(T.gross4, (f, t) => { ctx.scene = S4; EAR4.group.visible = true; ctx.pos = V(-1.8, 0.8, LAND ? 9.5 : 17); ctx.look = V(-1.8, 0, 0); });
shot(T.jahr4, (f, t) => { ctx.scene = S4; const a = f * 6.283 * 1.6; LV.position.copy(ST4.position).add(V(Math.cos(a) * 30, 0, Math.sin(a) * 30)); lvGlow.position.copy(LV.position); ctx.pos = ST4.position.clone().add(V(0, 55, 60)); ctx.look = ST4.position.clone(); ctx.fov = 42; });
shot(T.seite4, (f, t) => { ctx.scene = S4; ctx.pos = V(lerp(-3.2, -2.6, f), 0.8, lerp(3.2, 2.8, f)); ctx.look = V(-0.4, 0, 0); });
shot(T.vgl, (f, t) => { ctx.scene = S4; ctx.pos = V(-2.6, 1.3, 2.4); ctx.look = V(-0.6, 0.4, 0); });
shot(T.ozean4, (f, t) => { ctx.scene = S4; ctx.pos = V(lerp(-2.6, -2.3, f), 0.5, lerp(1.9, 1.6, f)); ctx.look = V(-0.8, 0.2, -0.3); });
shot(T.webb, (f, t) => { ctx.scene = SJ; JW.g.rotation.set(0.2, 0.5 + f * 0.6, 0); const a = 0.6 + f * 0.4; ctx.pos = V(Math.sin(a) * 34, 8, Math.cos(a) * 34); ctx.look = V(0, 3, 0); });
shot(T.diam, (f, t) => { ctx.scene = S4; sparkles.forEach((s) => (s.s.material.opacity = Math.max(0, Math.sin(t * 3 + s.ph)) ** 6)); ctx.pos = V(lerp(-3.6, -3.0, f), 1.0, lerp(3.6, 3.0, f)); ctx.look = V(0, 0, 0); });
shot(T.sicher, (f, t) => { ctx.scene = S4; ctx.pos = V(-4.2, 2.6, 4.4); ctx.look = V(0, 0, 0); });
shot(T.sonde, (f, t) => { ctx.scene = S4; const k = K.eio(f); PROBE.visible = true; PROBE.position.set(lerp(-2.6, -1.75, k), lerp(1.8, 0.95, k), lerp(0.6, 0.2, k)); PROBE.rotation.set(t, t * 0.6, 0); const heat = cl((f - 0.3) * 1.6); PROBE.scale.setScalar(Math.max(0.02, 2 * (1 - heat * 0.95))); probeG.position.copy(PROBE.position); probeG.material.opacity = heat; ctx.pos = PROBE.position.clone().add(V(-0.9, 0.5, 1.6)); ctx.look = PROBE.position.clone().add(V(0.3, -0.3, -0.4)); });
shot(T.nacht4, (f, t) => { ctx.scene = S4; ctx.pos = V(lerp(4.4, 4.0, f), 0.5, lerp(-3.6, -3.2, f)); ctx.look = V(0, 0, 0); });
// --- Frage ---
shot(T.frage, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(2 + f * 0.25) * 800, 520, Math.cos(2 + f * 0.25) * 800); ctx.look = V(0, -60, 0); ctx.fov = 40; });
// --- Platz 3 ---
shot(T.p3, (f, t) => { ctx.scene = S3; ctx.pos = V(lerp(16, 10, K.eio(f)), lerp(6, 3, f), lerp(26, 16, K.eio(f))); ctx.look = V(0, 0, 0); });
shot(T.rest, (f, t) => { ctx.scene = S3; big3.visible = true; MAG.visible = false; magG.material.opacity = 0; magG2.material.opacity = 0; const k = cl((f - 0.45) / 0.3); big3.scale.setScalar(Math.max(0.01, 1 - K.eio(k))); flare.material.opacity = 0.8 * (k > 0 && k < 1 ? Math.sin(k * Math.PI) : 0); flare.scale.setScalar(20 + 90 * k); if (f > 0.75) { MAG.visible = true; magG.material.opacity = 0.9; } ctx.pos = V(0, 8, 70); ctx.look = V(0, 0, 0); });
shot(T.kugel, (f, t) => { ctx.scene = S3; ctx.pos = V(lerp(9, 8, f), 2, lerp(12, 10.5, f)); ctx.look = V(0, 0, 0); });
shot(T.beben, (f, t) => { ctx.scene = S3; const q = Math.max(0, Math.sin((t - T.beben) * 9)) * cl((t - T.beben - 0.5) / 0.3) * (1 - cl((t - T.beben - 3) / 0.6)); MC.scale.setScalar(1 + 0.04 * q); magG.scale.setScalar(5 + 4 * q); ring3.material.opacity = q * 0.8; ring3.scale.setScalar(1 + ((t * 2) % 1) * 4); ring3.lookAt(ctx.pos || V(0, 0, 10)); ctx.pos = V(8, 1.6, 10).add(V(Math.sin(t * 53) * 0.04 * q, Math.sin(t * 71 + 1) * 0.04 * q, 0)); ctx.look = V(0, 0, 0); });
shot(T.tee, (f, t) => { ctx.scene = S3; ctx.pos = V(-7, 3, 10); ctx.look = V(0, 0, 0); });
shot(T.feld, (f, t) => { ctx.scene = S3; flM.opacity = 0.55 + 0.35 * f; const a = 0.4 + f * 0.6; ctx.pos = V(Math.sin(a) * 34, 8, Math.cos(a) * 34); ctx.look = V(0, 0, 0); });
shot(T.atome, (f, t) => { ctx.scene = S3; ctx.pos = V(lerp(14, 5.5, K.eio(f)), lerp(4, 1.4, f), lerp(16, 6.5, K.eio(f))); ctx.look = V(0, 0, 0); });
shot(T.karte, (f, t) => { ctx.scene = SM; dash.material.opacity = 0.9 * cl(f * 2); magM.material.opacity = 0.9; ctx.pos = V(30, 24, 58); ctx.look = V(30, -2, 0); ctx.fov = 44; });
shot(T.dez, (f, t) => { ctx.scene = S3; ctx.pos = V(0, 4, 40); ctx.look = V(0, 0, 0); });
shot(T.zehntel, (f, t) => { ctx.scene = S3; const k = cl(f * 3); flare.material.opacity = 0.7 * Math.max(0, 1 - k); flare.scale.setScalar(8 + 40 * K.eout(k)); E.grade.uniforms.flash.value = Math.max(0, 0.15 - k * 0.5); ctx.pos = V(0, 4, 40); ctx.look = V(0, 0, 0); });
shot(T.obwohl, (f, t) => { ctx.scene = SE.s; rayM.opacity = 0.7; rays.forEach((l) => { const k = (l.userData.ph + t * 0.9) % 1; const x = lerp(70, 10.6, k); l.geometry.attributes.position.setXYZ(0, x + 6, l.userData.y, l.userData.z); l.geometry.attributes.position.setXYZ(1, x, l.userData.y, l.userData.z); l.geometry.attributes.position.needsUpdate = true; }); SE.OZ.material.uniforms.op.value = 0.9; ctx.pos = V(-18, 8, 40); ctx.look = V(6, 0, 0); });
shot(T.glueck3, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(3 + f * 0.25) * 750, 380, Math.cos(3 + f * 0.25) * 750); ctx.look = V(0, -40, 0); ctx.fov = 40; });
// --- Platz 2 ---
shot(T.p2, (f, t) => { ctx.scene = S2; ctx.pos = V(lerp(26, 20, K.eio(f)), lerp(6, 4, f), lerp(40, 30, K.eio(f))); ctx.look = V(0, 0, 0); });
const boom2 = (t, t0) => { const k = cl((t - t0) / 2.2); RSG.visible = k < 0.12; rsgG.material.opacity = RSG.visible ? 0.7 : 0; snF.material.opacity = k > 0 ? 0.9 * Math.max(0, 1 - k) : 0; snF.scale.setScalar(15 + 90 * K.eout(k)); snF2.material.opacity = k > 0 ? 0.45 * (1 - k) : 0; snF2.scale.setScalar(30 + 160 * k); return k; };
shot(T.stirbt, (f, t) => { ctx.scene = S2; const t0 = W("explodiert", 275) - 0.1; const sw = cl((t - T.stirbt) / 2); RSG.scale.setScalar(1 + 0.12 * Math.sin(sw * 20) * (1 - sw)); const k = boom2(t, t0); if (k > 0) { setShell(6 + 22 * K.eout(k)); SHELL.material.opacity = 0.9; } E.grade.uniforms.flash.value = k > 0 ? Math.max(0, 0.25 - k) : 0; ctx.pos = V(0, 10, 110); ctx.look = V(0, 0, 0); });
shot(T.hell2, (f, t) => { ctx.scene = SG; const sn = K.sprite; ctx.pos = V(Math.sin(f * 0.2) * 900, 500, Math.cos(f * 0.2) * 900); ctx.look = V(0, -60, 0); ctx.fov = 40; pops[0].s.position.set(120, 0, 80); pops[0].s.material.opacity = 1; pops[0].s.scale.setScalar(260 + 40 * Math.sin(t)); });
shot(T.gas2, (f, t) => { ctx.scene = S2; RSG.visible = false; rsgG.material.opacity = 0; setShell(28 + 30 * f); SHELL.material.opacity = 0.85; snF.material.opacity = 0.25; snF.scale.setScalar(60); ctx.pos = V(Math.sin(f * 0.6) * 120, 20, Math.cos(f * 0.6) * 120); ctx.look = V(0, 0, 0); });
shot(T.koerper, (f, t) => { ctx.scene = S2; RSG.visible = false; rsgG.material.opacity = 0; setShell(60 + 10 * f); SHELL.material.opacity = 0.7; pulsar.material.opacity = 0.8; ctx.pos = V(lerp(30, 0, f), 10, lerp(90, 60, f)); ctx.look = V(0, 0, 0); });
shot(T.schoen, (f, t) => { ctx.scene = S2; RSG.visible = false; rsgG.material.opacity = 0; setShell(72); SHELL.material.opacity = 0.65; pulsar.material.opacity = 0.8; ctx.pos = V(Math.sin(1 + f * 0.4) * 115, 20, Math.cos(1 + f * 0.4) * 115); ctx.look = V(0, 0, 0); });
shot(T.nah2, (f, t) => { ctx.scene = SE.s; SE.OZ.material.uniforms.op.value = 0.9 * cl(f * 3); ctx.pos = V(-14, 6, 32); ctx.look = V(2, 0, 0); });
shot(T.ozon, (f, t) => { ctx.scene = SE.s; SE.OZ.material.uniforms.op.value = 0.9; SE.OZ.material.uniforms.dmg.value = 0.85 * K.eio(f); rayM.opacity = 0.7; rays.forEach((l) => { const k = (l.userData.ph + t * 0.9) % 1; const x = lerp(70, 10.6, k); l.geometry.attributes.position.setXYZ(0, x + 6, l.userData.y, l.userData.z); l.geometry.attributes.position.setXYZ(1, x, l.userData.y, l.userData.z); l.geometry.attributes.position.needsUpdate = true; }); ctx.pos = V(-14, 6, 32); ctx.look = V(2, 0, 0); });
shot(T.creme, (f, t) => { ctx.scene = SE.s; SE.OZ.material.uniforms.op.value = 1; SE.OZ.material.uniforms.dmg.value = 0; ctx.pos = V(lerp(-12, -8, f), 13, 14); ctx.look = V(-2, 9, 0); });
shot(T.strahl2, (f, t) => { ctx.scene = SE.s; SE.OZ.material.uniforms.op.value = 0.9; SE.OZ.material.uniforms.dmg.value = 0.9; rayM.opacity = 0.8; rays.forEach((l) => { const k = (l.userData.ph + t * 0.9) % 1; const x = lerp(70, 10.2, k); l.geometry.attributes.position.setXYZ(0, x + 6, l.userData.y, l.userData.z); l.geometry.attributes.position.setXYZ(1, x, l.userData.y, l.userData.z); l.geometry.attributes.position.needsUpdate = true; }); ctx.pos = V(lerp(18, 14, f), 4, 30); ctx.look = V(0, 0, 0); });
shot(T.gut2, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(4 + f * 0.25) * 800, 420, Math.cos(4 + f * 0.25) * 800); ctx.look = V(0, -50, 0); ctx.fov = 40; });
shot(T.beteig, (f, t) => { ctx.scene = S2; RSG.visible = true; RSG.scale.setScalar(1.6); rsgG.material.opacity = 0.7; rsgG.scale.setScalar(50); const a = 0.2 + f * 0.3; ctx.pos = V(Math.sin(a) * 40, 6, Math.cos(a) * 40); ctx.look = V(0, 0, 0); });
shot(T.schau, (f, t) => { ctx.scene = S2; RSG.scale.setScalar(1.6); const k = boom2(t, T.schau + 0.8); if (k > 0) { setShell(10 + 30 * K.eout(k)); SHELL.material.opacity = 0.9; } ctx.pos = V(0, 8, 150); ctx.look = V(0, 0, 0); });
shot(T.wann, (f, t) => { ctx.scene = S2; RSG.visible = true; RSG.scale.setScalar(1.6); rsgG.material.opacity = 0.7; rsgG.scale.setScalar(50); ctx.pos = V(lerp(-30, -40, f), 5, lerp(34, 44, f)); ctx.look = V(0, 0, 0); });
// --- Platz 1 ---
shot(T.p1, (f, t) => { ctx.scene = S1; ctx.pos = V(0, 10, lerp(90, 70, f)); ctx.look = V(0, 0, 0); });
shot(T.blitz, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; const k = cl(f * 2); jets.forEach((j) => { j.material.uniforms.op.value = k; j.material.uniforms.time.value = t; }); core1.material.opacity = k; disk1.material.opacity = 0.4 * k; E.grade.uniforms.flash.value = Math.max(0, 0.4 - f * 2); ctx.pos = V(50, 15, 90); ctx.look = V(0, 0, 0); });
shot(T.entsteht, (f, t) => { ctx.scene = S1; const k = cl((f - 0.15) / 0.5); GS.scale.setScalar(Math.max(0.02, 1 - K.eio(k))); gsG.scale.setScalar(26 * (1 - 0.8 * k)); const b = cl((f - 0.7) / 0.2); core1.material.opacity = b; core1.scale.setScalar(6 + 30 * b * (1 - b)); ctx.pos = V(16, 5, 34); ctx.look = V(0, 0, 0); });
shot(T.strahlen, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; const k = K.eout(cl(f * 1.3)); jets.forEach((j) => { j.scale.set(1, k, 1); j.material.uniforms.op.value = 1; j.material.uniforms.time.value = t; }); core1.material.opacity = 1; disk1.material.opacity = 0.5; ctx.pos = V(70, 20, 120); ctx.look = V(0, 0, 0); });
shot(T.lampe, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; jets.forEach((j) => { j.material.uniforms.op.value = 1; j.material.uniforms.time.value = t; }); core1.material.opacity = 1; disk1.material.opacity = 0.5; const p = V(-Math.sin(0.5) * 40, Math.cos(0.5) * 40, 0); ctx.pos = p.clone().add(V(10, 6, 26)); ctx.look = V(0, 0, 0); });
shot(T.energie, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; jets.forEach((j) => { j.material.uniforms.op.value = 1; j.material.uniforms.time.value = t; }); core1.material.opacity = 1; core1.scale.setScalar(10 + 4 * Math.sin(t * 6)); disk1.material.opacity = 0.5; const a = f * 0.6; ctx.pos = V(Math.sin(a) * 150, 30, Math.cos(a) * 150); ctx.look = V(0, 0, 0); });
shot(T.glueck1, (f, t) => { ctx.scene = SG; pops.forEach((p) => { const k = ((t - T.glueck1) * 0.6 + p.t0) % 4; p.s.material.opacity = k < 0.8 ? Math.sin(k / 0.8 * Math.PI) : 0; p.s.scale.setScalar(130); }); ctx.pos = V(0, 0, 900); ctx.look = V(0, 0, -2000); ctx.fov = 50; MW.visible = false; });
shot(T.okt, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; jets.forEach((j) => { j.material.uniforms.op.value = 1; j.material.uniforms.time.value = t; }); core1.material.opacity = 1; disk1.material.opacity = 0.5; const d = lerp(150, 1200, K.eio(f)); ctx.pos = V(d * 0.3, d * 0.1, d); ctx.look = V(0, 0, 0); });
shot(T.licht1, (f, t) => { ctx.scene = S1; const z = lerp(-200, -15400, f); lightP.material.opacity = 1; lightP.position.set(0, 0, z); ctx.pos = V(6, 4, z + 60); ctx.look = V(0, 0, z - 300); ctx.fov = 50; GS.visible = false; gsG.material.opacity = 0; });
shot(T.trotz, (f, t) => { ctx.scene = SE.s; rayM.opacity = 0.6; rays.forEach((l) => { const k = (l.userData.ph + t * 1.2) % 1; const x = lerp(70, 10.6, k); l.geometry.attributes.position.setXYZ(0, x + 6, l.userData.y, l.userData.z); l.geometry.attributes.position.setXYZ(1, x, l.userData.y, l.userData.z); l.geometry.attributes.position.needsUpdate = true; }); SE.OZ.material.uniforms.op.value = 0.8 + 0.3 * Math.sin(t * 8); ctx.pos = V(-16, 7, 34); ctx.look = V(4, 0, 0); });
shot(T.vorstell, (f, t) => { ctx.scene = SG; youD.material.opacity = 1; ctx.pos = V(Math.sin(5 + f * 0.2) * 700, 400, Math.cos(5 + f * 0.2) * 700); ctx.look = V(40, -40, 20); ctx.fov = 40; });
shot(T.ozon1, (f, t) => { ctx.scene = SE.s; beamE.material.uniforms.op.value = 0.6; beamE.material.uniforms.time.value = t; SE.OZ.material.uniforms.op.value = 1; SE.OZ.material.uniforms.dmg.value = 0.95 * K.eio(cl(f * 1.2)); E.grade.uniforms.flash.value = Math.max(0, 0.35 - f * 2); ctx.pos = V(-20, 10, 38); ctx.look = V(4, 0, 0); });
shot(T.vermut, (f, t) => { ctx.scene = SE.s; SE.OZ.material.uniforms.op.value = 0.4; SE.OZ.material.uniforms.dmg.value = 0.9; SE.EA.U.sun.value.set(-1, 0.3, 0.6).normalize(); ctx.pos = V(lerp(-10, 6, f), 4, 26); ctx.look = V(0, 0, 0); });
shot(T.gut1, (f, t) => { ctx.scene = SE.s; beamE.material.uniforms.op.value = 0.9; beamE.material.uniforms.time.value = t; beamE.position.set(80, 22, -10); SE.OZ.material.uniforms.op.value = 0.9; ctx.pos = V(-24, 8, 44); ctx.look = V(10, 6, 0); });
shot(T.deshalb, (f, t) => { ctx.scene = S1; GS.visible = false; gsG.material.opacity = 0; jets.forEach((j) => { j.material.uniforms.op.value = 1; j.material.uniforms.time.value = t; }); core1.material.opacity = 1; disk1.material.opacity = 0.5; const a = 1 + f * 0.4; ctx.pos = V(Math.sin(a) * 110, 20, Math.cos(a) * 110); ctx.look = V(0, 0, 0); });
// --- Outro ---
shot(T.ende, (f, t) => { ctx.scene = SG; ctx.pos = V(Math.sin(6 + f * 0.2) * 800, 450, Math.cos(6 + f * 0.2) * 800); ctx.look = V(0, -50, 0); ctx.fov = 40; });
shot(T.wirsitzen, (f, t) => { ctx.scene = SE.s; ctx.pos = V(lerp(-8, -14, f), lerp(3, 5, f), lerp(26, 34, f)); ctx.look = V(lerp(2, 4, f), 0, 0); });
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.14, 0.95); E.grade.uniforms.flash.value = 0; cam.aspect = FMT.W / FMT.H;
  // Grundzustand
  SE.EA.group.rotation.y = 2.4 + t * 0.01; SE.EA.clouds.rotation.y = t * 0.005; SE.OZ.material.uniforms.op.value = 0; SE.OZ.material.uniforms.dmg.value = 0; rayM.opacity = 0; beamE.material.uniforms.op.value = 0; beamE.position.set(80, 0, 0);
  MW.rotation.y = t * 0.01; MW.visible = true; pops.forEach((p) => (p.s.material.opacity = 0)); youD.material.opacity = 0;
  HD.position.set(30, 0, 0); HDM.rotation.y = t * 0.05; hdT.offset.x = 0; GL.material.opacity = 0; orbit5.material.opacity = 0; ST5.rotation.y = t * 0.02; ST5.material.color.setRGB(1.5, 0.93, 0.48);
  LV.position.set(0, 0, 0); LV.rotation.y = 1.2 + t * 0.02; lvGlow.position.set(0, 0, 0); EAR4.group.visible = false; EAR4.group.rotation.y = t * 0.05; sparkles.forEach((s) => (s.s.material.opacity = 0)); PROBE.visible = false; probeG.material.opacity = 0; ST4.rotation.y = t * 0.02;
  MAG.visible = true; MAG.rotation.y = t * 1.2; MC.scale.setScalar(1); magG.material.opacity = 0.7; magG.scale.setScalar(5); magG2.material.opacity = 0.18; big3.visible = false; flare.material.opacity = 0; ring3.material.opacity = 0; flM.opacity = 0.55; beams3.forEach((b) => (b.material.uniforms.time.value = t));
  dash.material.opacity = 0; magM.material.opacity = 0; EM.group.rotation.y = t * 0.02;
  RSG.visible = true; RSG.scale.setScalar(1); RSG.rotation.y = t * 0.02; neb.forEach((n) => (n.s.material.opacity = 0)); rsgG.material.opacity = 0.7; rsgG.scale.setScalar(30); snF.material.opacity = 0; snF2.material.opacity = 0; SHELL.material.opacity = 0; pulsar.material.opacity = 0;
  GS.visible = true; GS.scale.setScalar(1); gsG.material.opacity = 0.7; gsG.scale.setScalar(26); jets.forEach((j) => { j.material.uniforms.op.value = 0; j.scale.set(1, 1, 1); }); core1.material.opacity = 0; core1.scale.setScalar(6); disk1.material.opacity = 0; disk1.rotation.z = t * 0.5; lightP.material.opacity = 0; gals1.forEach((G, i) => (G.rotation.y = t * 0.02 + i));
  ctx = { scene: SE.s, pos: V(0, 0, 30), look: V(0, 0, 0), fov: 36 };
  let i = 0; while (i < SHOTS.length - 1 && t >= SHOTS[i + 1][0] - 0.05) i++;
  const t0 = SHOTS[i][0], t1 = i < SHOTS.length - 1 ? SHOTS[i + 1][0] : END; SHOTS[i][1](prog(t, t0, Math.max(0.1, t1 - t0)), t);
  const sp = ctx.pos.clone().add(shake(t, 0.004 * ctx.pos.distanceTo(ctx.look)));
  cam.fov = FV(ctx.fov); cam.near = 0.01; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(sp); cam.lookAt(ctx.look);
  E.render(ctx.scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`, rank = (n, s) => `<div class='rank'>PLATZ ${n}</div>${s}`;
  seg(T.p5, T.name5 - 0.1, rank(5, "Glas-Regen")); seg(W("vierundsechzig") - 0.2, T.weit5 - 0.1, "64 Lichtjahre"); seg(W("tausend", 66) - 0.2, T.dreht - 0.1, "über 1.000 °C"); seg(W("neuntausend") - 0.2, T.kein - 0.1, "fast 9.000 km/h" + sub("7× Schallgeschwindigkeit"));
  seg(T.p4, T.name4 - 0.1, rank(4, "Lava-Welt")); seg(W("achtzehn") - 0.2, T.seite4 - 0.1, "1 Jahr = 18 Stunden"); seg(W("zweitausend", 137) - 0.2, T.vgl - 0.1, "über 2.000 °C");
  seg(T.p3, T.rest - 0.1, rank(3, "Magnetar")); seg(W("zwanzig", 204) - 0.2, T.beben - 0.1, "20 km groß" + sub("schwerer als die Sonne")); seg(W("teelöffel") - 0.2, T.feld - 0.1, "1 Teelöffel" + sub("≈ 1 Milliarde Tonnen")); seg(W("billiarde") - 0.2, T.atome - 0.1, "1 Billiarde ×" + sub("stärker als das Erdmagnetfeld"));
  seg(T.zehntel + 0.2, T.obwohl - 0.1, "0,1 Sekunden" + sub("mehr Energie als die Sonne in 100.000 Jahren"));
  seg(T.p2, T.stirbt - 0.1, rank(2, "Supernova")); seg(T.staub, T.schoen - 0.1, "Du bist Sternenstaub"); seg(W("fünfzig", 302) - 0.2, T.ozon - 0.1, "unter 50 Lichtjahren" + sub("wird es gefährlich")); seg(W("beteigeuze") - 0.2, T.schau - 0.1, "Beteigeuze" + sub("über 500 Lichtjahre entfernt"));
  seg(T.p1 + 0.9, T.blitz + 3, rank(1, "Gammablitz")); seg(W("zehn", 372) - 0.2, T.hellste - 0.1, "mehr Energie" + sub("als die Sonne in 10 Milliarden Jahren")); seg(T.sat, T.okt - 0.1, "≈ 1 Gammablitz pro Tag"); seg(T.okt + 0.3, T.spitz - 0.1, "Oktober 2022" + sub("2,4 Milliarden Lichtjahre entfernt")); seg(W("vierhundertvierzig") - 0.2, T.gut1 - 0.1, "vor 440 Mio. Jahren?" + sub("nicht bewiesen"));
  word(wh, wa); cap(t);
};
