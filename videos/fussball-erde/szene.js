// Was wäre, wenn die Erde ein Fußball wäre: Größenvergleich mit Mond und Sonne
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.8).normalize());
const moon = new THREE.Mesh(new THREE.SphereGeometry(46, 96, 64), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1 })); moon.position.set(250, 0, 40); sc.add(moon);
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(600, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.5, 1.1, 0.8), toneMapped: false })); sun.position.set(0, 0, -1200); sc.add(sun);
const logo = (f, h = 80) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [6.0, 11.5, "Erde: 22 cm"],
  [11.7, 14.5, "Mond: Tennisball"],
  [14.7, 20.4, "6,6 m entfernt"],
  [20.7, 24.6, "Erde + Mond = Fußball"],
  [24.7, 30.8, "Sonne: 24 m, 2,6 km weit"],
  [31.1, 35.2, "So hoch wie 8 Stockwerke"],
  [35.3, 39.2, "Die Sonne: ein normaler Stern"],
  [39.3, 45.4, "109 Erden quer über die Sonne"],
  [45.5, 56, "Größer als du denkst!"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  const near = t < 25;
  if (near) { cam.position.set(120, 0, 1000); cam.lookAt(120, 0, 0); }
  else { const k = K.eio(K.prog(t, 25, 6)); cam.position.set(0, 0, 1000 + 1800 * k); cam.lookAt(0, 0, -1200 * k); }
  sun.visible = !near || t > 24; EA.group.visible = near; moon.visible = near;
  EA.mesh.rotation.y = t * 0.15; EA.clouds.rotation.y = t * 0.17; moon.rotation.y = t * 0.1;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
