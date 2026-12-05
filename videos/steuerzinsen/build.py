#!/usr/bin/env python3
"""HundeFinanzTv Short 06.12.2026: Steuerzinsen verdoppeln sich (0,15 -> 0,3 %/Monat = 1,8 -> 3,6 %/Jahr ab 2027). Bundestag 12.11., Bundesrat 18.12. Quellen: cash-online, ms-aktuell, plpartner, finanz.de."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s3") - 0.05)  # Logo-Intro nach s3

import glow_short as gs  # noqa: E402
import news_look as nl  # noqa: E402
from analyse_kit import KIT_JS, laufband_szene, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402

G, R, O, W = "#22c55e", "#ff4d4d", nl.ORANGE, "#ffffff"
LOGOS = []
K = Kit(HERE, 10, ["frei-laptop"], logos=LOGOS)
cap, st = K.cap, K.st
S = K.szene
HG = "frei-laptop"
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


def chip(id_, f, x, y, w=380, h=170):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center"><img src="assets/logos/{f}" style="max-width:82%;max-height:70%"/></div>')


def weg(sel, at):
    return f' tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {at});'


def pf(farbe):
    return f'<span style="color:{farbe}">{"▲" if farbe == G else "▼"}</span>'


# s1
S("s1", HG, nl.CSS + DUNKEL_CSS + gross("n1", "3,6 %", 520, G, 260) + pille("p1", "Zinsen vom Finanzamt", 850, "#1d2330", "#fff", 52) + pille("p1b", "ab 2027 geplant", 980, O, "#fff", 50),
  lambda a, d: KIT_JS + f' tl.set("#n1", {{ opacity: 1 }}, 0); pop("#n1", {a}); pop("#p1", {a} + 0.15); pop("#p1b", {cap("s1", 2)});')

S("s2", HG, titel("t2", "Steuerzinsen pro Jahr", 520, W, 56)
  + nl.karte("k2", "Gesetz · Bundestag 12.11.", nl.zeile("r2a", "Heute", "1,8 %", W, "") + nl.zeile("r2b", "Ab Januar 2027", "3,6 %", R, pf(R)), y=610),
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.1); pop("#r2a", {cap("s2", 12)}); pop("#r2b", {cap("s2", 14)});')

S("s3", HG, titel("t3", "Bundesrat", 520, W, 70) + gross("n3", "18. Dezember", 640, O, 110) + pille("p3", "muss noch zustimmen", 880, "#1d2330", "#fff", 52),
  lambda a, d: f'pop("#t3", {a}); pop("#n3", {a} + 0.2); pop("#p3", {cap("s3", 1)});')

S("s4", HG, titel("t4", "Gilt in beide Richtungen", 520, W, 60) + pille("p4a", "Nachzahlung → Zinsen ▼", 680, R, "#fff", 50) + pille("p4b", "Erstattung → Zinsen ▲", 830, G, "#fff", 50),
  lambda a, d: f'pop("#t4", {a}); pop("#p4a", {cap("s4", 2)}); pop("#p4b", {cap("s4", 4)});')

S("s5", HG, titel("t5", "Beispiel", 520, W, 62)
  + nl.karte("k5", "1.000 € Nachzahlung", nl.zeile("r5a", "Heute · pro Jahr", "18 €", W, "") + nl.zeile("r5b", "Künftig · pro Jahr", "36 €", R, pf(R)), y=610),
  lambda a, d: f'pop("#t5", {a}); pop("#k5", {a} + 0.1); pop("#r5a", {cap("s5", 3)}); pop("#r5b", {cap("s5", 2)});')

TXT = "Gibst du deine Steuer früh ab?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s6"), len(TXT), SFX_CTA, 1.2)
S("s6", HG, titel("t6", "Keine Panik", 520, W, 70) + pille("p6", "Zinsen erst nach 15 Monaten", 680, "#1d2330", "#fff", 46)
  + pille("p6b", "Steuerjahr 2025 → ab April 2027", 790, G, "#fff", 44) + CTA,
  lambda a, d: f'pop("#t6", {a}); pop("#p6", {cap("s6", 1)}); pop("#p6b", {cap("s6", 4)});' + cta_js, SFX_CTA)

S("s7", HG, titel("t7", "Dein Vorteil", 520, W, 70) + pille("p7", "Früh abgeben", 680, G, "#fff", 62) + pille("p7b", "Früh nachzahlen = Zinsen vermeiden", 830, "#1d2330", "#fff", 42),
  lambda a, d: f'pop("#t7", {a}); pop("#p7", {cap("s7", 0)}); pop("#p7b", {cap("s7", 2)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Steuerzinsen", f'<div style="font-weight:900;font-size:58px;color:{O};text-align:center;padding:14px 0;line-height:1.15">früh abgeben spart bald doppelte Zinsen</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 3)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h8, j8 = merk("s8")
S("s8", HG, h8, j8)
h9, j9 = cta("s9")
S("s9", HG, h9, j9)
h10, j10 = cta("s10", True)
S("s10", HG, h10, j10)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s2", 14), "falsch"), (cap("s9", 3), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append(laufband_szene([("STEUERZINSEN ● 1,8 % → 3,6 %", O), ("AB 01.01.2027", W), ("BUNDESRAT 18.12.", G), ("1.000 € NACHZAHLUNG: 18 € → 36 €", R)], K.dauer, top=1560, farbe=G))
K.SZ.append((0.0, K.dauer, news_kopf("06.12.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s6"), st("s7"))
