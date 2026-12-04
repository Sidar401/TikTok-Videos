// Wetter-Satellit Metop-SG B1 kreist um die Erde
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.4, 0.6).normalize());
const piv = new THREE.Group(); piv.rotation.set(1.05, 0, 0.25); sc.add(piv);
const ring = new THREE.Mesh(new THREE.RingGeometry(239, 241, 256), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0.45, side: THREE.DoubleSide })); piv.add(ring);
const orb = new THREE.Group(); piv.add(orb);
const body = new THREE.Mesh(new THREE.BoxGeometry(16, 16, 16), new THREE.MeshStandardMaterial({ color: 0xd8dde6, metalness: 0.6, roughness: 0.4 })); body.position.x = 240; orb.add(body);
const panel = new THREE.Mesh(new THREE.BoxGeometry(50, 2, 16), new THREE.MeshStandardMaterial({ color: 0x2a4a80, metalness: 0.5, roughness: 0.3 })); panel.position.x = 240; orb.add(panel);
const logo = (f, h = 90) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [6.0, 13.0, logo("esa.svg") + "Metop-SG B1"],
  [13.2, 17.5, "800 km Höhe"],
  [17.8, 25.8, "Temperatur · Feuchte · Wind"],
  [26.0, 31.8, "Eine ganze Familie"],
  [32.0, 38.6, "Start: 17. Dezember"],
  [38.7, 43.3, "Ariane 62 · Guayana"],
  [43.4, 47.4, "Wetter-Satelliten!"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 720); cam.lookAt(0, 0, 0);
  orb.rotation.z = t * 0.9;
  EA.mesh.rotation.y = t * 0.15; EA.clouds.rotation.y = t * 0.17;
  E.render(sc, t); 
  let html = "", a = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; a = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, a);
};
