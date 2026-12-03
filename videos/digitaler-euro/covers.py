import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
import cover_hell as ch
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-"

# ---------- 9:16 (sichere Zone y 250–1670) ----------
cd.speichern(cd.BG + cd.kopf([("DER", None), ("DIGITALE EURO", O)], y=270, gr=118)
  + cd.coin(190, 640, 700, 2, 0, "€")
  + cd.neon(1400, "ENDE DES BARGELDS?", R, 78) + cd.pille(1540, "WAS ÄNDERT SICH?"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("OBERGRENZE", None), ("FÜRS GUTHABEN?", R)], y=270, gr=98)
  + cd.neon(760, "3.000 €?", O, 205) + cd.neon(1060, "Noch nicht beschlossen", "#ffffff", 62)
  + cd.coin(380, 1180, 320, 2, 0, "€") + cd.pille(1560, "DIGITALER EURO · 7 MIN"), OUT + "B.jpg")

# ---------- 16:9 (YouTube) ----------
def quer(inhalt, ziel):
    ch.speichern(cd.BG + inhalt, ziel, quer=True)

quer('<div style="position:absolute;left:110px;top:140px;width:1250px;z-index:5;font-weight:900;font-size:150px;line-height:1.0;letter-spacing:-4px;color:#fff;text-shadow:0 8px 30px #000">DER<br/><span style="color:#f28a1e;text-shadow:0 0 50px #f28a1e">DIGITALE EURO</span></div>'
     '<div style="position:absolute;left:110px;top:520px;z-index:5;font-weight:900;font-size:100px;color:#ef3b3b;text-shadow:0 0 50px #ef3b3b99">Ende des Bargelds?</div>'
     '<div style="position:absolute;left:110px;top:700px;z-index:5"><span style="display:inline-block;padding:18px 56px;border-radius:80px;background:#f28a1e;color:#fff;font-weight:900;font-size:64px;box-shadow:0 0 50px #f28a1e88">WAS ÄNDERT SICH FÜR DICH?</span></div>'
     + cd.coin(1280, 190, 560, 2, 8, "€"), OUT + "quer-A.jpg")
quer('<div style="position:absolute;left:110px;top:110px;width:1350px;z-index:5;font-weight:900;font-size:128px;line-height:1.02;letter-spacing:-3px;color:#fff;text-shadow:0 8px 30px #000">OBERGRENZE<br/><span style="color:#ef3b3b;text-shadow:0 0 50px #ef3b3b">FÜRS GUTHABEN?</span></div>'
     '<div style="position:absolute;left:110px;top:430px;z-index:5;font-weight:900;font-size:250px;line-height:1;color:#f28a1e;text-shadow:0 0 60px #f28a1e99">3.000 €?</div>'
     '<div style="position:absolute;left:110px;top:800px;z-index:5"><span style="display:inline-block;padding:16px 50px;border-radius:80px;background:#1d2330;color:#fff;font-weight:900;font-size:52px;border:3px solid #f28a1e">DIGITALER EURO · NOCH NICHT BESCHLOSSEN</span></div>'
     + cd.coin(1330, 400, 460, 2, -8, "€"), OUT + "quer-B.jpg")
print("ok")
