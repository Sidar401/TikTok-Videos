"""Cover nach dem VIRALEN Muster (Anthropic-Cover): Frage-Überschrift mit orangem Kasten, weiße schräge Karte, RIESEN-Zahl/-Satz grün/rot, roter 'aber'-Sticker.
Sichere Zone: nichts Wichtiges oben rechts (Reel-Icon) und unten links (Aufrufe) im Profil-Raster."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = "#2fd47a", "#ff4d4d", "#ff8a1f"
OUT = "/home/user/tiktok-videos/renders/thumbnails/faktencheck-verkauf-"
BG2 = ('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#ff8a1f40 0%,#ff8a1f10 35%,transparent 60%),radial-gradient(ellipse at 50% 50%,#1b1f22 0%,#0e1012 75%);z-index:0"></div>'
       '<div style="position:absolute;inset:0;background-image:linear-gradient(#ffffff0d 2px,transparent 2px),linear-gradient(90deg,#ffffff0d 2px,transparent 2px);background-size:96px 96px;z-index:0"></div>')


def titel(zeilen, y, gr=108):
    out = []
    for t, a in zeilen:
        if a == "box":
            out.append(f'<div><span style="display:inline-block;padding:4px 30px 10px;border-radius:22px;background:{O};color:#111;box-shadow:0 0 60px {O}88">{t}</span></div>')
        else:
            out.append(f'<div style="color:#fff;text-shadow:0 6px 0 #000">{t}</div>')
    return (f'<div style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-weight:900;font-size:{gr}px;line-height:1.02;letter-spacing:-2px;'
            f'display:flex;flex-direction:column;align-items:center;gap:14px;z-index:3">{"".join(out)}</div>')


def karte(x, y, w, text, dreh=-3, gr=70):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:44px 40px;border-radius:34px;background:#fff;box-shadow:0 0 90px #ffffff55;'
            f'transform:rotate({dreh}deg);text-align:center;font-weight:900;font-size:{gr}px;line-height:1.08;color:#111;z-index:2">{text}</div>')


def gross(y, text, farbe, gr=130):
    return (f'<div style="position:absolute;left:0;top:{y}px;width:1080px;text-align:center;font-weight:900;font-size:{gr}px;white-space:nowrap;color:{farbe};'
            f'text-shadow:0 0 60px {farbe}aa;z-index:3">{text}</div>')


def pille(x, y, text, farbe=R, gr=56, dreh=-3):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({dreh}deg);padding:16px 40px;border-radius:22px;background:{farbe};color:#fff;'
            f'font-weight:900;font-size:{gr}px;white-space:nowrap;box-shadow:0 0 50px {farbe}99;z-index:4">{text}</div>')


cd.speichern(BG2 + titel([("Haft fürs", "w"), ("VERKAUFEN", "box"), ("online?", "w")], 250, 108)
  + karte(120, 760, 840, "Ab dem 4. Verkauf im Monat", -3, 74) + gross(1130, "KEINE HAFT!", G, 128)
  + pille(150, 1380, "aber: Meldung ab 30 Verkäufen", R, 48, -3), OUT + "V1.jpg")
cd.speichern(BG2 + titel([("Wirklich", "w"), ("STRAFBAR", "box"), ("ab Verkauf 4?", "w")], 250, 108)
  + karte(120, 760, 840, "Gebrauchtes online verkaufen", 3, 70) + gross(1130, "FALSCH!", R, 150)
  + pille(170, 1380, "Echt: Meldepflicht seit 2023", G, 54, 3), OUT + "V2.jpg")
