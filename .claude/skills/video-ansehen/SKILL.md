---
name: video-ansehen
description: Ein virales Video (TikTok-/Instagram-Link oder vom Nutzer geschickte Datei) ansehen und zerlegen – Standbilder, gesprochener Text, Zahlen – und erklären, warum es funktioniert. Nutzen, sobald der Nutzer einen Video-Link oder eine Videodatei schickt und wissen will, was drin passiert oder was wir davon lernen.
---

# Video ansehen

1. `python3 scripts/video_ansehen.py "<link-oder-datei>" analyse/<kurzname>`
   (fehlt yt-dlp: `pip install -q -U yt-dlp`)
2. `analyse/<kurzname>/raster.jpg` mit **Read** ansehen (Standbilder alle 2,5 s mit Zeit).
3. `text.txt` (Sätze mit Zeiten) und `info.txt` (Aufrufe, Likes, Kommentare, Geteilt) lesen.
4. Dem Nutzer kurz, nummeriert, auf Deutsch antworten:
   - Eckdaten (Kanal, Länge, Zahlen – ehrlich sagen, ob es wirklich viral ist)
   - Aufbau: Einstieg (0–3 s), Text im Bild vs. Stimme, Bild/Schnitt, Untertitel, Schluss/Aufruf
   - Was wir für **unseren** Kanal übernehmen können
5. `analyse/` nicht committen (fremde Videos).

Grenzen: **YouTube blockiert** Downloads aus der Cloud. Dann den Nutzer bitten, das Video per
Bildschirm-Aufnahme (iPad: Kontrollzentrum → ⏺) aufzunehmen und die Datei zu schicken – die Datei geht mit demselben Befehl.
