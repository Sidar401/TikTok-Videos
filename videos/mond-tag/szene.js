// Ein Tag auf dem Mond: Mond dreht sich langsam, Tag und Nacht wechseln
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x202632, 0.3));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.8); sl.position.set(-1, 0.2, 0.5); sc.add(sl);
const moonT = await tex("moon.jpg");
const moon = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshStandardMaterial({ map: moonT, roughness: 1 })); sc.add(moon);
const W = [
  [6.8, 10.0, "Sehr langsam!"],
  [10.0, 16.6, "29,5 Erdentage"],
  [16.7, 21.3, "2 Wochen Tag<br><span style='font:600 44px Inter,sans-serif;color:rgba(255,255,255,.75)'>2 Wochen Nacht</span>"],
  [21.4, 27.8, "über 120 °C am Tag"],
  [27.9, 34.7, "Immer die gleiche Seite"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 900); cam.lookAt(0, 0, 0);
  moon.rotation.y = t * 0.2;
  E.render(sc, t);
  let html = "", a = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; a = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, a);
};
