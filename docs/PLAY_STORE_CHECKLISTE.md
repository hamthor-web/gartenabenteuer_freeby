# Gartenabenteuer für Google Play vorbereiten

Prüfstand 14.12.2026 · [Quellstand main](https://github.com/hamthor-web/gartenabenteuer_freeby/tree/61b9a4906fabf6c45c3fefb6e5f00a259daf5318) · [Webstand gh-pages](https://github.com/hamthor-web/gartenabenteuer_freeby/tree/62c92e3df2234fe790146688352dc64f66c1519e)

**Status: Webversion veröffentlicht, Android noch im Teststadium.** Die folgenden Aufgaben sind offen. Keine Freigabe zur Store-Veröffentlichung.

## 1. Start und Medien prüfen

- [x] [Web-App](https://hamthor-web.github.io/gartenabenteuer_freeby/garten.html) im Browser geprüft. Das Bücherwandvideo startet vor der Profilwahl. Überspringen führt zur Auswahl. Spiel beginnen führt ohne zweiten Film zu den Kisten. Die fünf Texte und die Blätterrichtung beibehalten.
- [x] Frischer Build aus main mit `python3 garden/build.py` geprüft. Die Android-HTML enthält den Film, verweist aber auf die fehlende Datei `Buecherwand.webp`.
- [ ] In [build.py](../garden/build.py) das Poster auch für Android als Daten-URL einbetten oder Datei mitliefern und in [GardenActivity.java](../garden/android/GardenActivity.java) zulassen. Aktuell akzeptiert die Android-Hülle neben index.html nur zweistellige Mediendateinamen. Mit leerem Ausgabeordner erneut bauen. Erstes Bild bei deaktivierten Animationen und blockiertem Autostart prüfen.
- [ ] Ältere Tests in garden/test_*.py auf die neue Startfolge umstellen, insbesondere test_game.py, test_garden.py und test_profiles.py. Bei internem Zurück zur Startseite und beim Nachlesen darf kein Intro dazwischenkommen. Nach echtem Neustart auch mit gespeichertem Profil testen. Fortsetzen darf den Spielstand nicht löschen.

## 2. Android-Paket erstellen

- [ ] [Manifest](../garden/android/AndroidManifest.xml), Java-Paket und Klassenpfad im [Buildskript](../garden/android/build.sh) gemeinsam prüfen. Testkennung mit Endung .testblick, Name „Garten · Blicktest“ und Version 0.1-test vor der ersten Store-Einreichung durch bestätigte Produktionswerte ersetzen. Symbol finalisieren. Mindest-API 26 und Ziel-API 36 sind aktuell eingetragen.
- [ ] Reproduzierbaren Release-Build für ein signiertes Android App Bundle einrichten. Das vorhandene Skript erzeugt nur eine Test-APK. Play App Signing und Uploadschlüssel einrichten. Testschlüssel getrennt halten. Keine Zugangsdaten oder Schlüssel ins Repository.
- [ ] Android SDK und Build Tools 36.0.0 bereitstellen. Beim Prüfversuch fehlte aapt2. Android-Kompilierung, Signatur und Gerätelauf sind daher unbestätigt. Bundle validieren und über den internen Play-Test installieren.

## 3. Abnahme auf Android

- [ ] Smartphone und Tablet, Hoch- und Querformat, alle Schrift- und Bildgrößen. Kaltstart im Flugmodus, vollständiges Intro, Überspringen, Zurück, Drehen, Hintergrund und Wiederaufnahme prüfen.
- [ ] Beide Wege bis zum Ende spielen. Nach erstem Höhlenbesuch Rankenwiese prüfen, alle Samenorte, freie Wegwahl, zweiter Drachenbesuch, Blumendialog, beide Flussvarianten, richtige Landung und Teerunde testen.
- [ ] Kisten und Türen, Denkblasen, Blickkontakt, Hilfen, Fehlantworten, Klopfrhythmus, JEMAND-Echo, Schritte und Stummschaltung prüfen. Zurück per Taste, Wischen und Android-Systemgeste, danach andere Wahl testen.
- [ ] Gast und zwei Profile testen. Speichern, Wechseln, Fortsetzen nach Prozessende, Löschen, Neustart mit Abbruch und Abschluss prüfen. Andere Profile müssen erhalten bleiben.
- [ ] Elternbereich, externe Links und E-Mail-Übergabe prüfen. Eine kurze Runde ohne Voraberklärung mit einem Kind beobachten. Hürden ohne personenbezogene Angaben festhalten.

## 4. Vor der Freigabe

- [ ] Gemeinsame Datenschutzerklärung für Android-Apps mit dem tatsächlichen Funktionsumfang abgleichen. Links in App und Store prüfen. Datensicherheit, Familienrichtlinien, Zielgruppe, Werbung und IARC je App bearbeiten.
- [ ] [Markenrecherche](../MARKENRECHERCHE.md) mit aktuellen Namen abgleichen. Die ältere Recherche betrifft noch Tüdelino. Wollke und Fledderlotte sowie offene Ähnlichkeitstreffer gesondert prüfen. Nutzungsnachweise für Bild, Film, Ton und Schrift zusammentragen. Andika-Lizenz ist in start.css enthalten.
- [ ] Store-Titel, Kurz- und Langbeschreibung, Symbol, Feature-Grafik, echte Screenshots, Preis und Länder festlegen. Pre-Launch-Bericht prüfen. Erst nach dokumentierter Abnahme veröffentlichen.

Je Test Datum, Commit, Gerät, Android-Version, Ergebnis und offene Fehler notieren. Geplant, umgesetzt, getestet und veröffentlicht getrennt führen.
