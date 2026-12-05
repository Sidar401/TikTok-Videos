// Schrott schlägt auf dem Mond ein (Falcon-9-Oberstufe)
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.6); sc.add(sl);
const moonT = await tex("moon.jpg");
const moon = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshStandardMaterial({ map: moonT, roughness: 1 })); sc.add(moon);
const crater = new THREE.Mesh(new THREE.RingGeometry(14, 20, 64), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0, side: THREE.DoubleSide })); crater.position.set(0, 0, 302); sc.add(crater);
const stage = new THREE.Group(); const body = new THREE.Mesh(new THREE.CylinderGeometry(9, 9, 60, 32), new THREE.MeshStandardMaterial({ color: 0xe2e4e7, metalness: 0.4, roughness: 0.4 })); stage.add(body); const cone = new THREE.Mesh(new THREE.ConeGeometry(9, 14, 32), new THREE.MeshStandardMaterial({ color: 0xe2e4e7 })); cone.position.y = 37; stage.add(cone); sc.add(stage);
const flash = K.sprite(sc, K.glowTex("rgba(255,220,150,1)"), 1, V(0, 0, 320), 0);
const logo = (f, h = 80) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [6.0, 16.0, logo("spacex.svg") + "Falcon 9-Oberstufe"],
  [16.4, 21.0, "Start: Januar 2025"],
  [21.2, 28.2, "8.700 km/h"],
  [28.5, 32.6, "Krater: 18 m"],
  [33.0, 36.3, "Keine Gefahr für die Erde"],
  [36.7, 44.0, "Erst der 2. Fall dieser Art"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  const zoom = K.eio(K.prog(t, 22, 10));
  const d = 980 - 380 * zoom; cam.position.set(0, 60 * zoom, d); cam.lookAt(0, 30 * zoom, 0);
  moon.rotation.y = t * 0.02;
  const fall = K.prog(t, 19, 3.5); stage.visible = t > 19 && t < 22.5; stage.position.set(0, lerp(640, 330, K.eio(fall)), lerp(420, 330, K.eio(fall)));
  stage.lookAt(0, 0, 0);
  crater.material.opacity = K.cl((t - 22.5) / 0.6) * (1 - K.cl((t - 40) / 2)); crater.lookAt(cam.position);
  const fl = Math.max(0, 1 - (t - 22.5) / 1.5) * (t > 22.5 ? 1 : 0); flash.material.opacity = fl; flash.scale.setScalar(60 + 120 * K.cl((t - 22.5) / 1.5));
  E.render(sc, t);
  let html = "", a = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; a = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, a);
};
