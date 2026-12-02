#!/usr/bin/env python3
"""Maskottchen-Probevideos (ohne Stimme, je 15 s). Baut videos/maskottchen-test1 und -test2 (index.html).
Test 1: sprechender Beagle (Sprech-Set nach Muster) + Pose-Wechsel (Posen-Set) + Zoom weit->nah.
Test 2: Reaktionen/Requisiten (Megafon, Schock, Fragezeichen, beschriftetes Schild, Idee)."""
import random
from pathlib import Path

W_ = Path(__file__).resolve().parent.parent
SK = {"sprech": 1.066, "posen": 1.03, "reaktion": 0.98, "requisit": 0.99}   # Größenangleichung je Set
BASE = 1.1          # Anzeigegröße der 560x900-Leinwand
ANK_Y = 880         # Fußlinie in Leinwand-Koordinaten


def seite(name, dauer, bilder, aktionen, pills, caps, zooms, schild=None, shake=()):
    """bilder: {name: set}; aktionen: Liste (t, bildname, pop?)"""
    random.seed(11)
    imgs = ""
    for n, s in bilder.items():
        imgs += (f'<img id="st_{n}" class="st" src="assets/m/{n}.png" style="opacity:0;transform:scale({SK[s]})"/>')
    js = []
    for t, n, pop in aktionen:
        js.append(f'tl.set(".st", {{opacity: 0}}, {t:.3f}); tl.set("#st_{n}", {{opacity: 1}}, {t:.3f});')
        if pop:
            js.append(f'tl.fromTo("#sq", {{scaleY: 0.86, scaleX: 1.1}}, {{scaleY: 1, scaleX: 1, duration: 0.35, ease: "back.out(2.4)"}}, {t:.3f});')
    # Wippen
    js.append(f'for (let i = 0; i < {int(dauer / 1.1)}; i++) {{ tl.to("#bob", {{y: -10, rotation: 0.9, duration: 0.55, ease: "sine.inOut"}}, 0.7 + i * 1.1); tl.to("#bob", {{y: 0, rotation: -0.9, duration: 0.55, ease: "sine.inOut"}}, 1.25 + i * 1.1); }}')
    js.append('tl.set("#zoom", {scale: 1}, 0);')
    js.append('tl.fromTo("#base", {y: 200, opacity: 0}, {y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.6)"}, 0.05);')
    for a, b, sc in zooms:
        js.append(f'tl.to("#zoom", {{scale: {sc}, duration: 0.4, ease: "power3.out"}}, {a}); tl.to("#zoom", {{scale: 1, duration: 0.5, ease: "power2.inOut"}}, {b});')
    for t in shake:
        js.append(f'tl.to("#root", {{x: 14, duration: 0.05}}, {t}); tl.to("#root", {{x: -14, duration: 0.05}}, {t + 0.05}); tl.to("#root", {{x: 9, duration: 0.05}}, {t + 0.1}); tl.to("#root", {{x: 0, duration: 0.05}}, {t + 0.15});')
    ph = ""
    for i, (a, b, text, farbe, x, y) in enumerate(pills):
        ph += f'<div id="pl{i}" class="pop" style="left:{x}px;top:{y}px;opacity:0"><span class="pill" style="background:{farbe};box-shadow:0 0 40px {farbe}88">{text}</span></div>'
        js.append(f'tl.fromTo("#pl{i}", {{scale: 0, opacity: 0, rotation: -8}}, {{scale: 1, opacity: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)"}}, {a}); tl.to("#pl{i}", {{scale: 0.6, opacity: 0, duration: 0.25, ease: "power2.in"}}, {b});')
    ch = ""
    for k, (a, b, text) in enumerate(caps):
        ch += f'<div id="cap{k}" class="cap" style="opacity:0">{text}</div>'
        js.append(f'tl.fromTo("#cap{k}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.2}}, {a}); tl.to("#cap{k}", {{opacity: 0, duration: 0.15}}, {b});')
    sch = ""
    if schild:
        a, b, text = schild
        sch = f'<div id="sg" style="position:absolute;left:144px;top:555px;width:272px;height:170px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:92px;color:#16a34a;opacity:0;z-index:3">{text}</div>'
        js.append(f'tl.fromTo("#sg", {{scale: 0.3, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)"}}, {a}); tl.to("#sg", {{opacity: 0, duration: 0.1}}, {b});')
    html = f'''<!doctype html>
<html lang="de" data-resolution="portrait">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face {{ font-family: Montserrat; font-weight: 900; src: url(assets/fonts/montserrat-900.woff2) format("woff2"); }}
@font-face {{ font-family: Montserrat; font-weight: 800; src: url(assets/fonts/montserrat-800.woff2) format("woff2"); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#0e1012; }}
#root {{ position:relative; width:100%; height:100%; font-family: Montserrat, sans-serif; overflow:hidden;
  background: radial-gradient(ellipse at 50% 60%, #ff8a1f33 0%, #ff8a1f0d 38%, transparent 62%), radial-gradient(ellipse at 50% 50%, #1b1f22 0%, #0e1012 75%); }}
#raster {{ position:absolute; inset:0; background-image: linear-gradient(#ffffff0c 2px, transparent 2px), linear-gradient(90deg, #ffffff0c 2px, transparent 2px); background-size:90px 90px; }}
#logo {{ position:absolute; left:445px; top:100px; width:190px; height:190px; border-radius:50%; overflow:hidden; border:5px solid #DB8622; box-shadow:0 0 30px #ff8a1f88; z-index:5; }}
#logo img {{ width:100%; height:100%; object-fit:cover; }}
#brand {{ position:absolute; left:0; top:300px; width:1080px; text-align:center; font-size:38px; font-weight:800; color:#ffffffdd; z-index:5; }}
#frame {{ position:absolute; inset:0; border:26px solid #DB8622; z-index:10; }}
#base {{ position:absolute; left:{540 - 280 * BASE:.0f}px; top:{1700 - ANK_Y * BASE:.0f}px; width:560px; height:900px; transform:scale({BASE}); transform-origin:0 0; z-index:4; }}
#zoom {{ position:absolute; inset:0; transform-origin: 50% 27%; }}
#bob {{ position:absolute; inset:0; transform-origin: 50% 97.8%; }}
#sq {{ position:absolute; inset:0; transform-origin: 50% 97.8%; }}
.st {{ position:absolute; inset:0; width:100%; height:100%; transform-origin: 50% 97.8%; }}
.pop {{ position:absolute; z-index:6; font-weight:900; white-space:nowrap; }}
.pill {{ display:inline-block; padding:14px 44px; border-radius:60px; font-size:70px; color:#fff; }}
.cap {{ position:absolute; left:110px; width:860px; top:1655px; padding:20px 20px; border-radius:26px; background:#000000b8; text-align:center; z-index:7; font-weight:800; font-size:50px; line-height:1.15; color:#fff; }}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dauer}" data-width="1080" data-height="1920">
<div id="raster"></div>
<div id="logo"><img src="assets/beagle.png" alt=""/></div><div id="brand">HundeFinanzTv</div>
{ph}
<div id="base"><div id="zoom"><div id="bob"><div id="sq">{imgs}{sch}</div></div></div></div>
{ch}
<div id="frame"></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
    (W_ / "videos" / name / "index.html").write_text(html)


def sprechmuster(a, b):
    m = ["halb", "sprech", "o", "halb", "sprech", "zu", "halb", "o", "sprech", "halb"]
    ev = []
    t = a
    while t < b - 0.12:
        ev.append((t, random.choice(m), False)); t += random.choice([0.10, 0.12, 0.14, 0.16, 0.2])
    ev.append((b, "zu", False))
    return ev


S = {n: "sprech" for n in "zu,halb,o,sprech,blink,gross".split(",")}
P = {n: "posen" for n in "zeigen,geld,schirm,jubel,lupe,daumen".split(",")}
R = {n: "reaktion" for n in "schock,denkt,aerger,freude,facepalm,hoch".split(",")}
Q = {n: "requisit" for n in "megafon,zeitung,tablet,schild,idee,muenze".split(",")}

# ---- Test 1: sprechen + Posen ----
random.seed(11)
ev = [(0.15, "zu", False)]
ev += sprechmuster(0.8, 4.2)
ev += [(2.4, "blink", False), (2.55, "zu", False)]
ev += [(4.4, "geld", True)]
ev += sprechmuster(8.0, 10.6)
ev += [(10.8, "jubel", True), (12.8, "daumen", True)]
ev.sort(key=lambda e: e[0])
seite("maskottchen-test1", 15.0, {**S, **P}, ev,
      pills=[(1.2, 3.8, "▲ DAX +0,9 %", "#22c55e", 70, 740), (4.9, 7.6, "+ 3 % ", "#22c55e", 640, 700), (11.0, 12.6, "NEUES HOCH!", "#DB8622", 280, 640)],
      caps=[(0.9, 4.2, "Hallo, ich bin dein Beagle!"), (4.5, 7.8, "Gewinne? Kein Problem!"), (8.1, 10.7, "Ich erkläre dir Geld."), (10.9, 15.0, "Folge uns für mehr!")],
      zooms=[(1.0, 3.9, 1.9), (8.0, 10.5, 1.7), (11.0, 12.7, 1.5)])

# ---- Test 2: Reaktionen/Requisiten ----
ev2 = [(0.15, "megafon", False), (3.0, "schock", True), (6.0, "denkt", True), (9.0, "schild", True), (12.0, "idee", True)]
seite("maskottchen-test2", 15.0, {**R, **Q}, ev2,
      pills=[(0.6, 2.8, "EILMELDUNG", "#ff4d4d", 300, 700), (3.2, 5.8, "▼ −5 %", "#ff4d4d", 360, 700), (12.3, 14.8, "TIPP: RUHE!", "#DB8622", 330, 640)],
      caps=[(0.5, 2.9, "Achtung, Eilmeldung!"), (3.1, 5.9, "Der Markt bricht ein!"), (6.1, 8.9, "Was soll ich jetzt tun?"), (9.1, 11.9, "Heute wieder im Plus!"), (12.1, 15.0, "Mein Tipp: Ruhe bewahren!")],
      zooms=[(0.8, 2.8, 1.5), (3.2, 4.6, 1.9), (6.2, 8.2, 1.6), (12.3, 14.3, 1.5)],
      schild=(9.3, 11.9, "+3 %"), shake=(3.05,))
print("ok")
