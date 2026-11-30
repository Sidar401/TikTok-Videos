const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
K.reseed(5);
// @modelle
// Neuer Look (30.11.): echte NASA-Oberfläche, hartes Licht, ruhige Kamera, wenig Text
const euT = await tex("europa_nasa.jpg"), jupT = await tex("jupiter.jpg"), rockT = await tex("moon.jpg");
E.R.localClippingEnabled = true;
const sc = new THREE.Scene(); K.stars(sc, 1800, -1, 50000, 1.4).material.opacity = 0.22;
const SUN = V(-1, 0.18, 0.35).normalize(); const L = new THREE.DirectionalLight(0xfff6ec, 4.2); L.position.copy(SUN).multiplyScalar(500); sc.add(L); sc.add(new THREE.AmbientLight(0x1a1d24, 0.08));
const JP = V(38, 14, -95); const JUP = new THREE.Mesh(new THREE.SphereGeometry(30, 192, 128), new THREE.MeshStandardMaterial({ map: jupT, roughness: 1 })); JUP.position.copy(JP); sc.add(JUP);
const fill = new THREE.DirectionalLight(0xffd9a8, 0.12); fill.position.copy(JP.clone().normalize()).multiplyScalar(500); sc.add(fill);
const EU = new THREE.Group(); sc.add(EU); const surfMat = new THREE.MeshStandardMaterial({ map: euT, bumpMap: euT, bumpScale: 0.008, roughness: 1 });
const SURF = new THREE.Mesh(new THREE.SphereGeometry(1, 256, 192), surfMat); EU.add(SURF);
const cutMat = surfMat.clone(); cutMat.clippingPlanes = [new THREE.Plane(V(0, 0, -1), 0)];
// Querschnitt: Eis, Ozean, Gestein (halb aufgeschnitten)
const cut = new THREE.Plane(V(0, 0, -1), 0); const CUT = new THREE.Group(); EU.add(CUT);
const layer = (r, col, rough, em = 0) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 160, 120), new THREE.MeshStandardMaterial({ color: col, roughness: rough, emissive: col, emissiveIntensity: em, side: THREE.DoubleSide, clippingPlanes: [cut] })); CUT.add(m); return m; };
const ICE = layer(0.995, 0xe8eef5, 0.6, 0.05), OCE = layer(0.95, 0x1d5a8a, 0.25, 0.25), ROCK = layer(0.86, 0x6a5a4a, 0.95, 0.02); ROCK.material.map = rockT;
const capM = (r, col, em) => { const m = new THREE.Mesh(new THREE.CircleGeometry(r, 128), new THREE.MeshStandardMaterial({ color: col, roughness: 0.6, emissive: col, emissiveIntensity: em })); m.position.z = 0.001; CUT.add(m); return m; };
const cap1 = capM(0.995, 0xdfe8f2, 0.12), cap2 = capM(0.95, 0x1f6aa5, 0.35), cap3 = capM(0.86, 0x8a7258, 0.06); cap3.material.map = rockT; cap2.position.z = 0.002; cap3.position.z = 0.003;
const iceO = new THREE.Object3D(), oceO = new THREE.Object3D(), rockO = new THREE.Object3D(); iceO.position.set(-0.7, 0.7, 0.01); oceO.position.set(0.7, -0.55, 0.01); rockO.position.set(0, 0, 0.01); [iceO, oceO, rockO].forEach((o) => CUT.add(o));
const life = []; K.reseed(12); for (let i = 0; i < 70; i++) { const a = K.rnd() * 6.283, r = 0.875 + K.rnd() * 0.065; const s = K.sprite(CUT, K.glowTex("rgba(120,255,220,1)"), 0.035, V(Math.cos(a) * r, Math.sin(a) * r, 0.01), 0); life.push(s); }
const plumes = [V(0.3, 0.2, 1), V(-0.2, 0.45, 0.9)].map((d) => K.sprite(SURF, K.glowTex("rgba(210,230,255,.45)"), 0.16, d.normalize().multiplyScalar(1.05), 0));
// Europa Clipper
const CL = new THREE.Group(); sc.add(CL); { const body = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.22, 32), MO.plain(0x8f959d, 0.5, 0.5)); body.rotation.z = Math.PI / 2; CL.add(body);
  const gold = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.1, 0.1), MO.mliM()); gold.position.x = -0.12; CL.add(gold);
  const dish = new THREE.Mesh(new THREE.SphereGeometry(0.11, 40, 12, 0, Math.PI * 2, 0, 0.55), MO.plain(0xeeeeee, 0.3, 0.4, 0.4, { side: THREE.DoubleSide })); dish.rotation.z = -Math.PI / 2; dish.position.x = 0.12; CL.add(dish);
  for (const s of [-1, 1]) { const w = new THREE.Group(); w.position.z = s * 0.07; CL.add(w); for (let k = 0; k < 5; k++) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.004, 0.09), MO.cellM()); p.position.z = s * (0.06 + k * 0.095); w.add(p); } } }
CL.scale.setScalar(0.6); const clO = new THREE.Object3D(); CL.add(clO); clO.position.set(0, 0.06, 0);
// ===== Zeiten =====
const tDas = W("das", 2.6), tSeine = W("seine"), tDoch = W("doch"), tFor = W("forscher"), tWarum = W("warum"), tDasE = W("das", 29.2), tDie = W("die", 33.7), tWas = W("was", 39.7), tDenn = W("denn"), tGen = W("genau"), tIhre = W("ihre"), tZu = W("zu", 61.3), END = 65.5, KARTE = 12.39;
label("Eis", iceO, 0.01, { t0: tDoch + 0.6, t1: tFor - 0.1, size: 54, gap: 10 }); label("Ozean", oceO, 0.01, { t0: tDoch + 1.2, t1: tFor - 0.1, size: 54, gap: 10 }); label("Gestein", rockO, 0.01, { t0: tDoch + 1.8, t1: tFor - 0.1, size: 50, gap: 10 });
label("Europa Clipper", clO, 0.05, { t0: tIhre + 0.3, t1: tZu - 0.1, size: 52, gap: 16 });
const logo = (f, h = 70) => `<div style="display:inline-block;background:#fff;border-radius:18px;padding:12px 24px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const WORDEL = document.getElementById("word");
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  SURF.visible = true; CUT.visible = false; CL.visible = false; EU.scale.setScalar(1); EU.position.set(0, 0, 0); SURF.rotation.y = 0.4 + t * 0.016; JUP.rotation.y = t * 0.01; plumes.forEach((p) => (p.material.opacity = 0)); life.forEach((s) => (s.material.opacity = 0));
  let pos, look = V(0, 0, 0), fov = 34;
  const orbit = (a, d, y) => V(Math.sin(a) * d, y, Math.cos(a) * d);
  const showCut = (k) => { CUT.visible = true; SURF.material = cutMat; SURF.rotation.y = 0.4; };
  SURF.material = surfMat;
  if (t < tDas - 0.05) { const f = K.eio(prog(t, 0, tDas)); pos = orbit(lerp(-0.1, -0.3, f), lerp(3.2, 3.6, f), 0.5); look = V(0.4, 0.3, -2); }
  else if (t < tSeine - 0.05) { const f = K.eio(prog(t, tDas, tSeine - tDas)); pos = orbit(lerp(-0.3, -0.5, f), lerp(5.0, 7.5, f), lerp(0.4, 0.9, f)); look = V(lerp(0, 3, f), lerp(0, 1.4, f), lerp(0, -9, f)); }
  else if (t < tDoch - 0.05) { const f = K.eio(prog(t, tSeine, tDoch - tSeine)); pos = orbit(lerp(0.15, -0.15, f), lerp(3.4, 3.1, f), 0.7); look = V(0, 0.1, 0); }
  else if (t < tWarum - 0.05) { const f = K.eio(prog(t, tDoch, tWarum - tDoch)); showCut(); pos = V(lerp(-5.4, -4.9, f), lerp(1.7, 1.4, f), lerp(3.6, 4.2, f)); look = V(0, -0.05, 0); }
  else if (t < tDasE - 0.05) { const f = prog(t, tWarum, tDasE - tWarum); const a = f * 2.2; EU.position.set(Math.cos(a) * 6 - 4, 0, Math.sin(a) * 2); EU.scale.set(1 + 0.04 * Math.sin(t * 3), 1 - 0.03 * Math.sin(t * 3), 1); pos = V(-4, 2.5, 13); look = V(4, 1, -20); fov = 40; }
  else if (t < tDie - 0.05) { const f = K.eio(prog(t, tDasE, tDie - tDasE)); showCut(); pos = V(lerp(-3.0, -2.7, f), lerp(1.8, 1.6, f), lerp(2.2, 2.1, f)); look = V(-0.45, 0.5, 0); fov = 34; }
  else if (t < tWas - 0.05) { const f = K.eio(prog(t, tDie, tWas - tDie)); plumes.forEach((p, i) => { p.material.opacity = cl((t - W("wasser", 37) + 0.2) / 0.8) * 0.6; p.scale.setScalar(0.14 + 0.03 * Math.sin(t + i)); }); pos = orbit(lerp(0.0, -0.25, f), lerp(2.7, 2.5, f), 0.75); look = V(-0.1, 0.25, 0); }
  else if (t < tDenn - 0.05) { const f = K.eio(prog(t, tWas, tDenn - tWas)); pos = orbit(lerp(-0.3, -0.45, f), 6.0, 0.6); look = V(1.8, 1, -6); }
  else if (t < tIhre - 0.05) { const f = K.eio(prog(t, tDenn, tIhre - tDenn)); showCut(); life.forEach((s, i) => { s.material.opacity = cl((t - tDenn - 0.8 - i * 0.03) / 0.6) * (0.5 + 0.5 * Math.sin(t * 2 + i)); }); pos = V(lerp(-4.6, -4.2, f), lerp(0.9, 0.8, f), lerp(3.2, 3.0, f)); look = V(0.1, -0.05, 0); }
  else if (t < tZu - 0.05) { const f = prog(t, tIhre, tZu - tIhre); CL.visible = true; CL.position.set(lerp(-1.8, 1.6, f), lerp(1.45, 1.2, f), lerp(1.0, 0.6, f)); CL.rotation.set(0.2, -0.4, 0.05); pos = V(CL.position.x - 0.9, CL.position.y + 0.35, CL.position.z + 1.6); look = CL.position.clone().add(V(0.3, -0.25, -0.6)); fov = 36; }
  else { const f = K.eio(prog(t, tZu, END - tZu)); pos = orbit(-0.45 + 0.1 * f, lerp(5.5, 7.0, f), lerp(0.4, 0.8, f)); look = V(lerp(1, 4, f), lerp(0.5, 2, f), lerp(-3, -12, f)); }
  pos.add(shake(t, 0.005 * pos.length())); cam.fov = fov; cam.near = 0.01; cam.far = 100000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(sc, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.5) * (1 - cl((t - b + 0.5) / 0.4)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(tDas + 0.3, tSeine - 0.1, "Europa" + sub("ein Mond des Jupiter")); seg(W("minus") - 0.2, tDoch - 0.1, "−160 °C"); seg(W("doppelt") - 0.2, tWarum - 0.1, "2× so viel Wasser" + sub("wie alle Meere der Erde"));
  seg(W("fünfzehn") - 0.2, tDie - 0.1, "15–25 km Eis"); seg(W("nasa", 49) - 0.2, tIhre - 0.1, logo("nasa.svg")); seg(W("zweitausenddreißig") - 0.2, tZu - 0.1, "Ankunft 2030");
  WORDEL.style.top = (t >= KARTE && t < KARTE + 5.4) ? "300px" : "";
  word(wh, wa); cap(t);
};
