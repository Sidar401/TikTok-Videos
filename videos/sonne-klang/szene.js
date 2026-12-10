// Die Sonne klingt: pulsierende Oberfläche mit Schall-Ringen
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(300, 128, 96), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.5, 1.1, 0.8), toneMapped: false })); sc.add(sun);
const glow = K.sprite(sc, K.glowTex("rgba(255,160,60,.5)"), 900, V(0, 0, -60), 0.9);
const rings = []; for (let i = 0; i < 4; i++) { const r = new THREE.Mesh(new THREE.RingGeometry(0.97, 1, 128), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0, side: THREE.DoubleSide, toneMapped: false })); r.position.z = 40; sc.add(r); rings.push(r); }
const W = [
  [6.1, 11.5, "Die Sonne schwingt"],
  [11.5, 14.6, "Zu tief zum Hören"],
  [14.9, 19.4, "Tausendmal schneller abspielen"],
  [19.7, 22.3, "Klingt wie eine Glocke"],
  [22.4, 25.7, "Blick ins Innere"],
  [26.0, 29.4, "Wie heiß? Wie dicht?"],
  [29.7, 34.3, "Drehung messbar"],
  [34.4, 38.6, "Die Sonne verrät sich"],
  [38.8, 42.0, "Erdbeben messen, nur bei der Sonne"],
  [42.1, 56, "Wusstest du das?"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1450); cam.lookAt(0, 0, 0);
  const on = t > 6; const beat = on ? 1 + 0.012 * Math.sin((t - 6) * 2 * Math.PI / 2.4) : 1;
  sun.scale.setScalar(beat); glow.scale.setScalar(900 * beat); sun.rotation.y = t * 0.03;
  rings.forEach((r, i) => { const k = ((t - 6 - i * 0.6) % 2.4 + 2.4) % 2.4 / 2.4; r.scale.setScalar(312 + 150 * k); r.material.opacity = on && t > 6 + i * 0.6 ? 0.35 * (1 - k) : 0; r.lookAt(cam.position); });
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
