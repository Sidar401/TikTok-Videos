# TikTok-Videos

Videos werden mit HyperFrames (HTML + GSAP → MP4) gebaut. Skills: `.claude/skills/hyperframes*`.

- Setup (läuft automatisch per SessionStart-Hook): `scripts/setup.sh`
- Neues Video: `scripts/new-video.sh <name>` → kopiert `vorlage/` nach `videos/<name>/`
- **Videos immer mit dem Skill `/finanz-video` bauen** (Kanal-Daten: `kanal.json`)
- **Stil-Regeln: `STIL.md` immer einhalten**
- Prüfen: `cd videos/<name> && npx hyperframes lint && npx hyperframes check --json`
- Rendern: `npx hyperframes render --quality delivery --output ../../renders/<name>.mp4`
- CDNs (jsdelivr, unpkg) sind gesperrt: Libraries lokal einbinden (GSAP liegt in `node_modules/gsap`).
- Fertige MP4s in `renders/` committen, damit sie auf dem iPad abrufbar sind.

## Kanäle des Nutzers (TikTok)
1. **HundeWissenTv** (@hundewissentv): Hunde-Wissen als Slideshow-Bilder (macht der Nutzer selbst).
   Ab ca. Ende Nov. 2026 zusätzlich **animierte Videos wie HundeFinanzTV**. Stimme = gleiche wie Kanal Novaro:
   ElevenLabs **„Dan“** (`BHr135B5EUBtaWheVj8S`, Modell `eleven_v4`), automatisch per `hundewissen/stimme.py`
   (mit Sprache-zu-Text-Kontrolle). Probe: `renders/hundewissen-stimmprobe.m4a`.
   - **Formate:** normale Videos (Shorts) immer **9:16**, Länge **60–80 s** (wird vom Algorithmus gepusht);
     gepostet auf TikTok, Instagram **und YouTube** (als Shorts).
   - **Ca. 1× pro Woche Longform:** in **16:9** (für YouTube) **und am selben Tag dasselbe Video zusätzlich in 9:16**
     (für TikTok/Instagram).
   - **Thumbnails:** für **jedes** erstellte Video immer passende Thumbnails mitliefern (16:9-Video → 16:9-Thumbnail,
     9:16-Video → 9:16-Thumbnail).
   - **Stil: „Magazin“** (vom Nutzer gewählt 13.11.): cremefarbenes Papier, Fraunces-Serif-Überschriften (Kursiv-Akzent orange),
     Aussie-Posen als sympathische Figur, saubere Schaubilder, kleine Quellenzeile. Kit: `hundewissen/magazin/`
     (CSS/JS, in `videos/<name>/assets/` kopieren). Beispiele: `videos/hw-mag-farben`, `hw-mag-hundejahre`, `hw-mag-gaehnen`.
   - **Kopf immer:** Beagle-Logo `beagle.png` (Kreis, oranger Rand) + darunter „HundeWissenTv“ – wie bei HundeFinanzTv.
     **Keine** „Nr. 01 – Thema“-Zeile oben rechts.
   - Demos ohne Stimme (spart ElevenLabs-Credits).
   - **Aktueller Stand (Nutzer 16.11.):** nur **ruhige Bilder** der Posen (kein Wackeln/Verformen – „sieht schrecklich aus“;
     vorerst keine Bewegung). **Kein Fortschrittsbalken** oben. **Ruhiges Tempo** (3 Szenen à ~4 s
     pro 15 s). **Schluss immer mit großem Logo** + oranger „+ Folgen“-Knopf.
     Bauen: `python3 hundewissen/bau_einfach.py <name>` (Inhalte dort in `VIDEOS`). Beispiele: `videos/hw-e-*`.
     (Altes Bewegungs-Werkzeug `hundewissen/rig/` nur zur Info, nicht benutzen.)
   - **Nutzer 16.11. (2):** **keine Lautwörter** („*kratz*“, „Zzz“ o. ä.), **keine kleine Überschrift (Kicker)** über dem
     großen Text (Überschrift **mittig**, Nutzer 24.11.). Schluss: nur Logo + „HundeWissenTv“ + **oranger „+ Folgen“-Knopf** (kein „Folg uns…“-Satz).
     Info-Kärtchen (z. B. „Flöhe?“) und Quellenzeile sind ok. Beispiele: `videos/hw-f-*`.
   - **Nutzer 17.11.:** **oranger Rahmen** (26 px, `#DB8622`) in **allen Videos und Thumbnails**. Demo-Stil `videos/hw-g-*`
     ist freigegeben („damit können wir anfangen“).
   - **Themen-Bilder:** Vor jedem Video passende Bilder zum Thema erzeugen (z. B. Lachsöl, Banane) – im gleichen
     Zeichenstil. **Kein Higgsfield** für diesen Kanal (Nutzer 17.11.: zu teuer) – immer ChatGPT-Texte für den Nutzer schreiben
     (Vorlage `renders/aussie-stil-neu.png`, Nutzer schafft ca. 3 Bilder pro Tag kostenlos).
   - **Posen fertig (20.11.):** 90 Posen in `brand/aussie/` (Liste in `STIL.md`). Keine weiteren Posen-Bögen nötig.
   - **Ablauf pro Video (Nutzer 20.11.):** Nutzer nennt das Thema → ich schreibe sofort die passenden **ChatGPT-Texte
     für Themen-Bilder** (Gegenstände/Futter/Szenen, gleicher Zeichenstil, weißer Hintergrund, ohne Text; max. 3 pro Tag)
     → Nutzer schickt Bilder → ausschneiden (`hundewissen/posen_schneiden.py` o. ä.) → Video bauen.
     Bögen mit Hund (2×3): `posen_schneiden.py` → `brand/aussie/`; Gegenstände in einer Reihe: `reihe_schneiden.py`
     → `brand/themen/` (im Builder als `pose="themen/<name>"`, Zusatzbilder über `bilder=[...]`).
     Mehr als 3 Szenen → automatisch 4,5 s je Szene + 3 s Schluss (6 Szenen = 30 s). Beispiel: `videos/hw-s*` (Schnellfresser).
   - **3-Teile-Serie pro Thema (Nutzer 23.11.):** am Posting-Tag aus einem Thema 3 Videos: **Teil 1 Problem & Gefahr**,
     **Teil 2 Tipps**, **Teil 3 Selbsttest** (Muster `videos/hw-s1-problem`, `hw-s2-tipps`, `hw-s3-test`).
   - **Kommentar-Aufruf (wie HundeFinanzTv-CTA, Nutzer 23.11.):** am Ende der letzten Szene dunkles Kommentar-Fenster,
     Text tippt mit Tasten-Klick, Zeiger klickt orangen „Kommentieren“-Knopf, Banner darunter. Im Builder `KOMMENTAR`
     (getippter Text + Banner) – danach Logo-Schluss.
   - **Logo-Intro (wie HundeFinanzTv, Nutzer 23.11.):** 3 s nach dem Hook (erste Szene), gleicher Jingle
     (`hundewissen/magazin/logo-jingle.mp3` = HundeFinanzTv `logo-jingle`). Logo knallt rein, rutscht nach links,
     „HundeWissen**Tv**“ + 3 Begriffe (`INTRO_TAG`: **GESUNDHEIT | VERHALTEN | ERZIEHUNG** – vom Nutzer festgelegt).
   - **Einstieg wie HundeFinanzTv:** Hook 0–3 s (stärkste Aussage, direkt an „du“, kein „Hallo“) → worum es geht →
     warum es dich betrifft → offene Schleife („am Ende …“) → Logo-Intro → Inhalt → Kommentar-CTA → Folgen-Schluss.
   - **Shop-Hinweis (Nutzer 24.11.):** Kommt ein Produkt vor, das es im Shop-Kanal **HundeWissenTv 2.0** gibt
     (z. B. Anti-Schling-Napf, Futterball, Schnüffelteppich), orange Shop-Karte (siehe unten). Nur bei Produkten, die wirklich im Shop sind – vorher beim Nutzer nachfragen.
     Beim Posten in TikTok als Werbung kennzeichnen (eigener Shop).
   - **Nutzer 24.11. (2):** **KEINE Untertitel** mehr (`UNTERTITEL = False`; Bilder rücken dafür tiefer/größer).
     **Info-Kästchen** (1–3 Mini-Boxen mit Plopp-Ton) bei Erklär-Bildern wie dem Magen: `infos=[(text, x, y), ...]` –
     Szene dann automatisch +2,5 s länger. **Shop-Hinweis als Karte mit Satz** („🛒 Den … gibt's in unserem Shop!
     Schau auf unserem 2. Kanal: HundeWissenTv 2.0“, `shop="Den Anti-Schling-Napf"`, Szene +1,5 s) **und die Stimme
     sagt es auch kurz** (z. B. „Diesen Napf findest du übrigens in unserem Shop auf HundeWissenTv 2.0.“).
   - **Shop (Nutzer 25.11.):** Anti-Schling-Napf, Schnüffelteppich, Futterball sind im Shop. Shop-Account steht in der
     **Beschreibung** (dort steht nur der **Account-Name HundeWissenTv 2.0**, kein Produkt-Link) → Stimme sagt
     „Tipp in der Beschreibung einfach auf unseren Account HundeWissenTv zwei Punkt null“. Weitere Shop-Produkte im
     selben Video kurz erwähnen („Und auch den … findest du in unserem Shop.“) – Nutzer 26.11.: geht klar.
   - **CTAs verteilen (Nutzer 25.11.):** Kommentar- oder Teilen-Aufruf **früh** (im Einstieg vor dem Logo-Intro),
     am Ende „Folg uns …“. Texte: `hundewissen/themen/01-schnellfresser-texte.md`.
   - **PFLICHT vor jedem Rendern (Nutzer 26.11.):** `node hundewissen/pruefen.js videos/<name>` – jeder Text komplett
     im Bild, **kein Text/Kästchen verdeckt Hund oder Bild**. Erst rendern, wenn „Prüfung ok“. Info-Kästchen neben das
     Bild (z. B. links Spalte x=60, Bild rechts px≈780), Chips über dem Hund statt daneben.
   - **Videos mit Stimme:** `sprechtext.txt` (eine Szene pro Zeile) → `hundewissen/stimme.py` → `zeilen.json` →
     `hundewissen/plan_voice.py` (Logo-Pause, Kommentar-/Teilen-Zeit) → Szenen in `bau_einfach.py` → prüfen → rendern.
     Fertig (26.11.): Schnellfresser Teil 1–3 `renders/hw-schnellfresser-teil{1,2,3}.mp4` + `renders/thumbnails/hw-schnellfresser-teil{1,2,3}-cover.jpg`.
   - **Thumbnails (Nutzer 26.11.):** 1080×1920 als **JPEG** (~200–300 KB, nicht PNG) per `hundewissen/cover.py`.
     Alles Wichtige im **mittleren 4:5-Bereich (y 285–1635)**, Titel zwischen y 400–1500 (wie Novaro-Regel 16.11.:
     Profil-Raster zeigt nur 3:4 = y 240–1680). Kein Untertitel-Satz unter dem Titel (Nutzer 26.11.).
     Text nie über Hund/Bild. Pro Video 3 Vorschläge, Nutzer wählt. Ablage: `renders/thumbnails/`.
   - **Neutral statt „er“ (Nutzer 28.11.):** Hunde nicht als Rüden ansprechen. In Texten, Titeln, Thumbnails und Stimme
     „Hunde“ / „dein Hund“ / „sie“ (Plural) statt „er/ihn“, z. B. „Darum werfen Hunde den Napf um“, „Frisst dein Hund kaum noch?“.
   - **Menschen/Motive immer komplett (Nutzer 02.12.):** In ChatGPT-Prompts IMMER dazuschreiben: „Jede Person und jeder
     Hund komplett von Kopf bis Fuß sichtbar, nichts vom Bildrand oder von der Szene abgeschnitten, jede Szene frei stehend
     mit viel weißem Rand.“ Beim Ausschneiden prüfen: kein gerader Schnitt-Rand an Person/Hund – sonst Bild nicht nutzen
     und den Nutzer um Neu-Generierung bitten.
   - **Feste Personen (Nutzer 02.12.):** Kommen Menschen vor, immer dieselbe **Frau** (lange braune Haare, grüner Pullover,
     Jeans) und/oder denselben **Mann** (kurze braune Strubbelhaare, roter Hoodie, Jeans). Referenz `brand/figuren-referenz.png`
     bei ChatGPT mit anhängen. Prompts: je Person 1 Prompt mit 6 Szenen (Muster `hundewissen/themen/03-emotionen-prompts.md`).
     Prompts immer als **Code-Blöcke** (zum Kopieren), Kopf „Code 1: …“, Motive nummeriert 1)–6).
   - **Nutzer 03.12.:** Vor jedem Video **zuerst das Skript** (Sprechtext) dem Nutzer zeigen und auf OK warten, erst dann
     Stimme/Video. **„Tipp“ statt „Trick“** (in Stimme, Text, Titeln) – wirkt professioneller.
   - **Kommentar-Aufruf in die MITTE (Nutzer 10.12., ersetzt „CTAs früh“ vom 25.11.):** Die Kommentar-Frage (Satz + Fenster)
     kommt nicht mehr am Anfang, sondern **ungefähr in der Mitte** des Videos (in allen Teilen). Am Anfang bleibt nur Hook,
     „Das ist Teil …“ und ggf. Teilen-Aufruf. In plan_voice `kommentar_zeile` = Zeile der Frage in der Mitte.
   - **Länge NEU (Nutzer 09.12.): ca. 2 Minuten** pro Video (ca. 270–300 Wörter). Zu jedem Grund/Tipp/Schritt **Mehrwert**:
     warum es so ist, wie es wirkt, worauf man achten muss (2–4 Sätze statt 1). Lange Szenen mit Info-Kästchen beleben.
   - **Kein Punkt am Ende der Überschrift (Nutzer 05.12.):** „Grund 3: Aufmerksamkeit“ statt „…Aufmerksamkeit.“ –
     macht `ohne_punkt()` in bau_einfach.py automatisch (? und ! bleiben). Gilt auch für Cover-Titel.
   - **Gratis-Guide (Nutzer 05.12.):** Nutzer hat kostenlose E-Books/Guides in der Bio (z. B. Bellen). Gibt es einen zum
     Thema: in Teil 1 + 2 am Ende Satz „…kostenlosen Guide… Link in unserer Bio“ + Szene mit `guide="…"` (Karte oben). Vorher fragen, ob es einen Guide gibt.
   - **Nutzer 05.12. (3):** Kommentar-Fenster jetzt **oben/mittig** (y 760, Banner 1030; Teilen-Banner seit 07.12. auch oben y 780) – unten war es auf TikTok kaum
     zu sehen (Bedienleiste). Bild rückt währenddessen automatisch kleiner nach unten (`.pw` in magazin.js).
     **Gesperrte Bilder** in `brand/aussie/gesperrt/` (alter flacher Zeichenstil: aengstlich, bellend, liegend, neugierig,
     sitzend, springend; nur Hand sichtbar: gekrault, gebuerstet, krallen, ohren-putzen, pfotenbalsam, spritze, zecke) – nie mehr nehmen.
   - **Nutzer 05.12. (2): KEINE Shop-Produkte/Shop-Hinweise mehr** in diesem Kanal, bis der Nutzer Bescheid gibt (Shop-Regeln oben ruhen).
   - **Nutzer 05.12.:** Nur **1 ChatGPT-Code (6 Motive) pro Thema** (Nutzer hat 3 Bilder/Tag, einer geht an den Shop) – Frau+Mann in einem Code, Rest aus vorhandenen Bildern.
   - **Nutzer 04.12.:** Überschrift-Schrift jetzt **Merriweather 900** (statt Fraunces – f/J/3 sahen unschön aus;
     magazin.css + cover.py umgestellt, Dateien `assets/fonts/merriweather-900-*.woff2`, Quelle `videos/hw-mag-farben/assets/fonts`).
     **Kommentar-Fragen konkret** mit Auswahl/Zahl (z. B. „Wie oft putzt du deinem Hund die Zähne pro Woche? Nie, einmal
     oder jeden Tag?“) – nie nur „Schreib es in die Kommentare“. Info-Kästchen **nie an Kopf/Bild kleben**: Bild rechts
     (`px≈740–760`), Kästchen links (x=60, y≥1000). Vor dem Rendern Standbilder ansehen, `pruefen.js` übersieht das.
2. **HundeWissenTv 2.0**: ab Nov. 2026 **reiner TikTok-Shop-Kanal** (nur Hundesachen) → Skill `/shop-video`.
3. **HundeFinanzTV**: Geld & Finanzen (faceless, animierte Grafiken) → Skill `/finanz-video`, `kanal.json`, `STIL.md`.

## Kanal 3: HundeFinanzTV
- Nische: **Geld & Finanzen** (faceless, animierte Grafiken, Zahlen, Diagramme)
- Ziele: maximale Reichweite, Sympathie, später Monetarisierung
- Finanzvideos per Code (HyperFrames), **ohne Higgsfield**.

## Kanal 2: HundeWissenTv 2.0 (TikTok Shop)
- Videos **immer mit dem Skill `/shop-video`** bauen. Anleitung: `shop/ANLEITUNG.md`, Vorlage: `scripts/shop_video.py`.
- Immer **9:16**, **max. 20 s**, vorerst **ohne Stimme** (Trend-Sound legt der Nutzer in TikTok drunter).
- Name „HundeWissenTv 2.0“ und Beagle-Logo bleiben. Nur Hundeprodukte.
- **Higgsfield ist hier erlaubt:** Bilder (`gpt_image_2_5`) und kurze Clips (`kling3_0`, 5 s). Vor größeren
  Ausgaben Kosten mit `get_cost` prüfen und dem Nutzer nennen. Schnitt/Text/Endkarte immer per HyperFrames.
- Ziel: ab ca. Mitte Nov. 2026 **ca. 5 Videos pro Tag**.
- Freigegebenes Muster (Nutzer: „super“, 31.10.): `shop/spielball/` – 4 Videos, Links in `shop/spielball/videos.md`.

- **Virale Videos ansehen (13.12.):** `python3 scripts/video_ansehen.py "<link oder datei>" analyse/<name>` → `raster.jpg` lesen (Skill `video-ansehen`). YouTube geht in der Cloud nicht. `analyse/` nicht committen.

## Regeln vom Nutzer
- **Demo 18.12. (wartet auf OK):** `videos/hw-demo-neu`: Logo-Intro mittig (logoIntro2), Gratis-E-Book-Balken (ebook(), Guides: hundewissen.mytentary.com = Link in Bio; Kokosöl, Herbst-Guide, Erste 5 Minuten Spaziergang, 10-Tage Anti-Bell-Plan, Leinenführigkeit), Abo-Leiste (abo()) statt „Folg uns“-Satz und Folgen-Schluss. Nach OK in bau_einfach.py einbauen.
- **Nutzer 16.12. (ALLE Kanäle): KEINE Gedankenstriche (– / —) und keine Bindestriche als Trenner** in Titeln, Beschreibungen, Überschriften, Covern und Texten. Wirkt nach KI. Stattdessen Punkt, Komma, Doppelpunkt oder neuer Satz.
- **Nutzer 15.12.: KEIN Teilen-Aufruf mehr am Anfang** („Kennst du jemanden … schick das Video weiter“ weglassen; Anfang = Hook + offene Schleife, dann Logo-Intro).
- **Nutzer 15.12.: Kommentar-Frage muss GENAU zum Thema passen** (z. B. Gelenke → „Machst du schon Übungen für die Gelenke deines Hundes? Ja, nein oder ab heute?“ statt „Wie alt ist dein Hund?“). Weiterhin in der Mitte.
- **Stimme 15 % schneller (Nutzer 13.12.):** stimme.py macht automatisch atempo 1.15 (≈ 180 Wörter/Min).
- **Einzel-Videos (Nutzer 13.12.):** wenn nur 1 Teil → kein „Teil x von y“ (plan teil=None, Cover ohne Badge).
- **Nutzer 13.12.: Antworten KURZ halten – nicht so viel schreiben.**
- **TikTok-Zahlen 13.12.:** Ø Wiedergabe ~5 s, die meisten weg bei 0:01. Grund: erstes Bild war leer (Text/Bild faden erst ein).
  Ab jetzt: Szene 1 sofort komplett sichtbar (bau_einfach.py), starker Hook-Satz.
- Alles auf Deutsch, Antworten sehr kurz und iPad-tauglich, ohne Fachwörter
- Higgsfield nur für Kanal 2 (siehe oben), sonst nicht (kostet Credits)
