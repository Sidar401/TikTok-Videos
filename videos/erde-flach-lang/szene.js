// Ist die Erde flach? Kapitel mit passenden Bildern: Erde, Mond, Sterne, Pendel, Satellit
const sc = new THREE.Scene();
const st = K.stars(sc, 4000, -1, 30000, 1.5); st.material.opacity = 0.55;
sc.add(new THREE.AmbientLight(0x30343e, 0.5));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.8); sl.position.set(-1, 0.3, 0.7); sc.add(sl);
const EA = K.earth(sc, { day, night, topo }, 170); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
EA.U.sun.value.copy(V(-1, 0.3, 0.7).normalize());
const moon = new THREE.Mesh(new THREE.SphereGeometry(60, 96, 64), new THREE.MeshStandardMaterial({ map: await tex("moon.jpg"), roughness: 1 })); moon.position.set(340, 0, 0); sc.add(moon);
const shadow = new THREE.Mesh(new THREE.CircleGeometry(115, 96), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.85 })); shadow.position.set(300, 0, 80); sc.add(shadow);
const pins = [[-120, 60], [120, 60]].map(([x, y]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(7, 24, 16), new THREE.MeshBasicMaterial({ color: 0xffd23f })); m.position.set(x, y, 160); m.visible = false; sc.add(m); return m; });
const arcPts = []; for (let i = 0; i <= 120; i++) { const a = -0.9 + 1.8 * i / 120; arcPts.push(V(Math.sin(a) * 240, Math.cos(a) * 240 - 30, 0)); }
const arc = new THREE.Line(new THREE.BufferGeometry().setFromPoints(arcPts), new THREE.LineBasicMaterial({ color: 0xffd23f })); arc.visible = false; sc.add(arc);
const satG = new THREE.Group(); sc.add(satG); const sat = new THREE.Mesh(new THREE.BoxGeometry(16, 16, 16), new THREE.MeshStandardMaterial({ color: 0xd8dde6, metalness: 0.5, roughness: 0.4 })); sat.position.x = 240; satG.add(sat);
const pend = new THREE.Group(); pend.position.set(0, 240, 0); sc.add(pend); const rod = new THREE.Mesh(new THREE.CylinderGeometry(2, 2, 260, 12), new THREE.MeshBasicMaterial({ color: 0xaaaaaa })); rod.position.y = -130; pend.add(rod); const bob = new THREE.Mesh(new THREE.SphereGeometry(26, 48, 32), new THREE.MeshStandardMaterial({ color: 0xc4ccd8, metalness: 0.8, roughness: 0.3 })); bob.position.y = -260; pend.add(bob);
const W = [
  [0.0, 14.6, "Ist die Erde flach?"],
  [18.8, 66.0, "Beweis 1: Der Horizont"],
  [67.6, 86.0, "Beweis 2: Der Erdschatten ist rund"],
  [86.5, 123.0, "Beweis 3: Eratosthenes"],
  [124.0, 162.0, "Beweis 4: Der Sternenhimmel"],
  [163.0, 180.0, "Die Erde dreht sich"],
  [181.0, 206.0, "Flugrouten sind Bögen"],
  [207.0, 238.0, "Fata Morgana"],
  [239.0, 277.0, "Beweis 6 und 7: Satelliten und Fotos"],
  [296.0, 332.0, "Schwerkraft zieht zur Mitte"],
  [335.0, 383.0, "Sonnenstand und Form"],
  [384.0, 404.0, "Antarktis: kein Eisrand"],
  [404.0, 428.0, "Zusammenfassung"],
  [429.0, 484.0, "Warum glauben Menschen das?"],
  [484.0, 519.0, "Was du selbst prüfen kannst"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  const horizon = (t >= 18.8 && t < 66.0) || (t >= 144 && t < 181) || (t >= 207 && t < 238);
  if (t >= 18.8 && t < 66.0) { cam.position.set(0, 230, 560); cam.lookAt(0, 120, 0); }
  else if (t >= 67.6 && t < 86.0) { cam.position.set(150, 0, 700); cam.lookAt(170, 0, 0); }
  else if (t >= 86.5 && t < 123.0) { cam.position.set(0, 60, 620); cam.lookAt(0, 0, 0); }
  else if (t >= 124.0 && t < 162.0) { cam.position.set(0, -60, 900); cam.lookAt(0, -180, 0); }
  else if (t >= 163.0 && t < 180.0) { cam.position.set(0, 120, 760); cam.lookAt(0, 100, 0); }
  else if (t >= 181.0 && t < 206.0) { cam.position.set(0, 200, 800); cam.lookAt(0, 0, 0); }
  else if (t >= 207.0 && t < 238.0) { cam.position.set(0, 240, 560); cam.lookAt(0, 120, 0); }
  else if (t >= 239.0 && t < 277.0) { cam.position.set(0, 120, 900); cam.lookAt(0, 0, 0); }
  else if (t >= 296.0 && t < 332.0) { cam.position.set(0, 0, 560); cam.lookAt(0, 0, 0); }
  else { cam.position.set(0, 0, 680); cam.lookAt(0, 0, 0); }
  const showMoon = t >= 67.6 && t < 86.0; moon.visible = showMoon; shadow.visible = showMoon;
  shadow.position.x = 300 - 60 * K.prog(t, 67.6, 18);
  const showPins = t >= 86.5 && t < 123.0; pins.forEach((p) => (p.visible = showPins));
  arc.visible = t >= 181.0 && t < 206.0; arc.rotation.z = -0.2 * K.prog(t, 181, 25);
  satG.visible = t >= 239.0 && t < 277.0; satG.rotation.z = t * 0.6;
  pend.visible = t >= 163.0 && t < 180.0; pend.rotation.z = 0.35 * Math.sin(t * 1.4);
  EA.group.visible = !(t >= 124.0 && t < 162.0 ? false : false);
  EA.mesh.rotation.y = t * 0.12 + (t >= 384 ? 1.0 : 0); EA.clouds.rotation.y = t * 0.14;
  st.rotation.y = t * 0.004;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
