#!/usr/bin/env python3
"""FORMAT-VIRAL 17.12.2026 Mittag: GEZ-Brief Meldedatenabgleich (Briefe ab 14.12.2026, bis 660,96 EUR = 18,36 x 36 Monate seit 1.1.2024 Hoechstwert, auch antworten wenn schon jemand zahlt, kostenlos online/Antwortbogen, VZ: 2 Wochen, Schweigen = Anmeldung, keine Links in Mails/SMS). Tempo 1.25."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (donut, GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, icon_gross, kalender, karte, kasten, kit_assets, kreis, laufband_szene, linie, pfeil, raster, stempel, vergleich, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
S1 = (KIT_CSS + icon_gross("i1", "📬", 0, 430, 250, ROT, True) + t("h1", "660 €", 710, 230, "glow-r") + hand("h-h", "Nachzahlung?!", 540, 1000, 84, GELB, -3, True) + partikel("h-p", 540, 800, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); pop("#h-h", {cap("s1", 2)} + 0.2); slam("#h1", {cap("s1", 3)} - 0.3); flash({cap("s1", 3)} - 0.3, 0.4); burst("#h-p", {cap("s1", 3)} - 0.2);'


# 2 Hoechstwert
S2 = (stempel("a-s", "HÖCHSTWERT", 250, 470, GELB, 96, -5) + icon_gross("a-i", "📈", 0, 700, 200, ROT, True) + kasten("a-k", "kein Normalfall", 140, 940, 800, 150, GELB, 60, ""))


def j2(a, d):
    return f'pop("#a-i", {a} + 0.2); stempeln("#a-s", {cap("s2", 2)} - 0.2); pop("#a-k", {cap("s2", 2)} + 0.6);'


# 3 Rechnung 18,36 x 36
S3 = (t("b-z", "18,36 €", 470, 170, "glow-o") + hand("b-h", "× 36 Monate", 540, 700, 84, GELB, -3, True) + t("b-e", "= 660,96 €", 840, 130, "glow-r") + hand("b-d", "seit Januar 2024", 540, 1040, 64, GELB, -3, True))


def j3(a, d):
    return f'slam("#b-z", {cap("s3", 1)} - 0.3); pop("#b-h", {cap("s3", 1)} + 0.8); slam("#b-e", {cap("s3", 2)} + 0.8); pop("#b-d", {cap("s3", 2)} + 1.8);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der gerade<br/>umgezogen ist!")

# 5 auch antworten
S5 = (icon_gross("w-i", "🏠", 0, 430, 240, OR, True) + kasten("w-k", "Auch wenn schon jemand zahlt", 60, 720, 960, 150, OR, 50, "") + stempel("w-s", "ANTWORTEN", 280, 940, GRUEN, 88, -5))


def j5(a, d):
    return f'pop("#w-i", {a}); pop("#w-k", {cap("s5", 2)} - 0.3); stempeln("#w-s", {cap("s5", 3)} + 0.5);'


# 6 Beitragsnummer
S6 = (icon_gross("n-i", "🔢", 0, 430, 240, GRUEN, True) + kasten("n-k", "Beitragsnummer angeben", 100, 720, 880, 150, GRUEN, 56, "") + hand("n-h", "der zahlenden Person", 540, 940, 72, GELB, -3, True))


def j6(a, d):
    return f'pop("#n-i", {a}); pop("#n-k", {cap("s6", 1)} - 0.2); pop("#n-h", {cap("s6", 2)});'


# 7 kostenlos online / Antwortbogen
S7 = (icon_gross("o-i", "💻", 0, 430, 240, GRUEN, True) + kasten("o-k", "kostenlos online", 140, 720, 800, 150, GRUEN, 62, "") + kasten("o-k2", "oder Antwortbogen", 140, 910, 800, 150, OR, 62, ""))


def j7(a, d):
    return f'pop("#o-i", {a}); pop("#o-k", {cap("s7", 1)}); pop("#o-k2", {cap("s7", 2)} + 0.2);'


# 8 zwei Wochen
S8 = (t("z-z", "2 Wochen", 500, 190, "glow-g") + hand("z-h", "laut Verbraucherzentrale", 540, 780, 70, GELB, -3, True) + kreis("z-kr", 540, 640, 450, 130, GELB, 7) + kasten("z-k", "am besten zügig antworten", 100, 920, 880, 140, OR, 50, ""))


def j8(a, d):
    return f'pop("#z-k", {cap("s8", 0)} + 0.8); slam("#z-z", {cap("s8", 2)} - 0.2); draw("#z-kr-p", {cap("s8", 2)} + 0.3, 0.5); pop("#z-h", {cap("s8", 2)} + 0.8);'


# 9 Schweigen = Anmeldung
S9 = (icon_gross("s-i", "🤐", 0, 430, 240, ROT, True) + kasten("s-k", "Wer schweigt", 240, 720, 600, 130, OR, 60, "") + stempel("s-s", "AUTOMATISCH ANGEMELDET", 70, 930, ROT, 56, -4))


def j9(a, d):
    return f'pop("#s-i", {a}); pop("#s-k", {cap("s9", 0)} + 0.4); stempeln("#s-s", {cap("s9", 2)} - 0.2);'


# 10 keine Links
S10 = (icon_gross("l-i", "⚠️", 0, 430, 240, ROT, True) + kasten("l-k", "Keine Links in Mails & SMS", 80, 720, 920, 150, ROT, 52, "") + hand("l-h", "das können Betrüger sein", 540, 940, 70, GELB, -3, True))


def j10(a, d):
    return f'pop("#l-i", {a}); pop("#l-k", {cap("s10", 0)} + 0.3); pop("#l-h", {cap("s10", 2)});'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (cta_html, cta_js), (S5, j5), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10), (S11, j11)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("GEZ-BRIEF: BIS ZU 660,96 €", ROT), ("HÖCHSTWERT, KEIN NORMALFALL", GELB), ("18,36 € × 36 MONATE", OR), ("ANTWORTEN: KOSTENLOS", GRUEN), ("KEINE LINKS IN MAILS & SMS", ROT)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (cap("s1", 3) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 12) if i != 4] + [(st("s4"), "swipe"), (cap("s2", 2) - 0.2, "stempel"), (cap("s5", 3) + 0.5, "stempel"), (cap("s9", 2) - 0.2, "stempel"), (cap("s3", 2) + 0.8, "nv-boom-kurz"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
