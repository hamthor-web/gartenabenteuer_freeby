# Gartenabenteuer · Spielakte und Masterübersicht vom 14.12.2026

## Entscheidung von Heike

Bei einem falschen Wort an der Schatztruhe erscheint der Häkelgeist und erklärt dem Kind das gewählte Wort.

## Entwicklungsstand

Im [Testzweig](https://github.com/hamthor-web/gartenabenteuer_freeby/tree/haekelgeist-truhe-20261214) umgesetzt, Programmstand 6bed7347c30b6520e51e4710a3dcd6bbb5278886. Die Hauptfassung und die öffentliche Spielseite bleiben unverändert. Keine Geräteabnahme.

Das Wollknäuel macht dem Häkelgeist Platz. Er erklärt Wasserrad, Wasserglas, Edelmut, Edelmann, Schatzkarte oder Schatzsuche. Bei einem weiteren Fehlversuch wechselt seine Sprechblase. Die Wortgleichung steht unter dem Rätsel. Die Auswahl bleibt in derselben Reihenfolge bedienbar. Bei der Lösung verschwindet er.

## Prüfung

Mit dem vollständigen Offline-Build in Chromium ab gespeichertem Brunnenzustand alle sechs Fehlversuche, die zusätzliche Hilfe, alle drei Lösungen und den Übergang zum Öffnen der Truhe geprüft. Bei Edelmann die Sprechblase in 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768 geprüft, mit normaler und großer Schrift sowie automatischer und manuell geänderter Spielfeldgröße. Auf dem kleinen Querbildschirm lässt sich der rechte Bereich scrollen. Tests auf echten Geräten stehen aus.

## Nachtrag zum Höhlendialog

Heike hat den Satz „Am Eingang hat JEMAND mir geantwortet.“ und vor der anschließenden Lichtfrage ein deutliches Augenrollen mit Kopfschütteln gewünscht. Im Testzweig folgt die Frage nach 1,75 Sekunden automatisch. Bei reduzierter Bewegung entfällt die Animation. Die Denkblase „Oh oh …“ ist offen und in dieser Fassung weggelassen.

Stand 913f5af. Im Chromium-Test mit direktem Einstieg in die Szene und übersprungener Tonwartezeit wurden die Augenbewegungen anhand von Einzelbildern und der Übergang zur Lichtfrage geprüft.

## Spielakte und Masterübersicht · Lesbarkeit am Brunnen

Heike möchte die Denkblase rechts vom Brunnen und freie Sicht auf die Gegenstände, von denen gerade die Rede ist. Teststand 77b92e9eddc4b975a103e883d0ff2667039adb87.

Am Brunnen steht die Denkblase rechts, wenn das Würstchen davorsteht und der Text in die freie Fläche passt. Bei Platzmangel und in den übrigen Szenen stehen die Blasen über dem Bild. Das gilt auch beim ersten Dialog mit dem Häkelgeist und dem Schlüsselanhänger.

Chromium mit simulierten Bildschirmgrößen. Eimerfrage bei 403 × 898, 360 × 800, 800 × 360, 768 × 1024 und 1024 × 768 mit verschiedenen Schrift- und Spielfeldgrößen geprüft. Alle elf Blasen des ersten Gesprächs mit dem Häkelgeist vermessen. Sechs Worterklärungen in der Höhle bis zum Öffnen der Truhe getestet. Zusätzlich 426 Textbeispiele im gemeinsamen Layout vermessen. Ein langer Hinweis mit „Anfangsbuchstaben“ überschritt im künstlichen Test die Blasenbreite. Im Spiel steht er unterhalb des Bilds außerhalb der Blasen. Kein vollständiger visueller Durchlauf aller Wege und keine Geräteabnahme. Testzweig, keine Veröffentlichung.
