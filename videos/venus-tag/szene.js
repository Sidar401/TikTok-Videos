// Venus: dreht sich rückwärts, Tag länger als Jahr
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const venusT = await tex("venus_atmosphere.jpg");
const venus = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: venusT, toneMapped: false })); sc.add(venus);
const glow = K.sprite(sc, K.glowTex("rgba(255,210,120,.35)"), 900, V(0, 0, -60), 0.8);
const W = [
  [6.4, 11.8, "243 Erdtage: eine Drehung"],
  [12.0, 16.6, "225 Erdtage: ein Jahr"],
  [16.9, 19.9, "Ihr Tag ist länger als ihr Jahr"],
  [20.1, 25.9, "Sie dreht sich rückwärts"],
  [26.1, 32.4, "Über 460 Grad heiß"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  venus.rotation.y = -t * 0.12;
  glow.material.opacity = 0.7 + 0.1 * Math.sin(t);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
