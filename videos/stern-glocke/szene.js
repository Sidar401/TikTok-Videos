// Stern klingt wie eine Glocke: Helligkeitskurve eines Sterns mit Schwingung
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
const starT = await tex("sun.jpg");
const star = new THREE.Mesh(new THREE.SphereGeometry(120, 96, 64), new THREE.MeshBasicMaterial({ map: starT, color: new THREE.Color(1.4, 1.1, 0.8), toneMapped: false })); star.position.set(0, 150, 0); sc.add(star);
const glow = K.sprite(sc, K.glowTex("rgba(255,170,70,.5)"), 420, V(0, 150, -40), 0.9);
const pts = []; for (let i = 0; i <= 300; i++) pts.push(V(-260 + 520 * i / 300, 0, 0));
const curve = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xffd23f, toneMapped: false })); curve.position.y = -230; sc.add(curve);
const W = [
  [6.8, 12.7, "Sterne schwingen"],
  [13.0, 18.0, "Kepler misst die Helligkeit"],
  [19.4, 25.3, "Schwankung = Schwingung"],
  [25.4, 29.9, "Größe und Alter"],
  [30.0, 36.2, "Das Licht verrät den Aufbau"],
  [36.3, 39.9, "Wie ein Stethoskop"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 900); cam.lookAt(0, 0, 0);
  const beat = 1 + 0.02 * Math.sin(t * 2 * Math.PI / 2.1);
  star.scale.setScalar(beat); glow.scale.setScalar(420 * beat); star.rotation.y = t * 0.05;
  const p = curve.geometry.attributes.position;
  for (let i = 0; i <= 300; i++) { const x = -260 + 520 * i / 300; const y = 40 * Math.sin((x + 260) * 0.09 - t * 6) * Math.exp(-((x + 260 - 260 * K.cl((t - 9) / 6) * 2) ** 2) / 40000) * (t > 9 ? 1 : 0); p.setXY(i, x, y); }
  p.needsUpdate = true;
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
