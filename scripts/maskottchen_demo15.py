#!/usr/bin/env python3
"""Maskottchen-Demos 15 s (ohne Stimme), alle Sets inkl. erklaeren/gefuehle2/verbraucher (19.12.): baut videos/maskottchen-demo-a (Börse, Sprech-Set + Boerse-Set) und -b (Bewegung + Gefühle).
Aufruf: python3 scripts/maskottchen_demo30.py  → dann je Ordner: npx hyperframes render ..."""
import random
import shutil
import sys
from pathlib import Path

W_ = Path(__file__).resolve().parent.parent
BM = W_ / "brand" / "maskottchen"
SK = {"sprech": 1.05, "posen": 1.10, "reaktion": 1.04, "requisit": 1.06, "boerse": 1.08, "gefuehle": 1.086, "bewegung": 1.22, "erklaeren": 1.26, "gefuehle2": 1.27, "verbraucher": 1.26}  # Größenangleichung (Höhe ≈ 600 px)
BASE = 1.05
ANK_Y = 880
FUSS = 1490   # Fußlinie im Video
GRUEN, ROT, OR = "#22c55e", "#ff4d4d", "#DB8622"


def bauen(name, dauer, segs, shake=()):
    """segs: dict(t0,t1,img='set/name',pill=(text,farbe,x,y)|None,cap=text,zoom=scale|None,pop=bool,slide=(x0,x1,dauer)|None,flip=bool,sprech=bool)"""
    if len(sys.argv) > 1 and name not in sys.argv[1:]:
        return
    random.seed(5)
    ordner = W_ / "videos" / name
    (ordner / "assets" / "m").mkdir(parents=True, exist_ok=True)
    for f in ("beagle.png", "gsap.min.js", "caveat.woff2"):
        shutil.copy(W_ / "videos" / "boerse-11-12" / "assets" / f, ordner / "assets" / f)
    shutil.copytree(W_ / "videos" / "boerse-11-12" / "assets" / "fonts", ordner / "assets" / "fonts", dirs_exist_ok=True)
    for f in ("hyperframes.json", "meta.json", "package.json"):
        shutil.copy(W_ / "videos" / "boerse-11-12" / f, ordner / f)
    (ordner / "meta.json").write_text((ordner / "meta.json").read_text().replace("boerse-11-12", name))
    (ordner / "package.json").write_text((ordner / "package.json").read_text().replace("boerse-11-12", name))
    imgs, js, pills, caps = "", [], "", ""
    used = {}
    ev = []                                     # (t, bildid, pop)
    for i, s in enumerate(segs):
        s.setdefault("flip", False)
        if s.get("sprech"):
            a, b = s["t0"], s["t1"]
            muster = ["halb", "sprech", "o", "halb", "sprech", "zu", "halb", "o", "sprech", "halb"]
            ev.append((a, "sprech/zu", False)); t = a + 0.1
            while t < b - 0.15:
                ev.append((t, "sprech/" + random.choice(muster), False)); t += random.choice([0.10, 0.12, 0.14, 0.16, 0.2])
            ev.append((b, "sprech/zu", False))
        else:
            ev.append((s["t0"], s["img"], s.get("pop", True)))
            ev.append(("flip", s["t0"], s["flip"]))
    for e in ev:
        if e[0] == "flip":
            continue
        used[e[1]] = e[1].split("/")[0]
    for k, st in used.items():
        sid = k.replace("/", "_")
        shutil.copy(BM / k.split("/")[0] / (k.split("/")[1] + ".png"), ordner / "assets" / "m" / f"{sid}.png")
        imgs += f'<img id="st_{sid}" class="st" src="assets/m/{sid}.png" style="opacity:0;transform:scale({SK[st]})"/>'
    for e in ev:
        if e[0] == "flip":
            js.append(f'tl.set("#fl", {{scaleX: {-1 if e[2] else 1}}}, {e[1]:.3f});')
            continue
        t, k, pop = e
        sid = k.replace("/", "_")
        js.append(f'tl.set(".st", {{opacity: 0}}, {t:.3f}); tl.set("#st_{sid}", {{opacity: 1}}, {t:.3f});')
        if pop:
            js.append(f'tl.fromTo("#sq", {{scaleY: 0.86, scaleX: 1.1}}, {{scaleY: 1, scaleX: 1, duration: 0.35, ease: "back.out(2.4)"}}, {t:.3f});')
    js.append(f'for (let i = 0; i < {int(dauer / 1.1)}; i++) {{ tl.to("#bob", {{y: -10, rotation: 0.9, duration: 0.55, ease: "sine.inOut"}}, 0.7 + i * 1.1); tl.to("#bob", {{y: 0, rotation: -0.9, duration: 0.55, ease: "sine.inOut"}}, 1.25 + i * 1.1); }}')
    js.append('tl.fromTo("#base", {y: 200, opacity: 0}, {y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.6)"}, 0.05);')
    for i, s in enumerate(segs):
        a, b = s["t0"], s["t1"]
        if s.get("zoom"):
            js.append(f'tl.to("#zoom", {{scale: {s["zoom"]}, duration: 0.4, ease: "power3.out"}}, {a + 0.1}); tl.to("#zoom", {{scale: 1, duration: 0.5, ease: "power2.inOut"}}, {b - 0.5});')
        if not s.get("slide"):
            js.append(f'tl.set("#slide", {{x: 0}}, {a:.3f});')
        if s.get("slide"):
            x0, x1, d = s["slide"]
            js.append(f'tl.fromTo("#slide", {{x: {x0}}}, {{x: {x1}, duration: {d}, ease: "power1.inOut"}}, {a});')
        if s.get("pill"):
            text, farbe, x, y = s["pill"]
            pills += f'<div id="pl{i}" class="pop" style="left:{x}px;top:{y}px;opacity:0"><span class="pill" style="background:{farbe};box-shadow:0 0 40px {farbe}88">{text}</span></div>'
            js.append(f'tl.fromTo("#pl{i}", {{scale: 0, opacity: 0, rotation: -8}}, {{scale: 1, opacity: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)"}}, {a + 0.25}); tl.to("#pl{i}", {{scale: 0.6, opacity: 0, duration: 0.2}}, {b - 0.2});')
        if s.get("cap"):
            caps += f'<div id="cap{i}" class="cap" style="opacity:0">{s["cap"]}</div>'
            js.append(f'tl.fromTo("#cap{i}", {{opacity: 0, y: 20}}, {{opacity: 1, y: 0, duration: 0.2}}, {a + 0.1}); tl.to("#cap{i}", {{opacity: 0, duration: 0.15}}, {b - 0.1});')
    for t in shake:
        js.append(f'tl.to("#root", {{x: 14, duration: 0.05}}, {t}); tl.to("#root", {{x: -14, duration: 0.05}}, {t + 0.05}); tl.to("#root", {{x: 9, duration: 0.05}}, {t + 0.1}); tl.to("#root", {{x: 0, duration: 0.1}}, {t + 0.15});')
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
#slide {{ position:absolute; inset:0; z-index:4; }}
#base {{ position:absolute; left:{540 - 280 * BASE:.0f}px; top:{FUSS - ANK_Y * BASE:.0f}px; width:560px; height:900px; transform:scale({BASE}); transform-origin:0 0; }}
#zoom {{ position:absolute; inset:0; transform-origin: 50% 40%; }}
#bob {{ position:absolute; inset:0; transform-origin: 50% 97.8%; }}
#fl {{ position:absolute; inset:0; transform-origin: 50% 50%; }}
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
{pills}
<div id="slide"><div id="base"><div id="zoom"><div id="bob"><div id="fl"><div id="sq">{imgs}</div></div></div></div></div></div>
{caps}
<div id="frame"></div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script>
</body></html>'''
    (ordner / "index.html").write_text(html)



def P(text, farbe):
    return (text, farbe, int(540 - (len(text) * 46 + 88) / 2), 640)

bauen("maskottchen-demo15-a", 15.0, [
    dict(t0=0.2, t1=1.7, img="bewegung/winken", pill=P("HALLO!", OR), cap="Hallo, ich bin dein Beagle!", zoom=1.4),
    dict(t0=1.8, t1=3.3, img="erklaeren/zeigt_r", pill=P("SCHAU HIN", OR), cap="Ich zeige dir, worauf es ankommt.", zoom=1.4),
    dict(t0=3.4, t1=4.9, img="verbraucher/brief", pill=P("POST!", OR), cap="Ein Brief kommt ins Haus …", zoom=1.4),
    dict(t0=5.0, t1=6.5, img="verbraucher/warnung", pill=P("ACHTUNG", ROT), cap="Vorsicht bei Fristen!", zoom=1.4),
    dict(t0=6.6, t1=8.1, img="erklaeren/lupe", pill=P("PRÜFEN", OR), cap="Erst genau nachsehen.", zoom=1.4),
    dict(t0=8.2, t1=9.7, img="verbraucher/kreuz", pill=P("FALSCH", ROT), cap="Das stimmt nicht.", zoom=1.4),
    dict(t0=9.8, t1=11.3, img="verbraucher/haken", pill=P("RICHTIG", GRUEN), cap="Das stimmt.", zoom=1.4),
    dict(t0=11.4, t1=12.9, img="verbraucher/schutz", pill=P("GESCHÜTZT", GRUEN), cap="So schützt du dein Geld.", zoom=1.4),
    dict(t0=13.0, t1=15.0, img="posen/daumen", pill=P("FOLGE UNS!", OR), cap="Folge uns für mehr Geld-Wissen!", zoom=1.4),
])

bauen("maskottchen-demo15-b", 15.0, [
    dict(t0=0.2, t1=1.7, sprech=True, pill=P("NEWS!", OR), cap="Eine Meldung macht die Runde.", zoom=1.4),
    dict(t0=1.8, t1=3.2, img="gefuehle2/schock", pill=P("WAS?!", ROT), cap="Wirklich?", zoom=1.4),
    dict(t0=3.3, t1=4.7, img="gefuehle2/traurig", pill=P("SCHADE", OR), cap="Das tut weh im Geldbeutel.", zoom=1.4),
    dict(t0=4.8, t1=6.2, img="gefuehle2/wuetend", pill=P("WUT!", ROT), cap="Da kann man sich ärgern.", zoom=1.4),
    dict(t0=6.3, t1=7.7, img="reaktion/facepalm", pill=P("OH NEIN", ROT), cap="Schon wieder …", zoom=1.4),
    dict(t0=7.8, t1=9.2, img="gefuehle2/skeptisch", pill=P("HMM?", OR), cap="Stimmt das überhaupt?", zoom=1.4),
    dict(t0=9.3, t1=10.7, img="requisit/idee", pill=P("TIPP!", OR), cap="Ich hab einen Tipp.", zoom=1.4),
    dict(t0=10.8, t1=12.2, img="gefuehle2/erleichtert", pill=P("PUH!", GRUEN), cap="Zum Glück gibt es eine Lösung.", zoom=1.4),
    dict(t0=12.3, t1=13.6, img="gefuehle2/lacht", pill=P("HAHA", GRUEN), cap="Jetzt bist du im Bilde!", zoom=1.4),
    dict(t0=13.7, t1=15.0, img="posen/jubel", pill=P("DANKE!", OR), cap="Danke fürs Zusehen!", zoom=1.3),
])
print("ok")
