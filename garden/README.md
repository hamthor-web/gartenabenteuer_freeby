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

1. Auf Android zuerst im Flugmodus öffnen. den Auftritt des Häkelgeists, Klopfdauer, Ton, Drehen, Zurück, Wechsel in den Hintergrund und Fortsetzen nach App-Neustart testen. Dann online die externen Links und E-Mail-Übergabe prüfen.
2. Ein Kind ohne Voraberklärung spielen lassen. Dauer, spontane Lesepausen, benötigte Hilfen und Missverständnisse festhalten. Nach dem Hilferuf fragen und beobachten, ob Interesse am anderen Weg besteht. Keine Klarnamen erfassen.
3. Impressum, öffentliche Datenschutzerklärung, Play-Console-Angaben, Zielgruppe, externe Verweise, finale App-Kennung, Symbol, Signierung und Store-Bundle vor der Veröffentlichung prüfen. Preis noch offen.


## Dialoge und feste Spielfläche

„Zurück“ blättert auf der Spielseite jeweils eine der bis zu 80 gespeicherten Textseiten zurück; „Weiter“ jeweils eine vor bis zur aktuellen Aufgabe. Kein separates Lesefenster. Die aktuelle Landschaft sowie Antworten und Aufgabenstand bleiben erhalten. Diese Änderung ist implementiert, aber noch nicht im Browser oder auf Geräten getestet.

Die Bedienleiste bleibt oben. Im Hochformat misst reserveGame vor der Anzeige die Sprechblasen sowie die Kombinationen aus Erzähltexten und Bedienelementen. Neue lange Texte und Aufgaben auch in measurementLines und layoutCases aufnehmen. Bei wenig Höhe bleibt der Inhalt scrollbar.

Nach dem Build prüft python test_dialogue.py beide Wege in Chromium mit Playwright, einschließlich der Blickrichtung des Häkelgeists, Nachlesen und konstanter Position des Spielfelds. Echte Android-Geräte gesondert testen. Die Test-App „Garten · Blicktest“ ist wegen des neuen Testschlüssels separat installierbar und übernimmt keine früheren Spielstände.

## Höhlenecho

Die reine Jemand-Aufnahme wird einmal beim Erscheinen der Frage „Ist hier unten jemand?“ automatisch über die bestehende Weiter-Bestätigung abgespielt. Beim nächsten Textwechsel und beim Verlassen der Seite stoppt der Ton. Der Build bettet die MP3-Datei in beide Offline-Ausgaben ein. Keine zusätzliche Schaltfläche. Die tatsächliche Tonwiedergabe und Klangqualität auf Geräten sind noch zu prüfen.
