"""5 Thumbnail-Ideen (9:16) im schwarzen Cover-Stil, sichere Zone y 250-1670."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-v4-"
GOLD = "#f7c948"
PY = 1520
m = lambda d: (1080 - d) // 2
FALL = [(0.0, 0.05), (0.18, 0.15), (0.3, 0.02), (0.5, 0.4), (0.62, 0.3), (0.82, 0.8), (0.9, 0.62), (1.0, 0.98)]

cd.speichern(cd.BG + cd.kopf([("BARGELD", None), ("WIRD ABGESCHAFFT?", R)], y=270, gr=104)
  + cd.coin(m(500), 620, 500, zeichen="€") + cd.schild(40, 700, "BARGELD ▼", R, -6, 60) + cd.schild(560, 1010, "DIGITAL ▲", G, 5, 60)
  + cd.neon(1230, "DER DIGITALE EURO", "#fff", 84) + cd.pille(PY, "WAS STIMMT WIRKLICH?"), OUT + "1.jpg")
cd.speichern(cd.BG_GRUEN + cd.kopf([("MAX. GUTHABEN", None), ("PRO PERSON?", None)], y=270, gr=104)
  + cd.neon(640, "3.000 €", G, 230) + cd.coin(m(380), 960, 380, zeichen="€")
  + cd.schild(30, 1010, "NOCH OFFEN", O, -6, 56) + cd.pille(PY, "NICHT BESCHLOSSEN"), OUT + "2.jpg")
cd.speichern(cd.BG + cd.kopf([("DEIN GELD", None), ("MIT ABLAUFDATUM?", R)], y=270, gr=104)
  + cd.coin(m(520), 600, 520, zeichen="€", rot=-8) + cd.schild(560, 700, "VERFÄLLT?", R, 7, 66)
  + cd.neon(1180, "GERÜCHT ODER FAKT?", GOLD, 64) + cd.pille(PY, "WIR HABEN NACHGESCHAUT"), OUT + "3.jpg")
cd.speichern(cd.BG + cd.kopf([("WAS BLEIBT", None), ("VON DEINEM GELD?", O)], y=270, gr=104)
  + cd.kurve(60, 640, 960, 520, FALL, z=3, dick=16) + cd.schild(40, 680, "BAR ▼", R, -6, 66) + cd.schild(600, 1090, "DIGITAL €", G, 5, 66)
  + cd.neon(1290, "ZAHLEN & FAKTEN", "#fff", 84) + cd.pille(PY, "DER DIGITALE EURO"), OUT + "4.jpg")
cd.speichern(cd.BG + cd.kopf([("WAS KOSTET DER", None), ("DIGITALE EURO?", O)], y=270, gr=104)
  + cd.zahnrad(m(460), 640, 460) + cd.schild(40, 720, "1,3 MRD. € Aufbau", R, -5, 52) + cd.schild(420, 1060, "320 MIO. € / Jahr", R, 4, 52)
  + cd.neon(1250, "UND DU?", G, 150) + cd.pille(PY, "QUELLE: EZB"), OUT + "5.jpg")
