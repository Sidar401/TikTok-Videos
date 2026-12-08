// Kaltverschweißung: zwei blanke Metallstücke im All verschmelzen bei Berührung
const sc = new THREE.Scene();
const st = K.stars(sc, 2500, -1, 30000, 1.4); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.6));
const sl = new THREE.DirectionalLight(0xfff2e0, 3.2); sl.position.set(-0.6, 0.6, 1); sc.add(sl); const sl2 = new THREE.DirectionalLight(0x9fc4ff, 1.4); sl2.position.set(0.8, -0.4, 0.6); sc.add(sl2);
const metal = () => new THREE.MeshStandardMaterial({ color: 0xd8dfea, metalness: 0.35, roughness: 0.35, emissive: 0x2a3140, emissiveIntensity: 0.6 });
const left = new THREE.Mesh(new THREE.BoxGeometry(120, 120, 120), metal()); sc.add(left);
const right = new THREE.Mesh(new THREE.BoxGeometry(120, 120, 120), metal()); sc.add(right);
const fused = new THREE.Mesh(new THREE.BoxGeometry(240, 120, 120), metal()); sc.add(fused);
const flash = K.sprite(sc, K.glowTex("rgba(255,240,200,1)"), 1, V(0, 0, 0), 0);
const logo = (f, h = 80) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:12px 26px;margin-bottom:14px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const W = [
  [6.3, 11.9, "Erde: Schutzschicht aus Luft"],
  [12.0, 16.5, "Im All: blanke Metalle"],
  [16.6, 20.9, "Atome verbinden sich"],
  [21.3, 25.6, "Kaltverschweißung!"],
  [25.6, 30.2, "Ganz ohne Hitze"],
  [30.3, 36.4, "Raumfahrt schützt die Teile"],
  [36.5, 40.8, "Satelliten: Teile kleben fest"],
  [40.9, 46.4, "Die Luft schützt uns!"],
  [46.5, 56, "Wusstest du das?"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  cam.position.set(0, 0, 1100); cam.lookAt(0, 0, 0);
  const touch = 20.4; const fuse = t >= touch + 1.0;
  const f = K.eio(K.prog(t, 6, touch - 6));
  const gap = fuse ? 0 : lerp(260, 62, f);
  left.position.set(-gap / 2 - 60, 0, 0); right.position.set(gap / 2 + 60, 0, 0);
  if (t < 6) { left.position.x = -260; right.position.x = 260; }
  left.visible = !fuse; right.visible = !fuse; fused.visible = fuse;
  left.rotation.y = 0.2 + t * 0.05; right.rotation.y = -0.2 - t * 0.05; fused.rotation.y = 0.2 * Math.sin(t * 0.5);
  const fl = Math.max(0, 1 - (t - touch) / 0.8) * (t > touch ? 1 : 0); flash.material.opacity = fl; flash.scale.setScalar(160 + 200 * K.cl((t - touch) / 0.8));
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
