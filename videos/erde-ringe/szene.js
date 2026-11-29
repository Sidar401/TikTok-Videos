const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(661);
// @modelle
const ringT = await tex("saturn_ring.png");
const R = 100, RIN = 125, ROUT = 290;
const sunDir = V(1, 0, 0.35).normalize();
const ringMat = () => new THREE.ShaderMaterial({ uniforms: { tex: { value: ringT }, sun: { value: sunDir }, R: { value: R }, inner: { value: RIN }, outer: { value: ROUT }, bright: { value: 1 } }, transparent: true, depthWrite: false, side: THREE.DoubleSide,
  vertexShader: `varying vec3 vW;void main(){vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader: `uniform sampler2D tex;uniform vec3 sun;uniform float R,inner,outer,bright;varying vec3 vW;void main(){float r=length(vW.xz);float k=clamp((r-inner)/(outer-inner),0.,1.);vec4 c=texture2D(tex,vec2(k,.5));
    float p=dot(vW,sun);float d=length(vW-sun*p);float sh=(p<0.&&d<R)?0.06:1.;float a=c.a*smoothstep(0.,.03,k)*(1.-smoothstep(.97,1.,k));gl_FragColor=vec4(c.rgb*1.25*sh*bright,a*.95);}` });
const makeRing = (scene) => { const m = new THREE.Mesh(new THREE.RingGeometry(RIN, ROUT, 512, 8), ringMat()); m.rotation.x = -Math.PI / 2; scene.add(m); return m; };
// ================= Weltall: Erde mit Ringen =================
const so = new THREE.Scene(); K.stars(so, 10000, -1, 60000, 1.7).material.opacity = 0.75; so.add(new THREE.AmbientLight(0x30343e, 0.4));
const lo = new THREE.DirectionalLight(0xfff2e0, 2.2); lo.position.copy(sunDir).multiplyScalar(1000); so.add(lo); K.sprite(so, K.glowTex("rgba(255,235,200,1)"), 3000, sunDir.clone().multiplyScalar(30000), 0.9);
const EA = K.earth(so, { day, night, topo }, R); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93); EA.U.sun.value = sunDir.clone();
const RING = makeRing(so); const EQ = new THREE.Mesh(new THREE.TorusGeometry(R * 1.003, 0.35, 8, 256), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0, toneMapped: false })); EQ.rotation.x = Math.PI / 2; so.add(EQ); const eqO = new THREE.Object3D(); eqO.position.set(0, 0, R * 1.02); so.add(eqO);
const SH = new THREE.Mesh(new THREE.SphereGeometry(R * 1.006, 96, 32, 0, Math.PI * 2, Math.PI / 2 - 0.8, 0.45), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0, depthWrite: false })); so.add(SH);
const craters = []; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 + 0.2; const s = K.sprite(so, K.glowTex("rgba(255,90,60,1)"), 6, V(Math.cos(a) * R * 1.01, (K.rnd() - 0.5) * 18, Math.sin(a) * R * 1.01), 0); craters.push(s); }
const sat = new THREE.Group(); sat.add(new THREE.Mesh(new THREE.BoxGeometry(1.2, 1.2, 1.6), MO.plain(0xd5d7da, 0.4, 0.4))); for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.05, 1.2), MO.cellM()); p.position.x = s * 2.3; sat.add(p); } so.add(sat);
const peb = []; { K.reseed(9); for (let i = 0; i < 4000; i++) { const r = lerp(RIN, ROUT, K.rnd()), a = K.rnd() * 0.2 - 0.1; peb.push(Math.cos(a) * r, (K.rnd() - 0.5) * 0.8, Math.sin(a) * r); } }
const pg = new THREE.BufferGeometry(); pg.setAttribute("position", new THREE.Float32BufferAttribute(peb, 3)); const PEB = new THREE.Points(pg, new THREE.PointsMaterial({ color: 0xd8d0c0, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0 })); so.add(PEB);
const boom = K.sprite(so, K.glowTex("rgba(255,200,140,1)"), 4, V(0, 0, 0), 0);
// ================= Himmel von der Erdoberfläche =================
const sk = new THREE.Scene(); sk.add(new THREE.AmbientLight(0x404858, 0.6)); const lk = new THREE.DirectionalLight(0xfff2e0, 1.6); lk.position.copy(sunDir).multiplyScalar(1000); sk.add(lk);
const SKY = K.sky(sk, 0x2a5a9a, 0x6a9ad0, 0xcfe0ee, 3000); const SST = K.stars(sk, 4000, 0.05, 2900, 1.6); SKY.add(SST); sk.remove(SST);
const ground = new THREE.Mesh(new THREE.SphereGeometry(R, 256, 128), new THREE.MeshStandardMaterial({ color: 0x2f3a28, roughness: 1 })); sk.add(ground);
const RING2 = makeRing(sk); const RLINE = new THREE.Mesh(new THREE.TorusGeometry((RIN + ROUT) / 2, 0.08, 6, 512), new THREE.MeshBasicMaterial({ color: 0xf2ead8, toneMapped: false })); RLINE.rotation.x = Math.PI / 2; RLINE.scale.set(1, 1, 1); sk.add(RLINE); const southO = new THREE.Object3D(); sk.add(southO);
const obs = (lat, lon) => { const a = lat * Math.PI / 180, b = lon * Math.PI / 180; const up = V(Math.cos(a) * Math.cos(b), Math.sin(a), Math.cos(a) * Math.sin(b)); const south = V(Math.sin(a) * Math.cos(b), -Math.cos(a), Math.sin(a) * Math.sin(b)); return { up, south, P: up.clone().multiplyScalar(R + 0.03) }; };
const skyAt = (o, alt, az, k) => { const east = o.south.clone().cross(o.up).negate(); const dir = o.south.clone().multiplyScalar(Math.cos(alt) * Math.cos(az)).add(east.clone().multiplyScalar(Math.cos(alt) * Math.sin(az))).add(o.up.clone().multiplyScalar(Math.sin(alt)));
  SKY.position.copy(o.P); SKY.quaternion.setFromUnitVectors(V(0, 1, 0), o.up); cam.up.copy(o.up); return dir; };
const CITY = new THREE.Group(); sk.add(CITY); { K.reseed(31); const m = new THREE.MeshStandardMaterial({ color: 0x0b0e14, roughness: 0.9, emissiveMap: K.windowsTex(0.12, true), emissive: 0xffffff, emissiveIntensity: 0 }); CITY.userData.m = m;
  for (let i = 0; i < 90; i++) { const a = (K.rnd() - 0.5) * 2.6, d = 1.2 + K.rnd() * 2.2, h = 0.04 + Math.pow(K.rnd(), 2.2) * 0.32, w = 0.05 + K.rnd() * 0.12; const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, w), m); b.position.set(Math.sin(a) * d, h / 2 - 0.02, -Math.cos(a) * d); b.rotation.y = -a; CITY.add(b); } }
const placeCity = (o) => { const east = o.up.clone().cross(o.south).negate(); const M = new THREE.Matrix4().makeBasis(east, o.up, o.south.clone().negate()); CITY.position.copy(o.up).multiplyScalar(R); CITY.quaternion.setFromRotationMatrix(M); };
const setSky = (day) => { const u = SKY.material.uniforms; u.t.value.setRGB(lerp(0.01, 0.17, day), lerp(0.015, 0.35, day), lerp(0.04, 0.62, day)); u.m.value.setRGB(lerp(0.03, 0.42, day), lerp(0.04, 0.6, day), lerp(0.1, 0.82, day)); u.h.value.setRGB(lerp(0.08, 0.8, day), lerp(0.08, 0.86, day), lerp(0.14, 0.92, day)); SST.material.opacity = 0.8 * (1 - day); };
// ===== Zeiten =====
const tDann = W("dann"), tUnd = W("und", 6.2), tDie = W("die", 10.8), tVon = W("von", 17.4), tWas = W("was", 23.1), tAntw = W("die", 27.8), tNachts = W("nachts"), tNur = W("nur", 37.3), tIm = W("im", 41.9), tAm = W("am", 48.6), tUndR = W("und", 53.5), tFor = W("forscher"), tSpur = W("spuren"), tZu = W("zu", 70.1), END = 74.4, KARTE = 10.85;
label("Äquator", eqO, 1, { t0: W("äquator") - 0.1, t1: tVon - 0.1, size: 50, gap: 14 }); label("Süden", southO, 1, { t0: tVon + 0.5, t1: tWas - 0.1, size: 48, gap: 0 });
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.3, 0.86);
  let scene = so, pos = V(300, 120, 420), look = V(0, 0, 0), fov = 40; cam.up.set(0, 1, 0); EA.group.rotation.y = 2.0 + t * 0.02; EA.clouds.rotation.y = t * 0.01; RING.material.uniforms.bright.value = 1; RING.visible = true;
  EQ.material.opacity = 0; SH.material.opacity = 0; craters.forEach((c) => (c.material.opacity = 0)); sat.visible = false; PEB.material.opacity = 0; boom.material.opacity = 0;
  const space = (a, d, y) => { pos = V(Math.sin(a) * d, y, Math.cos(a) * d); };
  const sky = (lat, alt, az, day, f) => { scene = sk; const o = obs(lat, 0); const dir = skyAt(o, alt, az); setSky(day); placeCity(o); CITY.visible = true; CITY.userData.m.emissiveIntensity = 0.2 * (1 - day); RING2.material.uniforms.bright.value = lerp(1.0, 1.5, day); RLINE.visible = false; pos = o.P.clone(); look = o.P.clone().add(dir.multiplyScalar(100)); southO.position.copy(o.P).add(skyAt(o, 0.35, 0).multiplyScalar(300)); };
  if (t < tDann - 0.05) { const f = prog(t, 0, tDann); space(0.9 + f * 0.25, lerp(520, 460, f), lerp(150, 110, f)); }
  else if (t < tUnd - 0.05) { const f = prog(t, tDann, tUnd - tDann); sky(50, lerp(0.26, 0.34, f), lerp(-0.25, -0.1, f), 1, f); fov = 112; }
  else if (t < tDie - 0.05) { const f = prog(t, tUnd, tDie - tUnd); RING.material.uniforms.bright.value = 0.5 + 0.5 * Math.sin(t * 2.5) ** 2; space(-0.3 + f * 0.3, 600, 260); }
  else if (t < tVon - 0.05) { const f = prog(t, tDie, tVon - tDie); EQ.material.opacity = 0.9 * cl((t - W("äquator") + 0.2) / 0.5); space(0.3 + f * 0.4, 420, lerp(70, 40, f)); }
  else if (t < tAntw - 0.05) { const f = prog(t, tVon, tAntw - tVon); sky(50, 0.3, lerp(-0.35, 0.35, f), 0.85, f); fov = 112; }
  else if (t < tNachts - 0.05) { const f = prog(t, tAntw, tNachts - tAntw); sky(50, 0.3, lerp(0.3, -0.1, f), 1, f); fov = 112; }
  else if (t < tIm - 0.05) { const f = prog(t, tNachts, tIm - tNachts); scene = sk; const o = obs(50, 180 + 20); placeCity(o); CITY.visible = true; CITY.userData.m.emissiveIntensity = 1.2; const dir = skyAt(o, 0.3, lerp(-0.4, 0.4, f)); setSky(0); RING2.material.uniforms.bright.value = 1.3; RLINE.visible = false; pos = o.P.clone(); look = o.P.clone().add(dir.multiplyScalar(100)); fov = 112; }
  else if (t < tAm - 0.05) { const f = prog(t, tIm, tAm - tIm); SH.material.opacity = 0.6 * cl((t - tIm - 0.6) / 1); SH.rotation.y = -0.2; space(0.25 + f * 0.2, 330, 200); look = V(0, 40, 0); }
  else if (t < tUndR - 0.05) { const f = prog(t, tAm, tUndR - tAm); scene = sk; const o = obs(0, 10); const east = o.south.clone().cross(o.up).negate(); setSky(0.9); RLINE.visible = true; CITY.visible = false; SKY.position.copy(o.P); SKY.quaternion.setFromUnitVectors(V(0, 1, 0), o.up); pos = o.P.clone(); look = o.P.clone().add(o.up.clone().multiplyScalar(100)).add(east.clone().multiplyScalar(lerp(-30, 30, f))); cam.up.copy(o.south); fov = 70; }
  else if (t < tFor - 0.05) { const f = prog(t, tUndR, tFor - tUndR); RING.visible = true; PEB.material.opacity = 0.9; sat.visible = true; const sp = V(lerp(RIN + 20, RIN + 60, f), 0.3, lerp(-14, 6, f)); sat.position.copy(sp); sat.rotation.set(t, t * 0.7, 0); const kb = cl((f - 0.55) / 0.25); boom.position.copy(sp); boom.material.opacity = kb > 0 ? (1 - kb) : 0; boom.scale.setScalar(4 + 30 * kb); sat.visible = kb < 0.3; pos = sp.clone().add(V(-18, 9, 26)); look = sp.clone(); fov = 44; }
  else if (t < tZu - 0.05) { const f = prog(t, tFor, tZu - tFor); RING.material.uniforms.bright.value = 0.6; craters.forEach((c, i) => (c.material.opacity = cl((t - tSpur - i * 0.12) / 0.4))); space(1.2 + f * 0.6, 470, 90); }
  else { const f = prog(t, tZu, END - tZu); space(1.9 + f * 0.25, lerp(500, 540, f), 140); }
  cam.fov = fov; cam.near = scene === sk ? 0.01 : 1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  seg(tVon + 0.2, tWas - 0.1, "🇩🇪 Blick nach Süden"); seg(W("ja", 28.8) - 0.1, tNachts - 0.1, "☀️ sogar am Tag"); seg(tIm + 0.3, tAm - 0.1, "❄️ Ring-Schatten im Winter");
  seg(W("steinchen") - 0.3, tFor - 0.1, "💥 Satelliten in Gefahr"); seg(W("vierhundertsechzig") - 0.2, tZu - 0.1, "⏳ vor 460 Mio. Jahren");
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
