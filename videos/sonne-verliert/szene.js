// Die Sonne: Masse verschwindet als Energie, Zähler läuft hoch
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const sunT = await tex("sun.jpg");
const sunMat = new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.5, 1.2, 0.8), toneMapped: false });
const sun = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), sunMat); sc.add(sun);
const glow = K.sprite(sc, K.glowTex("rgba(255,190,90,.5)"), 1100, V(0, 0, -60), 0.9);
const W = [
  [9.4, 13.2, "Jede Sekunde verliert sie"],
  [20.8, 25.4, "Energie wird zu Licht"],
  [25.5, 27.7, "Sie ist in der Mitte ihres Lebens"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1400); cam.lookAt(0, 0, 0);
  sun.rotation.y = t * 0.05;
  const s = 1 + 0.015 * Math.sin(t * 2); sun.scale.setScalar(s);
  glow.material.opacity = 0.8 + 0.1 * Math.sin(t * 1.5);
  E.render(sc, t);
  let html = "", al = 0;
  if (t >= 13.3 && t < 20.7) {
    const n = (4 * K.cl((t - 13.3) / 6.5)).toFixed(1).replace(".", ",");
    html = `<span class="y">${n} Mio.</span><br />Tonnen`; al = K.cl(Math.min((t - 13.3) / 0.4, (20.7 - t) / 0.4));
  }
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
