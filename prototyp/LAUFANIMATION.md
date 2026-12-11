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

Die zehn Medien aus der ursprünglichen HTML-Spielprobe und die Spieltexte wurden mit der Testfassung verglichen. Die separate Derwisch-Datei gehört zum Repository. Der HTML-Anhang endet an der Weggabelung und spielt sie nicht ab.

## Prüfung

| Prüfung | Ergebnis |
| --- | --- |
| Laufprobe | Seitenprofil bei Bewegung nach rechts und links, Fußwechsel, Stillstand und erneutes Loslaufen im Browser geprüft. Posen im Seitenprofil und von hinten visuell kontrolliert. Auf dem Gartenweg zusätzlich Blickrichtung, Bewegung in die Tiefe, Größenabnahme und Stillstand vor der Gabelung geprüft. |
| Spielablauf | Kistenwahl, variierende Schlüsselverteilung, alle drei Türfarben, jeweils beide falschen Türen, richtige Tür, Weggabelung, Neustart über beide Einstiege und Aa-Regler geprüft. |
| Ansichten | Chromium mit 393 × 873, 873 × 393, 768 × 1024 und 1024 × 768 Pixeln. Alle Spielabläufe mit deaktiviertem Netzwerk ausgeführt. |
| Browser | Keine JavaScript-Fehler und keine HTTP-Anfragen im Test. Reduzierte Bewegung zusätzlich geprüft. |
| Geräte | Die Ansichten wurden im Browser simuliert. Physische Geräte und Safari waren nicht Teil der Prüfung. |
