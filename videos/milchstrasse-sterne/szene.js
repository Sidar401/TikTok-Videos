// Die Milchstraße: Spiralscheibe mit Sternen, Sonne als kleiner Punkt am Rand
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const gal = new THREE.Group(); sc.add(gal);
const dust = K.glowTex("rgba(255,230,190,.9)");
const blue = K.glowTex("rgba(170,200,255,.9)");
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 1400; i++) {
  const r = Math.pow(rnd(), 0.6) * 1100 + 60;
  const arm = i % 2 ? 0 : Math.PI;
  const a = arm + r / 220 + (rnd() - 0.5) * 0.7;
  const y = (rnd() - 0.5) * 60 * (1 - r / 1300);
  K.sprite(gal, rnd() < 0.3 ? blue : dust, 8 + rnd() * 26, V(Math.cos(a) * r, y, Math.sin(a) * r), 0.15 + rnd() * 0.35);
}
const core = K.sprite(gal, K.glowTex("rgba(255,240,210,1)"), 300, V(0, 0, 0), 0.7);
const sunDot = K.sprite(gal, K.glowTex("rgba(255,255,0,1)"), 60, V(700, 0, 0), 1);
const W = [
  [6.5, 12.6, "Schätzungen: bis 400 Milliarden"],
  [13.0, 18.7, "Die Sonne: nur einer davon"],
  [19.2, 23.1, "Mitten in der Sternenstadt"],
  [23.5, 27.7, "Mancher Stern: Tausende Jahre Licht"],
  [28.1, 32.1, "100.000 Lichtjahre Durchmesser"],
  [32.3, 38.1, "Licht braucht 100.000 Jahre quer durch"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 1100 * 0.35, 1900); cam.lookAt(0, 0, 0);
  gal.rotation.x = -0.55; gal.rotation.y = t * 0.05;
  core.material.opacity = 0.7 + 0.2 * Math.sin(t * 1.3);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
