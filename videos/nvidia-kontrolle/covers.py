import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/nvidia-kontrolle-"
m = lambda d: (1080 - d) // 2
foto = (f'<div style="position:absolute;left:{m(440)}px;top:620px;width:440px;height:440px;border-radius:50%;overflow:hidden;border:14px solid {R};box-shadow:0 0 90px {R}88,0 40px 90px #000c;z-index:3">'
        f'<img src="file://{B}fotos/jensen-huang.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 18%"/></div>')
logo = (f'<div style="position:absolute;left:40px;top:930px;z-index:6;transform:rotate(-6deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a"><img src="file://{B}logos/nvidia.svg" style="height:64px;display:block"/></div>')
cd.speichern(cd.BG + cd.kopf([("NVIDIA GIBT", None), ("SCHWÄCHEN ZU!", R)], y=270, gr=96) + foto + logo
  + cd.neon(1110, "−8 %", R, 220) + cd.pille(1520, "KONTROLLEN VERSAGT"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("HUANG MUSS", None), ("AUSSAGEN!", R)], y=270, gr=124) + foto + logo
  + cd.neon(1110, "10. Dezember", O, 130) + cd.neon(1270, "hinter verschlossenen Türen", "#fff", 62) + cd.pille(1520, "GEHEIMDIENST-AUSSCHUSS"), OUT + "B.jpg")
