// Neuer Look (Demo 30.11.): echte NASA-Oberfläche, hartes Sonnenlicht, ruhige Kamera, wenig Text
K.reseed(5);
const moonT = await tex("io_nasa.jpg"), jupT = await tex("jupiter.jpg");
const sc = new THREE.Scene(); const st = K.stars(sc, 1800, -1, 50000, 1.4); st.material.opacity = 0.22;
const SUN = V(-1, 0.18, 0.35).normalize();
const L = new THREE.DirectionalLight(0xfff6ec, 4.2); L.position.copy(SUN).multiplyScalar(500); sc.add(L); sc.add(new THREE.AmbientLight(0x1a1d24, 0.06));
const jupShine = new THREE.DirectionalLight(0xffd9a8, 0.12); sc.add(jupShine);
const M = new THREE.Mesh(new THREE.SphereGeometry(1, 256, 192), new THREE.MeshStandardMaterial({ map: moonT, bumpMap: moonT, bumpScale: 0.012, roughness: 1, metalness: 0 })); sc.add(M);
const JP = V(42, 16, -95); const JUP = new THREE.Mesh(new THREE.SphereGeometry(30, 192, 128), new THREE.MeshStandardMaterial({ map: jupT, roughness: 1 })); JUP.position.copy(JP); JUP.rotation.z = 0.05; sc.add(JUP);
jupShine.position.copy(JP.clone().normalize()).multiplyScalar(500);
const plumes = [V(0.2, 0.35, 1), V(-0.6, -0.1, 0.8)].map((d) => K.sprite(M, K.glowTex("rgba(185,205,255,.55)"), 0.22, d.normalize().multiplyScalar(1.05), 0.45));
const shake = (t, a) => V(Math.sin(t * 0.71) * 0.6 + Math.sin(t * 1.93 + 1) * 0.3, Math.sin(t * 0.53 + 2) * 0.5 + Math.sin(t * 1.37) * 0.3, 0).multiplyScalar(a);
const sub = (s) => `<div style="font:500 38px Inter,sans-serif;color:rgba(255,255,255,.72);margin-top:12px;letter-spacing:.5px">${s}</div>`;
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.12, 0.96); E.grade.uniforms.flash.value = 0;
  M.rotation.y = 2.6 + t * 0.018; JUP.rotation.y = t * 0.01;
  let pos, look;
  if (t < 10) { const f = K.eio(cl(t / 10)); const a = lerp(0.75, -0.3, f); const d = lerp(5.2, 4.4, f); pos = V(Math.sin(a) * d, lerp(0.35, 0.2, f), Math.cos(a) * d); look = V(0, 0, 0); }
  else if (t < 19) { const f = K.eio(cl((t - 10) / 9)); const a = lerp(0.15, -0.2, f); const d = lerp(3.6, 3.3, f); pos = V(Math.sin(a) * d, lerp(0.7, 0.55, f), Math.cos(a) * d); look = V(Math.sin(a) * 0.35, 0.1, Math.cos(a) * 0.35); }
  else { const f = K.eio(cl((t - 19) / 11)); const d = lerp(4.6, 8.5, f); const a = -0.45 + 0.25 * f * Math.sign(30); pos = V(Math.sin(a) * d, lerp(0.3, 1.0, f), Math.cos(a) * d); look = V(lerp(0, 4.5, f), lerp(0, 2.0, f), lerp(0, -14, f)); }
  pos.add(shake(t, 0.006 * pos.length())); cam.fov = 34; cam.near = 0.01; cam.far = 100000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  plumes.forEach((p, i) => p.scale.setScalar(0.2 + 0.03 * Math.sin(t * 0.8 + i)));
  E.render(sc, t); updLabels(t);
  const w1 = cl((t - 11.0) / 0.8) * (1 - cl((t - 17.2) / 0.8)), w2 = cl((t - 22.5) / 0.8) * (1 - cl((t - 29.0) / 0.6));
  if (w1 > 0) word("Io", w1); else word("Io" + sub("Über 400 aktive Vulkane"), w2);
};
