// Im All kann dich niemand schreien hören: lautlose Explosion, Funk statt Stimme
const sc = new THREE.Scene();
const st = K.stars(sc, 3000, -1, 30000, 1.5); st.material.opacity = 0.6;
const boom = K.sprite(sc, K.glowTex("rgba(255,170,70,1)"), 10, V(0, 0, 0), 0);
const boomCore = K.sprite(sc, K.glowTex("rgba(255,255,230,1)"), 10, V(0, 0, 1), 0);
const ring = new THREE.Mesh(new THREE.RingGeometry(0.9, 1, 96), new THREE.MeshBasicMaterial({ color: 0x8fe9ff, transparent: true, opacity: 0, side: THREE.DoubleSide })); sc.add(ring);
const W = [
  [5.5, 9.6, "Schall braucht Luft"],
  [9.7, 14.4, "Im All: fast leer"],
  [14.6, 17.8, "Kein Ton!"],
  [17.9, 22.7, "Funk statt Stimme"],
  [22.8, 27.3, "Knall = lautlos"],
  [27.4, 32.5, "Explosion im All"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 420); cam.lookAt(0, 0, 0);
  st.rotation.y = t * 0.01;
  const e = K.prog(t, 27.4, 4.5); const sz = 20 + 260 * K.eout(e);
  boom.material.opacity = 0.9 * (1 - e * 0.6) * (t > 27.4 ? 1 : 0); boom.scale.setScalar(sz); boom.position.set(0, 0, 0);
  boomCore.material.opacity = (t > 27.4 ? 1 : 0) * (1 - e); boomCore.scale.setScalar(sz * 0.4);
  const r = K.prog(t, 19.5, 3.5); ring.scale.setScalar(20 + 180 * K.eout(r)); ring.material.opacity = 0.7 * (1 - r) * (t > 19.5 ? 1 : 0); ring.lookAt(cam.position);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
