// Der Mond entfernt sich: Erde, Mond und ein Laserstrahl als Messung
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 120); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.8).normalize());
const moon = new THREE.Mesh(new THREE.SphereGeometry(40, 96, 64), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1 })); moon.position.set(0, 430, 0); sc.add(moon);
const laser = new THREE.Line(new THREE.BufferGeometry().setFromPoints([V(0, 120, 0), V(0, 390, 0)]), new THREE.LineBasicMaterial({ color: 0x7fe6ff, transparent: true, opacity: 0 })); sc.add(laser);
const W = [
  [6.7, 11.0, "Das klingt wenig, ist aber messbar"],
  [11.1, 17.5, "Spiegel auf dem Mond"],
  [17.6, 21.9, "Laserpuls hin und zurück"],
  [22.0, 26.3, "Auf Millimeter genau"],
  [26.4, 33.7, "Gezeitenreibung bremst die Erde"],
  [33.8, 39.5, "Die Energie wandert zum Mond"],
  [39.6, 45.1, "Über Millionen Jahre viel"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 260, 900); cam.lookAt(0, 260, 0);
  EA.mesh.rotation.y = t * 0.2; EA.clouds.rotation.y = t * 0.22;
  moon.position.x = 120 * Math.sin(t * 0.1); moon.position.z = 120 * Math.cos(t * 0.1) * 0.3; moon.position.y = 430;
  laser.material.opacity = t >= 17.6 && t < 22 ? 0.9 : 0; laser.geometry.setFromPoints([V(0, 120, 0), V(moon.position.x, moon.position.y, moon.position.z)]);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
