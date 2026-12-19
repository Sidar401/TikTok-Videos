// Merkur: sehr langsame Drehung, nah an der Sonne
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const merkurT = await tex("mercury.jpg");
const merkur = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: merkurT, toneMapped: false })); sc.add(merkur);
const sunGlow = K.sprite(sc, K.glowTex("rgba(255,200,110,.6)"), 700, V(520, 260, -200), 0.9);
const W = [
  [8.5, 11.7, "Der Sonne am nächsten"],
  [14.5, 18.7, "176 Erdtage"],
  [18.8, 20.8, "Fast ein halbes Jahr"],
  [20.9, 24.6, "Ein Jahr: nur 88 Erdtage"],
  [24.7, 27.7, "Ein Tag = doppeltes Jahr"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  merkur.rotation.y = t * 0.02;
  sunGlow.material.opacity = 0.8 + 0.1 * Math.sin(t);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
