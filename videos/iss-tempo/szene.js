// ISS fliegt sehr schnell um die Erde: Erde mit schnell kreisender Station
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.6); sl.position.set(-1, 0.3, 0.8); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.8).normalize());
const orb = new THREE.Group(); orb.rotation.x = 0.35; sc.add(orb);
const ring = new THREE.Mesh(new THREE.RingGeometry(239, 241, 256), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0.4, side: THREE.DoubleSide })); orb.add(ring);
const iss = new THREE.Group(); iss.position.x = 240; orb.add(iss);
const core = new THREE.Mesh(new THREE.BoxGeometry(18, 18, 18), new THREE.MeshStandardMaterial({ color: 0xd8dde6, metalness: 0.5, roughness: 0.4 })); iss.add(core);
const panel = new THREE.Mesh(new THREE.BoxGeometry(60, 2, 18), new THREE.MeshStandardMaterial({ color: 0x2a4a80, metalness: 0.5, roughness: 0.3 })); iss.add(panel);
const W = [
  [7.3, 13.6, "Etwa 8 km pro Sekunde"],
  [13.7, 19.1, "Eine Runde in 90 Minuten"],
  [19.2, 22.3, "16 Sonnenaufgänge am Tag"],
  [22.4, 24.8, "Rund 400 km Höhe"],
  [24.9, 29.7, "Im Inneren schwebt man"],
  [29.8, 34.4, "Dünne Luft bremst ab"],
  [34.5, 37.2, "Die Station muss angehoben werden"],
  [37.3, 41.9, "Raumtransporter helfen"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 900); cam.lookAt(0, 0, 0);
  orb.rotation.z = t * 1.2; EA.mesh.rotation.y = t * 0.15; EA.clouds.rotation.y = t * 0.17;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
