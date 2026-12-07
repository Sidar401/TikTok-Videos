// Neutronenstern: kleine, sehr schwere Kugel mit leuchtenden Strahlen
const sc = new THREE.Scene();
const st = K.stars(sc, 3000, -1, 30000, 1.5); st.material.opacity = 0.6;
sc.add(new THREE.AmbientLight(0x303848, 0.4));
const nl = new THREE.DirectionalLight(0xdfe8ff, 2.2); nl.position.set(-1, 0.4, 0.6); sc.add(nl);
const ns = new THREE.Mesh(new THREE.SphereGeometry(120, 128, 96), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), color: new THREE.Color(0.8, 0.9, 1.0), roughness: 0.9 })); sc.add(ns);
const halo = K.sprite(sc, K.glowTex("rgba(150,200,255,.8)"), 420, V(0, 0, 0), 0.9);
const beamG = new THREE.Group(); sc.add(beamG);
const beamMat = new THREE.MeshBasicMaterial({ color: 0x9fd8ff, transparent: true, opacity: 0.85, toneMapped: false });
const beam = new THREE.Mesh(new THREE.CylinderGeometry(3, 16, 900, 24, 1, true), beamMat); beam.position.y = 450; beamG.add(beam);
const beam2 = beam.clone(); beam2.position.y = -450; beam2.rotation.z = Math.PI; beamG.add(beam2);
const W = [
  [6.4, 11.1, "20 km breit"],
  [11.2, 15.5, "Schwerer als die Sonne"],
  [15.6, 19.7, "Atome werden zerdrückt"],
  [19.8, 23.3, "Fast nur Neutronen"],
  [23.5, 27.0, "1 Teelöffel: 6 Mrd. t"],
  [27.1, 31.4, "Mehr als 10× alle Menschen"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.3, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 520 - 60 * K.eio(K.prog(t, 0, 20))); cam.lookAt(0, 0, 0);
  ns.rotation.y = t * 0.6; beamG.rotation.z = t * 1.2; beamG.rotation.x = 0.25;
  halo.material.opacity = 0.7 + 0.25 * Math.sin(t * 9);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
