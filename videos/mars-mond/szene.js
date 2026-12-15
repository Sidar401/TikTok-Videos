// Der Mars und sein kleiner Mond Phobos, der schneller um den Planeten kreist als der Mars sich dreht
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const marsT = await tex("mars.jpg");
const mars = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: marsT, toneMapped: false })); sc.add(mars);
const phobos = new THREE.Mesh(new THREE.SphereGeometry(40, 48, 32), new THREE.MeshBasicMaterial({ color: new THREE.Color(0.55, 0.5, 0.45), toneMapped: false })); sc.add(phobos);
const glow = K.sprite(sc, K.glowTex("rgba(255,170,120,.35)"), 900, V(0, 0, -60), 0.8);
const W = [
  [5.6, 9.2, "Phobos und Deimos"],
  [9.6, 14.6, "Phobos: 8 Stunden pro Runde"],
  [15.0, 19.2, "Der Mars braucht 24 Stunden"],
  [19.5, 26.0, "Phobos überholt den Mars"],
  [26.4, 31.5, "Zweimal am Tag!"],
  [31.7, 37.4, "Nur 22 km groß: wie eine Kartoffel"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  mars.rotation.y = t * (2 * Math.PI / 24) * 0.25;
  const a = t * (2 * Math.PI / 8) * 0.25 - 0.5;
  phobos.position.set(Math.cos(a) * 520, 0, Math.sin(a) * 420);
  glow.material.opacity = 0.6 + 0.1 * Math.sin(t);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
