# TikTok-Shop-Videos (HundeWissenTv 2.0)

Ziel: ca. 5 Videos pro Tag, 9:16, max. 20 s.
**Stimme (ab 16.11.): immer Novaro-Stimme** (ElevenLabs „Dan – Engaging Science Instructor“, `BHr135B5EUBtaWheVj8S`, `eleven_v4`):
`python3 scripts/shop_stimme.py videos/<name> sprechtext.txt` (ein Satz pro Zeile, Zahlen ausgeschrieben).

## Ablauf pro Produkt (1 Produkt → 4 Videos)
1. Nutzer schickt Screenshots der Shop-Seite (Bild, Preis, Sterne, „verkauft“).
2. Produktbild freistellen → `shop/<produkt>/produkt.png`.
3. Higgsfield (`gpt_image_2_5`, high, 9:16, ca. 1,5 Credits/Bild): 8 Startbilder **mit dem Produktfoto als Referenz**,
   immer derselbe Hund (Papillon aus `shop/spielball`), damit der Kanal wiedererkennbar ist.
4. Higgsfield (`kling3_0`, std, 5 s, sound off, ca. 7,5 Credits/Clip): 10 Clips aus den Startbildern.
   URLs in `shop/<produkt>/clips.txt` eintragen.
5. 4 Konfigs `shop/<produkt>/*.json` schreiben (Vorbild: `shop/spielball/`), je 4–6 Schnitte à 2–3 s.
6. `python3 scripts/shop_video.py shop/<produkt>/<x>.json` → `videos/<name>/index.html`.
7. Clips holen + rendern: `scripts/hole_clips.sh shop/<produkt>`, dann in jedem Video
   `npx hyperframes render --quality delivery --output ../../renders/<name>.mp4`.
   Diese Sitzung erreicht Higgsfield nicht → Schritt 7 in der Higgsfield-Sandbox (`sandbox_exec`):
   Repo klonen, rendern, MP4 per `media_upload` zurück zu Higgsfield.

**Kosten pro Produkt: ca. 90 Credits → 4 Videos.** Für 5 Videos/Tag: Clips über mehrere Produkte
wiederverwenden (z. B. „Hund langweilt sich“, „Besitzer geht“, „Hund schläft“ sind produktunabhängig).

## Story-Formate (je Produkt alle 4)
- **A – POV:** „POV: Du musst zur Arbeit“ → Problem → Produkt → Reaktion → Ergebnis
- **B – Demo:** „Dieser … ist gerade überall 🔥“ → Funktionen im Schnelldurchlauf
- **C – Problem/Geld:** „Wenn dein Hund sich langweilt … wird's teuer“ → Lösung für X €
- **D – 3 Gründe:** „3 Gründe, warum 12.500 Hundehalter …“

## Untertitel
`|` = neue Zeile, `*Wort*` oder `*zwei Wörter*` = orange. Max. 2–3 Zeilen, kurze Wörter.

## Beim Posten
- Schalter **„KI-generiert“** an (KI-Clips!)
- Trend-Sound drunter, Produkt im Warenkorb verlinken
- Preis im Video vor dem Posten prüfen (Deals ändern sich)

## Demo-Videos ohne KI und ohne Stimme (kostenlos, ab 16.11.)
`python3 scripts/shop_demo.py shop/<produkt>/demo-<x>.json` – nur Produktfoto + Grafik (Emojis, Preis-Stempel, Merkmale).
Muster: `shop/spielball/demo-*.json` → `renders/demo-ball-*.mp4` (je 15 s).
Nutzer-Feedback 16.11.: **C (Problem/Geld) und D (3 Gründe) gut**, A (POV) und B (gerade überall) gefallen nicht → bei Demo-Videos A/B nicht mehr nutzen.

## Studio-Stil (ab 16.11., Nutzer: Emojis wirken unprofessionell)
`python3 scripts/shop_studio.py shop/<produkt>/studio-<x>.json` – Linien-Icons, Karten, Vergleichstabelle, Hinweise am Produkt, Zähler.
Formate: Vergleich, Fehler, Frage, Geld (Muster: `shop/spielball/studio-*.json` → `renders/studio-ball-*.mp4`). **Keine Emojis mehr.**
Nutzer-Feedback 24.11.: **Schwarzer Hintergrund + Orange gefällt** → Studio-Stil immer `bg: dunkel`.
Das Shop-Foto mit Hund (`shop/rollball/foto-hund.jpg`) wirkt zu sehr nach KI → solche Verkäufer-Fotos nicht verwenden; nur freigestelltes Produkt.

## Skript-Regeln (Nutzer 24.11.)
- **Erster Satz (0–3 s) lauter und betont** – automatisch in `scripts/shop_stimme.py`. Immer mit „!“ enden, starke Aussage.
- Aufbau: Einstieg (Problem/Überraschung) → Problem fühlen → Produkt als Lösung → Nutzen statt Technik → Zweifel ausräumen → Beweis (Verkäufe) → „Tippe unten links“.
- Keine erfundenen Erfahrungen („Seit wir ihn haben …“).

## Look-Regeln (Nutzer 24.11.)
- **Kein orangenes Unterstreichen.** Schlüsselwort stattdessen **orange in Fraunces kursiv** (wie HundeWissenTv „Schnellfresser!“).
- **Keine Computer-Icons** (Uhr, Stern …) als große Bilder. Stattdessen den **Kanal-Hund (Australian Shepherd)** aus `brand/aussie/` (104 Bilder, `hund` in der Konfig).
- Braucht ein Video ein anderes Bild (Stern, Uhr, Paket …): **Nutzer fragen** – er erstellt es mit ChatGPT.
- **Hintergrund (Nutzer 25.11.): Creme** (`bg: hell`, Papierfarbe wie HundeWissenTv) – Schwarz war zu dunkel. Endkarte **orange** (`produkt.endfarbe: orange`).
- **Preise (Nutzer 29.11.):** Stimme nennt nie genaue Preise → Schluss: „Den Preis siehst du unten links.“ Endkarte ohne Preis (Sterne, verkauft, Pfeil). Nur bei Produkten unter 20 € darf „unter zwanzig Euro“ gesagt werden.

## Vertonen (ab 30.11.)
`python3 scripts/shop_vertonen.py shop/<ordner>/<video>.json <sprechtext.txt>` – Stimme (erster Satz lauter), Szenen automatisch an die Sätze angepasst (Satz i = Szene i, letzter Satz = Endkarte), baut das Video. Danach rendern.
- **Beschreibungen (Nutzer 30.11.):** zu jedem fertigen Video immer eine Beschreibung mitliefern – kurz (1 Zeile), ohne Hashtags.
- **Beim Posten (TikTok):** Fenster „KI-Synchronisation mit mehreren Sprechern“ → **„Mit einem Sprecher fortfahren“**. Produktname kurz umbenennen (unter 20 Zeichen, ohne „BlackFriday“).

## Neu 3.12. (vidIQ)
- Länge **15–17 s**. Einstiege: „Zeig das bloß keinem Hundehalter …“, „Jeder Hundehalter braucht das …“.
- Motive passend zum Produkt wählen (LED-Geschirr: dunkel/abends statt Tag-Fenster). Neue Motive → ChatGPT-Aufträge für den Nutzer.

## Neu 4.12. (Einstiegs-Tipps, aus ManyChat-Video)
- **Negativ-Einstieg testen:** Problem/Fehler statt Versprechen, z. B. „Darum sieht dich nachts kein Autofahrer mit deinem Hund!“ (statt „So bist du nachts sicher“).
- **Text im Bild ≠ Stimme:** Der Einstiegstext im Bild sagt etwas anderes als die Stimme, passt aber dazu (z. B. Stimme: Negativ-Satz, Bild: „Fehler Nr. 1 beim Gassi“).
- **Beschreibung:** Erste Zeile immer spannend (macht neugierig, kein reiner Produktname).
- Pro Video mindestens 2 davon: Bild, Stimme, Text im Bild, Beschreibung.

## Neu 4.12. abends (Nutzer-Kritik Runde 5 – unbedingt einhalten!)
- **Keine runden Bilder/Kreise und keine Szenen-Hintergründe.** Nur freigestellte Figuren wie in Video 9/10 (`renders/chatgpt/so-soll-es-aussehen.png`).
- **Nur der detaillierte Aussie-Stil.** NICHT nutzen (einfacher blau-grauer Stil): aengstlich, bellend, liegend, neugierig, springend, sitzend.
- **Alles komplett sichtbar** (Hund, Mensch, Produkt nicht abgeschnitten). **Keine einzelnen Hände/Arme.**
  NICHT nutzen: gebuerstet, gekrault, krallen, ohren-putzen, pfotenbalsam, spritze, zecke, pflege-sauger, auto-haare.
- Runde Bilder NICHT nutzen: auto-nacht, led-dunkel, led-nacht, regen-fenster, silvester-angst.
- **Produkt muss genau unser Produkt sein.** NICHT nutzen: schnueffelteppich-frisst (falscher Teppich), auto-haare (falscher Sauger).
- **schlingt.png nie mehr nutzen** (eklig), gierig auch nicht.
- **Menschen erwünscht:** dieselben 2 Personen wie bei HundeWissenTv – Mann (rote Kapuzenjacke, braune Locken) und Frau
  (grüner Pulli, lange braune Locken), immer ganz zu sehen. Vorlage für ChatGPT: `renders/chatgpt/hund-und-paar.png`.
- **Schluss:** Stimme fordert zum Tippen auf den Button unten links auf, jedes Mal anders, gern auch lustig. Endkarte „Jetzt hier tippen“.
- ChatGPT: max. **2 Bilder pro Code**, max. **3 Codes pro Tag** → Produkte als Collage (`renders/chatgpt/`).
- 4.12.: 28 vom Nutzer markierte Aussie-Bilder gelöscht (u. a. satt, medaille, tafel, tisch, waelzen, zahnbuerste, schwimmen). Nur Bilder in `brand/aussie/` nutzen.
- Neue Motive Schritt für Schritt: 2 Codes pro Tag, zuerst Hund + Produkt zusammen (wie puzzle-pfote, ball-stupsen).
- 8.12. vidIQ-Einstiege (TikTok, Nov./Dez.): Weihnachtsgeschenk („Das perfekte Weihnachtsgeschenk für …“), „Wenn dein Hund nie müde wird, brauchst du das“,
  „Macht aus dem Badetag ein Wellness-Programm“, Rätsel/Test („Teste mal, ob dein Hund …“). Einstiege jede Runde wechseln, nie gleich wiederholen.

## Neu 15.12. (Nutzer)
- **Badebürste ist ausverkauft → nicht mehr in Videos.** Neues Produkt kommt bald. Aktuell 9 Produkte.
- **Schluss deutlich sprechen:** immer „Tippe jetzt unten links auf den Button.“ als eigener Satz (nicht „Tipp …“ – klang undeutlich),
  danach der lustige Satz extra, z. B. „Dein Boden freut sich!“.

## WICHTIG 16.12.: TikTok-Shop-Verstoß „Standbild-Inhalt“ (schon 5×, je −4 Punkte)
TikTok Shop erlaubt keine Standbilder, Diashows oder animierten Text mit wenig Bewegung. Gefordert: echtes Produkt in Aktion,
Bewegung, Menschen, Produkt sichtbar, gesprochene Ansprache. Folge: weniger Sichtbarkeit + Produkt-Links entfernt.
→ Unsere Zeichnungs-Videos (Runde 5–10) NICHT mehr mit Produkt-Link posten. Neuer Weg wird mit dem Nutzer festgelegt.
