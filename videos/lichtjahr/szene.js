// Ein Lichtjahr: ein Lichtpunkt fliegt durch das All, Proxima Centauri als Ziel
const sc = new THREE.Scene();
const st = K.stars(sc, 3000, -1, 30000, 1.6); st.material.opacity = 0.7;
const beam = K.sprite(sc, K.glowTex("rgba(255,240,180,1)"), 160, V(-300, 0, 0), 1);
const target = K.sprite(sc, K.glowTex("rgba(255,120,120,1)"), 150, V(300, 0, 0), 0.9);
const earth = K.sprite(sc, K.glowTex("rgba(120,180,255,1)"), 200, V(-300, 0, 0), 0.6);
const W = [
  [7.0, 10.7, "300.000 km pro Sekunde"],
  [11.0, 14.6, "Ein Jahr: fast 10 Billionen km"],
  [18.7, 23.0, "Nächster Stern: 4 Lichtjahre"],
  [23.3, 27.2, "Sein Licht: über 4 Jahre unterwegs"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 50; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  const p = K.cl((t - 4) / 20);
  beam.position.x = -300 + 600 * p;
  beam.material.opacity = t < 4 ? 0 : 1;
  target.material.opacity = 0.6 + 0.2 * Math.sin(t * 2);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
