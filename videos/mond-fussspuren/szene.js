// Der Mond: kein Wind, kein Wasser, Spuren bleiben
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const moonT = await tex("moon.jpg");
const moon = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: moonT, color: new THREE.Color(1.1, 1.1, 1.15), toneMapped: false })); sc.add(moon);
const glow = K.sprite(sc, K.glowTex("rgba(200,220,255,.35)"), 950, V(0, 0, -60), 0.8);
const W = [
  [7.5, 13.2, "Seit 1969 auf dem Mond"],
  [13.5, 16.8, "Auf der Erde: längst weg"],
  [17.0, 22.2, "Kein Wind, kein Wasser"],
  [22.5, 26.3, "Millionen Jahre!"],
  [26.5, 30.6, "Nur kleine Einschläge"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  moon.rotation.y = t * 0.06;
  glow.material.opacity = 0.7 + 0.1 * Math.sin(t);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
