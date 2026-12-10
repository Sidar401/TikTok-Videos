// Mondfinsternis: Mond verdunkelt sich, Erdlicht färbt ihn rot
const sc = new THREE.Scene();
const st = K.stars(sc, 2800, -1, 30000, 1.5); st.material.opacity = 0.55;
sc.add(new THREE.AmbientLight(0x202632, 0.35));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.2, 0.6); sc.add(sl);
const moonMat = new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1, color: new THREE.Color(1, 1, 1) });
const moon = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), moonMat); sc.add(moon);
const halo = K.sprite(sc, K.glowTex("rgba(255,90,40,.9)"), 760, V(0, 0, -20), 0);
const W = [
  [5.5, 12.0, "Erdschatten"],
  [12.2, 15.7, "Der Mond wird dunkel"],
  [15.9, 20.1, "Sonnenlicht durch die Luft"],
  [20.3, 25.6, "Blaues Licht: gestreut"],
  [25.7, 28.4, "Rot bleibt übrig"],
  [28.5, 32.1, "Wie beim Sonnenuntergang"],
  [32.3, 35.3, "Blutmond!"],
  [35.4, 42.0, "Nur bei Vollmond"],
  [42.2, 56, "Wusstest du das?"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 900); cam.lookAt(0, 0, 0);
  moon.rotation.y = t * 0.03;
  const dark = K.eio(K.prog(t, 9.5, 5)) * (1 - K.eio(K.prog(t, 33, 3)));
  const red = K.eio(K.prog(t, 24, 6)) * (1 - K.eio(K.prog(t, 34, 4)));
  moonMat.color.setRGB(1 - 0.75 * dark + 0.1 * red, (1 - 0.85 * dark) * (1 - 0.5 * red), (1 - 0.9 * dark) * (1 - 0.8 * red));
  halo.material.opacity = 0.75 * red; halo.scale.setScalar(700 + 60 * Math.sin(t));
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
