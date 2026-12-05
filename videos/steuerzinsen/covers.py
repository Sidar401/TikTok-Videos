import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/steuerzinsen-"
m = lambda d: (1080 - d) // 2
cd.speichern(cd.BG_GRUEN + cd.kopf([("FINANZAMT", None), ("ZAHLT DIR", None), ("ZINSEN!", G)], y=270, gr=116)
  + cd.neon(700, "3,6 %", G, 250) + cd.coin(m(380), 1000, 380, zeichen="€")
  + cd.schild(30, 1060, "ab 2027", O, -6, 56) + cd.pille(1520, "UND VERLANGT SIE AUCH"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("STEUER-NACHZAHLUNG", None), ("DOPPELT TEUER?", R)], y=270, gr=96)
  + cd.schild(60, 720, "HEUTE 1,8 %", "#fff" and G, -4, 66) + cd.schild(300, 920, "AB 2027 3,6 %", R, 4, 70)
  + cd.neon(1230, "1.000 € → 36 € Zinsen", "#fff", 76) + cd.pille(1520, "BUNDESRAT 18.12."), OUT + "B.jpg")
