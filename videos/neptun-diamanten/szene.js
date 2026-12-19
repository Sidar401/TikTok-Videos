// Neptun: blauer Gasriese (Jupiter-Textur blau getönt), Diamanten fallen durch die Atmosphäre
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const jT = await tex("jupiter.jpg");
const nep = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: jT, color: new THREE.Color(0.35, 0.6, 1.25), toneMapped: false })); sc.add(nep);
const dias = [];
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
for (let i = 0; i < 40; i++) {
  const s = K.sprite(sc, K.glowTex("rgba(255,255,255,1)"), 14 + rnd() * 16, V((rnd() - 0.5) * 520, 0, 320 + rnd() * 80), 0.9);
  s.userData = { x: (rnd() - 0.5) * 520, ph: rnd() * 6, z: 320 + rnd() * 80 };
  dias.push(s);
}
const W = [
  [6.0, 9.9, "Eiskalter Gasriese"],
  [10.3, 14.6, "Druck: Kohlenstoff wird Diamant"],
  [15.0, 18.6, "Diamanten fallen nach unten"],
  [18.9, 22.4, "Bisher nur eine Vermutung"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  nep.rotation.y = t * 0.03;
  for (const s of dias) {
    const k = ((t * 0.12 + s.userData.ph / 6) % 1);
    s.position.set(s.userData.x, 380 - k * 760, 420);
    s.material.opacity = t < 10 ? 0 : (0.9 * Math.sin(Math.PI * k));
  }
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
