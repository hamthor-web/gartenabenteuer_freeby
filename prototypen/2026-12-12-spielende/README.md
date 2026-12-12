# Das kleine Würstchen und der geheimnisvolle Garten

Spielprobe vom 12. Dezember 2026. Entwicklungsversion für den internen Test. Keine Veröffentlichung.

## Öffnen

Das Repository als ZIP herunterladen und entpacken. In diesem Ordner Spielprobe.html im Browser öffnen und spiel-00 bis spiel-08 sowie voll und ende gemeinsam auswählen. Die Seite prüft die Dateien lokal. Die gewünschte HTML-Datei speichern und im Browser öffnen.

- Gartenprobe-Spielende.html enthält das ganze Spiel.
- Gartenprobe-Nur-Ende.html beginnt beim Button „Ende“ mit dem Blumentopf und verwendet einen eigenen Speicherbereich. Sie dient zum Testen der Schlussnavigation.

Alternativ erzeugt `python entpacken.py` beide Dateien. Mit `python entpacken.py --medien` werden zusätzlich die 29 eingebetteten Bilder und Videos in den Ordner medien kopiert. Die beiden Fassungen teilen sich neun binäre Teile. Die letzten Bytes stehen je nach Version in voll oder ende. Die SHA-256-Prüfsummen stehen in beiden Hilfsprogrammen. Zum Bearbeiten die wiederhergestellte HTML-Datei separat kopieren.

## Spielverlauf

Die Aufschrift am Schlüsselanhänger führt zur passenden Tür und spielt später erneut eine Rolle. Im Park sind Brunnen und Blumenwiese in beiden Reihenfolgen erreichbar. Auf der Blumenwiese führt das Bild-Wort-Memory über den Schmetterling zum Leuchtsamen.

Am Brunnen folgen Artikel, Kurbel, Eimer und die Wahl zwischen Ranke und Leiter. Im Rankengarten löst das Kind vier Gegensatzpaare und befreit Flitzi. Bei einem frühen Besuch bleibt der Weg später frei.

In der Höhle folgen Wortbausteine, Truhe, Wollfaden und die Befreiung der Fledermaus. Die Reihenfolge der drei Steine wird ausgelost. Nach dem Lauschen entdeckt das Kind den Schlägel und klopft dreimal kurz und zweimal lang. Die Fledermaus schafft den Flug beim zweiten Anlauf. Der Brötchensatz steht zwischen den Versuchen.

Wasser, Licht und Erde werden in der Höhle besprochen. Erst draußen fällt die Wahl zwischen Garten und Hügel. Im Garten wird der Blumentopf aus dem Häuschen verwendet. Auf dem Hügel wächst die Pflanze direkt in der Erde. Beide Wege führen mit der Gießkanne zur Mauer, zu den Zetteln und zum Fluss.

Der Blumentopf samt Erde oder der Strauß bringt Licht in die Höhle. Hinter den Augen steckt Flämmchen. Auf das Niesen folgen Funken, dann eine Feuerflamme. „Ende“ öffnet die Links und die Spielnavigation. „Spiel beenden“ zeigt den Abschied und bewahrt den gespeicherten Stand.

## Tests und offene Punkte

Im Chromium-Browser wurden beide Pflanzwege, Flug, Drachenfeuer, Ende und Neustart in Abschnittstests geprüft. Stichproben zum Fortsetzen umfassten Brunnen, teilweise gelöste Schlingen, Flussufer, Samenfragen und Türen. Beide Originaldateien wurden aus den Teilen rekonstruiert und anhand ihrer Prüfsummen verglichen.

Die Speicherung erfolgt an Aufgabenständen im lokalen Browserspeicher. Einzelne Texte oder Übergänge können sich wiederholen. Keine geräteübergreifende Synchronisation. Ein echtes iPad, sämtliche Schriftgrößen in allen Szenen und das Öffnen externer Links auf Zielgeräten sind noch abzunehmen. Preis und Vertriebsform bleiben offen.
