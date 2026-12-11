// Der Mond bremst die Erde: Erde mit Mond, der um sie kreist
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.8).normalize());
const orb = new THREE.Group(); sc.add(orb);
const moon = new THREE.Mesh(new THREE.SphereGeometry(46, 96, 64), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1 })); moon.position.x = 330; orb.add(moon);
const W = [
  [7.3, 13.8, "Gezeiten: Flut und Ebbe"],
  [14.1, 18.8, "Reibung bremst die Erde"],
  [19.0, 23.0, "2 Millisekunden pro Jahrhundert"],
  [23.0, 26.6, "Das summiert sich"],
  [26.8, 33.8, "Früher waren Tage kürzer"],
  [33.9, 39.3, "Korallen zählen die Tage"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 780); cam.lookAt(0, 0, 0);
  orb.rotation.y = t * 0.35;
  EA.mesh.rotation.y = t * 0.6; EA.clouds.rotation.y = t * 0.65;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
