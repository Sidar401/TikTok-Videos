// Die Sonne ist eigentlich weiß: gelb von der Erde, weiß im All
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const sunT = await tex("sun.jpg");
const sunMat = new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.6, 1.15, 0.6), toneMapped: false });
const sun = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), sunMat); sc.add(sun);
const white = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 2.2, 2.2), toneMapped: false })); sc.add(white);
const glow = K.sprite(sc, K.glowTex("rgba(255,255,255,.45)"), 1100, V(0, 0, -60), 0.9);
const W = [
  [4.7, 8.4, "Von der Erde: gelb"],
  [8.5, 13.0, "Alle Farben = weißes Licht"],
  [13.1, 19.3, "Blaues Licht wird gestreut"],
  [19.4, 23.3, "Übrig: gelb und rot"],
  [23.4, 27.7, "Im All: weiß!"],
  [27.8, 31.5, "Astronauten: weiß und hell"],
  [31.6, 36.2, "Sonnenuntergang: rot"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  sun.rotation.y = t * 0.03;
  const toWhite = K.eio(K.prog(t, 23.0, 1.2)); const c = [1.6 + (1.6 - 1.6) * toWhite, 1.15 + (1.6 - 1.15) * toWhite, 0.6 + (1.6 - 0.6) * toWhite];
  const yel = t >= 4.7 && t < 23.3; sun.visible = yel; white.visible = !yel; white.rotation.y = t * 0.03;
  sunMat.color.setRGB(c[0], c[1], c[2]);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
