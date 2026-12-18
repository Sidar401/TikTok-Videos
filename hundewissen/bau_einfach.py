#!/usr/bin/env python3
"""HundeWissenTv – einfaches Magazin-Video (ruhige Bilder, 3 Szenen + Logo-Schluss) aus einer Beschreibung bauen.

Aufruf: python3 hundewissen/bau_einfach.py <name>   (Daten unten in VIDEOS)
Regeln (Nutzer 16.11.): keine Wackel-/Bewegungs-Effekte am Hund, kein Fortschrittsbalken, ruhigeres Tempo,
Schluss immer mit großem Logo + „Folg uns für mehr“.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
T = [(0.0, 4.2), (4.2, 8.4), (8.4, 12.4)]  # Szenenzeiten
SCHLUSS = 12.4
DUR = 15

VIDEOS = {
    "hw-f-schokolade": [
        dict(h="Schokolade ist <i>giftig</i> für Hunde.", size=104, pose="bettelnd", ph=580,
             caps=["dein hund bettelt um <b>schokolade</b>?", "bitte <b>niemals</b> geben"]),
        dict(h="Schuld ist der Stoff <i>Theobromin.</i>", size=100, pose="ueberrascht", ph=560, px=690,
             extra='<div class="chip x" style="top:1000px">🍫 je dunkler,</div><div class="chip x" style="top:1130px">desto gefährlicher</div>',
             caps=["schuld ist <b>theobromin</b>", "dunkle schokolade ist <b>am schlimmsten</b>"]),
        dict(h="Hat er genascht? <i>Sofort zum Tierarzt.</i>", size=96, pose="zeigend", ph=560,
             caps=["hat er doch genascht?", "dann <b>sofort zum tierarzt</b>"]),
    ],
    "hw-f-schlaf": [
        dict(h="Dein Hund schläft <i>ständig?</i>", size=112, pose="gaehnend", ph=580,
             caps=["schläft dein hund <b>den ganzen tag</b>?", "das ist <b>völlig normal</b>"]),
        dict(h="Erwachsene Hunde: <i>12 bis 14 Stunden.</i>", size=100, pose="schlafend", ph=440,
             caps=["erwachsene hunde schlafen", "<b>12 bis 14 stunden</b> am tag"]),
        dict(h="Welpen sogar <i>bis zu 20.</i>", size=112, pose="rueckenlage", ph=380,
             caps=["welpen schlafen", "sogar <b>noch viel mehr</b>"]),
    ],
    "hw-f-kopfschief": [
        dict(h="Warum legt er den Kopf <i>schief?</i>", size=104, pose="verwirrt", ph=580,
             caps=["dein hund legt den kopf <b>schief</b>?", "das hat einen <b>grund</b>"]),
        dict(h="Er hört <i>ganz genau hin.</i>", size=112, pose="brille", ph=580, src="Studie: Universität Budapest (2022)",
             caps=["er will dich <b>besser verstehen</b>", "vor allem bei wörtern, die er <b>kennt</b>"]),
        dict(h="Sag mal <i>„Gassi“</i> – und schau hin!", size=104, pose="freudig", ph=560,
             caps=["probier's aus: sag mal <b>gassi</b>", "und achte auf <b>seinen kopf</b>"]),
    ],
    "hw-f-dunkel": [
        dict(h="Im Dunkeln sieht er <i>besser als du.</i>", size=104, pose="stolz", ph=560,
             caps=["im dunkeln sieht dein hund", "<b>viel besser</b> als du"]),
        dict(h="Sein Auge hat einen <i>Licht-Spiegel.</i>", size=104, pose="ueberrascht", ph=580,
             caps=["hinter der netzhaut sitzt ein <b>spiegel</b>", "der das restlicht <b>verstärkt</b>"]),
        dict(h="Dafür sieht er <i>weniger Farben.</i>", size=104, pose="rennend", ph=440,
             caps=["dafür sieht er <b>weniger farben</b>", "aber <b>bewegung</b> erkennt er super"]),
    ],
    "hw-g-zaehne": [
        dict(h="Putzt du deinem Hund <i>die Zähne?</i>", size=104, pose="zahnbuerste", ph=560,
             caps=["putzt du deinem hund <b>die zähne</b>?", "das solltest du <b>unbedingt</b>"]),
        dict(h="Die meisten haben mit 3 Jahren <i>Zahnprobleme.</i>", size=92, pose="krank", ph=400, src="Tierärzte-Verband AVMA",
             caps=["die meisten hunde haben mit 3 jahren", "schon <b>probleme mit den zähnen</b>"]),
        dict(h="Nur <i>Hunde-Zahnpasta</i> nehmen!", size=104, pose="aufmerksam", ph=580, px=700,
             extra='<div class="chip x" style="top:1000px">❌ Menschen-Zahnpasta</div><div class="chip x" style="top:1130px">✅ Hunde-Zahnpasta</div>',
             caps=["nimm nie <b>deine eigene</b> zahnpasta", "sondern <b>spezielle für hunde</b>"]),
    ],
    "hw-g-schuldblick": [
        dict(h="Fühlt er sich <i>wirklich schuldig?</i>", size=104, pose="schuldig", ph=580,
             caps=["kennst du diesen <b>blick</b>?", "als hätte er ein <b>schlechtes gewissen</b>"]),
        dict(h="Er reagiert auf <i>deine Stimme.</i>", size=104, pose="aufmerksam", ph=580, src="Studie: Barnard College, New York (2009)",
             caps=["forscher sagen: er reagiert", "auf <b>deinen ärger</b>, nicht auf schuld"]),
        dict(h="Schimpfen danach <i>bringt nichts.</i>", size=104, pose="traurig", ph=540,
             caps=["schimpfen im nachhinein", "<b>versteht er nicht</b>"]),
    ],
    "hw-g-winterpfoten": [
        dict(h="Schnee macht Spaß – <i>aber Vorsicht!</i>", size=100, pose="schnee", ph=520,
             caps=["schnee macht <b>riesig spaß</b>", "aber pass auf <b>seine pfoten</b> auf"]),
        dict(h="Streusalz <i>reizt die Pfoten.</i>", size=110, pose="pfoetchen", ph=580,
             caps=["streusalz kann die pfoten", "<b>wund und rissig</b> machen"]),
        dict(h="Nach dem Gassi: <i>Pfoten abspülen.</i>", size=100, pose="badewanne", ph=480,
             caps=["darum nach dem gassi", "die pfoten mit <b>warmem wasser</b> abspülen"]),
    ],
    "hw-g-buddeln": [
        dict(h="Warum buddelt er <i>ständig Löcher?</i>", size=100, pose="buddeln", ph=540,
             caps=["buddelt dein hund <b>ständig löcher</b>?", "dafür gibt es <b>gründe</b>"]),
        dict(h="Oft steckt <i>Langeweile</i> dahinter.", size=104, pose="gelangweilt", ph=380,
             extra='<div class="chip x" style="top:860px">🦴 Etwas verstecken</div><div class="chip x" style="top:990px">😎 Kühler Liegeplatz</div>',
             caps=["er versteckt etwas, sucht kühle", "oder ihm ist <b>einfach langweilig</b>"]),
        dict(h="Mehr Spielen hilft <i>am besten.</i>", size=104, pose="ball", ph=560,
             caps=["mehr <b>spielen und schnüffeln</b>", "dann buddelt er <b>weniger</b>"]),
    ],
    "hw-s1-problem": [
        dict(h="Ist dein Hund ein <i>Schnellfresser?</i>", size=104, pose="schlingt", ph=560,
             caps=["ist sein napf in sekunden <b>leer</b>?", "dann frisst er <b>zu schnell</b>"]),
        dict(h="Er schluckt dabei <i>viel Luft.</i>", size=110, pose="themen/magen-luft", ph=560,
             caps=["beim schlingen schluckt er <b>viel luft</b>", "der bauch <b>bläht sich auf</b>"]),
        dict(h="Die Folge: <i>Bauchweh.</i>", size=110, pose="aufgeblaeht", ph=600,
             caps=["das kann <b>bauchweh</b> machen", "oder er <b>würgt</b> alles wieder hoch"]),
        dict(h="Im schlimmsten Fall: <i>Magendrehung.</i>", size=96, pose="themen/magen-verdreht", ph=540, px=480,
             bilder=[("themen/warnung", 220, 850, 820)],
             caps=["im schlimmsten fall dreht sich <b>der magen</b>", "vor allem bei <b>großen hunden</b>"]),
        dict(h="Das ist ein <i>Notfall!</i>", size=116, pose="themen/tierarzt-koffer", ph=330, px=830,
             extra='<div class="chip x" style="top:880px">🎈 Dicker Bauch</div><div class="chip x" style="top:1010px">🤢 Würgen ohne Erbrechen</div><div class="chip x" style="top:1140px">😰 Unruhe</div>',
             caps=["bei diesen zeichen sofort", "<b>zum tierarzt</b> – jede minute zählt"]),
        dict(h="Die Lösung: <i>langsamer fressen.</i>", size=104, pose="antischling-frisst", ph=560,
             caps=["ein <b>anti-schling-napf</b> hilft", "so frisst er <b>ganz entspannt</b>"]),
    ],
    "hw-s2-tipps": [
        dict(h="5 Tipps gegen <i>Schlingen.</i>", size=116, pose="schlingt", ph=560,
             caps=["dein hund <b>schlingt</b> sein futter?", "diese <b>5 tipps</b> helfen"]),
        dict(h="Tipp 1: <i>Anti-Schling-Napf.</i>", size=100, pose="themen/antischling-napf", ph=380,
             caps=["die rillen im napf", "<b>bremsen</b> ihn beim fressen"]),
        dict(h="Tipp 2: <i>Schnüffelteppich.</i>", size=100, pose="schnueffelteppich-frisst", ph=540,
             caps=["im schnüffelteppich muss er", "jedes stück <b>erst suchen</b>"]),
        dict(h="Tipp 3: <i>Muffinblech.</i>", size=110, pose="themen/muffinblech", ph=340,
             caps=["futter ins <b>muffinblech</b> verteilen", "der <b>günstige trick</b> von zuhause"]),
        dict(h="Tipp 4: <i>Kleinere Portionen.</i>", size=100, pose="themen/portionen", ph=520,
             caps=["lieber <b>2 bis 3 kleine</b> mahlzeiten", "statt einer <b>großen</b>"]),
        dict(h="Tipp 5: <i>Ruhe nach dem Fressen.</i>", size=96, pose="wartet-napf", ph=600,
             caps=["nach dem fressen <b>kein toben</b>", "lieber <b>ausruhen</b> lassen"]),
    ],
    "hw-s3-test": [
        dict(h="Mach den <i>Schnellfresser-Test!</i>", size=100, pose="themen/stoppuhr", ph=520,
             caps=["mach mal einen <b>kleinen test</b>", "es dauert nur <b>eine minute</b>"]),
        dict(h="Napf füllen, <i>Uhr starten.</i>", size=110, pose="themen/napf-voll", ph=360,
             bilder=[("themen/stoppuhr", 260, 850, 780)],
             caps=["füll seinen napf <b>wie immer</b>", "und starte <b>die uhr</b>"]),
        dict(h="In Sekunden fertig? <i>Schnellfresser!</i>", size=96, pose="schlingt", ph=560,
             caps=["ist er nach <b>wenigen sekunden</b> fertig?", "dann ist er ein <b>schnellfresser</b>"]),
        dict(h="Achte auf <i>diese Zeichen.</i>", size=110, pose="wuergt", ph=520, px=790,
             extra='<div class="chip x" style="top:900px">🤢 Würgt oft</div><div class="chip x" style="top:1030px">💨 Viele Pupse</div><div class="chip x" style="top:1160px">🎈 Bläht sich auf</div>',
             caps=["würgt er oft oder <b>pupst</b> viel?", "auch das sind <b>hinweise</b>"]),
        dict(h="Mach Fressen <i>zum Spiel.</i>", size=110, pose="themen/futterball", ph=440,
             bilder=[("themen/schnueffelteppich", 240, 830, 860)], px=380,
             caps=["mit <b>futterball</b> oder", "<b>schnüffelteppich</b> wird's ein spiel"]),
        dict(h="So frisst er <i>gesund.</i>", size=116, pose="antischling-frisst", ph=560,
             caps=["so frisst er <b>langsamer</b>", "und viel <b>gesünder</b>"]),
    ],

    "hw-p1-schnellfresser": [
        dict(h='Dein Hund frisst in <i>10 Sekunden?</i>', size=104, pose='schlingt', ph=560, caps=['ist sein napf nach <b>10 sekunden</b> leer?', 'dann solltest du <b>jetzt aufpassen</b>']),
        dict(h='Schlingen ist <i>gefährlicher,</i> als du denkst.', size=96, pose='themen/warnung', ph=420, caps=['schlingen ist <b>gefährlicher</b> als gedacht', 'am ende zeig ich dir <b>die lösung</b>']),
        dict(h='Er schluckt dabei <i>viel Luft.</i>', size=110, pose='themen/magen-luft', ph=560, caps=['beim schlingen schluckt er <b>viel luft</b>', 'der bauch <b>bläht sich auf</b>'], infos=[('Luft + Futter = <b>Blähbauch</b>', 70, 830), ('Magen dehnt sich <b>stark</b>', 560, 1050), ('Kann <b>Schmerzen</b> machen', 70, 1270)]),
        dict(h='Die Folge: <i>Bauchweh.</i>', size=116, pose='aufgeblaeht', ph=600, caps=['das kann richtig <b>bauchweh</b> machen', 'und er fühlt sich <b>unwohl</b>']),
        dict(h='Oder er <i>würgt</i> alles wieder hoch.', size=100, pose='wuergt', ph=580, caps=['oft würgt er das futter', '<b>gleich wieder hoch</b>']),
        dict(h='Im schlimmsten Fall: <i>Magendrehung.</i>', size=96, pose='themen/magen-verdreht', ph=540, caps=['im schlimmsten fall dreht sich <b>der magen</b>', 'das ist <b>lebensgefährlich</b>'], px=470, bilder=[('themen/warnung', 210, 850, 830)], infos=[('Magen <b>dreht sich</b>', 60, 1190), ('Blut wird <b>abgeschnürt</b>', 560, 1130), ('Nur eine <b>OP</b> hilft', 600, 1290)]),
        dict(h='Das ist ein <i>Notfall!</i>', size=116, pose='themen/tierarzt-koffer', ph=330, caps=['bei diesen zeichen sofort', '<b>zum tierarzt</b> – jede minute zählt'], px=830, extra='<div class="chip x" style="top:880px">🎈 Dicker Bauch</div><div class="chip x" style="top:1010px">🤢 Würgen ohne Erbrechen</div><div class="chip x" style="top:1140px">😰 Unruhe</div>'),
        dict(h='Besonders gefährdet: <i>große Hunde.</i>', size=100, pose='stolz', ph=580, caps=['große hunde mit <b>tiefer brust</b>', 'haben das <b>höchste risiko</b>']),
        dict(h='Lösung 1: <i>Anti-Schling-Napf.</i>', size=96, pose='antischling-frisst', ph=560, caps=['die rillen im napf', '<b>bremsen</b> ihn beim fressen'], shop='Den Anti-Schling-Napf'),
        dict(h='Lösung 2: <i>Schnüffelteppich.</i>', size=96, pose='schnueffelteppich-frisst', ph=540, caps=['im schnüffelteppich muss er', 'jedes stück <b>erst suchen</b>'], shop='Den Schnüffelteppich'),
        dict(h='Lösung 3: <i>Kleinere Portionen.</i>', size=96, pose='themen/portionen', ph=520, caps=['lieber <b>2 bis 3 kleine</b> mahlzeiten', 'statt einer <b>großen</b>']),
        dict(h='Nach dem Fressen: <i>Ruhe.</i>', size=110, pose='korb', ph=420, caps=['nach dem fressen <b>kein toben</b>', 'lieber <b>ausruhen</b> lassen']),
        dict(h='So frisst er <i>gesund.</i>', size=116, pose='wartet-napf', ph=600, caps=['so frisst er <b>langsam</b>', 'und bleibt <b>gesund</b>']),
    ],
    "hw-p2-test": [
        dict(h='Schlingt dein Hund? <i>Mach den Test!</i>', size=100, pose='themen/stoppuhr', ph=520, caps=['wie schnell frisst <b>dein hund</b>?', 'mach jetzt diesen <b>einfachen test</b>']),
        dict(h="Viele Hunde schlingen – <i>keiner merkt's.</i>", size=96, pose='gierig', ph=540, caps=['viele hunde schlingen <b>unbemerkt</b>', 'am ende verrat ich dir, <b>was hilft</b>']),
        dict(h='Napf füllen, <i>Uhr starten.</i>', size=110, pose='themen/napf-voll', ph=360, caps=['füll seinen napf <b>wie immer</b>', 'und starte <b>die uhr</b>'], bilder=[('themen/stoppuhr', 260, 850, 780)]),
        dict(h='In Sekunden leer? <i>Schnellfresser!</i>', size=100, pose='schlingt', ph=560, caps=['ist er nach <b>wenigen sekunden</b> fertig?', 'dann ist er ein <b>schnellfresser</b>']),
        dict(h='Zeichen 1: <i>Er würgt oft.</i>', size=110, pose='wuergt', ph=580, caps=['würgt er oft', '<b>nach dem fressen</b>?']),
        dict(h='Zeichen 2: <i>Dicker Bauch.</i>', size=110, pose='aufgeblaeht', ph=600, caps=['ist sein bauch danach', '<b>dick und prall</b>?']),
        dict(h='Zeichen 3: <i>Er bettelt sofort weiter.</i>', size=96, pose='bettelnd', ph=580, caps=['bettelt er direkt', '<b>um mehr futter</b>?']),
        dict(h='Darum ist das <i>gefährlich.</i>', size=110, pose='themen/magen-luft', ph=560, caps=['er schluckt dabei <b>viel luft</b>', 'im schlimmsten fall <b>dreht sich der magen</b>'], infos=[('Luft + Futter = <b>Blähbauch</b>', 70, 830), ('Magen dehnt sich <b>stark</b>', 560, 1050), ('Im Notfall: <b>Magendrehung</b>', 70, 1270)]),
        dict(h='Tipp 1: <i>Muffinblech.</i>', size=116, pose='themen/muffinblech', ph=340, caps=['futter ins <b>muffinblech</b> verteilen', 'der <b>günstige trick</b> von zuhause']),
        dict(h='Tipp 2: <i>Futterball.</i>', size=116, pose='themen/futterball', ph=460, caps=['im futterball muss er', 'sich jedes stück <b>erarbeiten</b>'], shop='Den Futterball'),
        dict(h='Tipp 3: <i>Anti-Schling-Napf.</i>', size=100, pose='themen/antischling-napf', ph=380, caps=['die rillen im napf', '<b>bremsen</b> ihn beim fressen'], shop='Den Anti-Schling-Napf'),
        dict(h='Tipp 4: <i>Futter suchen lassen.</i>', size=96, pose='schnueffelteppich-frisst', ph=540, caps=['futter im <b>schnüffelteppich</b> verstecken', 'das macht ihn <b>langsam und satt</b>'], shop='Den Schnüffelteppich'),
        dict(h='Ruhig fressen = <i>gesund fressen.</i>', size=96, pose='antischling-frisst', ph=560, caps=['so frisst er <b>langsamer</b>', 'und viel <b>gesünder</b>']),
    ],
    "hw-schnellfresser-teil1": [
        dict(h='Dein Hund frisst in <i>10 Sekunden?</i>', size=104, pose='schlingt', ph=560, caps=[]),
        dict(h='Schlingen ist <i>gefährlicher,</i> als du denkst.', size=96, pose='themen/warnung', ph=420, caps=[]),
        dict(h='Schlingt deiner <i>auch?</i>', size=116, pose='gierig', ph=520, caps=[]),
        dict(h='Teil 1: <i>Die Gefahr beim Schlingen.</i>', size=96, pose='aufmerksam', ph=600, caps=[]),
        dict(h='Er schluckt dabei <i>viel Luft.</i>', size=110, pose='themen/magen-luft', ph=480, px=790, caps=[], infos=[('Luft + Futter = <b>Blähbauch</b>', 60, 900), ('Bläht sich auf wie ein <b>Ballon</b>', 60, 1060), ('Kann <b>Schmerzen</b> machen', 60, 1220)]),
        dict(h='Die Folge: <i>Bauchweh.</i>', size=116, pose='aufgeblaeht', ph=560, px=770, caps=[], infos=[('<b>Blähungen</b>', 60, 1000), ('Fühlt sich <b>unwohl</b>', 60, 1160)]),
        dict(h='Oft würgt er <i>alles wieder hoch.</i>', size=100, pose='wuergt', ph=580, caps=[]),
        dict(h='Im schlimmsten Fall: <i>Magendrehung.</i>', size=96, pose='themen/magen-verdreht', ph=480, px=790, caps=[], infos=[('Magen <b>dreht sich</b>', 60, 900), ('Blut wird <b>abgeschnürt</b>', 60, 1060), ('Nur eine <b>OP</b> hilft', 60, 1220)]),
        dict(h='Besonders gefährdet: <i>große Hunde.</i>', size=100, pose='themen/dogge', ph=600, px=340, caps=[], bilder=[('themen/schaeferhund', 500, 770, 900)], infos=[('<b>Doggen</b>', 120, 1420), ('<b>Schäferhunde</b>', 640, 1420)]),
        dict(h='Achte auf diese <i>Notfall-Zeichen.</i>', size=100, pose='zittert', ph=380, px=540, caps=[], extra='<div class="chip x" style="top:700px">🎈 Dicker, harter Bauch</div><div class="chip x" style="top:810px">🤢 Würgen, aber nichts kommt</div><div class="chip x" style="top:920px">😰 Große Unruhe</div>'),
        dict(h='Jede Minute zählt: <i>sofort zum Tierarzt!</i>', size=96, pose='themen/tierarzt-koffer', ph=420, caps=[]),
        dict(h='In Teil 2: <i>So frisst er langsamer.</i>', size=96, pose='antischling-frisst', ph=580, caps=[]),
    ],
    "hw-schnellfresser-teil2": [
        dict(h='Dein Hund <i>schlingt?</i>', size=120, pose='schlingt', ph=560, caps=[]),
        dict(h='Teil 2: <i>5 Tipps gegen Schlingen.</i>', size=100, pose='zeigend', ph=600, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='freudig', ph=520, caps=[]),
        dict(h='Tipp 1: <i>Anti-Schling-Napf.</i>', size=100, pose='antischling-frisst', ph=580, caps=[]),
        dict(h='Gibt\'s in <i>unserem Shop!</i>', size=110, pose='themen/shop-antischling-napf', ph=380, caps=[], shop='Den Anti-Schling-Napf'),
        dict(h='Tipp 2: <i>Schnüffelteppich.</i>', size=100, pose='themen/shop-schnueffelteppich', ph=360, caps=[], shop='Den Schnüffelteppich', infos=[('Futter mit der <b>Nase</b> suchen', 60, 760), ('Macht <b>langsam</b> und müde', 560, 760)]),
        dict(h='Tipp 3: <i>Muffinblech.</i>', size=116, pose='themen/muffinblech', ph=320, caps=[], infos=[('<b>0 €</b> – hast du schon zuhause', 270, 760)]),
        dict(h='Tipp 4: <i>Kleinere Portionen.</i>', size=100, pose='themen/portionen', ph=480, caps=[], infos=[('<b>2–3</b> kleine statt <b>1</b> große', 260, 740)]),
        dict(h='Tipp 5: <i>Ruhe nach dem Fressen.</i>', size=96, pose='korb', ph=350, px=770, caps=[], infos=[('Mind. <b>1 Stunde</b> kein Toben', 60, 1040), ('Schont den <b>Magen</b>', 60, 1180)]),
        dict(h='Welchen Tipp <i>probierst du?</i>', size=104, pose='nachdenken', ph=540, caps=[]),
        dict(h='In Teil 3: <i>Der große Test.</i>', size=104, pose='themen/stoppuhr', ph=480, caps=[]),
    ],
    "hw-schnellfresser-teil3": [
        dict(h='Schnellfresser? <i>Mach den Test!</i>', size=104, pose='themen/stoppuhr', ph=520, caps=[]),
        dict(h='Teil 3: <i>Der Schnellfresser-Test.</i>', size=96, pose='gierig', ph=520, caps=[]),
        dict(h='Teile das Video <i>mit Freunden!</i>', size=104, pose='winkend', ph=560, caps=[]),
        dict(h='Napf füllen, <i>Uhr starten.</i>', size=110, pose='themen/napf-voll', ph=330, px=400, caps=[], bilder=[('themen/stoppuhr', 300, 840, 1100)]),
        dict(h='In Sekunden leer? <i>Schnellfresser!</i>', size=100, pose='schlingt', ph=560, caps=[]),
        dict(h='Zeichen 1: <i>Er würgt oft.</i>', size=110, pose='wuergt', ph=580, caps=[]),
        dict(h='Zeichen 2: <i>Dicker Bauch.</i>', size=110, pose='aufgeblaeht', ph=600, caps=[]),
        dict(h='Zeichen 3: <i>Bettelt sofort weiter.</i>', size=100, pose='bettelnd', ph=580, caps=[]),
        dict(h='Erkennst du <i>deinen Hund?</i>', size=110, pose='themen/magen-luft', ph=480, px=790, caps=[], infos=[('Er schluckt viel <b>Luft</b>', 60, 950), ('Kann <b>gefährlich</b> werden', 60, 1110)]),
        dict(h='Die Lösung: <i>Futterball!</i>', size=110, pose='themen/shop-futterball', ph=520, caps=[], infos=[('Fressen wird zum <b>Spiel</b>', 280, 740)]),
        dict(h='Gibt\'s in <i>unserem Shop!</i>', size=110, pose='ball', ph=520, caps=[], shop='Den Futterball'),
        dict(h='Alles in <i>Teil 1 und 2.</i>', size=110, pose='zeigend', ph=580, caps=[]),
        dict(h='Wie schnell ist <i>deiner?</i>', size=110, pose='pfote-oben', ph=540, caps=[]),
    ],
    "hw-napf-teil1": [
        dict(h='Wirft dein Hund seinen <i>Napf um?</i>', size=104, pose='napf-umwerfen', ph=540, caps=[]),
        dict(h='Grund 4 überrascht <i>fast jeden.</i>', size=104, pose='verwirrt', ph=560, caps=[]),
        dict(h='Passiert dir <i>das auch?</i>', size=116, pose='wasser-umgekippt', ph=520, caps=[]),
        dict(h='Teil 1: <i>Warum macht er das?</i>', size=100, pose='nachdenken', ph=560, caps=[]),
        dict(h='Grund 1: <i>Langeweile.</i>', size=116, pose='gelangweilt', ph=290, px=745, caps=[], infos=[('Napf wird zum <b>Spielzeug</b>', 60, 1080), ('Zu wenig <b>Beschäftigung</b>', 60, 1230)]),
        dict(h='Grund 2: <i>Aufmerksamkeit.</i>', size=110, pose='napf-auffordernd', ph=560, px=740, caps=[], infos=[('Napf klappert →<br>du schaust <b>hin</b>', 60, 1000)]),
        dict(h='Grund 3: <i>Schmeckt nicht</i> oder satt.', size=100, pose='satt', ph=330, caps=[]),
        dict(h='Grund 4: <i>Schnurrhaare!</i>', size=110, pose='napf-eng', ph=460, px=760, caps=[], infos=[('Enger, tiefer <b>Napf</b>', 60, 1000), ('Haare stoßen an den <b>Rand</b>', 60, 1150), ('Fühlt sich <b>unangenehm</b> an', 60, 1300)]),
        dict(h='Grund 5: <i>Der Napf klappert.</i>', size=104, pose='napf-erschrickt', ph=520, caps=[]),
        dict(h='Grund 6: <i>Alter Instinkt.</i>', size=110, pose='buddeln', ph=480, px=740, caps=[], infos=[('Wie der <b>Wolf</b>', 60, 1060), ('Futter <b>verstecken</b>', 60, 1210)]),
        dict(h='Frisst er kaum noch? <i>Zum Tierarzt.</i>', size=96, pose='themen/tierarzt-koffer', ph=420, caps=[]),
        dict(h='In Teil 2: <i>Was wirklich hilft.</i>', size=104, pose='themen/napf-keramik', ph=320, caps=[]),
    ],
    "hw-napf-teil2": [
        dict(h='Napf umgeworfen? <i>5 Tricks!</i>', size=110, pose='napf-umwerfen', ph=540, caps=[]),
        dict(h='Teil 2: <i>Trick 3 kennt kaum einer.</i>', size=96, pose='zeigend', ph=580, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='freudig', ph=520, caps=[]),
        dict(h='Trick 1: <i>Schwerer Napf.</i>', size=110, pose='themen/napf-keramik', ph=280, px=330, caps=[], bilder=[('themen/napf-edelstahl', 270, 790, 1130)], infos=[('Keramik oder Edelstahl mit <b>Gummiring</b>', 230, 760)]),
        dict(h='Trick 2: <i>Napfständer.</i>', size=116, pose='themen/napfstaender', ph=380, caps=[], infos=[('Steht <b>fest</b>', 90, 780), ('Frisst <b>bequemer</b>', 640, 780)]),
        dict(h='Trick 3: <i>Flacher Napf.</i>', size=116, pose='themen/napf-flach', ph=260, px=320, caps=[], bilder=[('themen/napf-tief', 300, 790, 1100)], infos=[('✅ <b>Flach</b> & breit', 90, 860), ('❌ Tief & <b>eng</b>', 630, 860)]),
        dict(h='Trick 4: <i>Beschäftigung.</i>', size=110, pose='schnueffelteppich-frisst', ph=540, caps=[]),
        dict(h='Gibt\'s in <i>unserem Shop!</i>', size=110, pose='themen/shop-schnueffelteppich', ph=330, px=360, caps=[], bilder=[('themen/shop-futterball', 400, 820, 1000)], shop='Den Schnüffelteppich'),
        dict(h='Trick 5: <i>Nicht reagieren.</i>', size=110, pose='themen/napf-umgekippt', ph=360, px=330, caps=[], bilder=[('themen/stoppuhr', 300, 790, 1100)], infos=[('Nach <b>15 Min.</b> wegnehmen', 230, 760)]),
        dict(h='Genug <i>Bewegung & Spiel!</i>', size=110, pose='ball', ph=560, caps=[]),
        dict(h='Welcher Trick <i>klappt bei dir?</i>', size=104, pose='nachdenken', ph=540, caps=[]),
    ],
    "hw-emotionen-teil1": [
        dict(h='Dein Hund weiß, <i>wie es dir geht.</i>', size=104, pose='emo-entspannt', ph=560, caps=[]),
        dict(h='Merkt deiner, wenn du <i>traurig</i> bist?', size=100, pose='emo-troesten', ph=520, caps=[]),
        dict(h='Teil 1: <i>So lesen Hunde dich.</i>', size=104, pose='aufmerksam', ph=580, caps=[]),
        dict(h='1. Dein <i>Gesicht.</i>', size=120, pose='emo-gesicht', ph=560, caps=[], src='Studie: Vet-Uni Wien (2015)'),
        dict(h='Zuerst die <i>linke Gesichtshälfte.</i>', size=100, pose='emo-gesicht', ph=500, px=760, caps=[], infos=[('Hier zeigen Menschen Gefühle oft <b>stärker</b>', 60, 1050)]),
        dict(h='2. Deine <i>Stimme.</i>', size=120, pose='emo-hoeren', ph=580, caps=[], infos=[('<b>Fröhlich</b>', 80, 900), ('<b>Traurig</b>', 760, 1000), ('<b>Gestresst</b>', 80, 1150)]),
        dict(h='3. Dein <i>Geruch.</i>', size=120, pose='emo-schnueffeln', ph=540, caps=[], src='Studie: Queen\'s University Belfast (2022)'),
        dict(h='4. Deine <i>Körpersprache.</i>', size=104, pose='aufmerksam', ph=560, px=760, caps=[], infos=[('Hängende <b>Schultern</b>', 60, 1030), ('Hektische <b>Bewegungen</b>', 60, 1180)]),
        dict(h='Alles zusammen: <i>ein ganzes Bild.</i>', size=100, pose='lupe', ph=560, caps=[]),
        dict(h='In Teil 2: <i>Was Gefühle bewirken.</i>', size=100, pose='emo-wut', ph=540, caps=[]),
    ],
    "hw-emotionen-teil2": [
        dict(h='Dein Stress <i>färbt ab.</i>', size=120, pose='emo-schnueffeln', ph=540, caps=[]),
        dict(h='Teil 2: <i>Mit 3 Tipps am Ende.</i>', size=100, pose='zeigend', ph=580, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='freudig', ph=520, caps=[]),
        dict(h='Hunde <i>spiegeln</i> deine Gefühle.', size=104, pose='zittert', ph=420, px=760, caps=[], src='Studie: Universität Linköping, Schweden (2019)', infos=[('Mensch <b>gestresst</b>', 60, 1080), ('Hund oft <b>auch</b>', 60, 1230)]),
        dict(h='Bist du traurig? <i>Trost!</i>', size=110, pose='emo-troesten', ph=540, caps=[]),
        dict(h='Bist du laut? <i>Rückzug.</i>', size=110, pose='emo-wut', ph=560, caps=[]),
        dict(h='Bist du entspannt? <i>Ruhe.</i>', size=104, pose='emo-entspannt', ph=580, caps=[]),
        dict(h='Tipp 1: <i>Tief durchatmen.</i>', size=110, pose='sitz-leckerli', ph=560, caps=[]),
        dict(h='Tipp 2: <i>Ruhig sprechen.</i>', size=110, pose='emo-hoeren', ph=580, caps=[]),
        dict(h='Tipp 3: <i>Kuschelzeit.</i>', size=116, pose='gekrault', ph=540, caps=[]),
        dict(h='Spürt dein Hund <i>deine Laune?</i>', size=104, pose='verliebt', ph=560, caps=[]),
    ],
    "hw-trinken-teil1": [
        dict(h='Trinkt dein Hund <i>genug?</i>', size=110, pose='tr-hechelt', ph=420, caps=[]),
        dict(h='Wie viel trinkt <i>deiner?</i>', size=110, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Mit Test am Ende.</i>', size=104, pose='zeigend', ph=580, caps=[]),
        dict(h='Faustregel: <i>50–60 ml pro Kilo.</i>', size=100, pose='tr-trinkt', ph=520, caps=[]),
        dict(h='20 Kilo = <i>gut 1 Liter.</i>', size=110, pose='waage', ph=520, caps=[], infos=[('☀️ Im <b>Sommer</b> mehr', 300, 1500)]),
        dict(h='Nassfutter? <i>Weniger Durst.</i>', size=104, pose='fressend', ph=540, caps=[]),
        dict(h='Warnzeichen: <i>müde & schlapp.</i>', size=100, pose='erschoepft', ph=480, caps=[]),
        dict(h='Klebriges <i>Zahnfleisch?</i>', size=110, pose='tr-zahnfleisch', ph=620, caps=[]),
        dict(h='Der Test: <i>Hautfalte im Nacken.</i>', size=100, pose='tr-frau-streichelt', ph=600, caps=[]),
        dict(h='Falte bleibt? <i>Ab zum Tierarzt.</i>', size=100, pose='fig-frau-erschrocken', ph=620, caps=[]),
        dict(h='Teil 2: <i>6 Tricks zum Trinken.</i>', size=100, pose='fig-frau-handy', ph=580, caps=[]),
    ],
    "hw-trinken-teil2": [
        dict(h='6 Tricks: <i>Mehr trinken!</i>', size=110, pose='tr-trinkt', ph=520, caps=[]),
        dict(h='Teil 2: <i>Trick 6 kennt kaum wer.</i>', size=100, pose='zeigend', ph=580, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Trick 1: <i>Frisches Wasser.</i>', size=110, pose='trinkend', ph=540, caps=[]),
        dict(h='Trick 2: <i>Mehrere Näpfe.</i>', size=110, pose='themen/wasserschale', ph=300, px=330, caps=[], bilder=[('themen/napf-voll', 270, 790, 1130)]),
        dict(h='Trick 3: <i>Trinkbrunnen.</i>', size=110, pose='tr-brunnen', ph=540, caps=[]),
        dict(h='Trick 4: <i>Wasser für unterwegs.</i>', size=100, pose='tr-flasche', ph=640, caps=[]),
        dict(h='Trick 5: <i>Wasser ins Futter.</i>', size=104, pose='wartet-napf', ph=540, caps=[]),
        dict(h='Trick 6: <i>Eiswürfel!</i>', size=116, pose='fig-mann-leckerli', ph=580, caps=[]),
        dict(h='Plötzlich viel Durst? <i>Zum Tierarzt.</i>', size=96, pose='nachdenken', ph=560, caps=[]),
        dict(h='Welchen Trick <i>probierst du?</i>', size=104, pose='fig-mann-daumen', ph=620, caps=[]),
    ],
    "hw-mundgeruch-teil1": [
        dict(h='Riecht dein Hund <i>aus dem Maul?</i>', size=104, pose='mg-riecht', ph=640, px=540, caps=[]),
        dict(h='Morgens, nach dem Fressen <i>oder immer?</i>', size=96, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Die ersten 3 Lebensmittel.</i>', size=100, pose='zeigend', ph=580, caps=[]),
        dict(h='Schuld sind <i>Bakterien.</i>', size=110, pose='mg-zaehne', ph=540, px=740, caps=[], infos=[('Im <b>Zahnbelag</b>', 60, 1000)]),
        dict(h='Oft schon <i>ab 3 Jahren.</i>', size=110, pose='zahnbuerste', ph=500, px=760, caps=[], infos=[('Die meisten Hunde haben <b>Zahnprobleme</b>', 60, 1000)]),
        dict(h='Lebensmittel 1: <i>Karotte.</i>', size=110, pose='mg-karotte', ph=520, caps=[]),
        dict(h='Roh & in <i>großen Stücken.</i>', size=104, pose='themen/karotte', ph=500, px=760, caps=[], infos=[('Reibt <b>Belag</b> ab', 60, 1000), ('Richtig <b>kauen</b>', 60, 1150)]),
        dict(h='Lebensmittel 2: <i>Apfel.</i>', size=110, pose='mg-apfel', ph=560, caps=[]),
        dict(h='Achtung: <i>Ohne Kerne!</i>', size=110, pose='themen/apfel', ph=440, px=760, caps=[], infos=[('❌ Kein <b>Kerngehäuse</b>', 60, 1000), ('❌ Keine <b>Kerne</b>', 60, 1150)]),
        dict(h='Lebensmittel 3: <i>Petersilie.</i>', size=110, pose='themen/petersilie', ph=480, px=760, caps=[], infos=[('Nur <b>wenig</b>', 60, 1000), ('Fein <b>gehackt</b>', 60, 1150)]),
        dict(h='Teil 2: <i>3 weitere Lebensmittel.</i>', size=96, pose='mg-kuscheln', ph=600, caps=[]),
    ],
    "hw-mundgeruch-teil2": [
        dict(h='3 Lebensmittel gegen <i>Mundgeruch.</i>', size=100, pose='mg-riecht', ph=640, px=540, caps=[]),
        dict(h='Teil 2: <i>Mit Warnzeichen am Ende.</i>', size=100, pose='zeigend', ph=580, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Lebensmittel 4: <i>Naturjoghurt.</i>', size=104, pose='mg-joghurt', ph=560, caps=[]),
        dict(h='Nur ohne <i>Zucker!</i>', size=116, pose='themen/joghurt', ph=300, px=760, caps=[], infos=[('❌ Kein <b>Zucker</b>', 60, 1000), ('❌ Kein <b>Xylit</b> – giftig!', 60, 1150)]),
        dict(h='Lebensmittel 5: <i>Gurke.</i>', size=110, pose='themen/gurke', ph=380, px=760, caps=[], infos=[('Fast nur <b>Wasser</b>', 60, 1000), ('Erfrischt das <b>Maul</b>', 60, 1150)]),
        dict(h='Lebensmittel 6: <i>Sellerie.</i>', size=110, pose='themen/sellerie', ph=480, px=760, caps=[], infos=[('Knackig & <b>leicht</b>', 60, 1000), ('In <b>kleinen Stücken</b>', 60, 1150)]),
        dict(h='Ersetzt kein <i>Zähneputzen!</i>', size=104, pose='zahnbuerste', ph=500, px=760, caps=[], infos=[('<b>Mehrmals</b> pro Woche', 60, 1000)]),
        dict(h='Stark? <i>Vielleicht Entzündung.</i>', size=96, pose='nachdenken', ph=560, caps=[]),
        dict(h='Süßlich oder Urin? <i>Zum Tierarzt.</i>', size=96, pose='themen/tierarzt-koffer', ph=420, caps=[]),
        dict(h='Wie oft putzt du <i>pro Woche?</i>', size=104, pose='mg-zaehne', ph=600, caps=[]),
    ],
    "hw-mentalfit-teil1": [
        dict(h='Kommt dein Hund <i>nie zur Ruhe?</i>', size=100, pose='af-verwirrt', ph=600, caps=[]),
        dict(h='Wie lange <i>Kopfarbeit</i> am Tag?', size=104, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Warum Kopfarbeit zählt.</i>', size=96, pose='zeigend', ph=580, caps=[]),
        dict(h='Schnüffeln, denken, <i>Aufgaben lösen.</i>', size=96, pose='schnueffelnd', ph=480, caps=[]),
        dict(h='Zeichen 1: <i>Unruhig.</i>', size=110, pose='rennend', ph=460, caps=[]),
        dict(h='Zeichen 2: <i>Zerkaut & buddelt.</i>', size=100, pose='buddeln', ph=480, caps=[]),
        dict(h='Zeichen 3: <i>Bellt viel.</i>', size=110, pose='bellend', ph=540, caps=[]),
        dict(h='Oft steckt <i>Langeweile</i> dahinter.', size=100, pose='gelangweilt', ph=320, caps=[]),
        dict(h='Kopfarbeit <i>macht müde.</i>', size=110, pose='af-becher', ph=440, px=760, caps=[], infos=[('15 Min. Suchen', 60, 1000), ('≈ langer <b>Spaziergang</b>', 60, 1150)]),
        dict(h='Zum Beispiel: <i>Futterball.</i>', size=104, pose='themen/futterball', ph=400, px=760, caps=[], infos=[('Futter selbst <b>herausholen</b>', 60, 1000)]),
        dict(h='Ausgelastet = <i>entspannt.</i>', size=104, pose='bl-decke', ph=480, caps=[]),
    ],
    "hw-mentalfit-teil2": [
        dict(h='5 Tipps: <i>Mental fit!</i>', size=110, pose='af-sitz', ph=620, caps=[]),
        dict(h='Teil 2: <i>Tipp 5 vergessen die meisten.</i>', size=92, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>Neue Wege.</i>', size=110, pose='af-gassi', ph=600, caps=[]),
        dict(h='Tipp 2: <i>Schnüffeln lassen.</i>', size=104, pose='schnueffelteppich-frisst', ph=480, caps=[]),
        dict(h='Tipp 3: <i>Neuer Trick.</i>', size=110, pose='af-pfote', ph=560, caps=[]),
        dict(h='Tipp 4: <i>Ratespiele.</i>', size=110, pose='af-faeuste', ph=580, caps=[]),
        dict(h='Tipp 5: <i>Ruhe & Schlaf.</i>', size=110, pose='schlafend', ph=380, caps=[]),
        dict(h='Lieber <i>oft und kurz.</i>', size=110, pose='themen/stoppuhr', ph=380, px=760, caps=[], infos=[('5–10 <b>Minuten</b> reichen', 60, 1000)]),
        dict(h='Welchen Tipp <i>probierst du?</i>', size=104, pose='fig-mann-daumen', ph=620, caps=[]),
    ],
    "hw-bellen-teil1": [
        dict(h='Dein Hund bellt <i>ständig?</i>', size=110, pose='bl-ohren', ph=620, caps=[]),
        dict(h='Tür, Gassi oder <i>allein?</i>', size=110, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Mit dem größten Fehler.</i>', size=96, pose='zeigend', ph=580, caps=[]),
        dict(h='Bellen ist <i>Hundesprache.</i>', size=110, pose='bellt-froh', ph=540, caps=[]),
        dict(h='Grund 1: <i>Wachsamkeit.</i>', size=110, pose='haustuer', ph=600, caps=[]),
        dict(h='Grund 2: <i>Langeweile.</i>', size=110, pose='gelangweilt', ph=320, caps=[]),
        dict(h='Grund 3: <i>Aufmerksamkeit.</i>', size=104, pose='bettelnd', ph=560, caps=[]),
        dict(h='Grund 4: <i>Angst.</i>', size=116, pose='gewitter', ph=380, caps=[]),
        dict(h='Der größte Fehler: <i>Schimpfen!</i>', size=100, pose='bl-schimpfen', ph=620, caps=[]),
        dict(h='Klingt wie <i>Mitbellen.</i>', size=110, pose='bl-schimpfen', ph=560, px=760, caps=[], infos=[('Bellen wird oft <b>lauter</b>', 60, 1000)]),
        dict(h='Teil 2: <i>So wird dein Hund ruhiger.</i>', size=96, pose='bl-ignorieren', ph=620, caps=[]),
        dict(h='Mehr Tipps: <i>Gratis-Guide!</i>', size=104, pose='bl-decke', ph=440, caps=[], guide='Kostenloser Guide gegen Bellen!'),
    ],
    "hw-bellen-teil2": [
        dict(h='5 Tipps: <i>Weniger Bellen!</i>', size=110, pose='bl-handzeichen', ph=560, caps=[]),
        dict(h='Teil 2: <i>Tipp 4 ist der wichtigste.</i>', size=96, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>Bleib ruhig.</i>', size=110, pose='emo-entspannt', ph=600, caps=[]),
        dict(h='Tipp 2: <i>Wegdrehen.</i>', size=110, pose='bl-ignorieren', ph=620, caps=[]),
        dict(h='Tipp 3: <i>Ruhe-Signal.</i>', size=110, pose='bl-handzeichen', ph=560, caps=[]),
        dict(h='Tipp 4: <i>Ruhe belohnen.</i>', size=110, pose='bl-leckerli', ph=560, caps=[]),
        dict(h='Tipp 5: <i>Auslastung.</i>', size=110, pose='bl-decke', ph=480, caps=[]),
        dict(h='Trotzdem viel Gebell? <i>Hundetrainer.</i>', size=100, pose='nachdenken', ph=560, caps=[]),
        dict(h='Was klappt <i>am besten?</i>', size=110, pose='bl-leckerli', ph=560, caps=[]),
        dict(h='Alle Tipps: <i>Gratis-Guide!</i>', size=104, pose='bl-decke', ph=440, caps=[], guide='Kostenloser Guide gegen Bellen!'),
    ],
    "hw-schnecken-teil1": [
        dict(h='Schnecken: <i>Gefahr für Hunde!</i>', size=104, pose='sn-entdeckt', ph=560, caps=[]),
        dict(h='Schon mal <i>Schnecke gefressen?</i>', size=104, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Was ist noch gefährlicher?</i>', size=96, pose='zeigend', ph=580, caps=[]),
        dict(h='Das Problem: <i>Lungenwurm.</i>', size=104, pose='lupe', ph=560, caps=[]),
        dict(h='Fressen oder lecken: <i>Ansteckung.</i>', size=96, pose='lefzen', ph=540, caps=[]),
        dict(h='Schon der <i>Schleim</i> reicht.', size=110, pose='sn-napf', ph=480, caps=[]),
        dict(h='Auch auf <i>Spielzeug.</i>', size=110, pose='sn-ball', ph=480, caps=[]),
        dict(h='Bis in <i>Herz und Lunge.</i>', size=110, pose='krank', ph=440, caps=[]),
        dict(h='Warnzeichen: <i>Husten & Atemnot.</i>', size=100, pose='sn-husten', ph=520, caps=[]),
        dict(h='Noch gefährlicher: <i>Schneckenkorn!</i>', size=96, pose='sn-korn', ph=500, caps=[]),
        dict(h='Teil 2: <i>So schützt du deinen Hund.</i>', size=96, pose='fig-frau-handy', ph=580, caps=[]),
    ],
    "hw-schnecken-teil2": [
        dict(h='So schützt du <i>deinen Hund.</i>', size=110, pose='sn-aufraeumen', ph=600, caps=[]),
        dict(h='Teil 2: <i>Tipp 5 ist der wichtigste.</i>', size=96, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>Napf rein.</i>', size=110, pose='sn-napf', ph=440, caps=[], px=740, infos=[('Nicht über <b>Nacht</b> draußen', 60, 1000)]),
        dict(h='Tipp 2: <i>Spielzeug rein.</i>', size=110, pose='sn-ball', ph=480, caps=[]),
        dict(h='Tipp 3: <i>Weg von Schnecken.</i>', size=104, pose='sn-entdeckt', ph=540, caps=[]),
        dict(h='Tipp 4: <i>Kein Schneckenkorn!</i>', size=104, pose='sn-korn', ph=500, caps=[]),
        dict(h='Tipp 5: <i>Frag den Tierarzt.</i>', size=104, pose='themen/tierarzt-koffer', ph=400, caps=[], px=760, infos=[('Nicht jede <b>Wurmkur</b> wirkt', 60, 1000)]),
        dict(h='Husten oder schlapp? <i>Zum Tierarzt.</i>', size=96, pose='sn-husten', ph=520, caps=[]),
        dict(h='Wie viele <i>Schnecken</i> im Garten?', size=104, pose='nachdenken', ph=560, caps=[]),
    ],
    "hw-rueckruf-teil1": [
        dict(h='Dein Hund <i>kommt nicht?</i>', size=116, pose='rr-eichhorn', ph=440, caps=[]),
        dict(h='Wie oft kommt <i>deiner sofort?</i>', size=104, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1 von 3: <i>Die 5 Fehler.</i>', size=100, pose='zeigend', ph=580, caps=[]),
        dict(h='Fehler 1: <i>Falscher Moment.</i>', size=104, pose='rr-eichhorn', ph=440, caps=[]),
        dict(h='Rufen? <i>Kann man ignorieren.</i>', size=100, pose='wegschauen', ph=520, caps=[]),
        dict(h='Fehler 2: <i>Hinterherrennen.</i>', size=104, pose='rr-hinterher', ph=520, caps=[]),
        dict(h='Fehler 3: <i>Komm, komm, komm …</i>', size=100, pose='verwirrt', ph=560, caps=[]),
        dict(h='Fehler 4: <i>Schimpfen.</i>', size=110, pose='rr-schimpfen', ph=560, caps=[]),
        dict(h='Zurückkommen <i>lohnt sich nicht.</i>', size=100, pose='traurig', ph=520, caps=[]),
        dict(h='Fehler 5: <i>Spaß vorbei.</i>', size=110, pose='leine', ph=560, caps=[]),
        dict(h='Teil 2: <i>Der richtige Aufbau.</i>', size=100, pose='rr-arme', ph=440, caps=[]),
    ],
    "hw-rueckruf-teil2": [
        dict(h='So kommt dein Hund <i>immer zurück.</i>', size=100, pose='rr-arme', ph=460, caps=[]),
        dict(h='Teil 2 von 3: <i>Schritt 3 ist das Geheimnis.</i>', size=90, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Schritt 1: <i>Neues Signal.</i>', size=110, pose='rr-pfeife', ph=520, caps=[]),
        dict(h='Schritt 2: <i>Drinnen starten.</i>', size=110, pose='rr-drinnen', ph=400, caps=[]),
        dict(h='Schritt 3: <i>Party!</i>', size=116, pose='rr-leckerli', ph=480, caps=[]),
        dict(h='Schritt 4: <i>Lange Leine.</i>', size=110, pose='rr-schleppleine', ph=560, caps=[]),
        dict(h='Schritt 5: <i>Weglaufen!</i>', size=110, pose='rr-weglaufen', ph=480, caps=[]),
        dict(h='Nicht jedes Mal <i>anleinen.</i>', size=104, pose='rr-rennen', ph=560, caps=[]),
        dict(h='Welchen Schritt <i>übst du?</i>', size=104, pose='fig-mann-daumen', ph=620, caps=[]),
    ],
    "hw-rueckruf-teil3": [
        dict(h='3 Übungen: <i>Starker Rückruf.</i>', size=104, pose='rr-rennen', ph=560, caps=[]),
        dict(h='Teil 3 von 3: <i>Übung 3 kennt kaum wer.</i>', size=90, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=110, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Übung 1: <i>Das Ball-Spiel.</i>', size=110, pose='rr-ball', ph=440, caps=[]),
        dict(h='Übung 2: <i>Hin und her.</i>', size=110, pose='rr-arme', ph=440, caps=[]),
        dict(h='Übung 3: <i>Das Anleinen-Spiel.</i>', size=100, pose='rr-anleinen', ph=520, caps=[]),
        dict(h='Leine = <i>nicht das Ende vom Spaß.</i>', size=96, pose='freudig', ph=520, caps=[]),
        dict(h='Jeden Tag <i>ein paar Minuten.</i>', size=104, pose='themen/stoppuhr', ph=380, caps=[]),
        dict(h='Kommt nicht? <i>Ruhig bleiben.</i>', size=104, pose='emo-entspannt', ph=560, caps=[]),
        dict(h='Welche Übung <i>probierst du?</i>', size=104, pose='rr-leckerli', ph=460, caps=[]),
    ],
    "hw-spielen-teil1": [
        dict(h='Spielen ist <i>kein Luxus!</i>', size=100, pose='sp2-toben', ph=460, caps=[]),
        dict(h='Wie oft spielst <i>du mit deinem Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Warum Spielen so wichtig ist</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Gassi ja, <i>Spielen kaum</i>', size=100, pose='sp-handy', ph=460, caps=[]),
        dict(h='Spielen = <i>gemeinsam erleben</i>', size=100, pose='sp-tauziehen', ph=500, caps=[]),
        dict(h='Grund 1: <i>Weniger Stress</i>', size=100, pose='sp2-toben', ph=460, caps=[]),
        dict(h='Danach: <i>tiefer Schlaf</i>', size=100, pose='sp2-zudecken', ph=480, caps=[]),
        dict(h='Grund 2: <i>Kopf fit</i>', size=100, pose='sp2-becher', ph=520, caps=[]),
        dict(h='Kopfarbeit <i>macht müde</i>', size=100, pose='sp-verstecken', ph=440, caps=[]),
        dict(h='Grund 3: <i>Fitter Körper</i>', size=100, pose='sp-frisbee', ph=540, caps=[]),
        dict(h='Vorher <i>aufwärmen</i>', size=100, pose='sp2-joggen', ph=600, caps=[]),
        dict(h='Grund 4: <i>Weniger Unsinn</i>', size=100, pose='sp2-kissen', ph=560, caps=[]),
        dict(h='Ein <i>gutes Ventil</i>', size=100, pose='sp-aufforderung', ph=520, caps=[]),
        dict(h='Das Wichtigste: <i>Bindung</i>', size=100, pose='sp2-stirn', ph=560, caps=[]),
        dict(h='Mit dir ist es <i>am schönsten</i>', size=100, pose='sp-zu-dritt', ph=480, caps=[]),
        dict(h='Teil 2: <i>Die 5 besten Spiele</i>', size=100, pose='sp3-huepfen', ph=560, caps=[]),
    ],
    "hw-spielen-teil2": [
        dict(h='5 Spiele, <i>die jeder Hund liebt</i>', size=100, pose='sp2-toben', ph=460, caps=[]),
        dict(h='Teil 2: <i>Spiel 5 ist das einfachste</i>', size=100, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Spiel 1: <i>Tauziehen</i>', size=100, pose='sp-tauziehen', ph=500, caps=[]),
        dict(h='Klare Regeln: <i>Aus!</i>', size=100, pose='sp3-aus', ph=480, caps=[]),
        dict(h='Ruhig mal <i>gewinnen lassen</i>', size=100, pose='tauziehen', ph=400, caps=[]),
        dict(h='Spiel 2: <i>Verstecken</i>', size=100, pose='sp3-tuer', ph=560, caps=[]),
        dict(h='Trainiert <i>Nase & Rückruf</i>', size=100, pose='sp-verstecken', ph=440, caps=[]),
        dict(h='Spiel 3: <i>Frisbee & Ball</i>', size=100, pose='sp-frisbee', ph=540, caps=[]),
        dict(h='Lieber mit <i>Pausen</i>', size=100, pose='sp3-pause', ph=440, caps=[]),
        dict(h='Spiel 4: <i>Leckerli suchen</i>', size=100, pose='sp3-kissen', ph=500, caps=[]),
        dict(h='Perfekt für <i>Regentage</i>', size=100, pose='schnueffelnd', ph=480, caps=[]),
        dict(h='Spiel 5: <i>Einfach mitmachen</i>', size=100, pose='sp-aufforderung', ph=520, caps=[]),
        dict(h='Hüpfen <i>reicht schon</i>', size=100, pose='sp3-huepfen', ph=560, caps=[]),
        dict(h='10–15 Minuten <i>am Tag</i>', size=100, pose='sp3-uhr', ph=600, caps=[]),
        dict(h='Welches Spiel <i>liebt dein Hund?</i>', size=100, pose='sp2-stirn', ph=560, caps=[]),
    ],
    "hw-pflege-teil1": [
        dict(h='Dein Hund verdient <i>die beste Pflege</i>', size=100, pose='pf-buersten', ph=500, caps=[]),
        dict(h='Wie oft <i>bürstest du?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Teil 1: <i>Fell, Pfoten, Krallen</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Mehr als <i>schönes Aussehen</i>', size=100, pose='pf2-ohr', ph=560, caps=[]),
        dict(h='Hilft auch <i>beim Tierarzt</i>', size=100, pose='pf2-leckerli', ph=560, caps=[]),
        dict(h='Schritt 1: <i>das Fell</i>', size=100, pose='pf2-buersten', ph=560, caps=[]),
        dict(h='In <i>Wuchsrichtung</i> bürsten', size=100, pose='pf-buersten', ph=500, caps=[]),
        dict(h='Langes Fell: <i>mehrmals pro Woche</i>', size=100, pose='kratzend', ph=440, caps=[], px=760, infos=[('Knoten hinter den <b>Ohren</b>', 60, 1000), ('… und an den <b>Beinen</b>', 60, 1150)]),
        dict(h='Schritt 2: <i>die Pfoten</i>', size=100, pose='pf-pfote', ph=500, caps=[]),
        dict(h='Lange Haare? <i>Rutschgefahr</i>', size=100, pose='pfote-oben', ph=520, caps=[]),
        dict(h='Winter: <i>Pfotenbalsam</i>', size=100, pose='schnee', ph=440, caps=[]),
        dict(h='Pfoten <i>abspülen</i>', size=100, pose='pf2-waschen', ph=520, caps=[]),
        dict(h='Schritt 3: <i>die Krallen</i>', size=100, pose='pf2-krallen', ph=540, caps=[]),
        dict(h='Nur die <i>Spitze</i> kürzen', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[], px=760, infos=[('In der Kralle: <b>Blutgefäße</b>', 60, 1000)]),
        dict(h='Das vergessen die meisten: <i>Zecken!</i>', size=100, pose='pf-zecken', ph=520, caps=[]),
        dict(h='Je früher, <i>desto besser</i>', size=100, pose='lupe', ph=480, caps=[], px=760, infos=[('Kopf & <b>Ohren</b>', 60, 1000), ('Hals & <b>Beine</b>', 60, 1150)]),
        dict(h='Teil 2: <i>Ohren, Zähne, Baden</i>', size=100, pose='pf2-trocknen', ph=540, caps=[]),
    ],
    "hw-pflege-teil2": [
        dict(h="Ohren, Zähne, Fell: <i>So geht's richtig</i>", size=100, pose='pf-ohr', ph=540, caps=[]),
        dict(h='Teil 2: <i>Tipp 4 überrascht viele</i>', size=100, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>die Ohren</i>', size=100, pose='pf2-ohr', ph=560, caps=[]),
        dict(h='Rot oder Geruch? <i>Zum Tierarzt</i>', size=100, pose='schuetteln', ph=480, caps=[]),
        dict(h='Nur <i>außen</i> reinigen', size=100, pose='pf-ohr', ph=540, caps=[]),
        dict(h='Niemals <i>Wattestäbchen!</i>', size=100, pose='nachdenken', ph=500, caps=[], px=760, infos=[('❌ Schmutz rutscht <b>tiefer</b>', 60, 1000), ('❌ Ohr kann <b>verletzt</b> werden', 60, 1150)]),
        dict(h='Tipp 2: <i>die Zähne</i>', size=100, pose='pf-zaehne', ph=540, caps=[]),
        dict(h='Langsam <i>gewöhnen</i>', size=100, pose='pf2-leckerli', ph=500, caps=[], px=760, infos=[('1. Lefzen <b>anheben</b>', 60, 950), ('2. Mit dem <b>Finger</b>', 60, 1100), ('3. Mit der <b>Bürste</b>', 60, 1250)]),
        dict(h='Keine Zahnpasta <i>für Menschen!</i>', size=100, pose='zahnbuerste', ph=500, caps=[], px=760, infos=[('❌ <b>Xylit</b> ist giftig', 60, 1000)]),
        dict(h='Schmeckt <i>nach Fleisch</i>', size=100, pose='lefzen', ph=520, caps=[]),
        dict(h='Tipp 3: <i>Baden</i>', size=100, pose='pf-baden', ph=540, caps=[]),
        dict(h='Nur mit <i>Hundeshampoo</i>', size=100, pose='badewanne', ph=380, caps=[], px=760, infos=[('✅ <b>Lauwarmes</b> Wasser', 60, 1000), ('✅ Mildes <b>Hundeshampoo</b>', 60, 1150)]),
        dict(h='Tipp 4: <i>Nicht zu oft baden</i>', size=100, pose='pf2-trocknen', ph=540, caps=[]),
        dict(h='Meist reicht <i>Bürsten</i>', size=100, pose='pf2-buersten', ph=560, caps=[]),
        dict(h='Welche Pflege <i>mag dein Hund?</i>', size=100, pose='pf-pfote', ph=500, caps=[]),
    ],
    "hw-hoeren-teil1": [
        dict(h='Dein Hund hört <i>mehr als du denkst</i>', size=100, pose='hr-ohren', ph=560, caps=[]),
        dict(h='Teil 1: <i>So gut hören Hunde</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Menschen: <i>bis 20.000 Hertz</i>', size=100, pose='nachdenken', ph=540, caps=[]),
        dict(h='Hunde: <i>bis 45.000 Hertz</i>', size=100, pose='rr-pfeife', ph=520, caps=[]),
        dict(h='Etwa <i>4× weiter</i> als du', size=100, pose='aufmerksam', ph=540, caps=[]),
        dict(h='Ohren wie <i>Antennen</i>', size=100, pose='hr-drehen', ph=580, caps=[]),
        dict(h='Woher kommt <i>das Geräusch?</i>', size=100, pose='ueberrascht', ph=540, caps=[]),
        dict(h='Merkt dein Hund, <i>wenn du kommst?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Dein Auto? <i>Längst erkannt!</i>', size=100, pose='hr-fenster', ph=520, caps=[]),
        dict(h='Hört <i>sogar im Schlaf</i>', size=100, pose='hr-schlaf', ph=420, caps=[]),
        dict(h='Welpen: <i>taub geboren</i>', size=100, pose='welpe-schlaeft', ph=420, caps=[]),
        dict(h='Im Alter: <i>Handzeichen</i>', size=100, pose='hr-handzeichen', ph=600, caps=[]),
        dict(h='Teil 2: <i>Schutz vor Lärm</i>', size=100, pose='hr-fluestern', ph=540, caps=[]),
    ],
    "hw-hoeren-teil2": [
        dict(h='Für Hunde <i>oft viel zu laut</i>', size=100, pose='hr-musik', ph=540, caps=[]),
        dict(h='Teil 2: <i>Tipp 5 für Silvester</i>', size=100, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>Leise sprechen</i>', size=100, pose='hr-fluestern', ph=540, caps=[]),
        dict(h='Ruhige Stimme = <i>alles gut</i>', size=100, pose='emo-entspannt', ph=560, caps=[]),
        dict(h='Tipp 2: <i>Musik leiser</i>', size=100, pose='hr-musik', ph=540, caps=[]),
        dict(h='Zeichen für <i>zu laut</i>', size=100, pose='traurig', ph=500, caps=[], px=760, infos=[('Ohren <b>angelegt</b>', 60, 950), ('Starkes <b>Hecheln</b>', 60, 1100), ('Will <b>weg</b>', 60, 1250)]),
        dict(h='Tipp 3: <i>Ruhiger Platz</i>', size=100, pose='korb', ph=400, caps=[]),
        dict(h='Wovor hat dein Hund <i>Angst?</i>', size=100, pose='gewitter', ph=380, caps=[]),
        dict(h='Tipp 4: <i>Ruhige Musik</i>', size=100, pose='hr-radio', ph=480, caps=[]),
        dict(h='Tipp 5: <i>Silvester vorbereiten</i>', size=100, pose='hr-feuerwerk', ph=520, caps=[]),
        dict(h='Verstecken ist <i>okay</i>', size=100, pose='geduckt', ph=440, caps=[]),
        dict(h='Rücksicht = <i>Sicherheit</i>', size=100, pose='hr-ohren', ph=560, caps=[]),
    ],
    "hw-chia-teil1": [
        dict(h='Chiasamen: <i>klein, aber stark</i>', size=100, pose='ch-schale', ph=340, caps=[]),
        dict(h='Teil 1: <i>Warum Chia gut ist</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Winzig, aber <i>voller Nährstoffe</i>', size=100, pose='ch-schale', ph=300, caps=[], px=760, infos=[('Eiweiß & <b>Fett</b>', 60, 1000), ('<b>Ballaststoffe</b>', 60, 1150), ('Calcium & <b>Magnesium</b>', 60, 1300)]),
        dict(h='Vorteil 1: <i>Glänzendes Fell</i>', size=100, pose='ch-fell', ph=560, caps=[]),
        dict(h='Gute Ergänzung, <i>kein Wundermittel</i>', size=100, pose='nachdenken', ph=540, caps=[]),
        dict(h='Vorteil 2: <i>Gute Verdauung</i>', size=100, pose='fressend', ph=480, caps=[]),
        dict(h='Vorteil 3: <i>Macht satt</i>', size=100, pose='ch-glas', ph=480, caps=[]),
        dict(h='Schon mal <i>Chiasamen</i> gegeben?', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Vorteil 4: <i>Starke Abwehr</i>', size=100, pose='ch-laufen', ph=560, caps=[]),
        dict(h='Der häufigste Fehler: <i>trocken geben!</i>', size=100, pose='ch-bauchweh', ph=480, caps=[]),
        dict(h="Teil 2: <i>So geht's richtig</i>", size=100, pose='ch-einweichen', ph=540, caps=[]),
    ],
    "hw-chia-teil2": [
        dict(h="Chiasamen: <i>So geht's richtig</i>", size=100, pose='ch-streuen', ph=540, caps=[]),
        dict(h='Teil 2: <i>Tipp 3 ist der wichtigste</i>', size=100, pose='zeigend', ph=540, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Tipp 1: <i>Immer einweichen</i>', size=100, pose='ch-einweichen', ph=480, caps=[], px=760, infos=[('1 Teil <b>Chia</b>', 60, 950), ('10 Teile <b>Wasser</b>', 60, 1100), ('20 Min. <b>warten</b>', 60, 1250)]),
        dict(h='Gel <i>unters Futter</i>', size=100, pose='ch-glas', ph=480, caps=[]),
        dict(h='Tipp 2: <i>Die richtige Menge</i>', size=100, pose='ch-loeffel', ph=520, caps=[], px=760, infos=[('¼ TL pro <b>5 kg</b>', 60, 1000)]),
        dict(h='20 kg = <i>1 Teelöffel</i>', size=100, pose='waage', ph=480, caps=[]),
        dict(h='Wie viel wiegt <i>dein Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Tipp 3: <i>Langsam anfangen</i>', size=100, pose='ch-streuen', ph=540, caps=[]),
        dict(h='Zu viel? <i>Bauchweh!</i>', size=100, pose='ch-bauchweh', ph=480, caps=[]),
        dict(h='Tipp 4: <i>Genug Wasser</i>', size=100, pose='ch-trinken', ph=500, caps=[]),
        dict(h='Tipp 5: <i>Tierarzt fragen</i>', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[]),
        dict(h='Natürlich <i>gut für deinen Hund</i>', size=100, pose='ch-fell', ph=560, caps=[]),
    ],
    "hw-sprudel": [
        dict(h='Sprudelwasser: <i>gesund oder gefährlich?</i>', size=100, pose='sw-schnuppern', ph=480, caps=[]),
        dict(h='Am Ende: <i>das gefährliche Getränk</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Nicht <i>giftig</i>', size=100, pose='sw-glas', ph=440, caps=[]),
        dict(h='Ein paar Schlucke? <i>Keine Panik</i>', size=100, pose='sw-blasen', ph=600, caps=[]),
        dict(h='Aber: <i>Gas im Magen</i>', size=100, pose='sw-blaeh', ph=440, caps=[]),
        dict(h='Blähungen & <i>Aufstoßen</i>', size=100, pose='aufgeblaeht', ph=520, caps=[]),
        dict(h='Große Hunde: <i>Magendrehung!</i>', size=100, pose='themen/schaeferhund', ph=520, caps=[]),
        dict(h='Was trinkt <i>dein Hund am liebsten?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Warnzeichen: <i>sofort zum Tierarzt</i>', size=100, pose='wuergt', ph=460, caps=[], px=760, infos=[('Bauch <b>dick & hart</b>', 60, 950), ('Würgt <b>ohne Erbrechen</b>', 60, 1100), ('Sehr <b>unruhig</b>', 60, 1250)]),
        dict(h='Kribbeln? <i>Trinkt weniger</i>', size=100, pose='sw-schnuppern', ph=480, caps=[]),
        dict(h='Gefährlich: <i>Limo & Xylit!</i>', size=100, pose='sw-limo', ph=540, caps=[]),
        dict(h='Am besten: <i>stilles Wasser</i>', size=100, pose='sw-still', ph=500, caps=[]),
        dict(h='Fazit: <i>lieber still</i>', size=100, pose='trinkend', ph=480, caps=[]),
    ],
    "hw-rassen": [
        dict(h='5 Rassen, die <i>kaum haaren</i>', size=100, pose='ra-fusselrolle', ph=560, caps=[]),
        dict(h='Am Ende: <i>die Wahrheit über Allergien</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Schuld ist <i>die Unterwolle</i>', size=100, pose='pf2-buersten', ph=520, caps=[]),
        dict(h='Rasse 1: <i>Pudel</i>', size=100, pose='ra-pudel', ph=520, caps=[]),
        dict(h='Schlau & <i>pflegeintensiv</i>', size=100, pose='ra-pudel', ph=480, caps=[], px=760, infos=[('Alle 6–8 Wochen <b>Friseur</b>', 60, 1000)]),
        dict(h='Rasse 2: <i>Bichon Frisé</i>', size=100, pose='ra-bichon', ph=480, caps=[]),
        dict(h='Rasse 3: <i>Malteser</i>', size=100, pose='ra-malteser', ph=480, caps=[]),
        dict(h='Wie viele Haare <i>auf deinem Sofa?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Rasse 4: <i>Zwergschnauzer</i>', size=100, pose='ra-schnauzer', ph=480, caps=[]),
        dict(h='Rasse 5: <i>Yorkshire Terrier</i>', size=100, pose='ra-yorkie', ph=520, caps=[]),
        dict(h='Auch: <i>Havaneser & Co.</i>', size=100, pose='nachdenken', ph=540, caps=[], px=760, infos=[('<b>Havaneser</b>', 60, 950), ('<b>Shih Tzu</b>', 60, 1100), ('<b>Lagotto</b> Romagnolo', 60, 1250)]),
        dict(h='Kein Hund ist <i>100 % allergiefrei</i>', size=100, pose='lupe', ph=500, caps=[]),
        dict(h='Vorher <i>testen!</i>', size=100, pose='ra-bichon', ph=480, caps=[]),
        dict(h='Aussie? <i>Fusselrolle!</i>', size=100, pose='ra-fusselrolle', ph=560, caps=[]),
    ],
    "hw-nuesse": [
        dict(h='Nüsse für Hunde: <i>gut oder gefährlich?</i>', size=100, pose='nu-tisch', ph=500, caps=[]),
        dict(h='Am Ende: <i>diese Nuss ist okay</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Nüsse sind <i>sehr fettig</i>', size=100, pose='ch-bauchweh', ph=480, caps=[]),
        dict(h='Gefahr: <i>Verschlucken</i>', size=100, pose='wuergt', ph=480, caps=[]),
        dict(h='Tabu: <i>Macadamia!</i>', size=100, pose='nu-macadamia', ph=340, caps=[]),
        dict(h='Zittern? <i>Sofort zum Tierarzt</i>', size=100, pose='nu-zittern', ph=520, caps=[]),
        dict(h='Hast du das <i>gewusst?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Gefährlich: <i>Walnüsse</i>', size=100, pose='nu-walnuss', ph=380, caps=[]),
        dict(h='Auch nicht: <i>Bittermandeln & Co.</i>', size=100, pose='stopp', ph=520, caps=[], px=760, infos=[('❌ <b>Bittermandeln</b>', 60, 950), ('❌ <b>Pekannüsse</b>', 60, 1100), ('❌ <b>Pistazien</b>', 60, 1250)]),
        dict(h='Nie <i>gesalzen oder schokoliert</i>', size=100, pose='themen/warnung', ph=360, caps=[]),
        dict(h='Okay: <i>Erdnüsse</i>', size=100, pose='nu-erdnuss', ph=340, caps=[], px=760, infos=[('✅ <b>Ungesalzen</b>', 60, 1000), ('✅ <b>Ohne Schale</b>', 60, 1150)]),
        dict(h='Erdnussbutter: <i>ohne Xylit!</i>', size=100, pose='nu-erdnussbutter', ph=540, caps=[]),
        dict(h='Fazit: <i>nur als Ausnahme</i>', size=100, pose='freudig', ph=520, caps=[]),
    ],
    "hw-gelenke": [
        dict(h='Starke Gelenke: <i>6 Übungen</i>', size=100, pose='gl-stangen', ph=520, caps=[]),
        dict(h='Am Ende: <i>der größte Fehler</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Muskeln = <i>Schutz für Gelenke</i>', size=100, pose='rennend', ph=440, caps=[]),
        dict(h='Übung 1: <i>Stangen laufen</i>', size=100, pose='gl-stangen', ph=520, caps=[]),
        dict(h='Übung 2: <i>Balance</i>', size=100, pose='gl-kissen', ph=520, caps=[]),
        dict(h='Übung 3: <i>Rückwärtsgehen</i>', size=100, pose='gl-rueckwaerts', ph=520, caps=[]),
        dict(h='Wie alt ist <i>dein Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Übung 4: <i>Sitz & Steh</i>', size=100, pose='gl-sitzsteh', ph=540, caps=[]),
        dict(h='Übung 5: <i>Schwimmen</i>', size=100, pose='gl-schwimmen', ph=440, caps=[]),
        dict(h='Übung 6: <i>Bergauf gehen</i>', size=100, pose='gl-bergauf', ph=480, caps=[]),
        dict(h='Fehler: <i>zu viel auf einmal</i>', size=100, pose='themen/stoppuhr', ph=380, caps=[], px=760, infos=[('✅ Täglich <b>5–10 Min.</b>', 60, 1000), ('✅ Vorher <b>aufwärmen</b>', 60, 1150)]),
        dict(h='Gewicht <i>im Blick behalten</i>', size=100, pose='waage', ph=480, caps=[]),
    ],
    "hw-kratzen": [
        dict(h='Dein Hund <i>kratzt sich ständig?</i>', size=100, pose='kr-ohr', ph=520, caps=[]),
        dict(h='Grund 6 <i>übersehen fast alle</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schick das Video <i>weiter!</i>', size=100, pose='fig-paar-lacht', ph=620, caps=[]),
        dict(h='Wann ist es <i>zu viel?</i>', size=100, pose='kratzend', ph=460, caps=[]),
        dict(h='Grund 1: <i>Flöhe</i>', size=100, pose='kr-kamm', ph=520, caps=[]),
        dict(h='Grund 2: <i>Milben</i>', size=100, pose='schuetteln', ph=480, caps=[]),
        dict(h='Grund 3: <i>Futter-Allergie</i>', size=100, pose='kr-pfote', ph=400, caps=[]),
        dict(h='Grund 4: <i>Umwelt-Allergie</i>', size=100, pose='kr-schubbern', ph=400, caps=[]),
        dict(h='Wo kratzt sich <i>dein Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Grund 5: <i>Entzündete Haut</i>', size=100, pose='kr-rot', ph=480, caps=[]),
        dict(h='Grund 6: <i>Heizungsluft</i>', size=100, pose='kr-befeuchter', ph=480, caps=[]),
        dict(h='Grund 7: <i>Langeweile & Stress</i>', size=100, pose='gelangweilt', ph=320, caps=[]),
        dict(h='Länger? <i>Zum Tierarzt</i>', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[]),
    ],
    "hw-schmerzen": [
        dict(h='Schmerzen erkennen: <i>wann dein Hund leidet</i>', size=100, pose='sm-stuhl', ph=480, caps=[]),
        dict(h='Das letzte Zeichen <i>übersehen fast alle</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Warum Hunde <i>Schmerzen verstecken</i>', size=100, pose='nachdenken', ph=540, caps=[]),
        dict(h='Zeichen 1: <i>Rückzug</i>', size=100, pose='sm-stuhl', ph=480, caps=[]),
        dict(h='Zeichen 2: <i>Humpeln & steifer Gang</i>', size=100, pose='sm-humpeln', ph=540, caps=[]),
        dict(h='Zeichen 3: <i>Gebetshaltung</i>', size=100, pose='sm-gebet', ph=440, caps=[]),
        dict(h='Zeichen 4: <i>Ständiges Lecken</i>', size=100, pose='sm-lecken', ph=380, caps=[]),
        dict(h='Woran merkst <i>du es bei deinem Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Zeichen 5: <i>Will nicht angefasst werden</i>', size=100, pose='sm-abwehr', ph=520, caps=[]),
        dict(h='Zeichen 6: <i>Hecheln ohne Grund</i>', size=100, pose='sm-hecheln', ph=460, caps=[]),
        dict(h='Das übersehen alle: <i>das Gesicht</i>', size=100, pose='sm-gebet', ph=440, caps=[], px=760, infos=[('Augen <b>zusammengekniffen</b>', 60, 950), ('Ohren <b>angelegt</b>', 60, 1100), ('Stirn <b>angespannt</b>', 60, 1250)]),
        dict(h='Niemals <i>Menschen-Schmerzmittel!</i>', size=100, pose='themen/warnung', ph=360, caps=[]),
        dict(h='Mehrere Zeichen? <i>Zum Tierarzt</i>', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[]),
    ],
    "hw-magendrehung": [
        dict(h='Magendrehung: <i>Ursache & Symptome</i>', size=100, pose='md-bauch', ph=520, caps=[]),
        dict(h='Am Ende: <i>So senkst du das Risiko</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Der Magen <i>dreht sich</i>', size=100, pose='themen/magen-verdreht', ph=440, caps=[]),
        dict(h='Ein <i>Notfall!</i>', size=100, pose='themen/warnung', ph=360, caps=[]),
        dict(h='Gefährdet: <i>große Hunde</i>', size=100, pose='themen/dogge', ph=520, caps=[]),
        dict(h='Ursache 1: <i>Schlingen</i>', size=100, pose='md-schlingen', ph=440, caps=[]),
        dict(h='Ursache 2: <i>Toben nach dem Fressen</i>', size=100, pose='md-toben', ph=440, caps=[]),
        dict(h='Wie lange wartest du <i>nach dem Fressen?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Symptom 1: <i>Bauch dick & hart</i>', size=100, pose='md-bauch', ph=520, caps=[]),
        dict(h='Symptom 2: <i>Würgen ohne Erbrechen</i>', size=100, pose='wuergt', ph=460, caps=[]),
        dict(h='Symptom 3: <i>Große Unruhe</i>', size=100, pose='md-unruhig', ph=500, caps=[]),
        dict(h='Jede Minute zählt: <i>sofort los!</i>', size=100, pose='md-telefon', ph=500, caps=[]),
        dict(h='Kleine Portionen & <i>Anti-Schling-Napf</i>', size=100, pose='themen/antischling-napf', ph=340, caps=[]),
        dict(h='Danach: <i>1–2 Stunden Ruhe</i>', size=100, pose='md-ruhe', ph=500, caps=[]),
    ],
    "hw-name-teil1": [
        dict(h='Warum dein Hund <i>nicht auf den Namen hört</i>', size=100, pose='nm-schnueffeln', ph=500, caps=[]),
        dict(h='Teil 1: <i>Die 6 Gründe</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Der Name ist <i>ein Signal</i>', size=100, pose='nachdenken', ph=540, caps=[]),
        dict(h='Grund 1: <i>Alles ist spannender</i>', size=100, pose='nm-schnueffeln', ph=500, caps=[]),
        dict(h='Grund 2: <i>Name = Ärger</i>', size=100, pose='nm-schimpfen', ph=520, caps=[]),
        dict(h='Grund 3: <i>Ständig nebenbei</i>', size=100, pose='nm-sofa', ph=480, caps=[]),
        dict(h='Wie oft rufst du <i>einfach so?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Grund 4: <i>Zu viele Spitznamen</i>', size=100, pose='nm-verwirrt', ph=520, caps=[]),
        dict(h='Grund 5: <i>Zu früh zu viel Ablenkung</i>', size=100, pose='nm-vogel', ph=480, caps=[]),
        dict(h='Grund 6: <i>Schlechteres Gehör</i>', size=100, pose='nm-schlaf', ph=440, caps=[]),
        dict(h='Der größte Fehler: <i>immer wieder rufen</i>', size=100, pose='rr-schimpfen', ph=520, caps=[]),
        dict(h='Teil 2: <i>So hört dein Hund wieder</i>', size=100, pose='nm-rennt', ph=460, caps=[]),
    ],
    "hw-name-teil2": [
        dict(h='Name wird <i>zum Lieblingswort</i>', size=100, pose='nm-rennt', ph=460, caps=[]),
        dict(h='Teil 2: <i>Schritt 4 ist entscheidend</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Schritt 1: <i>Drinnen starten</i>', size=100, pose='nm-leckerli', ph=500, caps=[]),
        dict(h='Schritt 2: <i>Den Blick belohnen</i>', size=100, pose='nm-blick', ph=520, caps=[]),
        dict(h='Schritt 3: <i>Name = nur Gutes</i>', size=100, pose='nm-lob', ph=500, caps=[]),
        dict(h='Welcher Schritt <i>ist deiner?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Schritt 4: <i>Ablenkung langsam steigern</i>', size=100, pose='nm-ball', ph=500, caps=[]),
        dict(h='Schritt 5: <i>Mach dich spannend</i>', size=100, pose='nm-rennt', ph=460, caps=[]),
        dict(h='Schritt 6: <i>Kurz & oft</i>', size=100, pose='nm-uhr', ph=520, caps=[], px=760, infos=[('✅ 5× am Tag <b>1 Minute</b>', 60, 1000), ('✅ Mit <b>Erfolg</b> aufhören', 60, 1150)]),
        dict(h='Nur <i>einmal rufen</i>', size=100, pose='nm-verwirrt', ph=520, caps=[]),
        dict(h='Nach wenigen Tagen: <i>sofort Blickkontakt</i>', size=100, pose='nm-blick', ph=520, caps=[]),
    ],
    "hw-wuermer": [
        dict(h='Anzeichen, dass dein Hund <i>Würmer hat</i>', size=100, pose='wu-rutschen', ph=480, caps=[]),
        dict(h='Am Ende: <i>Wurmkur reicht nicht immer</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Würmer sind <i>sehr häufig</i>', size=100, pose='schnueffelnd', ph=480, caps=[]),
        dict(h='Zeichen 1: <i>Schlittenfahren</i>', size=100, pose='wu-rutschen', ph=480, caps=[]),
        dict(h='Zeichen 2: <i>Stumpfes Fell</i>', size=100, pose='wu-fell', ph=540, caps=[]),
        dict(h='Zeichen 3: <i>Dicker Bauch</i>', size=100, pose='wu-welpe', ph=500, caps=[]),
        dict(h='Zeichen 4: <i>Heißhunger, trotzdem dünn</i>', size=100, pose='wu-gierig', ph=500, caps=[]),
        dict(h='Wann zuletzt <i>Wurmkur oder Test?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Auch: <i>Durchfall & Reiskörner im Kot</i>', size=100, pose='krank', ph=220, caps=[], px=770, infos=[('<b>Durchfall</b> & Erbrechen', 60, 950), ('<b>Blähungen</b>', 60, 1100), ('Weiße <b>Reiskörner</b> im Kot', 60, 1250)]),
        dict(h='Oft <i>ganz ohne Zeichen</i>', size=100, pose='nachdenken', ph=540, caps=[]),
        dict(h='Wurmkur: <i>kein Dauerschutz</i>', size=100, pose='wu-tablette', ph=520, caps=[]),
        dict(h='Kotprobe: <i>3 Tage sammeln</i>', size=100, pose='wu-probe', ph=520, caps=[]),
        dict(h='Wie oft? <i>Frag den Tierarzt</i>', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[]),
    ],
    "hw-omega": [
        dict(h='Omega 3 für <i>glänzendes Fell</i>', size=100, pose='om-glanz', ph=560, caps=[]),
        dict(h='Am Ende: <i>der häufigste Fehler</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Muss <i>übers Futter</i> kommen', size=100, pose='fressend', ph=480, caps=[]),
        dict(h='Wirkung 1: <i>Glänzendes Fell</i>', size=100, pose='om-glanz', ph=560, caps=[]),
        dict(h='Wirkung 2: <i>Weniger Juckreiz</i>', size=100, pose='om-schuppen', ph=520, caps=[]),
        dict(h='Wirkung 3: <i>Gelenke & Herz</i>', size=100, pose='senior-geht', ph=440, caps=[]),
        dict(h='Gibst du schon <i>Omega 3?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Beste Quelle: <i>Fisch & Fischöl</i>', size=100, pose='om-lachs', ph=380, caps=[]),
        dict(h='Einfach <i>übers Futter</i>', size=100, pose='om-pipette', ph=520, caps=[]),
        dict(h='Leinöl? <i>Nur zweite Wahl</i>', size=100, pose='om-lachsgeben', ph=540, caps=[]),
        dict(h='Fehler: <i>zu viel auf einmal</i>', size=100, pose='om-loeffel', ph=520, caps=[]),
        dict(h='Geduld: <i>6 bis 8 Wochen</i>', size=100, pose='om-glanz', ph=560, caps=[]),
    ],
    "hw-schuetteln": [
        dict(h='Dein Hund <i>schüttelt sich ständig?</i>', size=100, pose='st-kopf', ph=500, caps=[]),
        dict(h='Am Ende: <i>wann zum Tierarzt</i>', size=100, pose='zeigend', ph=560, caps=[]),
        dict(h='Grund 1: <i>Nässe</i>', size=100, pose='st-nass', ph=500, caps=[]),
        dict(h='Grund 2: <i>Nach dem Aufwachen</i>', size=100, pose='st-aufwachen', ph=400, caps=[]),
        dict(h='Grund 3: <i>Stress abschütteln</i>', size=100, pose='st-umarmung', ph=480, caps=[]),
        dict(h='Wann schüttelt sich <i>dein Hund?</i>', size=100, pose='fig-frau-denkt', ph=620, caps=[]),
        dict(h='Grund 4: <i>Etwas im Ohr</i>', size=100, pose='st-kopf', ph=500, caps=[]),
        dict(h='Grund 5: <i>Ohrenentzündung</i>', size=100, pose='st-kratzen', ph=480, caps=[], px=760, infos=[('Ohr <b>rot</b>', 60, 950), ('Riecht <b>unangenehm</b>', 60, 1100), ('Dunkles <b>Schmalz</b>', 60, 1250)]),
        dict(h='Grund 6: <i>Milben & Flöhe</i>', size=100, pose='kratzend', ph=460, caps=[]),
        dict(h='Tipp: <i>Ohren checken</i>', size=100, pose='st-ohrcheck', ph=500, caps=[]),
        dict(h='Sofort zum Tierarzt: <i>Granne im Ohr?</i>', size=100, pose='themen/tierarzt-koffer', ph=400, caps=[]),
    ],
}

# Kommentar-Aufruf am Ende der letzten Szene: (getippter Text, Banner)
KOMMENTAR = {
    "hw-wuermer": ('Weiß ich gar nicht!', 'WANN ZULETZT? <b>KOMMENTIER!</b>'),
    "hw-omega": ('Ja, mit Fischöl!', 'GIBST DU OMEGA 3? <b>KOMMENTIER!</b>'),
    "hw-schuetteln": ('Nach dem Kuscheln!', 'WANN GENAU? <b>KOMMENTIER!</b>'),
    "hw-name-teil1": ('Ehrlich? Ständig!', 'WIE OFT RUFST DU? <b>KOMMENTIER!</b>'),
    "hw-name-teil2": ('Ich starte mit Schritt 1', 'WELCHER SCHRITT? <b>KOMMENTIER!</b>'),
    "hw-schmerzen": ('Meiner zieht sich zurück', 'WORAN MERKST DU ES? <b>KOMMENTIER!</b>'),
    "hw-magendrehung": ('Wir warten 2 Stunden', 'WIE LANGE WARTEST DU? <b>KOMMENTIER!</b>'),
    "hw-gelenke": ('Meiner ist 5 Jahre!', 'WIE ALT IST DEINER? <b>KOMMENTIER!</b>'),
    "hw-kratzen": ('Bei uns: die Pfoten!', 'WO KRATZT SICH DEINER? <b>KOMMENTIER!</b>'),
    "hw-sprudel": ('Meiner trinkt aus Pfützen!', 'WAS TRINKT DEINER? <b>KOMMENTIER!</b>'),
    "hw-rassen": ('Aussie – Haare überall!', 'WELCHE RASSE HAST DU? <b>KOMMENTIER!</b>'),
    "hw-nuesse": ('Wusste ich nicht!', "HAST DU'S GEWUSST? <b>KOMMENTIER!</b>"),
    "hw-hoeren-teil1": ('Ja, schon an der Haustür!', 'MERKT DEINER ES? <b>KOMMENTIER!</b>'),
    "hw-hoeren-teil2": ('Bei uns: Feuerwerk!', 'WOVOR HAT DEINER ANGST? <b>KOMMENTIER!</b>'),
    "hw-chia-teil1": ('Noch nie gehört!', 'SCHON MAL CHIA? <b>KOMMENTIER!</b>'),
    "hw-chia-teil2": ('Meiner wiegt 22 kg', 'WIE VIEL WIEGT DEINER? <b>KOMMENTIER!</b>'),
    "hw-spielen-teil1": ('Bei uns 2× am Tag!', 'WIE OFT SPIELST DU? <b>KOMMENTIER!</b>'),
    "hw-spielen-teil2": ('Meiner liebt Verstecken!', 'WELCHES SPIEL? <b>KOMMENTIER!</b>'),
    "hw-pflege-teil1": ('Bei uns 1× pro Woche', 'WIE OFT BÜRSTEST DU? <b>KOMMENTIER!</b>'),
    "hw-pflege-teil2": ('Meiner liebt Bürsten!', 'WELCHE PFLEGE? <b>KOMMENTIER!</b>'),
    "hw-schnecken-teil1": ('Ja, leider schon!', 'SCHON MAL SCHNECKE? <b>KOMMENTIER!</b>'),
    "hw-schnecken-teil2": ('Bei uns ganz viele!', 'WIE VIELE SCHNECKEN? <b>KOMMENTIER!</b>'),
    "hw-rueckruf-teil1": ('Bei uns: manchmal', 'WIE OFT KOMMT DEINER? <b>KOMMENTIER!</b>'),
    "hw-rueckruf-teil2": ('Wir üben Schritt 2!', 'WELCHER SCHRITT? <b>KOMMENTIER!</b>'),
    "hw-rueckruf-teil3": ('Ich probier Übung 3!', 'WELCHE ÜBUNG? <b>KOMMENTIER!</b>'),
    "hw-bellen-teil1": ("Bei uns an der Tür!", "WANN BELLT DEINER? <b>KOMMENTIER!</b>"),
    "hw-bellen-teil2": ("Bei uns: Leckerli!", "WAS KLAPPT? <b>KOMMENTIER!</b>"),
    "hw-mentalfit-teil1": ("Bei uns 5 Minuten", "WIE LANGE? <b>KOMMENTIER!</b>"),
    "hw-mentalfit-teil2": ("Ich probier Tipp 4!", "WELCHER TIPP? <b>KOMMENTIER!</b>"),
    "hw-mundgeruch-teil1": ("Bei uns morgens!", "WANN RIECHT DEINER? <b>KOMMENTIER!</b>"),
    "hw-mundgeruch-teil2": ("Bei uns 2× pro Woche", "WIE OFT PUTZT DU? <b>KOMMENTIER!</b>"),
    "hw-trinken-teil1": ("Meiner trinkt 1 Liter!", "WIE VIEL TRINKT DEINER? <b>KOMMENTIER!</b>"),
    "hw-trinken-teil2": ("Ich probier Trick 3!", "WELCHER TRICK? <b>KOMMENTIER!</b>"),
    "hw-emotionen-teil1": ("Meiner merkt alles!", "SCHREIB'S IN DIE <b>KOMMENTARE</b>"),
    "hw-emotionen-teil2": ("Meine tröstet mich!", "SPÜRT DEINER ES? <b>KOMMENTIER!</b>"),
    "hw-napf-teil2": ("Trick 3 hat geklappt!", "WELCHER TRICK? <b>KOMMENTIER!</b>"),
    "hw-napf-teil1": ("Meiner auch!", "PASSIERT DIR DAS AUCH? <b>KOMMENTIER!</b>"),
    "hw-schnellfresser-teil3": ("Meiner: 20 Sekunden", "WIE SCHNELL IST DEINER? <b>KOMMENTIER!</b>"),
    "hw-schnellfresser-teil2": ("Ich probier Tipp 3!", "WELCHER TIPP? <b>AB IN DIE KOMMENTARE</b>"),
    "hw-schnellfresser-teil1": ("Meiner schlingt auch!", "SCHREIB'S IN DIE <b>KOMMENTARE</b>"),
    "hw-p1-schnellfresser": ("Meiner schlingt auch!", "SCHREIB'S IN DIE <b>KOMMENTARE</b>"),
    "hw-p2-test": ("Meiner braucht 20 Sekunden", "WIE SCHNELL IST DEINER? <b>KOMMENTIER!</b>"),
    "hw-s1-problem": ("Meiner schlingt auch!", "SCHREIB'S IN DIE <b>KOMMENTARE</b>"),
    "hw-s2-tipps": ("Tipp 3 probier ich aus!", "WELCHER TIPP? <b>AB IN DIE KOMMENTARE</b>"),
    "hw-s3-test": ("Meiner braucht 20 Sekunden", "WIE SCHNELL IST DEINER? <b>KOMMENTIER!</b>"),
}
KOM_DAUER = 4.2
UNTERTITEL = False  # Nutzer 24.11.: ab sofort keine Untertitel
# Hinweis: Produkt gibt's im Shop-Kanal (nur bei Produkten, die dort wirklich verkauft werden)
SHOP = ('<div class="shop"><img src="assets/beagle.png" alt="" /><span>🛒 Gibt\'s bei uns!<small>HundeWissenTv 2.0</small></span></div>')
# Logo-Intro nach der ersten Szene (Hook), 3 s, mit Jingle wie HundeFinanzTv
INTRO = {"hw-s1-problem", "hw-s2-tipps", "hw-s3-test", "hw-p1-schnellfresser", "hw-p2-test"}
INTRO_DAUER = 3.0
INTRO_TAG = "GESUNDHEIT <i>|</i> VERHALTEN <i>|</i> ERZIEHUNG"  # Nutzer 24.11.


def kommentar_html(text):
    z = "".join(f'<span class="tz">{"&nbsp;" if c == " " else c}</span>' for c in text)
    return (f'<div id="co"><div class="t1">Kommentare</div><div class="row"><div class="av"><img src="assets/beagle.png" alt="" /></div>'
            f'<div class="in">{z}<span id="co-cur"></span></div></div><div class="bt"><span class="ab">Abbrechen</span><span id="co-btn">Kommentieren</span></div></div>'
            '<div id="co-z"><svg viewBox="0 0 24 24" style="width:100%;height:100%;filter:drop-shadow(0 4px 6px #0006)"><path d="M4 2 L4 20 L9 15.5 L12.5 23 L15.5 21.6 L12 14.3 L19 14 Z" fill="#fff" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/></svg></div>')


def infos_html(sz):
    out = ""
    for k, (txt, x, y) in enumerate(sz.get("infos", [])):
        out += f'<div class="info info{k}" style="left:{x}px;top:{y}px">{txt}</div>'
    return out


def shopk(sz):
    if sz.get("guide"):  # Hinweis auf kostenlosen Guide/E-Book in der Bio (Nutzer 05.12.) – oben, nicht in der TikTok-Leiste
        return (f'<div class="shopk" style="top:780px"><img src="assets/beagle.png" alt="" /><div>📘 {sz["guide"]}'
                f'<small>👆 Link in unserer Bio</small></div></div>')
    if not sz.get("shop"):
        return ""
    ding = sz["shop"] if isinstance(sz["shop"], str) else "Das"
    return (f'<div class="shopk"><img src="assets/beagle.png" alt="" /><div>🛒 {ding} gibt\'s in unserem Shop!'
            f'<small>👇 In der Beschreibung: @HundeWissenTv 2.0</small></div></div>')


def sfx(ziel, dur, tick_at, pops):
    import numpy as np, soundfile as sf
    sr = 44100; y = np.zeros(int(sr * dur) + sr); rng = np.random.default_rng(3)
    def tick(t, lv, f):
        i = int(t * sr); L = int(0.03 * sr); e = np.exp(-np.arange(L) / (0.004 * sr))
        y[i:i + L] += lv * e * (0.6 * rng.standard_normal(L) + np.sin(2 * np.pi * f * np.arange(L) / sr))
    def plopp(t):  # kurzer, weicher Plopp (Ton fällt schnell ab)
        i = int(t * sr); L = int(0.12 * sr); tt = np.arange(L) / sr
        f = 900 * np.exp(-tt * 28) + 180
        y[i:i + L] += 0.8 * np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-tt * 30)
    if tick_at:
        a, n = tick_at
        for k in range(n): tick(a + 0.5 + k * 0.08, 0.25, 1800 + 300 * (k % 3))
        tick(a + 0.5 + n * 0.08 + 0.9, 0.6, 900)
    for t in pops: plopp(t)
    y = y[: int(sr * dur)]
    sf.write(ziel, (y / max(1e-6, np.abs(y).max()) * 0.5).astype("float32"), sr)


def kommentar_sound(ziel, dur, a, n):
    import numpy as np, soundfile as sf
    sr = 44100; y = np.zeros(int(sr * dur)); rng = np.random.default_rng(3)
    def tick(t, lv, f):
        i = int(t * sr); L = int(0.03 * sr); e = np.exp(-np.arange(L) / (0.004 * sr))
        y[i:i + L] += (lv * e * (0.6 * rng.standard_normal(L) + np.sin(2 * np.pi * f * np.arange(L) / sr)))[: len(y[i:i + L])]
    for k in range(n): tick(a + 0.5 + k * 0.08, 0.25, 1800 + 300 * (k % 3))
    tick(a + 0.5 + n * 0.08 + 0.9, 0.6, 900)
    sf.write(ziel, (y / max(1e-6, np.abs(y).max()) * 0.5).astype("float32"), sr)

# Videos mit Stimme: Zeiten je Szene (aus hundewissen/plan_voice.py)
PLAENE = {}
_pl = ROOT / "hundewissen" / "plaene.json"
if _pl.exists():
    import json as _j
    PLAENE = _j.loads(_pl.read_text())

HTML = """<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <link rel="stylesheet" href="assets/magazin.css" />
    <style>
      .h {{ text-align: center; }}
      .pose {{ position: absolute; filter: drop-shadow(0 26px 30px #00000030); }}
      .shadow {{ position: absolute; height: 40px; border-radius: 50%; background: radial-gradient(#0000002a, transparent 70%); }}
      .chip {{ position: absolute; left: 80px; padding: 16px 34px 20px; border-radius: 40px; background: #fbf8f2; border: 2px solid #1d1b1922; box-shadow: 0 14px 30px #0000001a; font-weight: 800; font-size: 44px; }}
      .call {{ position: absolute; padding: 14px 30px 18px; border-radius: 40px; background: #fbf8f2; border: 2px solid #1d1b1922; box-shadow: 0 14px 30px #0000001a; font-weight: 800; font-size: 40px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{SCENES}
{CAPS}
      <div id="logo"><img src="assets/beagle.png" alt="" /></div>
      <div id="name">HundeWissenTv</div>
      <div id="cta"><div class="ring"><img src="assets/beagle.png" alt="" /></div><div class="n">HundeWissenTv</div><div class="pill"><span>+ Folgen</span></div></div>
{KOM}
      <div id="grain"></div>
      <div id="frame"></div>
    </div>
    <script>
      const DUR = {DUR};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
    <script src="assets/magazin.js"></script>
    <script>
      kopf2();
{JS}
{KOMJS}
      schluss({SCHLUSS});
      tl.to({{}}, {{ duration: 0.01 }}, DUR - 0.01);
    </script>
  </body>
</html>
"""


def ohne_punkt(h):
    """Nutzer 05.12.: Überschriften ohne Schluss-Punkt („Grund 3: Aufmerksamkeit“). ? und ! bleiben."""
    import re
    return re.sub(r"\.(\s*</i>)?\s*$", lambda m: m.group(1) or "", h)


def bildpfad(n):
    return ROOT / "brand" / (f"{n}.png" if "/" in n else f"aussie/{n}.png")


def bau(name):
    d = ROOT / "videos" / name
    if not d.exists():
        subprocess.run(["bash", str(ROOT / "hundewissen/neu.sh"), name], check=True)
    for f in ["magazin.css", "magazin.js"]:
        (d / "assets" / f).write_bytes((ROOT / "hundewissen/magazin" / f).read_bytes())
    (d / "assets/themen").mkdir(exist_ok=True)
    sz_list = VIDEOS[name]
    plan = PLAENE.get(name)
    kom = KOMMENTAR.get(name)
    if plan:  # mit Stimme: Zeiten kommen aus der Sprachaufnahme
        zeiten, t_intro, schluss, dur = plan["zeiten"], plan.get("t_intro"), plan["schluss"], plan["dur"]
    else:
        if len(sz_list) == 3:
            zeiten, schluss, dur = T, SCHLUSS, DUR
        else:  # längere Videos: je Szene 4,5 s, Schluss 3 s
            zeiten, t = [], 0.0
            for sz in sz_list:
                l = 4.5 + sz.get("plus", 2.5 if sz.get("infos") else 0) + (1.5 if sz.get("shop") else 0)
                zeiten.append((round(t, 2), round(t + l, 2))); t += l
            schluss = zeiten[-1][1]; dur = schluss + 3
        t_intro = None
        if name in INTRO and len(zeiten) > 1:
            t_intro = zeiten[0][1]
            zeiten = [zeiten[0]] + [(round(a + INTRO_DAUER, 2), round(b + INTRO_DAUER, 2)) for a, b in zeiten[1:]]
            schluss += INTRO_DAUER; dur += INTRO_DAUER
        if kom:
            schluss += KOM_DAUER; dur += KOM_DAUER
    def img(n):
        if "/" in n:
            (d / "assets" / f"{n}.png").write_bytes(bildpfad(n).read_bytes())
            return f"assets/{n}.png"
        return f"assets/aussie/{n}.png"
    scenes, caps, js, pops = [], [], [], []
    for i, (sz, (a, b)) in enumerate(zip(sz_list, zeiten), 1):
        w0, h0 = Image.open(bildpfad(sz["pose"])).size
        ph = sz["ph"]; pw = round(w0 * ph / h0)
        if pw > 860: pw = 860; ph = round(h0 * pw / w0)
        cx = sz.get("px", 540); top = 1400 - ph
        src = f'<div class="src" style="top:{1418 if UNTERTITEL else 1700}px">{sz["src"]}</div>' if sz.get("src") else ""
        mehr = ""
        for (bn, bh, bx, by) in sz.get("bilder", []):
            bw0, bh0 = Image.open(bildpfad(bn)).size; bw = round(bw0 * bh / bh0)
            mehr += f'<img class="pose x" src="{img(bn)}" style="left:{bx - bw / 2:.0f}px;top:{by}px;width:{bw}px" alt="" />'
        scenes.append(f'''      <div id="s{i}" class="scene">
        <div id="h{i}" class="h" style="top: 470px; font-size: {sz["size"]}px">{ohne_punkt(sz["h"])}</div>
        <div class="pw" style="position:absolute;inset:0;transform:translateY({0 if UNTERTITEL else 100}px)">
        <div class="shadow" style="left:{cx - pw * 0.42:.0f}px;top:1378px;width:{pw * 0.84:.0f}px"></div>
        <img id="p{i}" class="pose" src="{img(sz["pose"])}" style="left:{cx - pw / 2:.0f}px;top:{top}px;width:{pw}px" alt="" />
        <div id="x{i}">{sz.get("extra", "")}{mehr}</div>{infos_html(sz)}</div>{src}{shopk(sz)}{SHOP if sz.get("shopbtn") else ""}
      </div>''')
        m = round((a + b) / 2, 2)
        for k, (c, ca, cb) in enumerate(zip(sz["caps"] if UNTERTITEL else [], [a, m], [m, b])):
            caps.append(f'      <div id="k{i}{k}" class="cap">{c}</div>')
            js.append(f'      show("#k{i}{k}", {ca}, {cb});')
        if i == 1:  # Nutzer 13.12.: Erstes Bild sofort voll sichtbar (sonst wischen alle bei 0:01 weg)
            js.append(f'      tl.fromTo("#p{i}", {{ scale: 1.08 }}, {{ scale: 1, duration: 0.6, ease: "back.out(2)" }}, 0);')
        else:
            js.append(f'      up("#h{i}", {a + 0.25}, 0.6);')
            js.append(f'      tl.fromTo("#p{i}", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.8, ease: "power3.out" }}, {a + 0.5});')
        if sz.get("shop") or sz.get("guide"):
            ts = a + 1.0 if sz.get("guide") else b - 2.6
            js.append(f'      tl.fromTo("#s{i} .shopk", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "back.out(2)" }}, {ts});')
            pops.append(ts)
        if sz.get("shopbtn"):
            js.append(f'      tl.fromTo("#s{i} .shop", {{ scale: 0.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2.5)" }}, {a + 1.2});')
            pops.append(a + 1.2)
        for k, _ in enumerate(sz.get("infos", [])):
            ti = a + 1.6 + k * 0.9
            js.append(f'      tl.fromTo("#s{i} .info{k}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(3)" }}, {ti:.2f});')
            pops.append(ti)
        js.append(f'      tl.fromTo("#x{i} .x", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, stagger: 0.35, ease: "power3.out" }}, {a + 1.4});')
    if plan:
        sc = [f'["#s{i}", {a}, {b if i < len(zeiten) else schluss + 0.2}]' for i, (a, b) in enumerate(zeiten, 1)]
    else:
        sc = [f'["#s{i}", {a}, {(t_intro if (t_intro and i == 1) else b) if i < len(zeiten) else schluss + 0.2}]' for i, (a, b) in enumerate(zeiten, 1)]
    js.insert(0, f'      scenes([{", ".join(sc)}]);')
    komhtml = komjs = ""; tick_at = None
    if kom:
        ka = plan["ka"] if plan and "ka" in plan else zeiten[-1][1] + 0.2; n = len(kom[0])
        komhtml = "      " + kommentar_html(kom[0]) + f'<div id="co-bn"><span>{kom[1]}</span></div>'
        tick_at = (ka, n)
        komjs = f"      kommentar({ka}, {n});"
    if tick_at or pops:
        sfx(d / "assets/cta.wav", dur, tick_at, pops)
        komhtml += f'\n      <audio id="ctasnd" src="assets/cta.wav" data-start="0" data-duration="{dur}" data-track-index="5" data-volume="0.7"></audio>'
    if plan:
        komhtml += f'\n      <audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{dur}" data-track-index="4"></audio>'
        if plan.get("teil"):
            komhtml += f'\n      <div id="teil">{plan["teil"]}</div>'
        if plan.get("teilen"):
            komhtml += f'\n      <div id="teilen"><span>📤 Teile das Video mit Freunden!</span></div>'
            komjs += f'\n      teilen({plan["teilen"]});'
    if t_intro is not None:
        (d / "assets/logo-jingle.mp3").write_bytes((ROOT / "hundewissen/magazin/logo-jingle.mp3").read_bytes())
        komhtml += (f'\n      <div id="ls-bg"></div><div id="ls-ring"></div><div id="ls-logo"><img src="assets/beagle.png" alt="" /></div>'
                    f'<div id="ls-txt"><div id="ls-name">HundeWissen<b>Tv</b></div><div id="ls-tag">{INTRO_TAG}</div></div>'
                    f'\n      <audio id="jingle" src="assets/logo-jingle.mp3" data-start="{t_intro + 0.05}" data-duration="2.5" data-track-index="6"></audio>')
        komjs = f"      logoIntro({t_intro}, {INTRO_DAUER});\n" + komjs
    (d / "index.html").write_text(HTML.format(DUR=dur, SCENES="\n".join(scenes), CAPS="\n".join(caps), JS="\n".join(js), SCHLUSS=schluss, KOM=komhtml, KOMJS=komjs))
    print("gebaut:", d)

if __name__ == "__main__":
    for n in sys.argv[1:] or VIDEOS:
        bau(n)
