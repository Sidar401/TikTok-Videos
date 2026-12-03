const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(11);
// @modelle
// Longform „Was passiert, wenn alle Menschen verschwinden?“ – bunter Look, so realistisch wie möglich
const LAND = FMT.W > FMT.H; const FV = (f) => (LAND ? f : f * 1.45);
E.R.shadowMap.enabled = true; E.R.shadowMap.type = THREE.PCFSoftShadowMap;
const moonT = await tex("moon.jpg"), mwT = await tex("stars_milky_way.jpg");
const mergeGeometries = (list) => { const names = Object.keys(list[0].attributes); const out = new THREE.BufferGeometry(); let vo = 0; const idx = [];
  names.forEach((n) => { const sz = list[0].attributes[n].itemSize; const arr = new Float32Array(list.reduce((s, g) => s + g.attributes[n].count * sz, 0)); let o = 0; list.forEach((g) => { arr.set(g.attributes[n].array, o); o += g.attributes[n].array.length; }); out.setAttribute(n, new THREE.BufferAttribute(arr, sz)); });
  list.forEach((g) => { const c = g.attributes.position.count; if (g.index) for (let i = 0; i < g.index.count; i++) idx.push(g.index.getX(i) + vo); else for (let i = 0; i < c; i++) idx.push(i + vo); vo += c; }); out.setIndex(idx); return out; };
// ---------- Rauschen / Texturen ----------
const hash = (x, y, s) => { const h = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return h - Math.floor(h); };
const vn = (x, y, s) => { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi; const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf); const a = hash(xi, yi, s), b = hash(xi + 1, yi, s), c = hash(xi, yi + 1, s), d = hash(xi + 1, yi + 1, s); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; };
const fbm = (x, y, s, o = 5) => { let t = 0, a = 0.5, f = 1; for (let i = 0; i < o; i++) { t += a * vn(x * f, y * f, s + i * 7); a *= 0.5; f *= 2; } return t; };
const pTex = (fn, w = 512, h = 512, srgb = true) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); const im = g.createImageData(w, h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const r = fn(x / w, y / h); const i = (y * w + x) * 4; im.data[i] = r[0]; im.data[i + 1] = r[1]; im.data[i + 2] = r[2]; im.data[i + 3] = r[3] ?? 255; }
  g.putImageData(im, 0, 0); const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
const dTex = (w, h, fn) => { const c = document.createElement("canvas"); c.width = w; c.height = h; const g = c.getContext("2d"); fn(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; };
const puffT = (() => { const c = K.noiseCanvas(256, 256, 2.2, 5, 0.2, 0.55); const g = c.getContext("2d"); g.globalCompositeOperation = "destination-in"; const gr = g.createRadialGradient(128, 128, 0, 128, 128, 128); gr.addColorStop(0, "rgba(0,0,0,1)"); gr.addColorStop(0.55, "rgba(0,0,0,.55)"); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.fillRect(0, 0, 256, 256); return new THREE.CanvasTexture(c); })();
const puff = (sc, col, op = 0) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: puffT, color: col, transparent: true, depthWrite: false, opacity: op })); sc.add(s); return s; };
const glow = (sc, col, size, pos, op = 0) => K.sprite(sc, K.glowTex(col), size, pos, op);
const add = (s, ...o) => o.forEach((x) => s.add(x));
const box = (w, h, d, m, x = 0, y = 0, z = 0, p) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); if (p) p.add(b); return b; };
const std = (col, rough = 0.85, metal = 0, o = {}) => new THREE.MeshStandardMaterial({ color: col, roughness: rough, metalness: metal, ...o });
const envScene = new THREE.Scene(); K.sky(envScene, 0x6f94c0, 0xa8c2da, 0xdde6ea, 50); const skyEnv = new THREE.PMREMGenerator(E.R).fromScene(envScene, 0.02).texture;
const concT = pTex((u, v) => { const n = fbm(u * 16, v * 16, 3) * 0.6 + fbm(u * 90, v * 90, 5) * 0.4; const st = fbm(u * 40, v * 3, 9); const k = 120 + 60 * n - 30 * st; return [k, k * 0.98, k * 0.95]; }, 256, 256);
const rain = (sc, n, R, H) => { const p = new Float32Array(n * 6), sd = []; for (let i = 0; i < n; i++) sd.push([K.rnd() * 2 - 1, K.rnd() * 2 - 1, K.rnd()]); const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.BufferAttribute(p, 3));
  const L = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: 0xc8d4e0, transparent: true, opacity: 0, depthWrite: false })); L.frustumCulled = false; sc.add(L);
  L.userData.upd = (c, t, len, sp, wind = 0) => { for (let i = 0; i < n; i++) { const [a, b, ph] = sd[i]; const y = H - ((ph * H + t * sp) % H); const x = c.x + a * R + wind * (H - y) * 0.05, z = c.z + b * R; p.set([x, c.y - H / 2 + y, z, x - wind * len * 0.05, c.y - H / 2 + y + len, z], i * 6); } g.attributes.position.needsUpdate = true; }; return L; };
// Tier (Wolf, Hund, Reh, Pferd, Ratte) – schlichtes Modell, wirkt im Nebel/Gegenlicht als Silhouette
const animal = (col, s, o = {}) => { const g = new THREE.Group(), m = std(col, 0.95); const leg = o.leg ?? 1, H = 0.55 * leg * s, nk = o.neck ?? 1;
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.2 * s * (o.fat ?? 1), 0.75 * s, 6, 12), m); body.rotation.x = Math.PI / 2; body.position.y = H + 0.12 * s; g.add(body);
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.08 * s, 0.13 * s, 0.38 * s * nk, 8), m); neck.position.set(0, H + 0.26 * s + 0.1 * s * nk, 0.48 * s); neck.rotation.x = 0.6; g.add(neck);
  const hy = H + 0.38 * s + 0.2 * s * nk; const head = new THREE.Mesh(new THREE.SphereGeometry(0.13 * s, 12, 10), m); head.scale.set(0.9, 0.9, 1.1); head.position.set(0, hy, 0.6 * s + 0.08 * s * nk); g.add(head);
  const sn = new THREE.Mesh(new THREE.ConeGeometry(0.07 * s, 0.24 * s * (o.snout ?? 1), 8), m); sn.rotation.x = Math.PI / 2; sn.position.set(0, hy - 0.03 * s, head.position.z + 0.17 * s * (o.snout ?? 1)); g.add(sn);
  for (const e of [-1, 1]) { const ear = new THREE.Mesh(new THREE.ConeGeometry(0.04 * s * (o.ear ?? 1), 0.12 * s * (o.ear ?? 1), 6), m); ear.position.set(e * 0.07 * s, hy + 0.12 * s, head.position.z - 0.02 * s); ear.rotation.z = -e * 0.25; g.add(ear); }
  const tail = new THREE.Mesh(new THREE.CylinderGeometry(0.03 * s * (o.tailW ?? 1), 0.06 * s * (o.tailW ?? 1), 0.45 * s * (o.tail ?? 1), 6), m); tail.position.set(0, H + 0.02 * s, -0.62 * s); tail.rotation.x = -0.6; g.add(tail);
  const legs = []; for (const [x, z] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) { const p = new THREE.Group(); p.position.set(x * 0.11 * s, H + 0.08 * s, z * 0.33 * s); const l = new THREE.Mesh(new THREE.CylinderGeometry(0.035 * s, 0.05 * s, H + 0.08 * s, 6), m); l.position.y = -(H + 0.08 * s) / 2; p.add(l); g.add(p); legs.push(p); }
  g.traverse((q) => { if (q.isMesh) q.castShadow = true; }); return { g, legs, s }; };
const walk = (A, t, sp) => { A.legs.forEach((l, i) => (l.rotation.x = Math.sin(t * sp + (i === 0 || i === 3 ? 0 : Math.PI)) * 0.45)); };

// ================= Erde (Weltall) =================
const SE = new THREE.Scene(); K.stars(SE, 9000, -1, 60000, 1.4).material.opacity = 0.7;
const seL = new THREE.DirectionalLight(0xfff4e6, 2.6); SE.add(seL); SE.add(new THREE.AmbientLight(0x1a1d24, 0.08));
const EA = K.earth(SE, { day, night, topo }, 10); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
const nlU = (() => { const m = EA.mesh.material; m.uniforms.nl = { value: 1 }; m.fragmentShader = m.fragmentShader.replace("uniform float ice,flood;", "uniform float ice,flood,nl;").replace("vec3 nc=texture2D(n,vUv).rgb", "float hh=fract(sin(dot(floor(vUv*vec2(520.,260.)),vec2(12.9898,78.233)))*43758.5453);vec3 nc=1.5*smoothstep(hh-.02,hh+.02,nl)*texture2D(n,vUv).rgb"); m.needsUpdate = true; return m.uniforms.nl; })();
const dirLL = (la, lo) => { la *= Math.PI / 180; lo *= Math.PI / 180; return V(Math.cos(la) * Math.cos(lo), Math.sin(la), -Math.cos(la) * Math.sin(lo)); };
const CITIES = [[51.5, -0.1], [48.9, 2.35], [52.5, 13.4], [40.4, -3.7], [41.9, 12.5], [48.2, 16.4], [52.2, 21], [52.4, 4.9], [48.1, 11.6], [45.5, 9.2], [50.1, 14.4], [59.3, 18.1], [59.9, 10.7], [55.7, 12.6], [50.8, 4.4], [47.4, 8.5], [45.8, 4.8], [41.4, 2.2], [53.6, 10], [47.5, 19], [44.4, 26.1], [50.4, 30.5], [38, 23.7], [38.7, -9.1], [53.3, -6.3], [43.3, 5.4], [50.1, 8.7], [50.06, 19.9], [44.8, 20.5], [53.9, 27.6], [55.8, 37.6], [60.2, 24.9], [42.7, 23.3], [37.4, -5.9], [51.2, 6.8], [53.4, -2.2], [56, -3.2], [45.4, 15.9], [39.5, -0.4], [54.4, 18.6]];
const GRID = []; { const done = {}; const gm = (k) => new THREE.MeshBasicMaterial({ color: new THREE.Color(3.2, 0.35, 0.25), transparent: true, opacity: 0, toneMapped: false, depthWrite: false });
  CITIES.forEach((a, i) => { const d = CITIES.map((b, j) => [Math.hypot(a[0] - b[0], (a[1] - b[1]) * Math.cos(a[0] * 0.0174)), j]).sort((p, q) => p[0] - q[0]).slice(1, 4);
    d.forEach(([dist, j]) => { const key = Math.min(i, j) + "-" + Math.max(i, j); if (done[key] || dist > 9) return; done[key] = 1; const A = dirLL(...a), B = dirLL(...CITIES[j]); const pts = []; for (let k = 0; k <= 16; k++) { const f = k / 16; pts.push(A.clone().lerp(B, f).normalize().multiplyScalar(10 * (1.003 + 0.006 * Math.sin(f * Math.PI)))); }
      const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 20, 0.014, 5), gm()); EA.group.add(m); GRID.push({ m, on: 35.6 + K.rnd() * 6, off: 47.8 + K.rnd() * 5.5 }); }); });
  CITIES.forEach((a) => { const s = glow(EA.group, "rgba(255,70,50,1)", 0.28, dirLL(...a).multiplyScalar(10.03), 0); GRID.push({ m: s, on: 35.6 + K.rnd() * 5, off: 47.8 + K.rnd() * 5.5, node: 1 }); }); }
const FIRES = [[26, 50], [27, 49], [5, 6], [4.8, 7], [61, 73], [62, 75], [31, 6], [29, 48], [57, 60], [25, 55], [36, 3], [32, 13], [10, 8], [28, 34]].map(([la, lo]) => glow(EA.group, "rgba(255,150,60,1)", 0.35, dirLL(la, lo).multiplyScalar(10.03), 0));
const stromO = new THREE.Object3D(); stromO.position.copy(dirLL(51, 12).multiplyScalar(10.05)); EA.group.add(stromO);
const EU = dirLL(48, 10);

// ================= Stadt (Nacht → Tag → Wildnis → Sturm) =================
const SC = new THREE.Scene(); SC.fog = new THREE.FogExp2(0x0b0e18, 0.0016);
const scSky = K.sky(SC, 0x02040c, 0x060b1c, 0x1b1c2a, 5200); scSky.renderOrder = -3; const scU = scSky.material.uniforms;
const scStars = K.stars(SC, 9000, 0.02, 5000, 1.6); scStars.material.opacity = 0; scStars.renderOrder = -2;
const MWm = new THREE.MeshBasicMaterial({ map: mwT, side: THREE.BackSide, transparent: true, opacity: 0, depthWrite: false, fog: false, blending: THREE.AdditiveBlending });
const MWs = new THREE.Mesh(new THREE.SphereGeometry(4900, 64, 32), MWm); MWs.renderOrder = -1; MWs.rotation.set(0.35, 0.4, 1.05); SC.add(MWs);
const MWD = V(280, 330, -2000).normalize(); MWs.quaternion.setFromUnitVectors(V(1, 0, 0), MWD).premultiply(new THREE.Quaternion().setFromAxisAngle(MWD, 1.05)); MWs.rotation.setFromQuaternion(MWs.quaternion);
const mwO = new THREE.Object3D(); mwO.position.copy(MWD).multiplyScalar(2000).add(V(-420, 60, 520)).add(V(-260, 260, 0)); SC.add(mwO);
const hemi = new THREE.HemisphereLight(0x9fb8d8, 0x3a342c, 0.2); SC.add(hemi);
const sunC = new THREE.DirectionalLight(0xfff0dc, 0.1); sunC.position.set(-300, 400, 200); SC.add(sunC); SC.add(sunC.target);
// Boden: Straßenraster (Blöcke 60 m: 40 m Grundstück + 20 m Straße)
const groundT = dTex(512, 512, (g, w, h) => { const k = w / 60; g.fillStyle = "#2b2c2f"; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 2500; i++) { const v = 30 + K.rnd() * 30; g.fillStyle = `rgba(${v},${v},${v + 3},.5)`; g.fillRect(K.rnd() * w, K.rnd() * h, 2 + K.rnd() * 5, 2 + K.rnd() * 5); }
  g.fillStyle = "#3e3f42"; g.fillRect(0, 0, 40 * k, 40 * k); g.fillStyle = "#38393c"; g.fillRect(4 * k, 4 * k, 32 * k, 32 * k);
  g.strokeStyle = "rgba(220,210,170,.55)"; g.lineWidth = 3; g.setLineDash([3 * k, 3 * k]); g.beginPath(); g.moveTo(50 * k, 0); g.lineTo(50 * k, h); g.moveTo(0, 50 * k); g.lineTo(w, 50 * k); g.stroke(); g.setLineDash([]);
  g.fillStyle = "rgba(235,235,235,.5)"; for (let i = 0; i < 8; i++) { g.fillRect(41 * k, (41.5 + i * 2.2) * k, 18 * k, 1 * k); g.fillRect((41.5 + i * 2.2) * k, 41 * k, 1 * k, 18 * k); }
  for (let i = 0; i < 40; i++) { g.strokeStyle = "rgba(10,10,10,.6)"; g.lineWidth = 1; g.beginPath(); let x = K.rnd() * w, y = K.rnd() * h; g.moveTo(x, y); for (let j = 0; j < 6; j++) { x += (K.rnd() - 0.5) * 30; y += (K.rnd() - 0.5) * 30; g.lineTo(x, y); } g.stroke(); } });
groundT.repeat.set(100, 100); const groundM = std(0xffffff, 0.92, 0, { map: groundT });
const ground = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), groundM); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; SC.add(ground);
const grassT = pTex((u, v) => { const n = fbm(u * 30, v * 30, 2), m = fbm(u * 120, v * 120, 8); return [40 + 50 * n + 30 * m, 70 + 70 * n + 30 * m, 25 + 25 * n, 255 * Math.min(1, Math.max(0, (n * 0.7 + m * 0.5 - 0.35) * 3))]; }, 512, 512); grassT.repeat.set(200, 200);
const grassM = std(0xffffff, 1, 0, { map: grassT, transparent: true, opacity: 0, depthWrite: false }); const grass = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), grassM); grass.rotation.x = -Math.PI / 2; grass.position.y = 0.04; SC.add(grass);
// Fassaden
const facade = (kind, base) => { const map = dTex(256, 512, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h);
    if (kind === "glass") { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "#6f8aa3"); gr.addColorStop(0.5, "#3a5066"); gr.addColorStop(1, "#5b7189"); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = "rgba(210,220,230,.5)"; for (let y = 0; y < h; y += 32) g.fillRect(0, y, w, 3); for (let x = 0; x < w; x += 16) g.fillRect(x, 0, 1.5, h); }
    else for (let r = 0; r < 16; r++) for (let c = 0; c < 8; c++) { const x = c * 32 + 7, y = r * 32 + 8; const k = 30 + K.rnd() * 25; const gr = g.createLinearGradient(0, y, 0, y + 18); gr.addColorStop(0, `rgb(${k + 40},${k + 52},${k + 66})`); gr.addColorStop(1, `rgb(${k},${k + 8},${k + 18})`); g.fillStyle = gr; g.fillRect(x, y, 18, 18); g.fillStyle = "rgba(0,0,0,.25)"; g.fillRect(x, y + 18, 18, 2); }
    for (let i = 0; i < 14; i++) { const x = K.rnd() * w; const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(1, "rgba(20,18,15,.25)"); g.fillStyle = gr; g.fillRect(x, K.rnd() * h, 3 + K.rnd() * 10, h); } });
  const em = dTex(256, 512, (g, w, h) => { g.fillStyle = "#000"; g.fillRect(0, 0, w, h); for (let r = 0; r < 16; r++) for (let c = 0; c < (kind === "glass" ? 16 : 8); c++) if (K.rnd() < 0.32) { const k = 0.5 + K.rnd() * 0.5; g.fillStyle = K.rnd() < 0.8 ? `rgba(255,${190 + K.rnd() * 40},${110 + K.rnd() * 60},${k})` : `rgba(180,210,255,${k * 0.7})`; if (kind === "glass") g.fillRect(c * 16 + 2, r * 32 + 4, 12, 26); else g.fillRect(c * 32 + 7, r * 32 + 8, 18, 18); } });
  return { map, em, kind }; };
const FAC = [facade("c", "#8d8a84"), facade("c", "#a39b8e"), facade("c", "#6f7378"), facade("c", "#9a6f5c"), facade("c", "#b5aa98"), facade("glass", "#3a5066"), facade("glass", "#4a5a60")];
const litU = { value: 1 }, ageU = { value: 0 };
const patchB = (m) => { m.onBeforeCompile = (sh) => { sh.uniforms.uLit = litU; sh.uniforms.uAge = ageU; sh.vertexShader = "attribute float bseed;\nvarying float vSeed;\nvarying float vH;\n" + sh.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\nvSeed = bseed; vH = position.y;");
  sh.fragmentShader = "uniform float uLit,uAge;\nvarying float vSeed;\nvarying float vH;\n" + sh.fragmentShader.replace("#include <emissivemap_fragment>", "#include <emissivemap_fragment>\ntotalEmissiveRadiance *= step(vSeed, uLit);").replace("#include <map_fragment>", "#include <map_fragment>\ndiffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*vec3(.38,.44,.28), uAge*(.6+.4*fract(vSeed*37.)));"); }; return m; };
const BM = FAC.map((f) => patchB(new THREE.MeshStandardMaterial({ map: f.map, emissiveMap: f.em, emissive: 0xffffff, emissiveIntensity: 1.3, roughness: f.kind === "glass" ? 0.12 : 0.85, metalness: f.kind === "glass" ? 0.7 : 0.05, envMap: skyEnv, envMapIntensity: f.kind === "glass" ? 1 : 0.2 })));
const mkB = (w, h, d, x, z, seed) => { const g = new THREE.BoxGeometry(w, h, d); const uv = g.attributes.uv; const off = Math.floor(K.rnd() * 4) * 0.25;
  for (let f = 0; f < 6; f++) for (let k = 0; k < 4; k++) { const i = f * 4 + k; let u = uv.getX(i), v = uv.getY(i); if (f < 2) { u = u * d / 24 + off; v = v * h / 56; } else if (f < 4) { u = 0.005; v = 0.995; } else { u = u * w / 24 + off; v = v * h / 56; } uv.setXY(i, u, v); }
  g.translate(x, h / 2, z); g.setAttribute("bseed", new THREE.Float32BufferAttribute(new Array(24).fill(seed), 1)); return g; };
const HERO = [[80, -200], [80, -260]]; const isHero = (x, z) => HERO.some(([a, b]) => Math.abs(a - x) < 5 && Math.abs(b - z) < 5);
const bG = FAC.map(() => []); const roofs = [];
for (let i = -11; i <= 11; i++) for (let j = -11; j <= 11; j++) { const cx = 60 * i + 20, cz = 60 * j + 20; const r = Math.hypot(cx - 50, cz + 150); if (r > 820 || isHero(cx, cz)) continue;
  if (cx > -220 && cx < 60 && cz > -340 && cz < -140) continue; const tall = Math.exp(-r / 260); const n = K.rnd() < 0.45 ? 2 : 1;
  for (let k = 0; k < n; k++) { const w = n === 2 ? 16 + K.rnd() * 3 : 24 + K.rnd() * 12, d = 22 + K.rnd() * 14; const h = 14 + Math.pow(K.rnd(), 1.6) * (40 + 190 * tall); const x = n === 2 ? cx + (k ? 9.5 : -9.5) : cx;
    const v = h > 90 && K.rnd() < 0.7 ? 5 + Math.floor(K.rnd() * 2) : Math.floor(K.rnd() * 5); bG[v].push(mkB(w, h, d, x, cz, K.rnd())); } }
const BLD = bG.map((list, v) => { if (!list.length) return null; const m = new THREE.Mesh(mergeGeometries(list), BM[v]); m.castShadow = true; m.receiveShadow = true; SC.add(m); return m; });
// Helden-Hochhäuser (fallen später um)
const heroT = HERO.map(([x, z], i) => { const h = i ? 205 : 235, w = 30, d = 30; const P = new THREE.Group(); P.position.set(x, 0, z - d / 2); SC.add(P); const g = mkB(w, h, d, 0, d / 2, 0.2 + i * 0.1); const m = new THREE.Mesh(g, BM[5 + i]); m.castShadow = true; P.add(m); return { P, h }; });
// Autos, Laternen, Müll
const carCols = [0x8a1c1c, 0x1d2c4a, 0xd9d9d9, 0x232323, 0x5c6066, 0x9aa1a8, 0x2f4a2a, 0xb08a2a];
const carM = carCols.map((c) => MO.plain(c, 0.55, 0.35, 0.7)), glassCM = MO.plain(0x0c0f14, 0.2, 0.1, 1.2), wheelM = std(0x111111, 0.9);
const CARS = []; const carC0 = carM.map((m) => m.color.clone()); for (let i = 0; i < 46; i++) { const g = new THREE.Group(); const lane = i % 2 ? 45.6 : 54.4; const z = 140 - i * 15.5 - K.rnd() * 6; const bm = carM[Math.floor(K.rnd() * carM.length)];
  const b = new THREE.Mesh(MO.RBox(1.85, 0.72, 4.5, 2, 0.18), bm); b.position.y = 0.62; g.add(b); const c = new THREE.Mesh(MO.RBox(1.62, 0.56, 2.3, 2, 0.2), glassCM); c.position.set(0, 1.2, -0.2); g.add(c);
  for (const [x, zz] of [[-0.85, 1.4], [0.85, 1.4], [-0.85, -1.4], [0.85, -1.4]]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.24, 14), wheelM); wh.rotation.z = Math.PI / 2; wh.position.set(x, 0.34, zz); g.add(wh); }
  g.position.set(lane + (K.rnd() - 0.5) * 1.2, 0, z); g.rotation.y = (K.rnd() - 0.5) * 0.25 + (i % 2 ? 0 : Math.PI); g.traverse((q) => { if (q.isMesh) q.castShadow = true; }); SC.add(g); CARS.push({ g, bm }); }
const rustC = new THREE.Color(0x5a3a26);
const poleG = mergeGeometries([new THREE.CylinderGeometry(0.1, 0.14, 8, 6).translate(0, 4, 0), new THREE.BoxGeometry(0.12, 0.12, 1.6).translate(0, 7.9, 0.75)]);
const LAMPS = []; const poleM = std(0x2a2d31, 0.6, 0.5); for (let z = 150; z > -560; z -= 32) for (const s of [-1, 1]) { const p = new THREE.Mesh(poleG, poleM); p.position.set(50 + s * 9.6, 0, z); p.rotation.y = s > 0 ? -Math.PI / 2 : Math.PI / 2; SC.add(p); LAMPS.push(glow(SC, "rgba(255,200,130,1)", 3.2, V(50 + s * 8.2, 7.8, z), 0)); }
const bagM = std(0x0d0d0f, 0.4, 0.1); for (let i = 0; i < 40; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(0.45, 10, 8), bagM); b.scale.set(1, 0.75, 1); b.position.set(i % 2 ? 41 + K.rnd() : 59 - K.rnd(), 0.32, 120 - i * 9 - K.rnd() * 5); SC.add(b); }
// Bäume (wachsen mit der Zeit)
const NT = 2600; const crownG = new THREE.IcosahedronGeometry(1, 3); { const p = crownG.attributes.position; for (let i = 0; i < p.count; i++) { const v = V(p.getX(i), p.getY(i), p.getZ(i)); const k = 0.75 + 0.5 * vn(v.x * 2 + 5, v.y * 2 + v.z * 2, 3); p.setXYZ(i, v.x * k, v.y * k * 1.25, v.z * k); } crownG.computeVertexNormals(); }
const leafT = pTex((u, v) => { const n = fbm(u * 24, v * 24, 4); const k = 0.6 + 0.6 * n; return [60 * k, 105 * k, 40 * k]; }, 256, 256);
const crowns = new THREE.InstancedMesh(crownG, std(0xffffff, 0.95, 0, { map: leafT }), NT), trunks = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.18, 0.3, 1, 6).translate(0, 0.5, 0), std(0x4a3a2c, 1), NT);
crowns.castShadow = true; trunks.castShadow = true; SC.add(crowns, trunks); const TREES = [];
for (let i = 0; i < NT; i++) { let x, z; const r = K.rnd(); if (r < 0.55) { x = 60 * Math.round(K.rnd() * 20 - 10) + 42 + K.rnd() * 16; z = 200 - K.rnd() * 900; } else if (r < 0.85) { z = 60 * Math.round(K.rnd() * 16 - 12) + 42 + K.rnd() * 16; x = 50 + (K.rnd() - 0.5) * 1200; } else { x = 50 + (K.rnd() - 0.5) * 1400; z = -150 + (K.rnd() - 0.5) * 1400; }
  if (Math.abs(x - 50) < 6.5) x = 50 + Math.sign(x - 50 || 1) * (6.5 + K.rnd() * 2.5); const col = new THREE.Color().setHSL(0.24 + K.rnd() * 0.08, 0.45 + K.rnd() * 0.2, 0.32 + K.rnd() * 0.2); crowns.setColorAt(i, col); TREES.push({ x, z, s: 0.6 + K.rnd() * 0.8, d: K.rnd() * 0.35, ry: K.rnd() * 6 }); }
const mtx = new THREE.Matrix4(), qq = new THREE.Quaternion(); let lastGrow = -1;
const growTrees = (g) => { if (Math.abs(g - lastGrow) < 1e-4) return; lastGrow = g; TREES.forEach((T, i) => { const k = cl((g - T.d) / 0.6) * T.s; const hh = 1 + 17 * k, cr = 0.3 + 5.6 * k; qq.setFromAxisAngle(V(0, 1, 0), T.ry);
    mtx.compose(V(T.x, k > 0.001 ? hh * 0.62 : -50, T.z), qq, V(cr, cr, cr)); crowns.setMatrixAt(i, mtx); mtx.compose(V(T.x, k > 0.001 ? 0 : -50, T.z), qq, V(0.3 + 0.9 * k, hh * 0.8, 0.3 + 0.9 * k)); trunks.setMatrixAt(i, mtx); });
  crowns.instanceMatrix.needsUpdate = true; trunks.instanceMatrix.needsUpdate = true; };
// Wasser (Überflutung) + Regen + Glassplitter + Vögel
const WC = K.water(SC, -5, 0x1d2a2e, 0x7c8a90, 0xdde4e8, V(-0.3, 0.5, -1)); WC.u.fogD.value = 0.0025; WC.mesh.visible = false;
const RAIN = rain(SC, 2500, 60, 80);
const NS = 700, shP = new Float32Array(NS * 3), shS = []; for (let i = 0; i < NS; i++) shS.push([K.rnd(), K.rnd(), K.rnd(), K.rnd()]); const shG = new THREE.BufferGeometry(); shG.setAttribute("position", new THREE.BufferAttribute(shP, 3));
const SHARDS = new THREE.Points(shG, new THREE.PointsMaterial({ color: 0xdfeaf2, size: 0.9, transparent: true, opacity: 0, depthWrite: false })); SHARDS.frustumCulled = false; SC.add(SHARDS);
const NBd = 60, bdP = new Float32Array(NBd * 3); const bdG = new THREE.BufferGeometry(); bdG.setAttribute("position", new THREE.BufferAttribute(bdP, 3)); const BIRDS = new THREE.Points(bdG, new THREE.PointsMaterial({ color: 0x05070a, size: 3, sizeAttenuation: false, transparent: true, opacity: 0 })); BIRDS.frustumCulled = false; SC.add(BIRDS);
// Tiere
const WOLVES = [0x6b6a66, 0x55524d, 0x7a7670, 0x4a4844, 0x8a857c].map((c) => animal(c, 1.05, { tail: 1.1, tailW: 1.4 }));
const DOGS = [0x8a5a2b, 0xd2b48c, 0x222222, 0x6e4a2f].map((c, i) => animal(c, 0.75 + i * 0.06, { ear: 1.2 }));
const DEER = [0x8a6a48, 0x93714c, 0x7c5e40].map((c) => animal(c, 1.0, { leg: 1.6, neck: 1.7, ear: 1.6, tail: 0.3, fat: 0.85 }));
const HORSES = [0xa0805a, 0x9a7a52].map((c) => animal(c, 1.7, { leg: 1.25, neck: 1.7, snout: 1.5, ear: 0.8, tail: 1.3, tailW: 1.6 }));
const RATS = [0, 1, 2, 3, 4, 5].map(() => animal(0x3a3632, 0.3, { leg: 0.5, tail: 2.2, ear: 1.4 }));
[...WOLVES, ...DOGS, ...DEER, ...HORSES, ...RATS].forEach((A) => { A.g.visible = false; SC.add(A.g); });
const herd = (list, t, t0, x0, z0, sp, dz = 4, dx = 2.2) => list.forEach((A, i) => { A.g.visible = true; A.g.rotation.y = 0; A.g.position.set(x0 + ((i * 37) % 5 - 2) * dx * 0.5, 0, z0 - i * dz + sp * (t - t0)); walk(A, t, sp * 2.6 / A.s); A.g.position.y = Math.abs(Math.sin(t * sp * 1.3 / A.s + i)) * 0.04 * A.s; });

// ================= U-Bahn-Tunnel (New York) =================
const ST = new THREE.Scene(); ST.fog = new THREE.FogExp2(0x07090c, 0.02); ST.add(new THREE.AmbientLight(0x2a2f38, 0.35));
const tileT = dTex(512, 512, (g, w, h) => { g.fillStyle = "#3a3c3a"; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 32) for (let x = 0; x < w; x += 64) { const k = 175 + K.rnd() * 40; g.fillStyle = `rgb(${k},${k - 4},${k - 14})`; g.fillRect(x + ((y / 32) % 2) * 32 + 2, y + 2, 60, 28); }
  const gr = g.createLinearGradient(0, h * 0.4, 0, h); gr.addColorStop(0, "rgba(40,32,20,0)"); gr.addColorStop(1, "rgba(40,32,20,.75)"); g.fillStyle = gr; g.fillRect(0, 0, w, h); for (let i = 0; i < 30; i++) { g.fillStyle = "rgba(60,45,25,.25)"; g.fillRect(K.rnd() * w, K.rnd() * h * 0.6, 3 + K.rnd() * 8, 60 + K.rnd() * 200); } });
const TL_ = 320; const tileM = std(0xffffff, 0.5, 0, { map: tileT }); tileT.repeat.set(TL_ / 6, 1);
for (const s of [-1, 1]) { const wl = new THREE.Mesh(new THREE.PlaneGeometry(TL_, 7.5), tileM); wl.rotation.y = s * -Math.PI / 2; wl.position.set(s * 7.5, 3.75, -TL_ / 2 + 20); ST.add(wl); }
const ceil = new THREE.Mesh(new THREE.PlaneGeometry(15, TL_), std(0x2a2b2c, 0.9, 0, { map: concT })); ceil.rotation.x = Math.PI / 2; ceil.position.set(0, 7.5, -TL_ / 2 + 20); ST.add(ceil);
const ballT = pTex((u, v) => { const n = fbm(u * 200, v * 20, 4); const k = 40 + 60 * n; return [k, k * 0.95, k * 0.9]; }, 256, 256); ballT.repeat.set(1, 30);
const fl = new THREE.Mesh(new THREE.PlaneGeometry(15, TL_), std(0xffffff, 1, 0, { map: ballT })); fl.rotation.x = -Math.PI / 2; fl.position.set(0, 0, -TL_ / 2 + 20); ST.add(fl);
const plat = box(5, 1.2, TL_, std(0x6d6a64, 0.9, 0, { map: concT }), -5, 0.6, -TL_ / 2 + 20, ST); box(0.4, 0.02, TL_, new THREE.MeshBasicMaterial({ color: 0xd8b52a }), -2.7, 1.21, -TL_ / 2 + 20, ST);
const railM = std(0x9a9ea4, 0.35, 0.9, { envMap: skyEnv, envMapIntensity: 0.4 }); for (const x of [1.0, 2.44]) box(0.09, 0.16, TL_, railM, x, 0.22, -TL_ / 2 + 20, ST);
{ const sl = new THREE.InstancedMesh(new THREE.BoxGeometry(2.6, 0.14, 0.24), std(0x5a5650, 1), 450); for (let i = 0; i < 450; i++) { mtx.makeTranslation(1.72, 0.07, 20 - i * 0.7); sl.setMatrixAt(i, mtx); } ST.add(sl); }
const lampsT = new THREE.InstancedMesh(new THREE.BoxGeometry(0.35, 0.12, 2.4), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 2.1, 1.8), toneMapped: false }), 64); for (let i = 0; i < 32; i++) for (const s of [0, 1]) { mtx.makeTranslation(s ? 3.2 : -3.6, 7.35, 15 - i * 10); lampsT.setMatrixAt(i * 2 + s, mtx); } ST.add(lampsT);
const PLs = [0, 1, 2, 3].map((i) => { const l = new THREE.PointLight(0xffe6c0, 30, 30, 1.6); l.position.set(0, 7, 8 - i * 11); ST.add(l); return l; });
// parkender Zug
const trainT = dTex(512, 128, (g, w, h) => { g.fillStyle = "#a9adb2"; g.fillRect(0, 0, w, h); for (let x = 20; x < w; x += 64) { g.fillStyle = "#1b2228"; g.fillRect(x, 30, 40, 40); } g.fillStyle = "#1a3d8a"; g.fillRect(0, 84, w, 10); g.fillStyle = "rgba(0,0,0,.25)"; for (let x = 0; x < w; x += 4) g.fillRect(x, 0, 1, h); }); trainT.repeat.set(6, 1);
const train = box(3, 3.6, 60, MO.plain(0xffffff, 0.6, 0.4, 0.5, { map: trainT }), 1.72, 2.15, -60, ST);
// Pumpe in Nische
const pumpG = new THREE.Group(); pumpG.position.set(-6.4, 1.2, -6); ST.add(pumpG); const pumpM = MO.plain(0x34506a, 0.6, 0.45, 0.6);
{ const c = new THREE.Mesh(new THREE.CylinderGeometry(0.7, 0.8, 1.8, 24), pumpM); c.position.y = 0.9; pumpG.add(c); const m = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 1.1, 20), MO.plain(0x5a5f66, 0.8, 0.3)); m.position.y = 2.3; pumpG.add(m);
  const p = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 4, 12), MO.plain(0x6a6f75, 0.8, 0.35)); p.position.set(0.4, 4.1, 0); pumpG.add(p); const p2 = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 3, 12), MO.plain(0x6a6f75, 0.8, 0.35)); p2.rotation.z = Math.PI / 2; p2.position.set(1.8, 0.3, 0); pumpG.add(p2); }
const pumpRot = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.08, 0.12), MO.plain(0xc8a030, 0.6, 0.4)); pumpRot.position.set(-6.4, 3.9, -6); ST.add(pumpRot);
const redL = glow(ST, "rgba(255,40,30,1)", 1.4, V(-6.6, 5.6, -5), 0); const greenL = glow(ST, "rgba(60,255,90,1)", 1.2, V(-6.6, 5.6, -5), 0);
const WT = K.water(ST, -1, 0x030507, 0x141c24, 0xff9a60, V(0.1, 1, 0.4)); WT.u.fogD.value = 0.045;
const drips = [0, 1, 2, 3, 4, 5, 6, 7].map((i) => puff(ST, 0x9aa49c, 0));

// ================= Atomkraftwerk (außen) =================
const SN = new THREE.Scene(); SN.fog = new THREE.FogExp2(0xb8c4cc, 0.0007); const snSky = K.sky(SN, 0x4f7fb8, 0x95b5d2, 0xd5dfe5, 5200); const snU = snSky.material.uniforms;
SN.add(new THREE.HemisphereLight(0xbcd4ea, 0x4a4030, 0.9)); const sunN = new THREE.DirectionalLight(0xfff0d8, 2.4); sunN.position.set(-600, 500, 300); SN.add(sunN);
const fieldT = pTex((u, v) => { const n = fbm(u * 8, v * 8, 12), m = fbm(u * 60, v * 60, 3); const cx = Math.floor(u * 14 + fbm(u * 3, v * 3, 4) * 3), cz = Math.floor(v * 14); const p = hash(cx, cz, 5);
  const base = p < 0.35 ? [92, 118, 52] : p < 0.6 ? [150, 140, 80] : p < 0.8 ? [70, 98, 45] : [120, 100, 70]; const k = 0.75 + 0.35 * n + 0.15 * m; return base.map((c) => c * k); }, 512, 512); fieldT.repeat.set(8, 8);
const snG = new THREE.PlaneGeometry(9000, 9000, 160, 160); { const p = snG.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); const r = Math.hypot(x, y); p.setZ(i, fbm(x / 900, y / 900, 21) * 260 * cl((r - 700) / 1500) - 2); } snG.computeVertexNormals(); }
const snGround = new THREE.Mesh(snG, std(0xffffff, 1, 0, { map: fieldT })); snGround.rotation.x = -Math.PI / 2; snGround.receiveShadow = true; SN.add(snGround);
box(420, 0.4, 300, std(0x8c8a84, 0.95, 0, { map: concT }), 0, 0.2, 0, SN);
const towProf = []; for (let i = 0; i <= 30; i++) { const y = i / 30 * 150; towProf.push(new THREE.Vector2(36 * Math.sqrt(1 + ((y - 112) / 52) ** 2), y)); }
const towT = pTex((u, v) => { const n = fbm(u * 40, v * 6, 2), s = fbm(u * 120, v * 2, 9); const k = 165 + 40 * n - 50 * s * (1 - v); return [k, k * 0.98, k * 0.94]; }, 512, 256);
const towM = std(0xffffff, 0.95, 0, { map: towT, side: THREE.DoubleSide }); const TOW = [[-120, -60], [-10, -150]].map(([x, z]) => { const m = new THREE.Mesh(new THREE.LatheGeometry(towProf, 64), towM); m.position.set(x, 0, z); m.castShadow = true; SN.add(m); return V(x, 150, z); });
const reactor = new THREE.Group(); reactor.position.set(90, 0, 40); SN.add(reactor); { const rm = std(0xd6d2c8, 0.8, 0, { map: concT }); const c = new THREE.Mesh(new THREE.CylinderGeometry(24, 24, 44, 48), rm); c.position.y = 22; const d = new THREE.Mesh(new THREE.SphereGeometry(24, 48, 24, 0, 6.283, 0, Math.PI / 2), rm); d.position.y = 44; add(reactor, c, d); }
const hallM = MO.plain(0x8fa2b4, 0.3, 0.6, 0.4); box(110, 32, 44, hallM, 160, 16, -40, SN); box(46, 26, 40, std(0xc9c2b4, 0.85, 0, { map: concT }), 40, 13, 60, SN); box(30, 18, 26, std(0xb5aea0, 0.85), 150, 9, 90, SN); box(14, 60, 14, std(0xb5aea0, 0.9), 200, 30, 60, SN);
const poolHouse = V(40, 26, 60);
for (let i = 0; i < 7; i++) { const p = new THREE.LineSegments(new THREE.WireframeGeometry(new THREE.ConeGeometry(7, 48, 4, 5, true)), new THREE.LineBasicMaterial({ color: 0x9da3a8, transparent: true, opacity: 0.8 })); p.position.set(260 + i * 140, 24, 60 + i * 50); SN.add(p); box(26, 0.6, 0.6, std(0x9da3a8), 260 + i * 140, 44, 60 + i * 50, SN); }
SN.children.forEach((c) => { if (c.isMesh && c !== snGround) c.castShadow = true; });
const STEAM = TOW.flatMap((p, k) => Array.from({ length: 22 }, (_, i) => ({ s: puff(SN, 0xf4f6f8, 0), p, ph: i / 22, k })));
const DIESEL = Array.from({ length: 10 }, (_, i) => ({ s: puff(SN, 0x3a3a3a, 0), ph: i / 10 }));
const FIRE = Array.from({ length: 14 }, (_, i) => ({ s: glow(SN, "rgba(255,120,40,1)", 20, poolHouse.clone(), 0), ph: K.rnd() * 6 }));
const SMOKE = Array.from({ length: 90 }, (_, i) => ({ s: puff(SN, new THREE.Color(0.36, 0.38, 0.18), 0), ph: K.rnd(), y: K.rnd(), z: (K.rnd() - 0.5) }));
// ================= Abklingbecken (innen) =================
const SP = new THREE.Scene(); SP.fog = new THREE.FogExp2(0x0e1418, 0.008); const spAmb = new THREE.AmbientLight(0x6a7480, 0.5); SP.add(spAmb);
const hallIn = new THREE.Mesh(new THREE.BoxGeometry(70, 56, 60), std(0x9a9a94, 0.9, 0, { map: concT, side: THREE.BackSide })); hallIn.position.y = 12; SP.add(hallIn); concT.repeat.set(4, 2);
{ const sh = new THREE.Shape(); sh.moveTo(-35, -30); sh.lineTo(35, -30); sh.lineTo(35, 30); sh.lineTo(-35, 30); const ho = new THREE.Path(); ho.moveTo(-9, -13); ho.lineTo(9, -13); ho.lineTo(9, 13); ho.lineTo(-9, 13); sh.holes.push(ho);
  const f = new THREE.Mesh(new THREE.ShapeGeometry(sh), std(0x7a7c78, 0.7, 0.1)); f.rotation.x = -Math.PI / 2; f.position.y = 0.01; SP.add(f); }
const poolIn = new THREE.Mesh(new THREE.BoxGeometry(18, 14, 26), std(0xdfe6ee, 0.5, 0.1, { side: THREE.BackSide, map: tileT })); poolIn.position.y = -7; SP.add(poolIn);
const rackM = new THREE.MeshBasicMaterial({ color: new THREE.Color(0.22, 0.65, 2.0), toneMapped: false }); const racks = new THREE.InstancedMesh(new THREE.BoxGeometry(1.25, 4.2, 1.25), rackM, 110);
{ let k = 0; for (let i = 0; i < 10; i++) for (let j = 0; j < 11; j++) { mtx.makeTranslation(-7.2 + i * 1.6, -11.8, -9.6 + j * 1.9); racks.setMatrixAt(k++, mtx); } } SP.add(racks);
const rackFrame = new THREE.InstancedMesh(new THREE.BoxGeometry(1.45, 4.3, 0.14), std(0x555b62, 0.5, 0.8), 110); { let k = 0; for (let i = 0; i < 10; i++) for (let j = 0; j < 11; j++) { mtx.makeTranslation(-7.2 + i * 1.6, -11.7, -8.7 + j * 1.9); rackFrame.setMatrixAt(k++, mtx); } } SP.add(rackFrame);
const poolL = new THREE.PointLight(0x3a7aff, 220, 50, 1.3); poolL.position.set(0, -6, 0); SP.add(poolL);
const waterP = new THREE.Mesh(new THREE.PlaneGeometry(18, 26), new THREE.MeshBasicMaterial({ color: 0x1f6dff, transparent: true, opacity: 0.35, blending: THREE.AdditiveBlending, depthWrite: false })); waterP.rotation.x = -Math.PI / 2; SP.add(waterP);
const poolG = glow(SP, "rgba(80,150,255,1)", 40, V(0, -4, 0), 0.5);
const craneM = MO.plain(0xe0b020, 0.4, 0.45, 0.5); box(2, 2.4, 60, craneM, -12, 24, 0, SP); box(2, 2.4, 60, craneM, 12, 24, 0, SP); box(26, 1.6, 3, craneM, 0, 23, 4, SP); box(0.2, 14, 0.2, std(0x333333), 0, 16, 4, SP);
for (const s of [-1, 1]) { box(18, 1.1, 0.08, std(0xd0c030, 0.5, 0.3), 0, 1.1, s * 13.3, SP); box(0.08, 1.1, 26, std(0xd0c030, 0.5, 0.3), s * 9.3, 1.1, 0, SP); }
const ceilL = [[-15, 0], [15, 0], [0, -20], [0, 20]].map(([x, z]) => { const l = new THREE.PointLight(0xffffff, 300, 70, 1.5); l.position.set(x, 37, z); SP.add(l); return l; });
const ceilLamps = new THREE.InstancedMesh(new THREE.BoxGeometry(4, 0.2, 1.2), new THREE.MeshBasicMaterial({ color: new THREE.Color(2, 2, 2), toneMapped: false }), 4); [[-15, 0], [15, 0], [0, -20], [0, 20]].forEach(([x, z], i) => { mtx.makeTranslation(x, 39.8, z); ceilLamps.setMatrixAt(i, mtx); }); SP.add(ceilLamps);
const emerL = new THREE.PointLight(0xff2a1a, 0, 80, 1.2); emerL.position.set(0, 30, -25); SP.add(emerL); const emerS = glow(SP, "rgba(255,40,20,1)", 6, V(0, 32, -29), 0);
const PSTEAM = Array.from({ length: 40 }, () => ({ s: (() => { const s = puff(SP, 0xe8eef4, 0); s.material.depthTest = false; return s; })(), x: (K.rnd() - 0.5) * 16, z: (K.rnd() - 0.5) * 24, ph: K.rnd() }));
const PFIRE = Array.from({ length: 16 }, () => ({ s: glow(SP, "rgba(255,110,30,1)", 6, V((K.rnd() - 0.5) * 14, -9, (K.rnd() - 0.5) * 20), 0), ph: K.rnd() * 6 }));

// ================= Brücke (Golden Gate) =================
const SB = new THREE.Scene(); SB.fog = new THREE.FogExp2(0xc6ccd2, 0.00055); const sbSky = K.sky(SB, 0x5f87b5, 0xa9bdd0, 0xdfe3e6, 5200);
SB.add(new THREE.HemisphereLight(0xc4d4e4, 0x50483c, 0.9)); const sunB = new THREE.DirectionalLight(0xfff0dc, 2.2); sunB.position.set(-500, 400, 600); SB.add(sunB);
const WB = K.water(SB, 0, 0x0d2a3a, 0x8ea4b2, 0xfff2dd, V(-0.5, 0.4, 0.6)); WB.u.fogD.value = 0.0007;
const hillG = new THREE.PlaneGeometry(9000, 9000, 180, 180); { const p = hillG.attributes.position, c = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); const ax = Math.abs(x); const land = cl((ax - 900) / 300); const h = land * (60 + fbm(x / 500, y / 500, 31) * 260) - 30 * (1 - land) + cl((-y - 2500) / 800) * 300; p.setZ(i, h);
  const k = fbm(x / 120, y / 120, 7); c.push(0.28 + 0.2 * k, 0.33 + 0.15 * k, 0.2 + 0.08 * k); } hillG.setAttribute("color", new THREE.Float32BufferAttribute(c, 3)); hillG.computeVertexNormals(); }
const hills = new THREE.Mesh(hillG, std(0xffffff, 1, 0, { vertexColors: true })); hills.rotation.x = -Math.PI / 2; SB.add(hills);
const rustT = pTex((u, v) => { const n = fbm(u * 8, v * 40, 5), m = fbm(u * 30, v * 160, 8); const r = cl((n * 0.7 + m * 0.5 - 0.5) * 3); return [182 - 90 * r, 62 - 22 * r, 44 - 20 * r]; }, 256, 512);
const ggM = std(0xffffff, 0.7, 0.2, { map: rustT }); const BR = new THREE.Group(); SB.add(BR);
for (const tx of [-640, 640]) for (const z of [-14, 14]) { const leg = box(10, 227, 9, ggM, tx, 113.5, z, BR); leg.castShadow = true; } for (const tx of [-640, 640]) for (const y of [80, 125, 165, 200, 222]) box(9, 7, 28, ggM, tx, y, 0, BR);
const deckSeg = []; for (let i = 0; i < 49; i++) { const x0 = -980 + i * 40; const g = new THREE.Group(); g.position.set(x0 + 20, 67, 0); box(40.2, 3, 27, std(0x5c5a58, 0.9), 0, 0, 0, g); box(40.2, 7.5, 26, ggM, 0, -5, 0, g); BR.add(g); deckSeg.push({ g, x: x0 + 20, mid: Math.abs(x0 + 20) < 620 }); }
const cabX = (x) => { const ax = Math.abs(x); if (ax <= 640) return 75 + 152 * (x / 640) ** 2; return 227 - (ax - 640) / 340 * 157; };
const cables = [-14, 14].map((z) => { const pts = []; for (let x = -980; x <= 980; x += 10) pts.push(V(x, cabX(x), z)); const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 400, 0.9, 8), ggM); BR.add(m); return m; });
const susP = []; for (let x = -960; x <= 960; x += 16) for (const z of [-14, 14]) susP.push(x, cabX(x), z, x, 69, z); const susG = new THREE.BufferGeometry(); susG.setAttribute("position", new THREE.Float32BufferAttribute(susP, 3));
const SUS = new THREE.LineSegments(susG, new THREE.LineBasicMaterial({ color: 0x8a3a2a, transparent: true, opacity: 0.9 })); BR.add(SUS);
const ggTop = new THREE.Object3D(); ggTop.position.set(640, 235, 0); SB.add(ggTop);
const SPLASH = Array.from({ length: 30 }, () => ({ s: puff(SB, 0xf2f6f8, 0), ph: K.rnd() }));
const fogBank = Array.from({ length: 24 }, (_, i) => { const s = puff(SB, 0xf0f2f4, 0.0); s.position.set(-1600 + i * 140 + (K.rnd() - 0.5) * 80, 40 + K.rnd() * 30, -600 - K.rnd() * 900); s.scale.set(500, 110, 1); return s; });

// ================= Pyramiden =================
const SY = new THREE.Scene(); SY.fog = new THREE.FogExp2(0xe6c29a, 0.00045); K.sky(SY, 0x3d6aa6, 0xd2a77a, 0xf6cf98, 5200);
SY.add(new THREE.HemisphereLight(0xffe0b8, 0x6a5030, 0.65)); const sunY = new THREE.DirectionalLight(0xffd09a, 3.2); sunY.position.set(700, 280, -250); sunY.castShadow = true; sunY.shadow.mapSize.set(2048, 2048);
Object.assign(sunY.shadow.camera, { left: -700, right: 700, top: 700, bottom: -700, near: 10, far: 3000 }); sunY.shadow.bias = -0.0008; SY.add(sunY); SY.add(sunY.target);
const sandT = pTex((u, v) => { const n = fbm(u * 20, v * 20, 41), m = fbm(u * 140, v * 140, 2); const k = 0.82 + 0.25 * n + 0.08 * m; return [214 * k, 170 * k, 118 * k]; }, 512, 512); sandT.repeat.set(40, 40);
const syG = new THREE.PlaneGeometry(9000, 9000, 220, 220); { const p = syG.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); const r = Math.hypot(x + 150, y - 150); p.setZ(i, (fbm(x / 700, y / 700, 51) * 90 + Math.sin(x / 60 + fbm(x / 300, y / 300, 3) * 6) * 4) * cl((r - 650) / 600) - 1); } syG.computeVertexNormals(); }
const syGround = new THREE.Mesh(syG, std(0xffffff, 1, 0, { map: sandT })); syGround.rotation.x = -Math.PI / 2; syGround.receiveShadow = true; SY.add(syGround);
const stoneT = dTex(1024, 1024, (g, w, h) => { g.fillStyle = "#c9a878"; g.fillRect(0, 0, w, h); const rows = 64; for (let r = 0; r < rows; r++) { let x = -K.rnd() * 30; const y = r * h / rows; while (x < w) { const bw = 18 + K.rnd() * 26; const k = 0.78 + K.rnd() * 0.3; g.fillStyle = `rgb(${200 * k},${165 * k},${115 * k})`; g.fillRect(x + 1, y + 1, bw - 2, h / rows - 2); x += bw; } g.fillStyle = "rgba(60,40,20,.45)"; g.fillRect(0, y + h / rows - 3, w, 3); }
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${K.rnd() < 0.5 ? "70,50,30" : "235,215,180"},${0.15 * K.rnd()})`; g.fillRect(K.rnd() * w, K.rnd() * h, 6 + K.rnd() * 30, 4 + K.rnd() * 10); } }); stoneT.repeat.set(6, 3);
const PYR = [[0, 0, 163, 139], [-280, 300, 152, 136], [-480, 560, 73, 62]].map(([x, z, r, h]) => { const g = new THREE.ConeGeometry(r, h, 4, 1).toNonIndexed(); g.computeVertexNormals(); const m = new THREE.Mesh(g, std(0xffffff, 0.95, 0, { map: stoneT })); m.rotation.y = Math.PI / 4; m.position.set(x, h / 2, z); m.castShadow = true; m.receiveShadow = true; SY.add(m); return m; });
const sunDisc = glow(SY, "rgba(255,220,160,1)", 420, V(3500, 1100, -1300), 0.9);
const pyrO = new THREE.Object3D(); pyrO.position.set(0, 150, 0); SY.add(pyrO);

// ================= Eiszeit =================
const SI = new THREE.Scene(); SI.fog = new THREE.FogExp2(0xcfd6dd, 0.00042); K.sky(SI, 0x6f7f92, 0xa9b4c0, 0xd8dee3, 5200);
SI.add(new THREE.HemisphereLight(0xdfe8f2, 0x8090a0, 1.1)); const sunI = new THREE.DirectionalLight(0xfff8f0, 1.6); sunI.position.set(-400, 300, 500); SI.add(sunI);
const snowG = new THREE.PlaneGeometry(9000, 9000, 120, 120); { const p = snowG.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, fbm(x / 600, y / 600, 61) * 60 - 20); } snowG.computeVertexNormals(); }
const snowGround = new THREE.Mesh(snowG, std(0xeef2f6, 0.9)); snowGround.rotation.x = -Math.PI / 2; SI.add(snowGround);
const RUINS = []; for (let i = 0; i < 26; i++) { const h = 12 + K.rnd() * 70; const b = box(18 + K.rnd() * 16, h, 18 + K.rnd() * 16, std(0x6a6660, 0.95, 0, { map: concT }), (K.rnd() - 0.5) * 900, h / 2 - 4, -300 - K.rnd() * 900, SI); b.rotation.y = K.rnd(); b.rotation.z = (K.rnd() - 0.5) * 0.15; box(1, 1, 1, std(0xf4f7fa, 0.8), 0, h / 2 + 0.6, 0, b).scale.set(b.geometry.parameters.width, 1.2, b.geometry.parameters.depth); RUINS.push(b); }
const GN = 140; const glG = new THREE.PlaneGeometry(6000, 3200, GN, 90); glG.rotateX(-Math.PI / 2); const glBase = glG.attributes.position.array.slice(); glG.setAttribute("color", new THREE.Float32BufferAttribute(new Float32Array(glG.attributes.position.count * 3), 3));
const GLAC = new THREE.Mesh(glG, std(0xffffff, 0.35, 0.05, { vertexColors: true, envMap: skyEnv, envMapIntensity: 0.6 })); GLAC.position.z = -1600; SI.add(GLAC);
const glacier = (front) => { const p = glG.attributes.position, c = glG.attributes.color; for (let i = 0; i < p.count; i++) { const x = glBase[i * 3], z = glBase[i * 3 + 2] - 1600; const d = front - z; const n = fbm(x / 140, z / 140, 71);
    const h = d > 0 ? Math.min(340, d * 0.75) * (0.85 + 0.3 * n) + 18 * fbm(x / 40, z / 40, 3) : -60; p.setY(i, h); const blue = cl(1 - d / 220); c.setXYZ(i, 0.88 - 0.45 * blue, 0.94 - 0.22 * blue, 1); } p.needsUpdate = true; c.needsUpdate = true; glG.computeVertexNormals(); };
const SNOW = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ color: 0xffffff, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0.8 })); { const p = []; for (let i = 0; i < 3000; i++) p.push((K.rnd() - 0.5) * 400, K.rnd() * 200, (K.rnd() - 0.5) * 400); SNOW.geometry.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); } SNOW.frustumCulled = false; SI.add(SNOW);

// ================= Gesteinsschichten =================
const SS = new THREE.Scene(); SS.fog = new THREE.FogExp2(0x2a2420, 0.004); K.sky(SS, 0x6f8fb8, 0xb8c8d8, 0xe0e4e6, 3000);
SS.add(new THREE.HemisphereLight(0xdde6f0, 0x504030, 0.7)); const sunS = new THREE.DirectionalLight(0xfff0dc, 2.6); sunS.position.set(-200, 160, 260); SS.add(sunS);
const LAY = [[6, [96, 72, 50]], [5, [150, 120, 86]], [3, [120, 112, 104]], [1.2, null], [7, [170, 140, 100]], [4, [110, 90, 70]], [9, [190, 160, 120]], [5, [140, 108, 82]], [8, [160, 150, 136]], [10, [120, 96, 72]]];
let ly = 0; const ourLayer = new THREE.Object3D(); SS.add(ourLayer);
LAY.forEach(([h, col], i) => { ly -= h; const c = col ?? [70, 66, 64]; const t = pTex((u, v) => { const n = fbm(u * 30, v * 4, 80 + i), m = fbm(u * 200, v * 30, 90 + i); const k = 0.75 + 0.35 * n + 0.15 * m; return c.map((q) => q * k); }, 512, 128); t.repeat.set(4, 1);
  box(400, h, 120, std(0xffffff, 0.95, 0, { map: t }), 0, ly + h / 2, -60, SS); if (!col) ourLayer.position.set(-8, ly + h / 2, 0.5); });
box(400, 1.5, 120, std(0x4f6a30, 1), 0, 0.75, -60, SS);
const bits = new THREE.InstancedMesh(new THREE.BoxGeometry(0.22, 0.12, 0.05), std(0xffffff, 0.4, 0.3), 1400); { const cols = [0xe63946, 0x1d7cf2, 0xf7d046, 0x2bb673, 0xffffff, 0xff8c1a, 0x9aa1a8, 0x6ad1e3]; for (let i = 0; i < 1400; i++) { qq.setFromAxisAngle(V(0, 0, 1), K.rnd() * 6); mtx.compose(V((K.rnd() - 0.5) * 380, ourLayer.position.y + (K.rnd() - 0.5) * 1.0, 0.02), qq, V(0.6 + K.rnd() * 1.4, 0.6 + K.rnd(), 1)); bits.setMatrixAt(i, mtx); bits.setColorAt(i, new THREE.Color(cols[i % cols.length])); } } SS.add(bits);

// ================= Mond (Apollo-Landestelle) =================
const SM = new THREE.Scene(); K.stars(SM, 4000, -1, 60000, 1.2).material.opacity = 0.35; SM.add(new THREE.AmbientLight(0x30343c, 0.12));
const sunM = new THREE.DirectionalLight(0xffffff, 3.4); sunM.position.set(-60, 22, 10); sunM.castShadow = true; sunM.shadow.mapSize.set(2048, 2048); Object.assign(sunM.shadow.camera, { left: -40, right: 40, top: 40, bottom: -40, near: 1, far: 200 }); sunM.shadow.bias = -0.0005; SM.add(sunM); SM.add(sunM.target);
const CR = []; for (let i = 0; i < 90; i++) { const r = Math.pow(K.rnd(), 2.5) * 30 + 0.8; let x = (K.rnd() - 0.5) * 500, z = (K.rnd() - 0.5) * 500; if (Math.hypot(x, z) < 26 + r) x += Math.sign(x || 1) * (30 + r); CR.push([x, z, r]); }
const mH = (x, z) => { let h = fbm(x / 60, z / 60, 101) * 3 + fbm(x / 6, z / 6, 7) * 0.25; for (const [cx, cz, r] of CR) { const d = Math.hypot(x - cx, z - cz) / r; if (d < 1) h -= (1 - d * d) * r * 0.22; else if (d < 1.5) h += Math.sin((d - 1) / 0.5 * Math.PI) * r * 0.05; } return h * cl((Math.hypot(x, z) - 8) / 30) + fbm(x / 3, z / 3, 9) * 0.08; };
const mG = new THREE.PlaneGeometry(600, 600, 300, 300); mG.rotateX(-Math.PI / 2); { const p = mG.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, mH(p.getX(i), p.getZ(i))); mG.computeVertexNormals(); }
moonT.wrapS = moonT.wrapT = THREE.RepeatWrapping; moonT.repeat.set(5, 5); const regT = pTex((u, v) => { const n = fbm(u * 64, v * 64, 3), m = fbm(u * 400, v * 400, 6); const k = 110 + 90 * n + 50 * m; return [k, k, k]; }, 512, 512, false); regT.repeat.set(60, 60);
const mGround = new THREE.Mesh(mG, std(0xb8b5ae, 1, 0, { map: moonT, bumpMap: regT, bumpScale: 1.4 })); mGround.receiveShadow = true; SM.add(mGround);
// Fußabdruck-Textur (Profil der Apollo-Stiefel)
const fpT = dTex(256, 128, (g, w, h) => { g.clearRect(0, 0, w, h); g.save(); g.translate(w / 2, h / 2); const path = () => { g.beginPath(); g.ellipse(-50, 0, 70, 46, 0, Math.PI * 0.5, Math.PI * 1.5); g.lineTo(60, -40); g.ellipse(60, 0, 58, 40, 0, -Math.PI * 0.5, Math.PI * 0.5); g.closePath(); };
  path(); g.fillStyle = "rgba(48,46,44,.92)"; g.fill(); g.clip(); for (let x = -120; x < 120; x += 14) { g.fillStyle = "rgba(150,146,140,.55)"; g.fillRect(x, -50, 6, 100); } const gr = g.createLinearGradient(0, -50, 0, 50); gr.addColorStop(0, "rgba(0,0,0,.55)"); gr.addColorStop(0.5, "rgba(0,0,0,0)"); gr.addColorStop(1, "rgba(220,215,205,.35)"); g.fillStyle = gr; g.fillRect(-130, -60, 260, 120); g.restore();
  g.save(); g.translate(w / 2, h / 2); path(); g.lineWidth = 6; g.strokeStyle = "rgba(225,220,210,.55)"; g.stroke(); g.restore(); });
const FPN = 260; const fps = new THREE.InstancedMesh(new THREE.PlaneGeometry(0.34, 0.17).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: fpT, transparent: true, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4 }), FPN);
{ let k = 0; const trail = (x0, z0, x1, z1, n) => { const a = Math.atan2(x1 - x0, z1 - z0); for (let i = 0; i < n && k < FPN; i++) { const f = i / n; const side = i % 2 ? 0.14 : -0.14; const x = lerp(x0, x1, f) + Math.cos(a) * side + Math.sin(i * 1.7) * 0.05, z = lerp(z0, z1, f) - Math.sin(a) * side; qq.setFromAxisAngle(V(0, 1, 0), a - Math.PI / 2 + (K.rnd() - 0.5) * 0.3); mtx.compose(V(x, mH(x, z) + 0.012, z), qq, V(1, 1, 1)); fps.setMatrixAt(k++, mtx); } };
  trail(2.5, 1, 9, 6, 26); trail(9, 6, 4, 12, 22); trail(4, 12, -3, 8, 26); trail(-3, 8, 1.5, 2, 22); trail(2, 1.5, -6, -4, 28); trail(-6, -4, 0.5, -1, 22); trail(1, 2, 14, 2, 40); trail(14, 2, 2, 3, 40); fps.count = k; } SM.add(fps);
const hero = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.17).rotateX(-Math.PI / 2), fps.material); hero.position.set(6.2, mH(6.2, 4.2) + 0.013, 4.2); hero.rotation.y = 0.4; SM.add(hero);
// Landefähre (Abstiegsstufe bleibt auf dem Mond)
const LM = new THREE.Group(); LM.position.set(-1.5, 0, -1.5); SM.add(LM); { const gold = MO.mliM(), dark = MO.plain(0x2a2a2a, 0.6, 0.5), grey = MO.plain(0x8c8f94, 0.8, 0.35);
  const body = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.1, 1.6, 8), gold); body.position.y = 2.0; body.rotation.y = Math.PI / 8; LM.add(body); const top = box(3.0, 0.15, 3.0, dark, 0, 2.85, 0, LM);
  const bell = new THREE.Mesh(new THREE.ConeGeometry(0.75, 1.0, 20, 1, true), MO.plain(0x3a3532, 0.85, 0.4, 0.6, { side: THREE.DoubleSide })); bell.position.y = 0.9; LM.add(bell);
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + Math.PI / 4; const fx = Math.cos(a) * 4.1, fz = Math.sin(a) * 4.1; const pad = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.5, 0.18, 20), grey); pad.position.set(fx, 0.12, fz); LM.add(pad);
    const st = (x0, y0, z0, x1, y1, z1, r) => { const A = V(x0, y0, z0), B = V(x1, y1, z1); const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, A.distanceTo(B), 10), gold); c.position.copy(A).add(B).multiplyScalar(0.5); c.quaternion.setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize()); LM.add(c); };
    st(fx, 0.2, fz, Math.cos(a) * 2.1, 2.6, Math.sin(a) * 2.1, 0.11); st(fx, 0.2, fz, Math.cos(a + 0.5) * 1.9, 1.3, Math.sin(a + 0.5) * 1.9, 0.05); st(fx, 0.2, fz, Math.cos(a - 0.5) * 1.9, 1.3, Math.sin(a - 0.5) * 1.9, 0.05); }
  for (let i = 0; i < 9; i++) box(0.7, 0.04, 0.06, grey, Math.cos(Math.PI / 4) * (2.4 + i * 0.18), 0.4 + i * 0.24, Math.sin(Math.PI / 4) * (2.4 + i * 0.18) + 0.0, LM).rotation.y = -Math.PI / 4;
  LM.traverse((q) => { if (q.isMesh) { q.castShadow = true; q.receiveShadow = true; } }); gold.roughness = 0.55; gold.envMapIntensity = 0.5; }
// Flagge
const FLG = new THREE.Group(); FLG.position.set(9, mH(9, 6), 6); SM.add(FLG); { const pm = MO.plain(0xd8d8d8, 0.9, 0.3); const p = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 2.4, 8), pm); p.position.y = 1.2; FLG.add(p); const b = new THREE.Mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.95, 8), pm); b.rotation.z = Math.PI / 2; b.position.set(0.47, 2.36, 0); FLG.add(b);
  const ft = dTex(380, 200, (g, w, h) => { for (let i = 0; i < 13; i++) { g.fillStyle = i % 2 ? "#f2f2f2" : "#b22234"; g.fillRect(0, (i * h) / 13, w, h / 13 + 1); } g.fillStyle = "#3c3b6e"; g.fillRect(0, 0, w * 0.4, (h * 7) / 13); g.fillStyle = "#fff"; for (let r = 0; r < 9; r++) for (let c = 0; c < (r % 2 ? 5 : 6); c++) { g.beginPath(); g.arc(12 + c * 25 + (r % 2) * 12, 9 + r * 11.5, 2.6, 0, 7); g.fill(); } });
  const fg = new THREE.PlaneGeometry(0.92, 0.6, 24, 12); { const q = fg.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i); q.setZ(i, Math.sin(x * 9 + y * 3) * 0.03 * (x + 0.46)); } fg.computeVertexNormals(); }
  const f = new THREE.Mesh(fg, new THREE.MeshStandardMaterial({ map: ft, side: THREE.DoubleSide, roughness: 0.8 })); f.position.set(0.48, 2.05, 0); FLG.add(f); FLG.rotation.y = -0.5; FLG.traverse((q) => { if (q.isMesh) q.castShadow = true; }); }
const EAm = K.earth(SM, { day, night, topo }, 26); EAm.group.position.set(-200, 120, -600); EAm.U.sun.value = V(0.15, 0.1, 1).normalize(); EAm.group.children[EAm.group.children.length - 1].scale.setScalar(0.93);
const MICRO = Array.from({ length: 6 }, (_, i) => ({ s: glow(SM, "rgba(255,255,255,1)", 0.08, V(6.2, 0, 4.2), 0), ph: i / 6, dx: (K.rnd() - 0.5) * 0.4, dz: (K.rnd() - 0.5) * 0.25 }));
const lmO = new THREE.Object3D(); lmO.position.set(-1.5, 3.4, -1.5); SM.add(lmO);
const DUST = Array.from({ length: 40 }, () => ({ s: puff(SC, 0x8a8478, 0), x: (K.rnd() - 0.5), z: (K.rnd() - 0.5), ph: K.rnd() }));

// ================= Zustände =================
const SKY = { night: [0x02040c, 0x0a1230, 0x3a2c2a, 0x10131c], dark: [0x010206, 0x050812, 0x182036, 0x06080f], day: [0x6f8fb4, 0xa6bacb, 0xcdd5da, 0xb9c3ca], sun: [0x3d74b8, 0x7fa8d4, 0xcfe0ea, 0xbccfdc], dusk: [0x1c2a4a, 0x6a5a7a, 0xf0a070, 0x8a7070], storm: [0x2e343c, 0x485058, 0x5f6872, 0x59616b] };
const LIGHT = { night: [0.45, 0x6a7aa0, 0.25, 0x9ab0ff], dark: [0.12, 0x4a5578, 0.07, 0x8aa0ff], day: [1.3, 0xbcd0e4, 1.1, 0xfff4e6], sun: [0.9, 0xbcd4ea, 2.8, 0xfff0d8], dusk: [1.0, 0xa090b8, 2.4, 0xffa060], storm: [0.8, 0x9aa4b0, 0.3, 0xdfe6ee] };
const FOGD = { night: 0.0016, dark: 0.0009, day: 0.0014, sun: 0.0007, dusk: 0.0013, storm: 0.003 };
const SUNP = { night: V(-300, 400, 200), dark: V(-300, 400, 200), day: V(-300, 500, 200), sun: V(-400, 380, 250), dusk: V(-600, 90, -400), storm: V(-300, 400, 200) };
const cB = new THREE.Color(); const mixHex = (a, b, f, out) => out.setHex(a).lerp(cB.setHex(b), f);
const setCity = (o) => { const a = o.sky, b = o.sky2 ?? a, f = o.mix ?? 0; [scU.t, scU.m, scU.h].forEach((u, i) => mixHex(SKY[a][i], SKY[b][i], f, u.value)); mixHex(SKY[a][3], SKY[b][3], f, SC.fog.color); SC.fog.density = lerp(FOGD[a], FOGD[b], f);
  hemi.intensity = lerp(LIGHT[a][0], LIGHT[b][0], f); mixHex(LIGHT[a][1], LIGHT[b][1], f, hemi.color); sunC.intensity = lerp(LIGHT[a][2], LIGHT[b][2], f); mixHex(LIGHT[a][3], LIGHT[b][3], f, sunC.color); sunC.position.copy(SUNP[a]).lerp(SUNP[b], f);
  const nightish = (a === "night" || a === "dark") && (b === "night" || b === "dark"); BM[5].envMapIntensity = BM[6].envMapIntensity = nightish ? 0.06 : 1; BM.forEach((m, i) => { if (i < 5) m.envMapIntensity = nightish ? 0.02 : 0.2; }); carM.forEach((m) => (m.envMapIntensity = nightish ? 0.1 : 0.7)); glassCM.envMapIntensity = nightish ? 0.15 : 1.2;
  litU.value = o.lit ?? 0; MWm.opacity = o.mw ?? 0; MWm.color.setScalar(4.2); scStars.material.opacity = (o.mw ?? 0) * 0.85; growTrees(o.grow ?? 0); grassM.opacity = o.grass ?? 0; ageU.value = o.age ?? 0;
  carM.forEach((m, i) => m.color.copy(carC0[i]).lerp(rustC, (o.age ?? 0) * 0.85)); LAMPS.forEach((s) => (s.material.opacity = 0.8 * (o.lamps ?? 0)));
  WC.mesh.visible = o.flood !== undefined; if (o.flood !== undefined) { WC.mesh.position.y = o.flood; WC.u.skyc.value.setHex(0x4a4538); WC.u.deep.value.setHex(0x231e14); } RAIN.material.opacity = o.rain ?? 0; };
// ================= Kamera-Plan =================
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
const SHOTS = []; const shot = (t0, fn) => SHOTS.push([t0, fn]); const END = 345; let ctx;
const NIGHT_SUN = dirLL(-15, 175);
// --- Hook + Intro ---
shot(0, (f, t) => { ctx.scene = SE; ctx.pos = dirLL(30, 8).multiplyScalar(lerp(44, 29, K.eio(f))); ctx.look = dirLL(48, 10).multiplyScalar(5); ctx.fov = 36; });
shot(5.0, (f, t) => { ctx.scene = SC; setCity({ sky: "night", lit: 1, lamps: 1 }); ctx.pos = V(lerp(-260, -170, f), lerp(300, 250, f), lerp(420, 320, f)); ctx.look = V(60, 0, -250); ctx.fov = 40; });
shot(14.5, (f, t) => { ctx.scene = SC; setCity({ sky: "night", lit: 1, lamps: 1 }); ctx.pos = V(48, 1.7, lerp(150, 132, f)); ctx.look = V(50.5, 4, -150); ctx.fov = 42; });
shot(22.9, (f, t) => { ctx.scene = SC; setCity({ sky: "night", lit: 1, lamps: 1 }); ctx.pos = V(lerp(42.6, 42.2, f), 1.0, lerp(70, 46, f)); ctx.look = V(47, 1.0, -60); ctx.fov = 40; });
shot(31.2, (f, t) => { ctx.scene = SC; setCity({ sky: "night", lit: 1, lamps: 1 }); const k = K.eio(f); ctx.pos = V(50, lerp(3, 140, k), lerp(40, 160, k)); ctx.look = V(50, lerp(6, 20, k), -220); ctx.fov = 42; });
// --- Stromnetz ---
const gridOn = (t, offOK) => GRID.forEach((g) => { const a = cl((t - g.on) / 0.8) * (offOK ? 1 - cl((t - g.off) / 0.3) : 1); g.m.material.opacity = (g.node ? 1 : 0.95) * a; });
shot(35.0, (f, t) => { ctx.scene = SE; gridOn(t, false); ctx.pos = dirLL(42, 11).multiplyScalar(lerp(21, 18.5, f)); ctx.look = dirLL(49, 11).multiplyScalar(9.6); ctx.fov = 38; });
shot(45.3, (f, t) => { ctx.scene = SE; gridOn(t, true); nlU.value = lerp(1, 0.75, cl((t - 48) / 5)); ctx.pos = dirLL(40, 11).multiplyScalar(lerp(18.5, 20, f)); ctx.look = dirLL(49, 11).multiplyScalar(9.6); ctx.fov = 38; });
shot(53.1, (f, t) => { ctx.scene = SE; nlU.value = lerp(0.75, 0.02, K.eio(cl((t - 53.6) / 5))); FIRES.forEach((s, i) => (s.material.opacity = cl((t - 57 - i * 0.2) / 1) * (0.75 + 0.25 * Math.sin(t * 7 + i)))); ctx.pos = dirLL(32, 18).multiplyScalar(lerp(26, 36, K.eio(f))); ctx.look = dirLL(40, 18).multiplyScalar(3); ctx.fov = 36; });
// --- Milchstraße ---
shot(64.3, (f, t) => { ctx.scene = SC; const k = cl((t - 65) / 3.2); setCity({ sky: "night", sky2: "dark", mix: k, lit: 1 - k * 1.02, lamps: 1 - cl((t - 65.5) / 0.6) }); ctx.pos = V(lerp(-130, -110, f), lerp(150, 140, f), lerp(320, 300, f)); ctx.look = V(60, 30, -300); ctx.fov = 42; });
shot(70.8, (f, t) => { ctx.scene = SC; setCity({ sky: "dark", mw: cl((t - 71) / 3), lit: 0 }); ctx.pos = V(lerp(-440, -420, f), 60, lerp(540, 520, f)); ctx.look = V(-420, 60, 520).add(MWD.clone().multiplyScalar(1000)).add(V(0, lerp(-120, -60, f), 0)); ctx.fov = 48; });
shot(78.6, (f, t) => { ctx.scene = SC; setCity({ sky: "dark", mw: 1, lit: 0 }); BIRDS.material.opacity = 0.9; const cx = lerp(-160, 220, f); for (let i = 0; i < NBd; i++) { const r = i % 2 ? 1 : -1, k = Math.floor(i / 2); bdP.set([cx - 300 - k * 3.2 + Math.sin(t * 3 + i) * 0.6, 170 + r * k * 2.2 + Math.sin(t * 2 + i) * 0.8, 150 - k * 1.5], i * 3); } bdG.attributes.position.needsUpdate = true; ctx.pos = V(-420, 60, 520); ctx.look = V(-420, 60, 520).add(MWD.clone().multiplyScalar(1000)).add(V(lerp(-20, 30, f), -60, 0)); ctx.fov = 48; });
// --- U-Bahn ---
const tunnelLights = (on, col = 0xffe6c0) => { PLs.forEach((l) => { l.intensity = 30 * on; l.color.setHex(col); }); lampsT.material.color.setRGB(2.2 * on, 2.1 * on, 1.8 * on); };
shot(84.1, (f, t) => { ctx.scene = ST; tunnelLights(1); greenL.material.opacity = 0.9; pumpRot.rotation.y = t * 20; ctx.pos = V(-4.6, 2.9, lerp(18, 11, f)); ctx.look = V(0.8, 2.6, -60); ctx.fov = 44; });
shot(89.2, (f, t) => { ctx.scene = ST; const off = cl((t - 90.6) / 0.15); const fl = t > 90.6 && t < 91.6 ? (Math.sin(t * 60) > 0 ? 1 : 0.2) : 1 - off; tunnelLights(Math.max(0.12, fl)); pumpRot.rotation.y = t < 91 ? t * 20 : 91 * 20 + (1 - Math.exp(-(t - 91) * 1.5)) * 6; greenL.material.opacity = 0.9 * (1 - off); redL.material.opacity = off * (0.6 + 0.4 * Math.sin(t * 6)); ctx.pos = V(-3.4, 2.7, lerp(-1.2, -2.2, f)); ctx.look = V(-6.4, 2.7, -6); ctx.fov = 44; });
shot(96.2, (f, t) => { ctx.scene = ST; tunnelLights(0.14, 0xff9a60); redL.material.opacity = 0.6 + 0.4 * Math.sin(t * 6); WT.mesh.position.y = lerp(0.1, 1.1, K.eio(f)); WT.u.time.value = t; ctx.pos = V(-4.6, 2.9, 9); ctx.look = V(0.8, 1.0, -40); ctx.fov = 44; });
shot(99.9, (f, t) => { ctx.scene = ST; tunnelLights(0.12, 0xff9a60); redL.material.opacity = 0.6 + 0.4 * Math.sin(t * 6); WT.mesh.position.y = lerp(1.1, 2.6, K.eio(f)); WT.u.time.value = t; ctx.pos = V(-3.5, lerp(4.4, 4.8, f), 15); ctx.look = V(1, 1.4, -50); ctx.fov = 44; });
shot(105.8, (f, t) => { ctx.scene = ST; tunnelLights(0.1, 0xff9a60); WT.mesh.position.y = 2.8; WT.u.time.value = t; ctx.pos = V(lerp(-1, 0, f), 3.4, lerp(4, 0, f)); ctx.look = V(1.7, 2.6, -40); ctx.fov = 44; });
shot(110.7, (f, t) => { ctx.scene = SC; setCity({ sky: "day", flood: lerp(0.5, 0.85, f), age: 0.1 }); WC.u.time.value = t; ctx.pos = V(47, lerp(4.5, 4, f), lerp(110, 92, f)); ctx.look = V(50.5, 3, -150); ctx.fov = 42; });
// --- Atomkraftwerk ---
const steam = (t, on) => STEAM.forEach((S) => { const k = (S.ph + t * 0.05) % 1; S.s.position.set(S.p.x + k * 120, S.p.y + 10 + k * 160, S.p.z - k * 30); S.s.scale.setScalar(70 + 230 * k); S.s.material.opacity = on * 0.55 * Math.sin(Math.min(1, k * 4) * Math.PI / 2) * (1 - k); });
shot(114.4, (f, t) => { ctx.scene = SN; steam(t, 1); ctx.pos = V(lerp(-430, -380, f), lerp(110, 100, f), lerp(540, 480, f)); ctx.look = V(0, 70, -40); ctx.fov = 40; });
shot(117.1, (f, t) => { ctx.scene = SN; steam(t, 1); const on = 1 - cl((t - 119.2) / 1.2); DIESEL.forEach((D) => { const k = (D.ph + t * 0.35) % 1; D.s.position.set(150 + k * 10, 20 + k * 30, 90 + k * 4); D.s.scale.setScalar(4 + 18 * k); D.s.material.opacity = on * 0.6 * (1 - k); }); ctx.pos = V(lerp(360, 340, f), lerp(70, 64, f), lerp(330, 310, f)); ctx.look = V(130, 30, 60); ctx.fov = 40; });
shot(121.0, (f, t) => { ctx.scene = SN; steam(t, 0.8); const a = 2.3 + f * 0.25; ctx.pos = V(Math.cos(a) * 760, 420, Math.sin(a) * 760); ctx.look = V(40, 20, 0); ctx.fov = 40; });
const poolLights = (on) => { ceilL.forEach((l) => (l.intensity = 300 * on)); ceilLamps.material.color.setScalar(2 * on); spAmb.intensity = 0.15 + 0.35 * on; };
shot(127.0, (f, t) => { ctx.scene = SP; poolLights(1); ctx.pos = V(lerp(-11, -9, f), lerp(11, 9.5, f), lerp(18, 15, f)); ctx.look = V(0, -9, -2); ctx.fov = 42; });
shot(135.0, (f, t) => { ctx.scene = SP; const on = t < 135.5 ? 1 : 0.05; poolLights(on); const em = Math.max(0, Math.sin(t * 4)); emerL.intensity = (1 - on) * 90 * em; emerS.material.opacity = (1 - on) * em; ctx.pos = V(lerp(11, 9.5, f), 10, lerp(-16, -14, f)); ctx.look = V(0, -9, 1); ctx.fov = 42; });
shot(137.4, (f, t) => { ctx.scene = SP; poolLights(0.05); const em = Math.max(0, Math.sin(t * 4)); emerL.intensity = 90 * em; emerS.material.opacity = em; waterP.position.y = lerp(-0.6, -7.5, K.eio(f)); poolG.material.opacity = lerp(0.5, 0.3, f);
  PSTEAM.forEach((S) => { const k = (S.ph + t * 0.18) % 1; S.s.position.set(S.x * 0.8 + k * 2, waterP.position.y + 1 + k * 12, S.z * 0.8); S.s.scale.setScalar(2.5 + k * 7); S.s.material.opacity = cl(f * 2 + 0.2) * 0.4 * (1 - k); }); ctx.pos = V(-9, 9, 15); ctx.look = V(0, -8, 0); ctx.fov = 44; });
const fallout = (t, f, big) => { FIRE.forEach((F, i) => { F.s.position.copy(poolHouse).add(V(Math.sin(i) * 14, Math.abs(Math.sin(t * 3 + F.ph)) * 12 + i % 4 * 3, Math.cos(i * 2) * 10)); F.s.scale.setScalar(18 + 10 * Math.sin(t * 5 + F.ph)); F.s.material.opacity = 0.8; });
  SMOKE.forEach((S) => { const k = (S.ph + t * 0.02) % 1; const L = (big ? 2000 : 900) * k; S.s.position.set(poolHouse.x + L, poolHouse.y + 20 + S.y * 50 + k * (big ? 140 : 80), poolHouse.z + S.z * L * 0.45); S.s.scale.setScalar(40 + k * (big ? 260 : 220)); S.s.material.opacity = (big ? 0.6 : 0.75) * Math.min(1, k * 8) * (1 - k * 0.7); }); };
shot(141.3, (f, t) => { ctx.scene = SN; fallout(t, f, false); snU.h.value.setHex(0xd8d0b8); ctx.pos = V(lerp(-320, -280, f), 90, lerp(400, 360, f)); ctx.look = V(150, 50, 0); ctx.fov = 42; });
shot(146.5, (f, t) => { ctx.scene = SN; SN.fog.density = 0.0003; fallout(t, f, true); snU.h.value.setHex(0xd8d0b8); ctx.pos = V(lerp(-900, -820, f), 520, lerp(800, 740, f)); ctx.look = V(500, 0, -100); ctx.fov = 42; });
// --- Natur kommt zurück ---
shot(150.5, (f, t) => { ctx.scene = SC; setCity({ sky: "dusk", grow: 0.85, grass: 1, age: 0.9 }); herd(WOLVES, t, 150.5, 50, -8, 1.5, 4.5); ctx.pos = V(52.5, 1.2, 20); ctx.look = V(45.5, 1.1, -6); ctx.fov = 34; ctx.fov = 44; });
shot(158.3, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.9, grass: 1, age: 1 }); ctx.pos = V(lerp(-150, -90, f), 180, lerp(320, 260, f)); ctx.look = V(60, 0, -200); ctx.fov = 42; });
shot(161.4, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.03, grass: 0.15, age: 0.15 }); herd(DOGS, t, 161.4, 50, 0, 1.5, 2.6); ctx.pos = V(48.5, 0.7, 17); ctx.look = V(50, 0.5, 4); ctx.fov = 30; });
shot(168.5, (f, t) => { ctx.scene = SC; setCity({ sky: "day", grow: 0.04, grass: 0.2, age: 0.2 }); RATS.forEach((A, i) => { A.g.visible = true; const k = ((t - 168.5) * 0.5 + i * 0.17) % 1; A.g.position.set(41.4 + (i % 3) * 0.6, 0, 30 + k * 14); walk(A, t + i, 22); }); ctx.pos = V(43.2, 0.45, 47); ctx.look = V(41.5, 0.2, 36); ctx.fov = 40; });
shot(175.3, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: lerp(0.04, 0.07, f), grass: lerp(0.05, 0.85, K.eio(cl(f * 1.3))), age: 0.25 }); ctx.pos = V(47, lerp(1.4, 2.2, f), lerp(44, 40, f)); ctx.look = V(50, 0, 22); ctx.fov = 42; });
shot(185.4, (f, t) => { ctx.scene = SC; setCity({ sky: "day", grow: 0.1, grass: 0.85, age: 0.35 }); ctx.pos = V(lerp(52, 50, f), lerp(10, 7, f), lerp(80, 60, f)); ctx.look = V(50, 0, -40); ctx.fov = 42; });
shot(192.0, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: lerp(0.15, 0.8, K.eio(f)), grass: 1, age: lerp(0.4, 0.8, f) }); ctx.pos = V(lerp(-260, -220, f), lerp(280, 300, f), lerp(420, 380, f)); ctx.look = V(40, 0, -150); ctx.fov = 42; });
shot(196.3, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.85, grass: 1, age: 0.85 }); ctx.pos = V(lerp(46, 48, f), 2.2, lerp(80, 62, f)); ctx.look = V(50, 7, -80); ctx.fov = 44; });
shot(202.6, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.9, grass: 1, age: 0.9 }); herd(WOLVES, t, 202.6, 50, 2, 1.6, 4); ctx.pos = V(48, 0.9, 22); ctx.look = V(50, 0.9, 4); ctx.fov = 30; });
shot(206.2, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.9, grass: 1, age: 0.9 }); herd(WOLVES, t, 202.6, 50, 2, 1.6, 4); ctx.pos = V(lerp(38, 39, f), 4, lerp(32, 31, f)); ctx.look = V(50, 0.5, 8); ctx.fov = 40; });
shot(210.3, (f, t) => { ctx.scene = SC; setCity({ sky: "sun", grow: 0.92, grass: 1, age: 0.95 }); herd(DEER, t, 210.3, 47.5, 0, 1.3, 4); herd(HORSES, t, 210.3, 53, -6, 1.1, 6); ctx.pos = V(47, 1.4, 24); ctx.look = V(50, 1.5, 0); ctx.fov = 32; });
// --- Brücke ---
const collapse = (t, t0) => { deckSeg.forEach((D) => { D.g.position.y = 67; D.g.rotation.set(0, 0, 0); if (!D.mid) return; const k = cl((t - t0 - Math.abs(D.x) / 640 * 1.4) / 2.4); D.g.position.y = 67 - 100 * k * k; D.g.rotation.z = Math.sign(D.x || 1) * 0.5 * k; D.g.rotation.x = Math.sin(D.x) * 0.3 * k; });
  const snap = t > t0 + 0.2; cables.forEach((c) => (c.visible = !snap)); SUS.visible = !snap;
  SPLASH.forEach((S, i) => { const x = -560 + i * 38.6; const th = t0 + Math.abs(x) / 640 * 1.4 + 1.6; const k = cl((t - th) / 3); S.s.position.set(x, 10 + k * 60, (S.ph - 0.5) * 20); S.s.scale.setScalar(30 + k * 120); S.s.material.opacity = k > 0 ? 0.8 * (1 - k) : 0; }); };
shot(217.0, (f, t) => { ctx.scene = SB; collapse(t, 999); WB.u.time.value = t; fogBank.forEach((s) => (s.material.opacity = 0.5)); ctx.pos = V(lerp(-1500, -1380, f), lerp(120, 140, f), lerp(950, 860, f)); ctx.look = V(0, 110, 0); ctx.fov = 40; });
shot(223.1, (f, t) => { ctx.scene = SB; collapse(t, 999); WB.u.time.value = t; ctx.pos = V(lerp(585, 595, f), lerp(150, 162, f), lerp(75, 66, f)); ctx.look = V(640, 172, 0); ctx.fov = 40; });
shot(227.5, (f, t) => { ctx.scene = SB; collapse(t, 229.4); WB.u.time.value = t; fogBank.forEach((s) => (s.material.opacity = 0.45)); ctx.pos = V(-620, 130, 880); ctx.look = V(0, 50, 0); ctx.fov = 40; });
// --- Hochhäuser ---
const falls = (t) => { const k1 = cl((t - 244.6) / 2.8), k2 = cl((t - 247.3) / 3.0); heroT[0].P.rotation.x = -1.5 * k1 * k1; heroT[1].P.rotation.x = -1.5 * k2 * k2;
  DUST.forEach((D, i) => { const tw = i % 2 ? 247.6 : 245.6, z0 = i % 2 ? -330 : -260; const k = cl((t - tw - D.ph) / 4); D.s.position.set(80 + D.x * 160, 10 + k * 50, z0 + D.z * 120); D.s.scale.setScalar(40 + k * 160); D.s.material.opacity = k > 0 ? 0.7 * (1 - k) : 0; }); };
const shards = (t, t0) => { for (let i = 0; i < NS; i++) { const [a, b, c, d] = shS[i]; const k = t - t0 - d * 3; const y = 40 + a * 180 - (k > 0 ? 9.8 * k * k * 0.5 : 0); shP.set([65 + b * 2 - (k > 0 ? k * 3 : 0), Math.max(-5, y), -215 + c * 30], i * 3); } shG.attributes.position.needsUpdate = true; SHARDS.material.opacity = cl(t - t0) * 0.9; };
shot(234.0, (f, t) => { ctx.scene = SC; setCity({ sky: "storm", grow: 0.95, grass: 1, age: 1, rain: 0.35 }); falls(0); RAIN.userData.upd(ctx.pos || V(0, 0, 0), t, 6, 60, 2); ctx.pos = V(lerp(-200, -180, f), 40, lerp(-180, -190, f)); ctx.look = V(80, 120, -240); ctx.fov = 44; });
shot(237.5, (f, t) => { ctx.scene = SC; setCity({ sky: "storm", grow: 0.95, grass: 1, age: 1, rain: 0.4 }); falls(0); shards(t, 238.3); ctx.pos = V(lerp(10, 18, f), 60, lerp(-175, -180, f)); ctx.look = V(66, 120, -205); ctx.fov = 44; RAIN.userData.upd(ctx.pos, t, 6, 60, 2); });
shot(243.8, (f, t) => { ctx.scene = SC; setCity({ sky: "storm", grow: 0.95, grass: 1, age: 1, rain: 0.35 }); falls(t); ctx.pos = V(-210, 60, lerp(-170, -180, f)); ctx.look = V(80, 80, -300); ctx.fov = 44; RAIN.userData.upd(ctx.pos, t, 6, 60, 2); });
// --- Pyramiden ---
shot(251.2, (f, t) => { ctx.scene = SY; ctx.pos = V(lerp(560, 480, f), lerp(40, 55, f), lerp(560, 480, f)); ctx.look = V(-90, 70, 90); ctx.fov = 40; });
shot(254.7, (f, t) => { ctx.scene = SY; ctx.pos = V(lerp(150, 135, f), lerp(18, 26, f), lerp(205, 190, f)); ctx.look = V(10, 70, 0); ctx.fov = 40; });
shot(260.2, (f, t) => { ctx.scene = SY; const a = 0.55 + f * 0.25; ctx.pos = V(Math.cos(a) * 1300 - 150, 160, Math.sin(a) * 1300 + 200); ctx.look = V(-200, 60, 250); ctx.fov = 40; });
// --- Eiszeit, Schichten, Erde ---
shot(265.2, (f, t) => { ctx.scene = SI; glacier(lerp(-1350, 260, K.eio(f))); SNOW.position.set(ctx.pos ? 0 : 0, -((t * 15) % 200), 0); ctx.pos = V(lerp(-220, -170, f), lerp(60, 90, f), 520); ctx.look = V(0, 70, -250); SNOW.position.x = ctx.pos.x; SNOW.position.z = ctx.pos.z - 150; SNOW.position.y = ctx.pos.y - 100 - ((t * 15) % 100); ctx.fov = 42; });
shot(275.9, (f, t) => { ctx.scene = SS; const y = ourLayer.position.y; ctx.pos = V(lerp(-70, -12, K.eio(f)), lerp(y + 10, y + 1, K.eio(f)), lerp(90, 18, K.eio(f))); ctx.look = V(lerp(-30, -2, f), lerp(y - 4, y, f), 0); ctx.fov = 42; });
shot(283.3, (f, t) => { ctx.scene = SE; nlU.value = 0; EA.U.sun.value.copy(dirLL(15, 35)); ctx.pos = dirLL(18, 25).multiplyScalar(lerp(30, 33, f)); ctx.look = V(0, 0, 0); ctx.fov = 38; });
// --- Mond ---
shot(293.4, (f, t) => { ctx.scene = SM; ctx.pos = V(lerp(24, 19, f), lerp(5, 4, f), lerp(30, 25, f)); ctx.look = V(-2, 5, -6); ctx.fov = 42; });
shot(296.8, (f, t) => { ctx.scene = SM; const h = hero.position; ctx.pos = h.clone().add(V(lerp(0.55, 0.42, f), lerp(0.5, 0.36, f), lerp(0.75, 0.55, f))); ctx.look = h.clone(); ctx.fov = 40; });
shot(301.7, (f, t) => { ctx.scene = SM; ctx.pos = V(lerp(16, 14.5, f), 1.0, lerp(4.5, 3.6, f)); ctx.look = V(0, 1.4, -1); ctx.fov = 42; });
shot(308.4, (f, t) => { ctx.scene = SM; ctx.pos = V(lerp(4.5, 4.0, f), 0.55, lerp(11.5, 10.8, f)); ctx.look = V(-10, 6, -14); ctx.fov = 44; });
shot(314.5, (f, t) => { ctx.scene = SM; const h = hero.position; MICRO.forEach((M) => { const k = ((t - 314.5) * 0.45 + M.ph) % 1; M.s.position.set(h.x + M.dx, h.y + 0.01 + (k < 0.08 ? (0.08 - k) * 3 : 0), h.z + M.dz); M.s.scale.setScalar(k < 0.12 ? 0.06 + k : 0.02); M.s.material.opacity = k < 0.12 ? 1 - k / 0.12 : 0; }); ctx.pos = h.clone().add(V(0.5, 0.42, 0.62)); ctx.look = h.clone(); ctx.fov = 44; });
shot(319.0, (f, t) => { ctx.scene = SM; ctx.pos = V(lerp(17, 15, f), 2.4, lerp(14, 12, f)); ctx.look = V(4, 1.6, 1); ctx.fov = 44; });
shot(322.4, (f, t) => { ctx.scene = SM; const k = K.eio(f); ctx.pos = V(lerp(15, 26, k), lerp(2.4, 9, k), lerp(12, 26, k)); ctx.look = V(lerp(4, -60, k), lerp(1.6, 40, k), lerp(1, -200, k)); ctx.fov = 44; });
shot(330.0, (f, t) => { ctx.scene = SE; nlU.value = 0; EA.U.sun.value.copy(dirLL(15, 35)); const a = 25 + f * 10; ctx.pos = dirLL(15, a).multiplyScalar(lerp(31, 36, f)); ctx.look = V(0, 0, 0); ctx.fov = 38; });
// ================= Beschriftungen =================
label("Stromnetz", stromO, 0, { t0: 36.2, t1: 45.2 }); label("Milchstraße", mwO, 0, { t0: 71.6, t1: 78.4 }); label("Golden Gate Bridge", ggTop, 0, { t0: 217.6, t1: 222.9 });
label("unsere Spur", ourLayer, 0, { t0: 279.2, t1: 283.1 }); label("Apollo-Landestelle", lmO, 0, { t0: 319.4, t1: 322.2 });
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.32, 0.86); E.grade.uniforms.flash.value = 0; cam.aspect = FMT.W / FMT.H;
  // Grundzustand
  nlU.value = 1; EA.U.sun.value.copy(NIGHT_SUN); seL.position.copy(EA.U.sun.value).multiplyScalar(1000); EA.clouds.rotation.y = t * 0.004; GRID.forEach((g) => (g.m.material.opacity = 0)); FIRES.forEach((s) => (s.material.opacity = 0));
  [...WOLVES, ...DOGS, ...DEER, ...HORSES, ...RATS].forEach((A) => (A.g.visible = false)); BIRDS.material.opacity = 0; SHARDS.material.opacity = 0; DUST.forEach((D) => (D.s.material.opacity = 0)); heroT.forEach((h) => (h.P.rotation.x = 0));
  WT.mesh.position.y = -1; redL.material.opacity = 0; greenL.material.opacity = 0; WT.u.time.value = t;
  steam(t, 0); DIESEL.forEach((D) => (D.s.material.opacity = 0)); FIRE.forEach((F) => (F.s.material.opacity = 0)); SMOKE.forEach((S) => (S.s.material.opacity = 0)); snU.h.value.setHex(0xd5dfe5); SN.fog.density = 0.0007;
  waterP.position.y = -0.6; poolG.material.opacity = 0.5; emerL.intensity = 0; emerS.material.opacity = 0; PSTEAM.forEach((S) => (S.s.material.opacity = 0));
  SPLASH.forEach((S) => (S.s.material.opacity = 0)); MICRO.forEach((M) => (M.s.material.opacity = 0)); EAm.group.rotation.y = 1.5;
  ctx = { scene: SE, pos: V(0, 0, 30), look: V(0, 0, 0), fov: 36 };
  let i = 0; while (i < SHOTS.length - 1 && t >= SHOTS[i + 1][0] - 0.05) i++;
  const t0 = SHOTS[i][0], t1 = i < SHOTS.length - 1 ? SHOTS[i + 1][0] : END; SHOTS[i][1](prog(t, t0, Math.max(0.1, t1 - t0)), t);
  seL.position.copy(EA.U.sun.value).multiplyScalar(1000);
  const sp = ctx.pos.clone().add(shake(t, 0.003 * ctx.pos.distanceTo(ctx.look)));
  cam.fov = FV(ctx.fov); cam.near = ctx.scene === SM ? 0.02 : 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(sp); cam.lookAt(ctx.look);
  E.render(ctx.scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(53.6, 58.2, "Nach wenigen Stunden" + sub("weltweit dunkel")); seg(86.9, 89.1, "New York" + sub("U-Bahn")); seg(96.4, 99.8, "Nach 2 Tagen" + sub("U-Bahn unter Wasser"));
  seg(114.6, 118.6, "Nach 1 Woche" + sub("Diesel leer")); seg(121.4, 126.8, "über 400" + sub("Atomreaktoren")); seg(141.5, 146.3, "Nach wenigen Wochen" + sub("strahlende Wolken ☢️"));
  seg(175.5, 179.7, "Erster Frühling 🌱"); seg(192.3, 196.1, "Nach Jahrzehnten" + sub("Wälder in den Straßen 🌲")); seg(202.9, 206.1, "Wölfe 🐺" + sub("wie in Tschernobyl"));
  seg(217.3, 222.9, "Nach Jahrhunderten" + sub("Brücken stürzen ein")); seg(254.9, 259.9, "über 4.000 Jahre" + sub("und sie stehen immer noch")); seg(265.4, 268.8, "In 10.000 Jahren" + sub("neue Eiszeit ❄️"));
  seg(283.5, 287.7, "Nach Millionen Jahren"); seg(301.9, 306.6, "12 Astronauten" + sub("1969 bis 1972")); seg(310.8, 314.4, "Millionen Jahre" + sub("kein Wind, kein Regen"));
  word(wh, wa); cap(t);
};
