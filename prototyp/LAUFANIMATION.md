# Würstchens Laufanimation

[Arbeitsauftrag #7](https://github.com/hamthor-web/Arbeitszentrale/issues/7)

- [Spielprobe](gartenabenteuer-spielprobe.html) herunterladen und im Browser öffnen. Die HTML-Datei enthält alle Medien und lässt sich offline spielen.
- [Laufprobe als MP4](wuerstchen-laufprobe.mp4) zeigt Anlaufen, Gehen nach rechts und links sowie Stehenbleiben. Auflösung 800 × 430, 24 Bilder pro Sekunde, 8 Sekunden, 245 034 Byte.

- [Laufprobe von hinten als MP4](wuerstchen-rueckansicht-laufprobe.mp4) zeigt Würstchen in der Gartenszene. Auflösung 800 × 450, 24 Bilder pro Sekunde, 6 Sekunden, 225 726 Byte.

## Figur und Bewegung im Seitenprofil

Würstchen ist in der von Heike gewählten Seitenansicht zu sehen und schaut in Laufrichtung. Für die Pose wurden die [freigegebene Häkelvorlage](../assets/referenzen/wuerstchen-haekelfigur.png) und die [ursprünglichen Gangposen](../assets/referenzen/wuerstchen-original.webp) als visuelle Referenzen genutzt. Die neuen Ansichten wurden daraus gestaltet und für die Spielprobe freigestellt. Der eingebettete transparente WebP-Bildatlas ist 696 × 1440 Pixel groß und umfasst 318 390 Byte. Er enthält acht vollständige Gehposen im Stop-Motion-Rhythmus und eine Standpose. Für die Gegenrichtung wird das Seitenprofil gespiegelt.

Jede Pose hat einen gemeinsamen Rahmen von 232 × 480 Pixeln mit der Sohlenlinie nahe y = 475. Bei jedem Posewechsel ändert sich gleichzeitig die Position in der Szene. Die Abstände orientieren sich an der Position des aufgesetzten Fußes. Beim Anhalten erscheint die Standpose in der jeweiligen Blickrichtung. Bei aktivierter Einstellung für reduzierte Bewegung erscheint sie direkt am Ziel.

Im Einstieg läuft Würstchen links vor dem Gartentor bis neben die erste Kiste.

## Rückansicht

An der Weggabelung geht Würstchen auf dem breiten Filzweg gerade von uns weg und bleibt vor der Verzweigung stehen. Seine Darstellung wird mit der Entfernung kleiner. Die Rückansicht orientiert sich an derselben Häkelvorlage und an der gezeichneten Rückansicht aus der ursprünglichen Referenz. Der eingebettete transparente WebP-Atlas ist 696 × 1440 Pixel groß und umfasst 319 176 Byte. Er enthält einen achtteiligen Gehzyklus und eine Standpose. Die alternierenden Bewegungen nutzen teilweise gespiegelte Posen derselben Figur. Alle Posen liegen in einem Rahmen von 232 × 480 Pixeln mit der Sohlenlinie nahe y = 475.

Die zehn Medien aus der ursprünglichen HTML-Spielprobe und die Spieltexte wurden mit der Testfassung verglichen. Die vorliegende Spielprobe führt von der Weggabelung zur Begegnung mit dem Derwisch.

## Derwisch an der Weggabelung

Sobald Würstchen vor der Gabelung steht, erscheint der Lesesatz „An der Kreuzung geschieht auf einmal ein Wunder:“. Über „Schau hier nach, was es ist.“ startet die Animation. Die Figur wird erst nach der Animation genannt. Die Probe verwendet das [vorhandene Originalvideo](../assets/animationen/derwisch-auftritt-freistellung-v3.webm), unverändert mit Transparenz und Originalton. Format WebM, VP9 mit Alpha und Opus, 640 × 800 Pixel, 8,028 Sekunden. Der Derwisch erscheint rechts neben Würstchen. Nach dem Auftritt oder falls der Clip nicht abgespielt werden kann, zeigt ein aus dem Video erzeugtes Standbild den Derwisch. „Sprich mit dem Derwisch“ öffnet die erste Gedankenblase. Dabei senkt der Derwisch seine Zeigehand und wendet sich dem kleinen Würstchen zu. Zwei freigestellte, anhand seiner Häkelvorlage gestaltete Posen zeigen den Wechsel im Stop-Motion-Stil. Die Figur behält die zugewandte Gesprächspose bis zum Abschied. Bei reduzierter Bewegung erscheint direkt die Endpose. Die Frage und der Abschied des kleinen Würstchens stehen in Gedankenblasen über seiner Figur. Die vier Antworten des Derwischs erscheinen einzeln in Sprechblasen über seiner Figur. „Weiter“ schaltet zur jeweils nächsten Blase. Beim Lesen des Merksatzes bleibt das Schlüsselbild sichtbar. Erst der anschließende Tipp auf „Weiter“ blendet es aus.

Nach dem Abschied und einem weiteren Tipp auf „Weiter“ verblasst der Derwisch über gut zwei Sekunden. Danach erscheint die freie Wegwahl mit der Frage „Wohin soll das kleine Würstchen gehen?“. Bei reduzierter Bewegung erfolgt der Übergang ohne Verblassen. Die GitHub-Fassung verwendet den relativen Pfad zum Original. Die separate Offline-Testdatei enthält dasselbe Video eingebettet.

## Freie Wegwahl

Links geht es zum Brunnen, rechts zur Blumenwiese. Die beiden Wege sind gleichwertige Entscheidungen. Würstchen geht zunächst bis an die Gabelung und folgt dann im Seitenprofil dem ausgewählten Weg. Am Ziel erscheint entweder die [Brunnen-Szene](../assets/landschaften/brunnen.png) oder die [Blumenwiese](../assets/landschaften/wiese.png). Beim Rückweg kann das Kind den anderen Weg ausprobieren. Der Schlüssel bleibt nach dem Merksatz auch auf beiden Wegen, am Ziel und nach der Rückkehr zur Gabelung verborgen.

Die Probe reicht bis zur Ankunft an den beiden Orten. Die Anlagen am Brunnen und die Aufgaben auf der Blumenwiese sind weitere Spielabschnitte. Die Offline-Fassung bindet die vorhandenen Landschaften als komprimierte WebP-Bilder ein.

## Prüfung

| Prüfung | Ergebnis |
| --- | --- |
| Laufprobe | Seitenprofil bei Bewegung nach rechts und links, Fußwechsel, Stillstand und erneutes Loslaufen im Browser geprüft. Posen im Seitenprofil und von hinten visuell kontrolliert. Auf dem Gartenweg zusätzlich Blickrichtung, Bewegung in die Tiefe, Größenabnahme und Stillstand vor der Gabelung geprüft. |
| Spielablauf | Kistenwahl, variierende Schlüsselverteilung, alle drei Türfarben, jeweils beide falschen Türen, richtige Tür, Weggabelung, Neustart über beide Einstiege und Aa-Regler geprüft. |
| Ansichten | Chromium mit 393 × 873, 873 × 393, 768 × 1024 und 1024 × 768 Pixeln. Alle Spielabläufe mit deaktiviertem Netzwerk ausgeführt. |
| Derwisch | Transparenter Auftritt, Start des Gesprächs, sechs einzelne Blasen, große Schrift, Ausblenden des Schlüssels nach dem Merksatz per „Weiter“, Verblassen und anschließende Wegwahl geprüft. Bei fehlender Datei erscheint das Standbild. |
| Wegwahl | Beide Ziele mit jeder Schlüsselfarbe, Rückkehr zur Gabelung, Neustart während des Weges und ausgeblendeter Schlüssel geprüft. |
| Browser | Keine JavaScript-Fehler und keine HTTP-Anfragen im Test. Reduzierte Bewegung zusätzlich geprüft. |
| Geräte | Die Ansichten wurden im Browser simuliert. Physische Geräte und Safari waren nicht Teil der Prüfung. |
