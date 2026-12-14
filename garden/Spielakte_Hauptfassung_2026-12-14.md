# Gartenabenteuer · Hauptfassung vom 14. Dezember 2026

Heike hat das vollständige Spiel für main und eine einzige feste Spieladresse freigegeben. [Gartenabenteuer öffnen](https://hamthor-web.github.io/gartenabenteuer_freeby/). Bei der Profilwahl bietet der Browser „Installieren“ an. Ein bereits gestartetes eigenständiges App-Fenster braucht diese Schaltfläche nicht.

## Stand

Der Spielcode auf main (eed478f) enthält die Zurück-Funktion, beide Wege zum Spielende, die sechs Erklärungen des Häkelgeists, die neue JEMAND-Antwort, Wollkes Augenrollen und die überarbeiteten Denkblasen. Das „Oh oh …“ bleibt eine offene Idee. Die [Entwicklungsnotizen](Spielakte_Truhe_2026-12-14.md) beschreiben den früheren Zwischenstand.

GitHub Pages liefert die Web-App aus gh-pages (a6e7f61) aus. Die alte Verknüpfung bleibt funktionsfähig. Bestehende Speicherkennungen bleiben unverändert. Profile und Fortschritt liegen lokal im jeweiligen Browser. Für die Pflege liegt die Hauptseite unter garden/web. Die veröffentlichte garden/index.html enthält das eingebettete Echo. Bei Änderungen die Prüfsummen und die Sicherungsadresse im Lader aktualisieren.

## Prüfung

Öffentlich ausgelieferte Startdateien an beiden Adressen und die Prüfsumme der Spielvorlage der Hauptseite kontrolliert. Lokaler Chromium-Start mit allen Medien, Profilwahl, Gastzugang, Service Worker und Installationshilfe. Die Installation auf einem echten Smartphone, eine vollständige Offline-Nutzung und eine Store-Veröffentlichung sind hier nicht bestätigt.

## Direkte Aufgaben und Lesezeit am Höhleneingang

Heike hat entschieden, dass das Ausführen einer sichtbaren Aufgabe die Lesebestätigung ersetzt. Kisten und Türen, beide Wegwahlen, Artikel am Brunnen, Truhenrätsel, Wollfaden, Lauschen und erneutes Klopfen sind unmittelbar bedienbar. Die Blätter, der goldene Samen und die Türen am Fluss können direkt mit dem zugehörigen Hinweis gewählt werden. Dialoge, Erzählpausen und eigene Aktionen wie „Truhe öffnen“ bleiben erhalten. Frühere Spielstände mit zwischengeschalteten Bestätigungen werden beim Zurückgehen berücksichtigt.

Heike möchte vor der Echoantwort Lesezeit und ab dem Höhleneingang Denkblasen unmittelbar am Kopf des Würstchens. Die eingestellten 3,5 Sekunden sind eine erste Abstimmung. Bei einem Seitenwechsel wird das Echo abgebrochen. In der Höhle rückt die Denkblase nur so weit nach oben, wie es für die Sicht auf andere Figuren und Gegenstände nötig ist.

Beide Wege mit den direkten Aufgaben in Chromium bis zum Ende gespielt. Frühere Türwahl, Zurück zur Kiste, Abzweigungen, drei Blattverstecke und Flusstüren geprüft. Echo mit verzögertem Start und Rücksprung geprüft. Position der Denkblase bei 403 × 898, 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768 mit verschiedenen Schrift- und Spielfeldgrößen kontrolliert. Keine Geräteabnahme. Webstand ea6d497.

## Flüssigeres Zurückgehen · 14. Dezember 2026

Heike möchte kürzere Wartezeiten beim Zurückgehen. Für direkt umkehrbare Aktionen stellt das Spiel die vorige Bedienung und die zugehörigen Zustände vor Ort wieder her. Das betrifft unter anderem Kisten, Türen, Artikel, Memory-Karten, die Wortwahl an der Truhe, Klopfzeichen, Rechtschreibung und viele Dialoge. Beim erneuten Öffnen, bei komplexen Übergängen und falls der vorige Zustand nicht exakt stimmt, rekonstruiert das Spiel den Ablauf vom letzten geeigneten Zwischenstand. Kurbel, Ranke und Wasserfall werden wiederverwendet. Profilkennungen bleiben unverändert.

### Prüfung

Mit `python test_back_speed.py` nach dem Build wurden 13 Rücksprünge in Chromium verglichen. Bei der Wortwahl an der Truhe brauchte die Wiederherstellung vor der Änderung 1483, 1560 und 1937 ms. Im erneuten Durchlauf waren es 8, 3 und 2 ms. Gemessen wurde vom Funktionsaufruf bis zur Wiederherstellung der Bedienung, ohne den anschließenden Bildaufbau auf dem Gerät. Die Zeiten sind keine Garantie für Mobilgeräte.

Weitere Prüfungen umfassten Wischen und Schaltfläche, geänderte Auswahl, beide Spielwege, Klopfen, Echo, Drachenstimme, drei Flusstüren, Rechtschreibung mit Eingabetaste und Schaltfläche sowie Wiederaufnahme an der Gabelung bei 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768. Noch keine Messung auf einem echten Smartphone oder iPad. Webstand 4a34bb9.

## Freie Wegwahl mit Leuchtsamen · 14. Dezember 2026

Heike möchte nach dem ersten Höhlenbesuch und dem Fund des Leuchtsamens frei wählen, ob das Würstchen erst den Rankengarten besucht oder mit dem Samen in die Höhle zurückkehrt.

Auf der Blumenwiese stehen jetzt „Ich gehe in den Rankengarten.“, „Zurück zur Höhle“ und „Zur Weggabelung“ zur Wahl. Die zusätzliche Auswahl erscheint, wenn das Würstchen bereits auf der Suche nach dem Samen ist und der Häkelgeist noch befreit werden kann. Nach der Befreiung geht es direkt mit dem Samen zur Höhle oder zurück zur Weggabelung. Die frühere Suche vor dem ersten Höhlenbesuch und die Einladung zur Teerunde am Ende behalten ihren eigenen Ablauf.

Chromium-Prüfung mit test_seed_choice.py bei 403 × 898, 800 × 360, 768 × 1024 und 1024 × 768. Geprüft wurden beide Abzweigungen, Zurück, Fortsetzen auf der Wiese, während der Befreiung und vor dem Rückflug, Erhalt des Samens und die anschließende Pflanzaufgabe. Zusätzlich wurden die drei Blattverstecke mit test_garden.py geprüft. Webstand c314356.

## Fehlersuche bei Wollke · 14. Dezember 2026

Heike möchte, dass das Kind das ganze Wort selbst schreibt. „Wollke“ steht nur in der Aufgabe. Das Eingabefeld beginnt leer. „Wolke“ ist richtig, „wolke“ führt zum Hinweis auf den großen Anfangsbuchstaben. Eine leere Eingabe zählt nicht als Fehlversuch. Der Drache behält seinen Namen mit zwei l.

Chromium mit test_back_input.py bei 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768. Geprüft wurden beide Größenregler, leere und falsche Eingaben, die vollständige Eingabe, Bestätigung per Taste und Schaltfläche sowie Zurück mit erhaltener Eingabe. Die Bildschirmtastatur auf echten Geräten bleibt ungeprüft.

## Schritte zum Ausprobieren · 14. Dezember 2026

Heike möchte die Schritte mit der Laufbewegung beurteilen. Die erste Hörprobe aus einzeln zusammengesetzten Schritten klang holprig. Im Spiel laufen zusammenhängende Ausschnitte der drei gelieferten Aufnahmen. Das Tempo orientiert sich am achtteiligen Gangzyklus von 864 ms. Es gibt keine einzelnen künstlichen Trittimpulse.

- Wiese und Gartenwege verwenden „Wiese Schritte.mp3“ (58,26 bis 60,81 s).
- An der Gartenmauer läuft „steps-on-Stein.mp3“ (0 bis 2,50 s). Die Höhle verwendet dieselbe Aufnahme mit kurzem Nachhall.
- Der animierte Abstieg im Brunnen verwendet „jensdickmann-schritte-auf-holz-388649.mp3“ (1,51 bis 5,02 s).
- Der Schalter „Schritte an“ beziehungsweise „Schritte aus“ gilt auf diesem Gerät für alle Profile. Die Vorgabe ist an. Andere Spielgeräusche bleiben unabhängig. Bei reduzierter Bewegung und während der Rekonstruktion entfallen Schritte.

Chromium, test_steps.py und test_back_speed.py. Geprüft wurden Tonstarts und -ende, Stummschalten, gespeicherte Einstellung, Fortsetzen ohne zusätzliche Schritte, Weg zum Brunnen, Abstieg und Höhleneingang, Rücknavigation und die Kopfzeile bei 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768 mit beiden Größenreglern.

**Entscheidung vom 14. Dezember 2026**

Heike hat die Schrittgeräusche der Webfassung 85be8c1 bestätigt. Klang, Lautstärke, Timing und Schalter bleiben unverändert. Die Nutzungsrechte für eine kommerzielle Fassung sind weiterhin ungeprüft.

## Wie das Würstchen in die Geschichte kommt · 14. Dezember 2026

Heike hat den Einstieg mit dem Bücherregal und dem Sturz ins Buch beauftragt. Die Grundlage ist ihr Clip „Würstchen liest.mp4“. Er ist für das Spiel als stummes WebM eingebettet. Bei reduzierter Bewegung steht das Bild mit dem aufgeschlagenen Buch bereit. Die drei Türen und das Würstchen stammen aus dem Gartenabenteuer.

Das Würstchen fragt sich, wie es wäre, selbst in einer Geschichte zu sein. Auf der Buchseite entdeckt es die Gartenmauer und purzelt hinein. „Huch!“ erscheint als Lesetext. Auf „Ähm … kommst du mit?“ führt „Na klar!“ zu den drei Kisten. Zurück, Intro überspringen, Schriftgröße und Bildgröße sind verfügbar. Der Einstieg erscheint bei einem neuen Spiel. Fortsetzen und die Rückkehr zum Spielende umgehen ihn.

Unter „Warum eigentlich ein Würstchen?“ steht im Infobereich Heikes Elterntext aus „Geschichten zum Lesen und Vorlesen“. Das Lese-Domino selbst bleibt unverändert.

Chromium-Prüfung mit test_intro.py, test_profiles.py und test_steps.py. Video bis zum Ende, Umblättern, Landung, Zurück, Einstieg und Fortsetzen, Elterntext, Profilwechsel, Neustart, Schritte und Größenregler geprüft. Bildschirmformate 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768. Keine Prüfung auf einem echten Android-Gerät.

## Denkblasen im Intro · 14. Dezember 2026

Auf Heikes Wunsch erscheinen die vier Fragen im Buchintro als gelbe Denkblasen in den Farben des Würstchens. Im Hochformat stehen sie über dem Bild, im Querformat auf breiten Geräten links daneben. Gesicht, Buch und Türen bleiben frei. „Huch!“ bleibt als Ausruf im bisherigen Textfeld.

Chromium mit test_intro.py bei 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768. Beide Größenregler, Navigation und Fortsetzen geprüft. Zusätzlich Sichtprüfung bei 320 × 640 mit großer Schrift. Auf kleinen Bildschirmen kann geringfügiges Scrollen nötig sein.

## Blickkontakt und Blätterrichtung · 14. Dezember 2026

Heike möchte, dass das Würstchen beim Fragen zum Kind sieht. Der eingebettete Clip endet jetzt nach dem Aufschlagen mit angehobenem Blick und einem Lächeln. Das letzte Bild bleibt beim Lesen stehen. Bei reduzierter Bewegung zeigt das Intro diese Einstellung als Standbild. Die hochgeladene Originalaufnahme bleibt unverändert.

Die Seite zur Gartenmauer blättert von rechts nach links. test_intro.py prüft die Lage der rechten und linken Blattkante während des Umblätterns, das Videoende sowie Navigation, Größenregler und Fortsetzen. Chromium in vier Handy- und Tabletformaten, keine Geräteprüfung.
