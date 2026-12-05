"""Gewähltes Thumbnail (Nutzer 5.12.: Nr. 1) – Hochformat + Querformat."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd, cover_hell as ch
G, R, O = cd.G, cd.R, cd.O
T = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-"
m = lambda d: (1080 - d) // 2
hoch = (cd.BG + cd.kopf([("BARGELD", None), ("WIRD ABGESCHAFFT?", R)], y=270, gr=104)
  + cd.coin(m(500), 620, 500, zeichen="€") + cd.schild(40, 700, "BARGELD ▼", R, -6, 60) + cd.schild(560, 1010, "DIGITAL ▲", G, 5, 60)
  + cd.neon(1230, "DER DIGITALE EURO", "#fff", 84) + cd.pille(1520, "WAS STIMMT WIRKLICH?"))
cd.speichern(hoch, T + "A.jpg")
import shutil; shutil.copy(T + "A.jpg", T + "tiktok.jpg")
links = ('<div style="position:absolute;left:0;top:0;width:1080px;height:1080px;z-index:5">'
         + cd.kopf([("BARGELD", None), ("WIRD", R), ("ABGESCHAFFT?", R)], y=170, gr=108)
         + cd.neon(570, "DER DIGITALE EURO", "#fff", 64) + cd.pille(800, "WAS STIMMT WIRKLICH?") + '</div>')
quer = (cd.BG.replace("inset:0", "left:0;top:0;width:1920px;height:1080px") + links
  + cd.coin(1180, 250, 560, zeichen="€") + cd.schild(1090, 300, "BARGELD ▼", R, -6, 64) + cd.schild(1450, 760, "DIGITAL ▲", G, 5, 64))
ch.speichern(quer, T + "quer-A.jpg", quer=True)
shutil.copy(T + "quer-A.jpg", T + "quer-tiktok.jpg")
