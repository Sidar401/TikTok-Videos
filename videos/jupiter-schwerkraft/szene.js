// Jupiter: größter Planet, starke Schwerkraft, Gaswelt ohne feste Oberfläche
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.4));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const jupT = await tex("jupiter.jpg");
const jup = new THREE.Mesh(new THREE.SphereGeometry(230, 128, 96), new THREE.MeshStandardMaterial({ map: jupT, roughness: 0.9 })); sc.add(jup);
const erdeT = await tex("mars.jpg");
const earthSmall = new THREE.Mesh(new THREE.SphereGeometry(20, 64, 48), new THREE.MeshStandardMaterial({ map: await tex("mars.jpg"), roughness: 1 })); earthSmall.position.set(-420, 0, 120); sc.add(earthSmall);
const W = [
  [3.5, 11.5, "11-mal so breit wie die Erde"],
  [11.5, 16.3, "Mehr Masse als alle Planeten zusammen"],
  [16.3, 21.9, "Viel stärkere Schwerkraft"],
  [21.9, 28.4, "70 Kilo werden fast 180"],
  [28.4, 36.9, "Keine feste Oberfläche"],
  [36.9, 43.6, "Ein Jupitertag: knapp 10 Stunden"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 900); cam.lookAt(0, 0, 0);
  jup.rotation.y = t * 0.35;
  earthSmall.visible = t >= 3.5 && t < 11.5;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
