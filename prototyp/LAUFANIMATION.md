# Würstchens Laufanimation · Testfassung

[Arbeitsauftrag #7](https://github.com/hamthor-web/Arbeitszentrale/issues/7)

- [Spielprobe](gartenabenteuer-spielprobe.html) herunterladen und im Browser öffnen. Die HTML-Datei enthält alle Medien und lässt sich offline spielen.
- [Laufprobe als MP4](wuerstchen-laufprobe.mp4) zeigt Stehen, Gehen nach rechts und links sowie erneutes Loslaufen. Auflösung 800 × 430, 24 Bilder pro Sekunde, 8 Sekunden, 267 527 Byte.

## Figur und Bewegung

Das transparente WebP im HTML besteht aus separat freigestellten Teilen der freigegebenen [Häkelvorlage](../assets/referenzen/wuerstchen-haekelfigur.png). Der Bildatlas ist 512 × 606 Pixel groß und umfasst 234 128 Byte. Die Figur bleibt in der Dreiviertelansicht der Vorlage. Der Gehzyklus verwendet dieselben Teile für beide Richtungen und spiegelt die Figur beim Richtungswechsel.

Der Figurenrahmen misst 512 × 624 Pixel. Seine horizontale Mitte liegt bei x = 256, die Sohlen liegen in der Standpose ungefähr bei y = 618. Der Weg ist als horizontale Strecke in der jeweiligen Szene definiert. Aus der zurückgelegten Strecke ergeben sich Schrittlänge und Takt. Der jeweils aufgesetzte Fuß behält seine Position in der Szene, bis der nächste Schritt beginnt. Die Knie biegen sich in der Schwungphase, die Arme bewegen sich gegenläufig. Am Ziel steht die Figur wieder ruhig. Bei aktivierter Systemeinstellung für reduzierte Bewegung erscheint sie direkt am Ziel.

Der unveränderte HTML-Anhang liegt im Elterncommit dieser Testfassung. Die zehn darin eingebetteten Medien und die Spieltexte wurden mit der Testfassung verglichen. Die separate Derwisch-Datei gehört zum Repository. Der vorliegende HTML-Anhang endet an der Weggabelung und spielt sie nicht ab.

## Prüfung

| Prüfung | Ergebnis |
| --- | --- |
| Laufprobe | Rechts und links, Fußwechsel, Stillstand und erneutes Loslaufen im Browser geprüft. Abgespielte Posen visuell in der Einzelprobe und im Spiel kontrolliert. |
| Spielablauf | Kistenwahl, variierende Schlüsselverteilung, alle drei Türfarben, jeweils beide falschen Türen, richtige Tür, Weggabelung, Neustart über beide Einstiege und Aa-Regler geprüft. |
| Ansichten | Chromium mit 393 × 873, 873 × 393, 768 × 1024 und 1024 × 768 Pixeln. Alle Spielabläufe mit deaktiviertem Netzwerk ausgeführt. |
| Browser | Keine JavaScript-Fehler und keine HTTP-Anfragen im Test. Reduzierte Bewegung zusätzlich geprüft. |
| Geräte | Die Ansichten wurden im Browser simuliert. Physische Geräte und Safari waren nicht Teil der Prüfung. |
