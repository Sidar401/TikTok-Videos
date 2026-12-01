#!/usr/bin/env python3
"""Test: sprechender Beagle (10 s, ohne Stimme). Mund-Zustände wechseln im Sprech-Muster, Blinzeln, Wippen, Zoom, Pop-Symbole."""
import random
from pathlib import Path
HERE = Path(__file__).parent
D = 10.0
random.seed(7)
STATES = ["zu", "halb", "o", "sprech", "blink", "gross"]
imgs = "".join(f'<img id="st_{s}" class="st" src="assets/sprech/{s}.png" style="opacity:{1 if s == "zu" else 0}"/>' for s in STATES)

tl = []
def T(js): tl.append(js)

def zustand(t, name):
    T(f'tl.set(".st", {{opacity: 0}}, {t:.3f}); tl.set("#st_{name}", {{opacity: 1}}, {t:.3f});')

# Sprechphasen (Start, Ende, Text)
phasen = [(0.9, 3.3, "Hallo, ich bin dein Beagle!"), (3.9, 6.6, "Heute: Geld-Tipps!"), (7.2, 9.4, "Folge uns für mehr!")]
muster = ["halb", "sprech", "o", "halb", "sprech", "zu", "halb", "o", "sprech", "halb"]
blinks = [2.0, 5.3, 8.4]
zoom_von, zoom_bis = 4.4, 6.0

events = []
for (a, b, _) in phasen:
    t = a
    while t < b - 0.12:
        events.append((t, random.choice(muster)))
        t += random.choice([0.10, 0.12, 0.14, 0.16, 0.2])
    events.append((b, "zu"))
for bt in blinks:
    events.append((bt, "blink")); events.append((bt + 0.15, "zu"))
events.append((zoom_von, "gross")); events.append((zoom_von + 0.55, "halb"))
events.sort(key=lambda e: e[0])
# Blinzeln darf nicht von Sprechzuständen überschrieben werden: einfach nach Zeit sortiert abspielen
for t, n in events:
    zustand(t, n)

# Wippen + Pop-in
T('tl.set("#zoom", {scale: 0.8}, 0); tl.fromTo("#fig", {scale: 0.55, y: 160, opacity: 0}, {scale: 1, y: 0, opacity: 1, duration: 0.55, ease: "back.out(1.8)"}, 0.1);')
T('for (let i = 0; i < 9; i++) { tl.to("#bob", {y: -12, rotation: 1.2, duration: 0.55, ease: "sine.inOut"}, 0.8 + i * 1.1); tl.to("#bob", {y: 0, rotation: -1.2, duration: 0.55, ease: "sine.inOut"}, 1.35 + i * 1.1); }')
# Zoom: weit -> nah -> weit (wie bei der Eule)
zooms = [(1.5, 2.8, 1.6), (4.4, 6.0, 2.2), (7.6, 8.9, 1.6)]
for a, b, sc in zooms:
    T(f'tl.to("#zoom", {{scale: {sc}, duration: 0.35, ease: "power3.out"}}, {a});')
    T(f'tl.to("#zoom", {{scale: 0.8, duration: 0.5, ease: "power2.inOut"}}, {b});')

# Pop-Symbole oben
pops = [(1.2, 2.9, "pop1"), (4.7, 6.3, "pop2"), (7.5, 9.2, "pop3")]
for a, b, i in pops:
    T(f'tl.fromTo("#{i}", {{scale: 0, opacity: 0, rotation: -8}}, {{scale: 1, opacity: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)"}}, {a});')
    T(f'tl.to("#{i}", {{scale: 0.6, opacity: 0, duration: 0.25, ease: "power2.in"}}, {b});')
# Untertitel
for k, (a, b, txt) in enumerate(phasen):
    T(f'tl.fromTo("#cap{k}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.2}}, {a});')
    T(f'tl.to("#cap{k}", {{opacity: 0, duration: 0.15}}, {b});')
caps = "".join(f'<div id="cap{k}" class="cap" style="opacity:0">{t}</div>' for k, (a, b, t) in enumerate(phasen))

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
  background: radial-gradient(ellipse at 50% 55%, #ff8a1f33 0%, #ff8a1f0d 38%, transparent 62%), radial-gradient(ellipse at 50% 50%, #1b1f22 0%, #0e1012 75%); }}
#raster {{ position:absolute; inset:0; background-image: linear-gradient(#ffffff0c 2px, transparent 2px), linear-gradient(90deg, #ffffff0c 2px, transparent 2px); background-size:90px 90px; }}
#logo {{ position:absolute; left:445px; top:100px; width:190px; height:190px; border-radius:50%; overflow:hidden; border:5px solid #DB8622; box-shadow:0 0 30px #ff8a1f88; z-index:5; }}
#logo img {{ width:100%; height:100%; object-fit:cover; }}
#brand {{ position:absolute; left:0; top:300px; width:1080px; text-align:center; font-size:38px; font-weight:800; color:#ffffffdd; z-index:5; }}
#frame {{ position:absolute; inset:0; border:26px solid #DB8622; z-index:10; }}
#zoom {{ position:absolute; left:260px; top:1020px; width:560px; height:640px; transform-origin: 50% 25%; }}
#bob {{ position:absolute; inset:0; transform-origin: 50% 100%; }}
#fig {{ position:absolute; inset:0; transform-origin: 50% 100%; }}
.st {{ position:absolute; inset:0; width:100%; height:100%; }}
.pop {{ position:absolute; z-index:6; font-weight:900; text-align:center; white-space:nowrap; opacity:0; }}
.pill {{ display:inline-block; padding:14px 44px; border-radius:60px; font-size:70px; color:#fff; }}
.cap {{ position:absolute; left:110px; width:860px; top:1650px; padding:22px 20px; border-radius:26px; background:#000000b3; text-align:center; z-index:7; font-weight:800; font-size:52px; line-height:1.15; color:#fff; }}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<div id="raster"></div>
<div id="logo"><img src="assets/beagle.png" alt=""/></div><div id="brand">HundeFinanzTv</div>
<div id="pop1" class="pop" style="left:80px;top:760px"><span class="pill" style="background:#22c55e;box-shadow:0 0 40px #22c55e88">▲ DAX +3 %</span></div>
<div id="pop2" class="pop" style="left:560px;top:700px"><span class="pill" style="background:#ff4d4d;box-shadow:0 0 40px #ff4d4d88">▼ CRASH?</span></div>
<div id="pop3" class="pop" style="left:300px;top:780px"><span class="pill" style="background:#DB8622;box-shadow:0 0 40px #ff8a1f88">+ FOLGEN</span></div>
<div id="zoom"><div id="bob"><div id="fig">{imgs}</div></div></div>
{caps}
<div id="frame"></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
(HERE / "index.html").write_text(html)
print("ok", len(events), "Zustandswechsel")
