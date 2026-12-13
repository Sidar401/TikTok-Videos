// Die Erde wiegt 6 Quadrillionen Kilo: rotierende Erde mit Einblendungen
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.8).normalize());
const moon = new THREE.Mesh(new THREE.SphereGeometry(46, 96, 64), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1 })); moon.position.set(330, 0, 0); sc.add(moon);
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.4, 1.1, 0.8), toneMapped: false })); sun.position.set(0, 0, -1700); sc.add(sun);
const logo = (f, h = 80) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [5.9, 11.2, "6 Quadrillionen Kilogramm"],
  [11.2, 16.6, "Der Mond: 81-mal leichter"],
  [16.6, 20.1, "Kern: Eisen und Nickel"],
  [20.1, 25.9, "Kern fast 5500 Grad heiß"],
  [25.9, 32.9, "Die Sonne: 300.000-mal schwerer"],
  [32.9, 40.3, "Satelliten messen das Gewicht"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 780); cam.lookAt(0, 0, 0);
  const onSun = t >= 25.9 && t < 32.9;
  sun.visible = onSun; EA.group.visible = !onSun; moon.visible = !onSun && t >= 11.2 && t < 16.6;
  moon.position.x = 330 * Math.cos(t * 0.3) ; moon.position.z = 330 * Math.sin(t * 0.3) * 0.2;
  if (onSun) { cam.position.set(0, 0, 1900); cam.lookAt(0, 0, -1700); }
  EA.mesh.rotation.y = t * 0.2; EA.clouds.rotation.y = t * 0.22; sun.rotation.y = t * 0.03;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
