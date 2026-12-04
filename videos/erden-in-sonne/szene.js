// Wie viele Erden passen in die Sonne? (Longform, Look wie demo-groesse, ruhige Kamera)
const sc = new THREE.Scene();
const st = K.stars(sc, 3000, -1, 30000, 1.6); st.material.opacity = 0.45;
const Ld = V(1, 0.25, 0.85).normalize();
const sunL = new THREE.DirectionalLight(0xfff6ea, 3.4); sunL.position.copy(Ld.clone().multiplyScalar(100)); sc.add(sunL); sc.add(new THREE.AmbientLight(0x223040, 0.25));
const ball = async (f, r) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 128, 96), new THREE.MeshStandardMaterial({ map: await tex(f), roughness: 1, metalness: 0 })); sc.add(m); return m; };
const R = { er: 6.37, ju: 69.9, so: 695.7 };
const EA = K.earth(sc, { day, night, topo }, R.er); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
const jup = await ball("jupiter.jpg", R.ju);
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(R.so, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.6, 1.15, 0.8), toneMapped: false })); sc.add(sun);
const glow = K.sprite(sc, K.glowTex("rgba(255,140,40,.55)"), R.so * 3.0, V(0, 0, -60), 0.9);
label("Erde", EA.group, R.er, { t0: 22, t1: 37 });
label("Jupiter", jup, R.ju, { t0: 64, t1: 74 });
label("Sonne", sun, R.so, { t0: 0, t1: 22, size: 110 });

// Szenen: [von, bis, Objekt, Kamera-Abstand, Wort-Einblendungen [von, bis, HTML]]
const SZ = [
  [0, 22, "sun", 2300, [[6, 22, "Die Sonne: 1,4 Mio. km breit"]]],
  [22, 37, "erde", 40, [[22, 31, "Erde: 12.700 km"], [31, 37, "Sonne = 109 × Erde"]]],
  [37, 52, "sun", 4300, [[40, 52, "1,3 Mio. Erden passen rein"]]],
  [52, 64, "sun", 2300, [[55, 65, "300.000 × Erde Gewicht"]]],
  [64, 74, "jup", 260, [[65, 74, "Wie viele Erden in Jupiter?"]]],
  [74, 87, "sun", 1800, [[77, 87, "15 Mio. Grad im Kern"]]],
  [87, 100, "sun", 1800, [[88, 100, "8 Min. 20 s bis zu uns"]]],
  [100, 113, "sun", 2600, [[101, 113, "130 Jahre mit dem Auto"]]],
  [113, 125, "jup", 260, [[114, 125, "1.300 Erden"]]],
  [125, 147, "sun", 2300, [[127, 147, "Mond passt genau vor die Sonne"]]],
  [147, 157, "sun", 2300, [[148, 157, "Sonne: 4,5 Mrd. Jahre"]]],
  [157, 165, "erde", 60, [[157, 165, "Januar: Erde am nächsten"]]],
  [165, 180, "sun", 2300, [[166, 180, "In ferner Zukunft: roter Riese"]]],
  [180, 200, "sun", 1800, [[186, 200, "Seit Milliarden Jahren"]]],
  [200, 212, "sun", 1800, [[201, 212, "4 Mio. Tonnen pro Sekunde"]]],
  [212, 232, "sun", 2300, [[218, 232, "Sonnenwind: Polarlichter"]]],
  [232, 246, "sun", 3000, [[233, 246, "Die Sonne dreht sich: 25 Tage"]]],
  [246, 256, "sun", 3000, [[247, 256, "230 Mio. Jahre um die Milchstraße"]]],
  [256, 266, "sun", 2000, [[256, 266, "Fußball-Sonne: Erde = Stecknadelkopf"]]],
  [266, 281, "sun", 2300, [[267, 281, "Erde 24 m entfernt im Garten"]]],
  [281, 300, "sun", 4300, []],
];
const OBJ = { sun: [sun, glow], erde: [EA.group], jup: [jup] };
const pos = { sun: [0, 0, 0], erde: [0, 0, 0], jup: [0, 0, 0] };
const HIDE = () => { [sun, glow, EA.group, jup].forEach((o) => (o.visible = false)); };

renderAt = (t) => {
  E.look([1.0, 1.0, 1.0], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  let s = SZ[SZ.length - 1];
  for (const x of SZ) if (t >= x[0] && t < x[1]) { s = x; break; }
  HIDE();
  OBJ[s[2]].forEach((o) => (o.visible = true));
  if (s[2] === "sun") { sun.visible = true; glow.visible = true; }
  const d = s[3] * (1 + 0.03 * K.prog(t, s[0], s[1] - s[0]));
  const k = (s[2] === "erde") ? 0 : 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(k, d * 0.05, d); cam.lookAt(0, -d * 0.02, 0);
  sun.rotation.y = t * 0.02; EA.mesh.rotation.y = t * 0.15; EA.clouds.rotation.y = t * 0.17; jup.rotation.y = t * 0.06;
  E.render(sc, t); updLabels(t);
  let html = "", a = 0;
  for (const w of s[4]) if (t >= w[0] && t < w[1]) { html = w[2]; a = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, a);
};
