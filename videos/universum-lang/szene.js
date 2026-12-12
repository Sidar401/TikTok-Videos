// Warum existiert das Universum? Kapitel mit Galaxien, Hintergrundstrahlung, Sonne und Erde
const sc = new THREE.Scene();
const bgT = await tex("stars_milky_way.jpg");
const bg = new THREE.Mesh(new THREE.SphereGeometry(4000, 64, 48), new THREE.MeshBasicMaterial({ map: bgT, side: THREE.BackSide, color: new THREE.Color(0.5, 0.5, 0.55), toneMapped: false })); sc.add(bg);
const st = K.stars(sc, 4000, -1, 30000, 1.5); st.material.opacity = 0.5;
sc.add(new THREE.AmbientLight(0x30343e, 0.6));
const sl = new THREE.DirectionalLight(0xfff2e0, 2.4); sl.position.set(-1, 0.4, 0.8); sc.add(sl);
// Galaxien als Punktwolken
const N = 1400; const gPos = new Float32Array(N * 3), gRad = new Float32Array(N), gAng = new Float32Array(N);
for (let i = 0; i < N; i++) { const r = Math.pow(K.rnd(i + 3), 0.6) * 420; const a = K.rnd(i + 9) * Math.PI * 2; const b = Math.acos(2 * K.rnd(i + 17) - 1); gRad[i] = r; gAng[i] = a; gPos[i * 3] = r * Math.sin(b) * Math.cos(a); gPos[i * 3 + 1] = r * Math.cos(b); gPos[i * 3 + 2] = r * Math.sin(b) * Math.sin(a); }
const gGeo = new THREE.BufferGeometry(); gGeo.setAttribute("position", new THREE.BufferAttribute(gPos, 3));
const gMat = new THREE.PointsMaterial({ color: 0xffe2b0, size: 14, map: K.glowTex("rgba(255,226,176,1)"), transparent: true, opacity: 0.9, depthWrite: false, sizeAttenuation: true, toneMapped: false });
const galaxies = new THREE.Points(gGeo, gMat); sc.add(galaxies);
const sunT = await tex("sun.jpg");
const sun = new THREE.Mesh(new THREE.SphereGeometry(70, 96, 64), new THREE.MeshBasicMaterial({ map: sunT, color: new THREE.Color(1.4, 1.1, 0.8), toneMapped: false })); sc.add(sun);
const EA = K.earth(sc, { day, night, topo }, 60); EA.group.children[EA.group.children.length - 1].scale.setScalar(0.93);
const hbg = new THREE.Mesh(new THREE.SphereGeometry(55, 64, 48), new THREE.MeshBasicMaterial({ color: 0xffb070, transparent: true, opacity: 0.6, toneMapped: false })); sc.add(hbg);
const bubbles = []; for (let i = 0; i < 9; i++) { const b = new THREE.Mesh(new THREE.SphereGeometry(70, 48, 32), new THREE.MeshStandardMaterial({ color: 0x5b7fb8, transparent: true, opacity: 0.25, roughness: 0.2 })); b.position.set((i % 3 - 1) * 190, (Math.floor(i / 3) - 1) * 150, -60 + (i % 2) * 40); sc.add(b); bubbles.push(b); }
const flash = K.sprite(sc, K.glowTex("rgba(255,240,200,1)"), 1, V(0, 0, 0), 0);
const W = [
  [0.0, 46.0, "Warum existiert das Universum?"],
  [47.0, 85.0, "Galaxien fliegen auseinander"],
  [86.0, 117.0, "Ein Lichtjahr"],
  [125.0, 151.0, "Das Echo des Urknalls"],
  [152.0, 170.0, "Der Hefeteig-Vergleich"],
  [171.0, 284.0, "Woraus besteht das Universum?"],
  [292.0, 391.0, "Warum gibt es Materie?"],
  [392.0, 419.0, "Feintuning"],
  [420.0, 508.0, "Multiversum: eine Hypothese"],
  [509.0, 578.0, "Die Sinnfrage"],
  [579.0, 650.0, "Wie geht es weiter?"],
  [651.0, 731.0, "Zusammenfassung"],
];
renderAt = (t) => {
  E.look([1, 1, 1], [0, 0, 0], 0.2, 0.9); E.grade.uniforms.flash.value = 0;
  cam.fov = 40; cam.aspect = window.FMT.W / window.FMT.H; cam.updateProjectionMatrix();
  const swing = 0.00003 * t; cam.position.set(Math.sin(swing * 400) * 120, 60, 700); cam.lookAt(0, 0, 0);
  const expand = K.prog(t, 47, 40); const exp = 1 + 0.9 * expand;
  galaxies.visible = true; galaxies.scale.setScalar(exp);
  galaxies.rotation.y = t * 0.02;
  gMat.opacity = t >= 579 ? Math.max(0.05, 0.9 - (t - 579) / 80) : 0.9;
  sun.visible = t >= 392 && t < 420; EA.group.visible = (t >= 392 && t < 420) || (t >= 509 && t < 579) || (t >= 651); EA.group.position.set(t >= 392 && t < 420 ? 150 : 0, 0, 0);
  EA.mesh.rotation.y = t * 0.15; EA.clouds.rotation.y = t * 0.17; sun.position.set(-150, 0, 0);
  hbg.visible = t >= 125 && t < 152; hbg.scale.setScalar(1 + 0.08 * Math.sin(t * 3));
  bubbles.forEach((b) => (b.visible = t >= 420 && t < 509));
  flash.material.opacity = t >= 285 && t < 292 ? (1 - (t - 285) / 7) : 0; flash.scale.setScalar(200);
  E.render(sc, t);
  let html = "", al = 0;
  for (const w of W) if (t >= w[0] && t < w[1]) { html = w[2]; al = K.cl(Math.min((t - w[0]) / 0.4, (w[1] - t) / 0.4)); }
  word(html, al);
};
