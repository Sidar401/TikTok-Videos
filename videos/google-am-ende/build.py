#!/usr/bin/env python3
"""HundeFinanzTv Short 29.11.2026 (~48 s), dunkler Look, Hook-Stil B: Ist Google am Ende? GOOGL 270,98 $ (27.11.) vs. Rekord 408,61 $ (Mai) = ca. −34 %; Q3: Umsatz +25 % (127,6 Mrd. $),
Cloud +103 % (30,7 Mrd. $), Aktie −12,6 % nach den Zahlen, 51 Mrd. $ Investitionen im Quartal; Umfrage Aug.: Google Suche vorn, Gemini holt auf ChatGPT auf. Quellen: aktiencheck, ad-hoc-news."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s3") - 0.01)  # Logo-Intro nach s3

import glow_short as gs  # noqa: E402
import news_look as nl  # noqa: E402
from analyse_kit import KIT_JS, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402

G, R, O, W = "#22c55e", "#ff4d4d", nl.ORANGE, "#ffffff"
import os
LOGOS = ["google.svg", "openai.svg"]
K = Kit(HERE, 9, ["frei-code-monitor"], logos=LOGOS)
cap, st = K.cap, K.st
S = K.szene
HG = "frei-code-monitor"
SFX_CTA = []

DUNKEL_CSS = ("<style>.nk-karte{background:linear-gradient(180deg,#14171bf0,#0c0e11f5);border:2px solid #ffffff22;box-shadow:0 0 60px #000a}"
              ".nk-kt{color:#fff;border-bottom-color:#ffffff22}.nk-row{color:#e5e7eb}.nk-gross{color:#fff;text-shadow:0 6px 20px #000}"
              ".nk-row img,.nk-kt img{background:#fff;padding:6px 12px;border-radius:10px;margin-right:18px}</style>")


def titel(id_, text, y=520, farbe=W, gr=62):
    return f'<div id="{id_}" class="nk-gross" style="top:{y}px;font-size:{gr}px;color:{farbe};line-height:1.1">{text}</div>'


def gross(id_, text, y, farbe, gr=170):
    return f'<div id="{id_}" class="nk-gross" style="top:{y}px;font-size:{gr}px;color:{farbe};line-height:1.05;text-shadow:0 0 50px {farbe}99,0 6px 20px #000">{text}</div>'


def pille(id_, text, y, farbe, schrift="#fff", gr=50):
    return (f'<div id="{id_}" style="position:absolute;left:0;width:1080px;top:{y}px;display:flex;justify-content:center;z-index:5">'
            f'<span style="padding:16px 46px;border-radius:60px;background:{farbe};color:{schrift};font-weight:900;font-size:{gr}px;box-shadow:0 0 40px {farbe}88;white-space:nowrap">{text}</span></div>')


def beagle(id_, y=520):
    return (f'<div id="{id_}" style="position:absolute;left:340px;top:{y}px;width:400px;height:400px;border-radius:50%;overflow:hidden;border:10px solid {O};'
            f'box-shadow:0 0 50px {O}88;background:#1b1f22;z-index:4"><img src="assets/beagle.png" style="width:100%;height:100%;object-fit:cover"/></div>')


def lg(f, h=60):
    return f'<img src="assets/logos/{f}" style="height:{h}px;vertical-align:middle"/>'


def flagge(f, h=56):
    return f'<img src="assets/logos/{f}" style="height:{h}px;vertical-align:middle;border-radius:10px;box-shadow:0 0 0 5px #fff"/>'


def firma(id_, datei, name, x, y, w=420, h=170):
    inner = (f'<img src="assets/logos/{datei}" style="max-width:82%;max-height:70%"/>' if datei in LOGOS
             else f'<span style="font-weight:900;font-size:54px;color:#1d2330">{name}</span>')
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center">{inner}</div>')


def chip(id_, f, x, y, w=380, h=170):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center"><img src="assets/logos/{f}" style="max-width:82%;max-height:70%"/></div>')


def pf(farbe):
    return f'<span style="color:{farbe}">{"▲" if farbe == G else "▼"}</span>'


# s1: Hook – stärkste Zahl sofort
S("s1", HG, nl.CSS + DUNKEL_CSS + firma("c1", "google.svg", "Google", 330, 500, 420, 170) + gross("n1", "−34 %", 730, R, 250) + pille("p1", "Aktie seit Mai", 1030, O, "#fff", 56),
  lambda a, d: KIT_JS + f' tl.set("#n1", {{ opacity: 1 }}, 0); pop("#c1", {a}); pop("#n1", {a} + 0.1); pop("#p1", {cap("s1", 1)});')

# s2–s3: Kommentar-Bild (ohne Untertitel)
TXT = "Hast du Google-Aktien?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s2"), len(TXT), SFX_CTA, 1.2)
S("s2", HG, titel("t2", "Google-Aktie", 510, W, 60)
  + nl.karte("k2", "Alphabet (GOOGL)", nl.zeile("r2a", "Rekord im Mai", "409 $", G, "") + nl.zeile("r2b", "27. November", "271 $", R, pf(R)) + nl.zeile("r2c", "Tag nach den Zahlen", "−12,6 %", R, pf(R)), y=590) + CTA,
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.15); pop("#r2a", {a} + 0.6); pop("#r2b", {cap("s2", 1)}); pop("#r2c", {cap("s3", 2)});' + cta_js, SFX_CTA, bis="s4")

# s4: KI-Ausgaben
S("s4", HG, titel("t4", "KI-Ausgaben", 520, W, 62) + gross("n4", "51 Mrd. $", 650, O, 160) + pille("p4", "in einem Quartal", 880, "#1d2330", "#fff", 54),
  lambda a, d: f'pop("#t4", {a}); pop("#n4", {cap("s4", 2)}); pop("#p4", {cap("s4", 3)});')

# s5: Geschäft läuft
S("s5", HG, titel("t5", "Aber das Geschäft läuft", 520, W, 58)
  + nl.karte("k5", "Quartal Q3 2026", nl.zeile("r5a", "Umsatz", "+25 %", G, pf(G)) + nl.zeile("r5b", "Google Cloud", "+103 %", G, pf(G)), y=640),
  lambda a, d: f'pop("#t5", {a}); pop("#k5", {a} + 0.1); pop("#r5a", {a} + 0.6); pop("#r5b", {cap("s5", 2)});')

# s6: Suche
S("s6", HG, titel("t6", "Und die Suche?", 520, W, 62) + firma("c6a", "google.svg", "Google", 90, 650) + firma("c6b", "openai.svg", "ChatGPT", 570, 650)
  + pille("p6", "Google weiter vorn", 900, G, "#fff", 50) + pille("p6b", "Gemini holt auf", 1030, O, "#fff", 50),
  lambda a, d: f'pop("#t6", {a}); pop("#c6a", {cap("s6", 2)}); pop("#p6", {cap("s6", 2)} + 0.3); pop("#c6b", {cap("s6", 4)}); pop("#p6b", {cap("s6", 3)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Google ist nicht am Ende", f'<div style="font-weight:900;font-size:62px;color:{O};text-align:center;padding:14px 0;line-height:1.15">aber die KI-Rechnung ist riesig</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 1)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h7, j7 = merk("s7")
S("s7", HG, h7, j7)
h8, j8 = cta("s8")
S("s8", HG, h8, j8)
h9, j9 = cta("s9", True)
S("s9", HG, h9, j9)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s2", 1), "falsch"), (cap("s5", 1), "richtig"), (cap("s8", 1), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append((0.0, K.dauer, news_kopf("29.11.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s2"), T0)  # kein Untertitel beim Kommentar-Bild (Nutzer 26.11.)
