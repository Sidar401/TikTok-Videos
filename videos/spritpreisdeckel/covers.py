import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/spritpreisdeckel-"
m = lambda d: (1080 - d) // 2
# Zapfsäule-ähnliches Schild: Preisschild mit Deckel
cd.speichern(cd.BG + cd.kopf([("SPRITPREIS", None), ("WIRD GEDECKELT!", O)], y=270, gr=92)
  + cd.coin(m(420), 620, 420, zeichen="€") + cd.schild(30, 700, "HÖCHSTPREIS ▼", G, -6, 56) + cd.schild(560, 960, "AB JANUAR", O, 5, 56)
  + cd.neon(1150, "Du sparst: 10–15 €?", R, 80) + cd.pille(1520, "PRO JAHR · SCHÄTZUNG RWI"), OUT + "tiktok.jpg")
cd.speichern(cd.BG_GRUEN + cd.kopf([("TANKRABATT", None), ("ENDET!", R)], y=270, gr=132)
  + cd.neon(640, "31.12.", R, 230) + cd.coin(m(380), 960, 380, zeichen="€") + cd.schild(30, 1010, "DECKEL ab 1.1.", G, -6, 54)
  + cd.pille(1520, "HILFT DER DECKEL WIRKLICH?"), OUT + "B.jpg")
