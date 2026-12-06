// Gaia: Sternkarte der Milchstraße mit Sternen und Hintergrund
const sc = new THREE.Scene();
const bgT = await tex("stars_milky_way.jpg");
const bg = new THREE.Mesh(new THREE.SphereGeometry(2000, 64, 48), new THREE.MeshBasicMaterial({ map: bgT, side: THREE.BackSide, color: new THREE.Color(0.55, 0.55, 0.6), toneMapped: false })); sc.add(bg);
const st = K.stars(sc, 5000, -1, 30000, 1.6); st.material.opacity = 0.7;
const logo = (f, h = 80) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [4.2, 10.8, logo("esa.svg") + "Gaia"],
  [11.8, 17.5, "1,5 Mio. km von der Erde"],
  [17.6, 23.5, "Position · Helligkeit · Bewegung"],
  [23.6, 28.0, "3D-Karte der Milchstraße"],
  [28.1, 33.0, "Sternhaufen im All"],
  [33.0, 37.4, "Tausende Asteroiden"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 60; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  const a = t * 0.02; cam.position.set(0, 0, 0); cam.lookAt(Math.sin(a) * 100, Math.sin(t * 0.07) * 40, -Math.cos(a) * 100);
  st.rotation.y = t * 0.01;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
