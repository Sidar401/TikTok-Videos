// Helfer für den Magazin-Stil. Erwartet globale Variable tl (GSAP-Timeline) und DUR.
const show = (s, a, b) => { tl.set(s, { opacity: 1 }, a); if (b !== undefined) tl.set(s, { opacity: 0 }, b); };
const up = (s, a, d = 0.5) => tl.fromTo(s, { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: d, ease: "power3.out" }, a);
const peek = (s, a, from = 520) => tl.fromTo(s, { y: from }, { y: 0, duration: 0.7, ease: "back.out(1.3)" }, a);
const note = (s, a) => tl.fromTo(s, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, a);
const count = (id, to, a, d, fmt = (v) => Math.round(v)) => { const o = { v: 0 }; tl.to(o, { v: to, duration: d, ease: "power2.out", onUpdate: () => (document.getElementById(id).textContent = fmt(o.v)) }, a); };
// Szenenwechsel: alte Szene kurz nach oben weg, neue kommt
const scenes = (list) => list.forEach(([s, a, b], i) => {
  tl.fromTo(s, { opacity: 0 }, { opacity: 1, duration: i ? 0.2 : 0.01 }, a);
  if (b !== undefined) tl.to(s, { opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }, b - 0.2);
  tl.fromTo(s, { scale: 1 }, { scale: 1.025, duration: (b ?? DUR) - a, ease: "none" }, a);
});
const kopf = () => {
  tl.fromTo("#logo", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.8)" }, 0);
  tl.fromTo("#name", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, 0.1);
  tl.to("#rule-in", { width: "100%", duration: DUR, ease: "none" }, 0);
};
const caps = (list) => list.forEach(([s, a, b]) => show(s, a, b));
const folgen = (a) => { tl.fromTo("#follow", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, a);
  tl.to("#follow span", { scale: 1.05, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, a + 0.5); };
// Kopf ohne Fortschrittsbalken (Nutzer 16.11.)
const kopf2 = () => {
  tl.fromTo("#logo", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(1.8)" }, 0);
  tl.fromTo("#name", { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, 0.1);
};
// Schluss-Karte mit großem Logo
const schluss = (a) => {
  tl.fromTo("#cta", { opacity: 0 }, { opacity: 1, duration: 0.35 }, a);
  tl.fromTo("#cta .ring", { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.6, ease: "back.out(1.7)" }, a + 0.1);
  tl.fromTo("#cta .n", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, a + 0.45);
  tl.fromTo("#cta .pill span", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)" }, a + 1.0);
  tl.to("#cta .pill span", { scale: 1.07, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, a + 1.5);
};
// Kommentar-Aufruf: Fenster, Text tippt, Zeiger klickt „Kommentieren“. Gibt Tipp-/Klick-Zeiten zurück (für Sound).
const kommentar = (a, n) => {
  const step = 0.08;
  tl.fromTo("#co", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, a);
  tl.fromTo("#co-bn", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, a + 0.15);
  tl.to("#co .tz", { opacity: 1, duration: 0.01, stagger: step }, a + 0.5);
  tl.fromTo("#co-cur", { opacity: 1 }, { opacity: 0, duration: 0.3, repeat: 13, yoyo: true, ease: "steps(1)" }, a + 0.3);
  const k = a + 0.5 + n * step + 0.9;
  tl.fromTo("#co-z", { x: -200, y: 120, opacity: 0 }, { x: 260, y: -175, opacity: 1, duration: 0.8, ease: "power2.inOut" }, k - 0.85);
  tl.to("#co-z", { scale: 0.82, duration: 0.08, yoyo: true, repeat: 1 }, k);
  tl.to("#co-btn", { scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }, k);
  tl.to(["#co", "#co-bn", "#co-z"], { opacity: 0, duration: 0.3 }, k + 0.9);
  // Bild rückt während des Aufrufs kleiner nach unten, damit nichts verdeckt wird (Nutzer 05.12.)
  tl.to(".pw", { y: 230, scale: 0.7, transformOrigin: "540px 1500px", duration: 0.4, ease: "power2.out" }, a);
  tl.to(".pw", { y: 100, scale: 1, duration: 0.4, ease: "power2.inOut" }, k + 0.9);
};
// Logo-Intro (3 s): Logo knallt in die Mitte, rutscht nach links, Name fährt rein, darunter 3 Begriffe.
const logoIntro = (a, d = 3) => {
  tl.set("#ls-bg", { opacity: 1 }, a); tl.set("#ls-bg", { opacity: 0 }, a + d);
  tl.set(["#logo", "#name"], { opacity: 0 }, a); tl.set(["#logo", "#name"], { opacity: 1 }, a + d);
  tl.fromTo("#ls-logo", { scale: 0, rotation: -25, opacity: 1 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.4)", immediateRender: false }, a);
  tl.fromTo("#ls-ring", { scale: 0.6, opacity: 1 }, { scale: 1.7, opacity: 0, duration: 0.7, ease: "power2.out", immediateRender: false }, a + 0.15);
  tl.fromTo(["#ls-logo", "#ls-ring"], { x: 0 }, { x: -278, duration: 0.5, ease: "power3.inOut" }, a + 0.75);
  tl.fromTo("#ls-txt", { x: 260, opacity: 0, clipPath: "inset(0 0 0 100%)" }, { x: 0, opacity: 1, clipPath: "inset(0 0 0 0%)", duration: 0.55, ease: "power3.out" }, a + 0.9);
  tl.fromTo("#ls-tag", { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease: "power2.out" }, a + 1.35);
  tl.to(["#ls-logo", "#ls-txt"], { scale: 1.02, duration: 1.2, ease: "none" }, a + 1.4);
  tl.to(["#ls-logo", "#ls-txt"], { opacity: 0, duration: 0.2 }, a + d - 0.2);
};
// Teilen-Aufruf (dunkle Pille unten, wackelt kurz)
const teilen = (a) => {
  tl.fromTo("#teilen", { y: 60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(2)" }, a);
  tl.to("#teilen span", { rotation: 3, duration: 0.12, yoyo: true, repeat: 7, ease: "sine.inOut" }, a + 0.5);
  tl.to("#teilen", { opacity: 0, duration: 0.3 }, a + 3.6);
};
// Nutzer 18.12.: Logo-Intro mittig – Logo oben, Schrift darunter
const logoIntro2 = (a, d = 3) => {
  tl.set("#ls-bg", { opacity: 1 }, a); tl.set("#ls-bg", { opacity: 0 }, a + d);
  tl.set(["#logo", "#name"], { opacity: 0 }, a); tl.set(["#logo", "#name"], { opacity: 1 }, a + d);
  tl.fromTo("#li-logo", { scale: 0, rotation: -25, opacity: 1 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.4)", immediateRender: false }, a);
  tl.fromTo("#li-ring", { scale: 0.6, opacity: 1 }, { scale: 1.6, opacity: 0, duration: 0.7, ease: "power2.out", immediateRender: false }, a + 0.15);
  tl.fromTo("#li-txt", { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, a + 0.55);
  tl.fromTo("#li-tag", { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.35, ease: "power2.out" }, a + 1.0);
  tl.to(["#li-logo", "#li-txt"], { scale: 1.02, duration: 1.4, ease: "none" }, a + 1.2);
  tl.to(["#li-logo", "#li-txt"], { opacity: 0, duration: 0.2 }, a + d - 0.2);
};
// Gratis-E-Book-Balken: fährt von links rein, bleibt d Sekunden
const ebook = (a, d = 5) => {
  tl.fromTo("#eb", { x: -1100, opacity: 1 }, { x: 0, duration: 0.6, ease: "power3.out", immediateRender: false }, a);
  tl.fromTo("#eb .bk", { rotation: -12, scale: 0.7 }, { rotation: 0, scale: 1, duration: 0.5, ease: "back.out(2)" }, a + 0.4);
  tl.to("#eb .c b", { scale: 1.08, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }, a + 1.2);
  tl.to("#eb", { x: 1100, duration: 0.5, ease: "power3.in" }, a + d - 0.5);
  tl.to(".pw", { y: -120, scale: 0.82, transformOrigin: "540px 600px", duration: 0.5, ease: "power2.out" }, a);
  tl.to(".pw", { y: 100, scale: 1, duration: 0.5, ease: "power2.inOut" }, a + d - 0.4);
};
// Abo-Leiste: Zeiger klickt „Folgen“ -> „Gefolgt“, Glocke wackelt
const abo = (a, d = 4.5) => {
  tl.fromTo("#ab", { y: 200, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.6)" }, a);
  tl.fromTo("#ab-z", { x: 220, y: 160, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.8, ease: "power2.inOut" }, a + 0.7);
  tl.to("#ab-z", { scale: 0.8, duration: 0.08, yoyo: true, repeat: 1 }, a + 1.55);
  tl.to("#ab .b1", { opacity: 0, duration: 0.15 }, a + 1.6); tl.to("#ab .b2", { opacity: 1, duration: 0.15 }, a + 1.6);
  tl.fromTo("#ab .up", { scale: 1 }, { scale: 1.3, duration: 0.15, yoyo: true, repeat: 1 }, a + 1.9);
  tl.to("#ab-z", { x: 120, duration: 0.4, ease: "power2.inOut" }, a + 2.1);
  tl.to("#ab .gl", { rotation: 18, duration: 0.08, yoyo: true, repeat: 7, transformOrigin: "50% 10%" }, a + 2.5);
  tl.to(["#ab", "#ab-z"], { opacity: 0, duration: 0.3 }, a + d - 0.3);
  tl.to(".pw", { y: -120, scale: 0.82, transformOrigin: "540px 600px", duration: 0.5, ease: "power2.out" }, a);
  tl.to(".pw", { y: 100, scale: 1, duration: 0.5, ease: "power2.inOut" }, a + d - 0.4);
};
