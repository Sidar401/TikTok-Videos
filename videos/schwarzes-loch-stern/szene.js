const W = (w, ab = 0) => { const x = WORDS.find((q) => q.s >= ab - 0.01 && q.w.toLowerCase().replace(/[^a-zäöüß0-9]/g, "").startsWith(w)); return x ? x.s : ab; };
const lerpLog = (a, b, f) => Math.exp(lerp(Math.log(a), Math.log(b), f));
K.reseed(512);
// @modelle
const sunT = await tex("sun.jpg");
const greyT = (() => { const im = sunT.image; const c = document.createElement("canvas"); c.width = im.width; c.height = im.height; const x = c.getContext("2d"); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height); const a = d.data;
  for (let i = 0; i < a.length; i += 4) { const l = Math.min(255, (a[i] * 0.5 + a[i + 1] * 0.4 + a[i + 2] * 0.1) * 1.15); a[i] = a[i + 1] = a[i + 2] = l; } x.putImageData(d, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
const diskMat = () => new THREE.ShaderMaterial({ uniforms: { time: { value: 0 }, bright: { value: 1 } }, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending,
  vertexShader: `varying vec2 vP;void main(){vP=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader: `uniform float time,bright;varying vec2 vP;void main(){float r=length(vP);float a=atan(vP.y,vP.x);float k=(r-4.2)/12.;
    float sw=.55+.45*sin(a*7.-r*1.4+time*2.2)*sin(a*3.+r*.8-time*1.3);vec3 c=mix(vec3(1.,.97,.92),vec3(1.,.55,.2),smoothstep(0.,.4,k));c=mix(c,vec3(.55,.1,.04),smoothstep(.4,1.,k));
    float al=(1.-smoothstep(.0,1.,k))*(.5+.5*sw)*smoothstep(0.,.05,k);gl_FragColor=vec4(c*al*bright*1.15,al*bright);}` });
// ================= Schwarzes-Loch-Stern =================
const sb = new THREE.Scene(); K.stars(sb, 10000, -1, 60000, 1.7).material.opacity = 0.75;
const BH = new THREE.Group(); sb.add(BH); BH.add(new THREE.Mesh(new THREE.SphereGeometry(3, 64, 48), new THREE.MeshBasicMaterial({ color: 0x000000 })));
const DM = diskMat(); const DISK = new THREE.Mesh(new THREE.RingGeometry(4.2, 16, 200, 6), DM); DISK.rotation.x = -Math.PI / 2 + 0.25; BH.add(DISK);
const PR = new THREE.Mesh(new THREE.TorusGeometry(3.25, 0.12, 12, 128), new THREE.MeshBasicMaterial({ color: 0xffd9a8, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false })); BH.add(PR);
const bhO = new THREE.Object3D(); BH.add(bhO);
const RS = 26; // Gashülle
const shellM = new THREE.MeshBasicMaterial({ map: greyT, color: new THREE.Color(1.7, 0.36, 0.12), toneMapped: false, transparent: true, opacity: 1, depthWrite: false });
const SHELL = new THREE.Mesh(new THREE.SphereGeometry(RS, 128, 96), shellM); SHELL.renderOrder = 2; sb.add(SHELL);
const rimM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { a: { value: 1 } },
  vertexShader: `varying vec3 vN;varying vec3 vW;void main(){vN=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,
  fragmentShader: `uniform float a;varying vec3 vN;varying vec3 vW;void main(){vec3 v=normalize(cameraPosition-vW);float f=pow(1.-max(dot(vN,v),0.),2.5);gl_FragColor=vec4(vec3(1.,.35,.12)*f*1.6*a,1.);}` });
const RIM = new THREE.Mesh(new THREE.SphereGeometry(RS * 1.02, 96, 64), rimM); RIM.renderOrder = 3; sb.add(RIM);
const shG = K.sprite(sb, K.glowTex("rgba(255,90,40,1)"), RS * 4.2, V(0, 0, 0), 0.7); const shO = new THREE.Object3D(); sb.add(shO); shO.position.set(0, RS * 0.75, 0);
// Gas im Inneren + Einfall-Spirale
const gasN = 22000, gasP = new Float32Array(gasN * 3), gasS = []; { K.reseed(7); for (let i = 0; i < gasN; i++) { const r = 6 + Math.pow(K.rnd(), 0.6) * (RS - 7); const th = K.rnd() * 6.283, ph = Math.acos(2 * K.rnd() - 1); gasS.push([r, th, ph, 0.4 + K.rnd()]); } }
const gasGeo = new THREE.BufferGeometry(); gasGeo.setAttribute("position", new THREE.BufferAttribute(gasP, 3)); const GAS = new THREE.Points(gasGeo, new THREE.PointsMaterial({ color: 0xff7a3a, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); GAS.frustumCulled = false; sb.add(GAS);
const gasO = new THREE.Object3D(); sb.add(gasO); gasO.position.set(RS * 0.55, RS * 0.35, RS * 0.3);
// ================= Webb =================
const sj = new THREE.Scene(); K.stars(sj, 9000, -1, 60000, 1.6).material.opacity = 0.7; sj.add(new THREE.AmbientLight(0x2a2e38, 0.5)); const lj = new THREE.DirectionalLight(0xfff2e0, 2.4); lj.position.set(-3, 4, 5); sj.add(lj);
const JW = MO.jwst(); sj.add(JW.g); const jwO = new THREE.Object3D(); sj.add(jwO); jwO.position.set(0, 9, 0);
// ================= Tiefes Feld mit roten Punkten =================
const sf = new THREE.Scene(); { K.reseed(51); for (let i = 0; i < 900; i++) { const col = K.rnd() < 0.5 ? "rgba(255,215,175,.9)" : "rgba(170,200,255,.9)"; const s = K.sprite(sf, K.glowTex(col), 5 + K.rnd() * 16, V((K.rnd() - 0.5) * 1700, (K.rnd() - 0.5) * 3000, -K.rnd() * 1600), 0.55); s.material.rotation = K.rnd() * 3; s.scale.set(s.scale.x, s.scale.y * (0.35 + K.rnd() * 0.65), 1); } }
K.stars(sf, 6000, -1, 60000, 1.4).material.opacity = 0.5;
const RED = [], RING = []; { K.reseed(61); for (let i = 0; i < 26; i++) { const p = V((K.rnd() - 0.5) * 900, (K.rnd() - 0.5) * 1600, -100 - K.rnd() * 500); if (i === 0) p.set(30, -40, -200); RED.push(K.sprite(sf, K.glowTex("rgba(255,40,30,1)"), 26, p, 1));
    const rg = new THREE.Mesh(new THREE.TorusGeometry(24, 1.6, 8, 64), new THREE.MeshBasicMaterial({ color: 0xffd23f, transparent: true, opacity: 0, toneMapped: false, depthWrite: false })); rg.position.copy(p); sf.add(rg); RING.push(rg); } }
const redO = new THREE.Object3D(); redO.position.copy(RED[0].position); sf.add(redO);
// ===== Zeiten =====
const tDas = W("das", 3), tFor = W("forscher", 8.5), tIhr = W("ihr"), tSie = W("sie", 15.8), tWas = W("was", 20.5), tAnt = W("die", 26), tEs = W("es", 31), tDas2 = W("das", 35.5), tVon = W("von", 41), tFor2 = W("forscher", 44.5), tGen = W("genau"), tViel = W("vielleicht"), tHat = W("hättest"), END = 65.6, KARTE = 11.85;
label("James Webb", jwO, 3, { t0: tDas + 0.8, t1: tFor - 0.1, size: 54, gap: 18 }); label("Webb", jwO, 3, { t0: tGen + 0.3, t1: tViel - 0.1, size: 54, gap: 18 });
label("Schwarzes Loch", bhO, 3.4, { t0: W("riesiges") - 0.2, t1: tEs - 0.1, size: 54, gap: 18 }); label("dichtes Gas", gasO, 2, { t0: W("kugel") - 0.2, t1: tDas2 - 0.1, size: 52, gap: 14 });
label("Riesen-Stern?", shO, 4, { t0: W("riesen", 42) - 0.3, t1: tFor2 - 0.1, size: 56, gap: 18 });
const logo = (f, h = 100) => `<div style="display:inline-block;background:#fff;border-radius:22px;padding:14px 28px;margin-bottom:16px"><img src='assets/logos/${f}' style='height:${h}px;display:block'></div><br>`;
const WORDEL = document.getElementById("word");
renderAt = (t) => {
  E.grade.uniforms.flash.value = 0; E.look([1, 1, 1], [0, 0, 0], 0.32, 0.86);
  let scene = sb, pos = V(0, 10, 90), look = V(0, 0, 0), fov = 44, shell = 1, gas = 0, inflow = 0, disk = 1;
  DM.uniforms.time.value = t; SHELL.rotation.y = t * 0.05; BH.rotation.y = 0;
  const orbit = (a, r, y) => V(Math.sin(a) * r * 1.55, y, Math.cos(a) * r * 1.55);
  if (t < tDas) { const f = prog(t, 0, tDas); pos = orbit(0.2 + f * 0.25, lerp(70, 58, f), 14); shell = 1 - 0.85 * cl((t - 2.0) / 0.8); gas = 1 - shell; }
  else if (t < tFor) { scene = sj; const f = K.eio(prog(t, tDas, tFor - tDas)); JW.g.rotation.set(0.2, 0.5 + f * 0.6, 0); const a = 0.6 + f * 0.4; pos = V(Math.sin(a) * 34, 8, Math.cos(a) * 34); look = V(0, 3, 0); fov = 46; }
  else if (t < tIhr) { scene = sf; const f = prog(t, tFor, tIhr - tFor); pos = V(0, 0, lerp(900, 640, f)); look = V(0, 0, 0); fov = 50; }
  else if (t < tSie) { scene = sf; const f = K.eio(prog(t, tIhr, tSie - tIhr)); pos = V(lerp(0, 20, f), lerp(0, -30, f), lerp(640, 1200, f)); look = V(lerp(0, 20, f), lerp(0, -30, f), 0); fov = 50; }
  else if (t < tWas) { const f = prog(t, tSie, tWas - tSie); if (f < 0.35) { scene = sf; const g = K.eio(f / 0.35); pos = V(30, -40, lerpLog(400, -180, g)); look = V(30, -40, -200); fov = 50; } else { const g = (f - 0.35) / 0.65; pos = orbit(0.4 + g * 0.3, lerp(150, 95, K.eout(g)), 10); } }
  else if (t < tAnt) { const f = prog(t, tWas, tAnt - tWas); pos = orbit(0.7 + f * 0.3, 92, lerp(10, 18, f)); }
  else if (t < tEs) { const f = K.eio(prog(t, tAnt, tEs - tAnt)); shell = lerp(1, 0.1, cl((t - W("inneren") + 0.3) / 1.5)); gas = 1 - shell; pos = orbit(1.0 + f * 0.3, lerp(90, 52, f), lerp(18, 12, f)); }
  else if (t < tDas2) { const f = prog(t, tEs, tDas2 - tEs); shell = 0.1; gas = 1; pos = orbit(1.3 + f * 0.4, lerp(60, 70, f), 16); }
  else if (t < tVon) { const f = prog(t, tDas2, tVon - tDas2); shell = lerp(0.1, 0.5, cl((t - W("glüht") + 0.2) / 2)); gas = 1; inflow = 1; pos = orbit(1.7 + f * 0.4, lerp(48, 40, f), lerp(22, 14, f)); }
  else if (t < tFor2) { const f = K.eio(prog(t, tVon, tFor2 - tVon)); shell = lerp(0.5, 1, cl(f * 2)); gas = 1 - shell; pos = orbit(2.1 + f * 0.2, lerp(70, 110, f), 10); }
  else if (t < tGen) { const f = prog(t, tFor2, tGen - tFor2); shell = 0.5 + 0.5 * Math.cos(f * 6.283); gas = 1 - shell; inflow = gas; pos = orbit(2.3 + f * 0.5, 72, 14); }
  else if (t < tViel) { scene = sj; const f = K.eio(prog(t, tGen, tViel - tGen)); JW.g.rotation.set(0.25, 1.1 + f * 0.5, 0); const a = 0.3 + f * 0.5; pos = V(Math.sin(a) * 30, 6, Math.cos(a) * 30); look = V(0, 3, 0); fov = 46; }
  else if (t < tHat) { scene = sf; const f = K.eio(prog(t, tViel, tHat - tViel)); pos = V(lerp(-100, 100, f), lerp(200, -200, f), lerp(1400, 800, f)); look = V(0, 0, 0); fov = 50; }
  else { const f = prog(t, tHat, END - tHat); shell = 0.35; gas = 1; inflow = 1; pos = orbit(2.8 + f * 0.4, lerp(85, 70, f), 16); }
  if (scene === sb) { shellM.opacity = shell; rimM.uniforms.a.value = 0.5 + 0.5 * shell; shG.material.opacity = 0.25 + 0.5 * shell; DM.uniforms.bright.value = disk * (0.6 + 0.6 * inflow);
    GAS.material.opacity = 0.75 * gas; for (let i = 0; i < gasN; i++) { const [r0, th, ph, sp] = gasS[i]; let r = r0, a = th + t * 0.08 * sp; if (inflow > 0 && i % 3 === 0) { const k = ((t * 0.07 * sp + r0 / RS) % 1); r = lerp(RS - 1, 4.5, k); a = th + k * 9; }
      const flat = i % 3 === 0 && inflow > 0 ? 0.25 : 1; gasP[i * 3] = Math.sin(ph) * Math.cos(a) * r; gasP[i * 3 + 1] = Math.cos(ph) * r * flat; gasP[i * 3 + 2] = Math.sin(ph) * Math.sin(a) * r; } gasGeo.attributes.position.needsUpdate = true; }
  if (scene === sf) { const on = cl((t - W("punkte") + 0.2) / 0.6) * (1 - cl((t - tIhr) / 0.5)); RING.forEach((rg, i) => { rg.material.opacity = 0.9 * on * cl(i < 12 ? 1 : 0); rg.lookAt(cam.position); }); RED.forEach((s) => s.scale.setScalar(26 + 5 * Math.sin(t * 4))); }
  cam.fov = fov; cam.near = 0.1; cam.far = 200000; cam.updateProjectionMatrix(); cam.position.copy(pos); cam.lookAt(look);
  E.render(scene, t); updLabels(t);
  let wh = "", wa = 0; const seg = (a, b, h) => { if (t >= a && t < b) { wh = h; wa = cl((t - a) / 0.3) * (1 - cl((t - b + 0.4) / 0.3)); } };
  const sub = (s) => `<div class='sub'>${s}</div>`;
  seg(W("nasa") - 0.1, tFor - 0.1, logo("nasa.svg") + "Webb-Teleskop");
  seg(W("punkte") - 0.1, tIhr - 0.1, "🔴 kleine rote Punkte" + sub("hunderte davon"));
  seg(W("zwölf") - 0.1, tSie - 0.1, "über 12 Mrd. Jahre" + sub("war ihr Licht unterwegs"));
  seg(W("hell") - 0.1, tWas - 0.1, "zu hell · zu rot");
  seg(W("schwarzes", 45.5) - 0.1, tGen - 0.1, "Schwarzes-Loch-Stern" + sub("so etwas kannte man nicht"));
  seg(W("dezember") - 0.1, tViel - 0.1, "Dezember 2026" + sub("Webb schaut sich 2 genauer an"));
  seg(W("ersten") - 0.1, tHat - 0.1, "die ersten Riesen-Löcher?");
  WORDEL.style.top = t >= KARTE && t < KARTE + 5.4 ? "300px" : "";
  word(wh, wa); cap(t);
};
