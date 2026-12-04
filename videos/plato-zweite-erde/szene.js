// PLATO: Planet zieht vor dem Stern vorbei, Stern wird kurz dunkler
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(80, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.5, 1.1, 0.8), toneMapped: false })); sc.add(sun);
const glow = K.sprite(sc, K.glowTex("rgba(255,160,60,.5)"), 300, V(0, 0, -40), 0.9);
const EA = K.earth(sc, { day, night, topo }, 9); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(0.4, 0.3, 1).normalize());
EA.group.position.set(-170, 0, 120);
const logo = (f, h = 90) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [5.7, 15.0, logo("esa.svg") + "PLATO"],
  [17.9, 25.0, "Stern wird kurz dunkler"],
  [27.7, 33.0, "Viele Planeten"],
  [34.2, 38.4, "L2: 1,5 Mio. km weg"],
  [38.5, 48.4, "Start: Dezember<br><span style='font:600 44px Inter,sans-serif;color:rgba(255,255,255,.75)'>mit Ariane 6</span>"],
  [48.6, 53.5, "Zweite Erde?"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 420); cam.lookAt(0, 0, 0);
  EA.group.position.x = lerp(-170, 170, K.eio(K.prog(t, 16.5, 7)));
  EA.group.visible = t > 16 && t < 24;
  const bump = Math.exp(-Math.pow((t - 20.3) / 1.3, 2)); const dim = 1 - 0.3 * bump;
  sun.material.color.setRGB(1.5 * dim, 1.1 * dim, 0.8 * dim);
  sun.rotation.y = t * 0.02; EA.mesh.rotation.y = t * 0.2; EA.clouds.rotation.y = t * 0.22;
  E.render(sc, t);
  let html = "", a = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; a = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, a);
};
