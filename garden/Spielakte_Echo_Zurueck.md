# Gartenabenteuer · Spielakte und Masterübersicht
13. Dezember 2026 · Testzweig `ruecknavigation-test`

## Stand der Entwicklung

Die Testfassung verbindet die Flussfassung einschließlich Teerunde mit den Höhlentexten und der Tonspur aus dem Hauptzweig 54071d3. Bisherige Entscheidungen zu Fluss, Hügel und Teerunde gelten weiter. Hauptspiel, öffentliche Vorschau und installierte App bleiben unverändert.

- **Brunnenhöhle** · Beim Satz „Ist hier unten jemand?“ erklingt einmal „Jemand“. Beim nächsten Text stoppt die Wiedergabe. Die bestätigte Aufnahme aus dem Hauptzweig dauert rund 4,5 Sekunden. Die später bereitgestellte 5,5 Sekunden lange WAV-Datei wurde nicht eingesetzt.
- **Zurück** · Beim Antippen, Rechtswischen und Aufruf über die Android-Zurückfunktion bleibt das bisherige Bild sichtbar, bis die frühere Auswahl wieder bedienbar ist. Eine andere Antwort ändert den weiteren Weg. Das automatische Nachspielen lässt das Echo aus. Falls die Kontrolle des Ziels scheitert, versucht das Spiel einen Neustart mit dem gespeicherten Verlauf.
- **Offene Namensaufträge** · In dieser Fassung heißen die Figuren Häkelgeist und Tüdelino. Auch Hilfen, Bedienelemente, Abschlussfrage und Tests sind angepasst. Historische Prototypen behalten ihre Namen.
- **Fluss und Teerunde** · Wahl am Ufer, Abschied des Häkelgeists, drei Verstecke, direkter Hügelweg, Blumentopf oder Strauß und die nachgeholte Befreiung sind enthalten.

## Prüfung

In Chromium gelangen 16 Rücksprünge in Hoch- und Querformat ohne Neuladen. Die gemessenen Zeiten vom Auslösen bis zur geprüften Auswahl lagen zwischen 0,11 und 0,56 Sekunden. Geprüft wurden unter anderem Kisten, Türen, Gesprächsseiten und Hilfefragen. Das sind Messwerte aus einem Testlauf. Der Rücksprung zur Abschlussfrage nach fünf Flügen dauerte vor der Aufteilung des Verlaufs 14,68 Sekunden und danach 0,45 Sekunden. Vier weitere Rücksprünge vom Ende über die Antworten hinweg gelangen in einem separaten Test. Die Dauer hängt vom Gerät und vom Weg seit dem letzten geeigneten Speicherpunkt ab.

Die Browserprüfungen umfassten beide Offline-Ausgaben, Wiedergabefortschritt und Stopp der Tonspur, Profile, Dialoge, alle drei Verstecke, Flüge, beide regulären Abschlüsse und beide Wege zur Teerunde. Die Prüfung der Startansicht mit beiden Größenreglern erfolgte bei 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768 Pixeln.

## Noch offen

Klang, Wischgefühl und Bedienung auf einem echten Android-Gerät und iPad prüfen. Die Android-Zurückfunktion wurde über ihren JavaScript-Aufruf getestet. Die Übernahme in die Hauptfassung steht aus. Keine neue APK und keine Store-Freigabe.
