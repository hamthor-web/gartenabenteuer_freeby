# Das kleine Würstchen und der geheimnisvolle Garten

Interner Teststand vom 13.12.2026. Zielplattform Android. Kein Release und keine Veröffentlichung. Die Memory-Sammlung diente als Vorbild für Profile und den Info-Dialog. Sie wurde nicht verändert.

## Spielen und bauen

Im vollständig entpackten Repository im Ordner garden ausführen.

```sh
python3 build.py
```

Die Datei out/Gartenabenteuer.html lässt sich ohne Server im Browser öffnen. index.html ist die bearbeitbare Vorlage. Der Build übernimmt die 29 Originalmedien aus dem archivierten Stand in prototypen/2026-12-12-spielende. Der Build prüft zuerst dessen SHA-256. Die Videodaten sind auch in der Android-HTML eingebettet, damit das Spiel die Transparenz der Animation im Canvas verarbeiten kann. Keine Netzwerkverbindung zum Spielen nötig.

Für die Android-Testversion unter Linux werden Java 21, Android SDK Platform 36, Build Tools 36.0.0, Python 3 und zip benötigt. ANDROID_HOME auf das SDK setzen und im selben Ordner ausführen.

```sh
bash android/build.sh
```

Ergebnis ist out/Gartenabenteuer-Test.apk mit der eigenen Kennung de.heikeamthor.gartenabenteuer.testblick, Mindest-API 26 und Ziel-API 36. Aktuelles Android System WebView verwenden. Der Build erzeugt bei Bedarf einen lokalen Testschlüssel außerhalb des Projekts. GARDEN_TEST_KEY kann einen bestehenden passenden Testschlüssel auswählen. Schlüssel nicht einchecken. Eine APK mit anderer Signatur kann keine vorhandene Testinstallation aktualisieren. Bei einer Deinstallation gehen lokale Spielstände verloren. Die vorliegende Testsignatur ist für den Store ungeeignet.

## Verhalten

- Start mit Spitzname oder ohne Namen. Eigene Profil-ID, Spielstand und Schriftstufe je Kind. Feldgröße pro Gerät. Alle lokalen Profile sind für Nutzer desselben Geräts zugänglich. Kein Konto, keine Synchronisation. Ein vorhandener unbenannter Spielstand im gleichen Speicherbereich bleibt ohne Namen erreichbar. HTML und Android verwenden getrennte Speicherbereiche.
- „Start“ bietet eine Rückkehr zum Menü an. „Neu“ erfordert Bestätigung. „Spiel beenden“ erhält den Abschluss. Gespeichert werden Aufgabenstände. Einzelne Wege oder Dialoge können sich wiederholen. Bei blockiertem Speicher erscheint ein Hinweis.
- Der Info-Button ist vor und nach der Profilwahl erreichbar. Der Bereich für Erwachsene enthält die Website und alle Apps auf Google Play. Die Rechenfrage ist eine einfache Hürde und keine Altersprüfung. Das Impressum und die Datenschutzseite werden extern aufgerufen. Hinweise zur lokalen Speicherung sind auch offline verfügbar.
- Worterklärungen, Unterstützung nach zwei falschen Artikeln, ergänzte Übergänge, getrennte Dialoge für die beiden Wege durch den Rankengarten und eine Abschlussfrage zum Hilferuf. Die Geschichte behält ein gemeinsames Ende.

## Prüfstand

Mit Playwright und Chromium unter Linux wurden beide Wege mit reduzierter Bewegung per Klick vom Start bis zum Abschied getestet. Ein Weg führt zuerst zum Brunnen, befreit den Häkelgeist früh und endet mit dem Topf. Der andere beginnt auf der Wiese, befreit den Häkelgeist später und endet mit dem Strauß. Die Tests lesen die zufälligen Karten und Steine aus dem Zustand aus. Sie prüfen den Ablauf, keine pädagogische Wirkung.

```sh
python3 test_game.py
python3 test_profiles.py
```

Für ein eigenes Chromium kann CHROMIUM gesetzt werden. Weitere Prüfungen umfassten Profilwechsel und Löschung, Neustart und Abbruch, falsche Antworten, den Elternbereich und das Türenrätsel in großer Schrift bei 320 × 640, 360 × 800, 800 × 360 und 1024 × 768. Die APK wurde gebaut, mit apksigner und zipalign überprüft und der Inhalt mit den Build-Dateien verglichen. Kein Test auf einem Android-Gerät oder mit einem Kind erfolgt.

## Vor dem Verkauf

1. Auf Android zuerst im Flugmodus öffnen. Auftritt des Häkelgeists, Klopfdauer, Ton, Drehen, Zurück, Wechsel in den Hintergrund und Fortsetzen nach App-Neustart testen. Dann online die externen Links und E-Mail-Übergabe prüfen.
2. Ein Kind ohne Voraberklärung spielen lassen. Dauer, spontane Lesepausen, benötigte Hilfen und Missverständnisse festhalten. Nach dem Hilferuf fragen und beobachten, ob Interesse am anderen Weg besteht. Keine Klarnamen erfassen.
3. Impressum, öffentliche Datenschutzerklärung, Play-Console-Angaben, Zielgruppe, externe Verweise, finale App-Kennung, Symbol, Signierung und Store-Bundle vor der Veröffentlichung prüfen. Preis noch offen.


## Zurück, Schrift und Flussfahrten am 13.12.2026

„Zurück“, ein Wisch nach rechts im Spielbereich und die Zurück-Funktion der Android-Hülle stellen den vorigen bedienbaren Schritt samt Antworten wieder her. Eine andere Wahl eröffnet einen neuen Verlauf. Start, Neu und die Größenregler bleiben getrennt. Das Spiel speichert die Folge der Entscheidungen und den Startwert für die zufälligen Anordnungen. Beim Rücksprung bleibt das bisherige Bild sichtbar. Ab der Weggabelung und an späteren Aufgaben teilt das Spiel den Verlauf in Abschnitte. Es stellt die Eingaben des betroffenen Abschnitts im selben Fenster ohne Ton mit verkürzten Bewegungen wieder her und prüft das Ziel. Bei langen Wegen kann eine Pause entstehen. Erst wenn die Prüfung scheitert, versucht das Spiel eine Wiederherstellung per Neuladen. Nur der zusätzliche Wiederherstellungsversuch per Neuladen benötigt Sitzungsspeicher. Alte Spielstände haben erst ab dem Fortsetzen einen solchen Verlauf. Beim regulären Fortsetzen bleibt der Einstieg an der gespeicherten Aufgabe erhalten.

Die Schrift ist die Original-Andika aus Lese-Domino. Für die Höhenmessung bei neuen Dialogen auch measurementLines und die Beispielansichten in start.html pflegen. Die Hilfe am Brunnen nennt den aktuellen Gegenstand. Persönliche Fragen brauchen keine frühere Unterhaltung. Erst in der Höhle wird auf den Hilferuf Bezug genommen. Der Häkelgeist fragt neutral nach, auch wenn ihn das Kind vorher nie um Hilfe gebeten hat.


## Höhlenecho und Tests

Die reine Jemand-Aufnahme wird einmal beim Erscheinen der Frage „Ist hier unten jemand?“ automatisch über die bestehende Weiter-Bestätigung abgespielt. Beim nächsten Textwechsel und beim Verlassen der Seite stoppt der Ton. Der Build bettet die MP3-Datei in beide Offline-Ausgaben ein. Keine zusätzliche Schaltfläche. Der Browser-Test prüft den Wiedergabestart, die laufende Tonspur und den Stopp. Beim automatischen Nachspielen bleibt das Echo stumm. Die Klangqualität auf Geräten ist noch zu prüfen.
Alle Überquerungen zeigen die Fledermaus und das kleine Würstchen zusammen. Bei reduzierter Bewegung steht das gemeinsame Flugbild kurz über dem Wasser. Das Kind bestätigt den Erzähltext vor dem Flug. Der erste Weg über die Wiese umfasst drei Überquerungen, der erste Weg über den Brunnen mit späterer Samensuche fünf.

Weitere Prüfungen nach dem Build mit Playwright und Chromium

```sh
python3 test_dialogue.py
python3 test_rewind.py
python3 test_flight.py
```

Der Dialogtest kontrolliert Blickrichtung und Lage der Szene. Der Rücksprungtest prüft unter anderem die Wiederherstellung der Kistenauswahl und der Fragen. Der Flugtest prüft die beladenen Flüge mit Bewegung und die Startansicht mit beiden Größenreglern. Der komplette Spieltest zählt zusätzlich die Überquerungen und geht auf einem Weg zur Abschlussfrage zurück. Android-Hardware und iPad separat prüfen.

## Nachtrag zur Teerunde

Die neue [Spielakte](Spielakte_Teerunde.md) beschreibt die Bildauswahl, die Fragen, die Zufallsverstecke und den optionalen Schluss. Nach dem Build prüft zusätzlich `python3 test_garden.py` alle Verstecke, die freie Sicht auf die Türen und die Wahl per Bild. `python3 test_game.py 2` spielt bis zur Teerunde.

## Aktueller Ablauf für Fluss und Hügel

Die [Spielakte Fluss](Spielakte_Fluss.md) ersetzt den früheren Ablauf über den Rankengarten zum Hügel. Nach dem Build testet `python3 test_game.py 3` den Weg über Wiese und Hügel bis zur nachgeholten Befreiung. `python3 test_game.py 2` prüft die Variante mit späterem Samen und Blumentopf. `python3 test_garden.py` kontrolliert alle drei Verstecke einschließlich der Blickrichtung bei der Rückkehr zur Höhle.

## Rücknavigation vom 14. Dezember 2026

[Spielakte und Masterübersicht](Spielakte_Zurueck_2026-12-14.md) mit Prüfumfang und Grenzen. Nach dem Build zusätzlich `python3 test_back_input.py` und `python3 test_back_resume.py` ausführen.

## Web-App mit Bücherwand (14.12.2026)

Mit `python garden/build.py` entsteht die fertige App unter `garden/out/web/`. Deren Inhalt einschließlich medien/ im Stamm von gh-pages veröffentlichen. Der Ordner garden/web enthält nur die Vorlagen. Der alte Dateilader entfällt. Beim ersten Online-Aufruf speichert der Service Worker die Medien im Hintergrund. Nach vollständiger Speicherung funktioniert der Start offline. Die App startet mit dem Bücherwandfilm vor der Profilwahl. Nach dem Intro oder Überspringen folgt die Startseite. Spiel beginnen und Spiel fortsetzen führen ohne zweiten Film ins Spiel.
