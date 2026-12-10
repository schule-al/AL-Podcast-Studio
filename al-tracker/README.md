# AL-Tracker

Ein Tracker für Schulkinder: Musik wird in Listen von oben nach unten geschrieben, wie in den Programmen LSDJ (Game Boy) und M8. Entwickelt mit Claude am Schulhaus Altstetterstrasse, Zürich.

Änderungen: [CHANGELOG.md](CHANGELOG.md)

## Benutzen
1. [`dist/AL-Tracker.html`](dist/AL-Tracker.html) herunterladen.
2. Per Doppelklick in **Chrome oder Edge** öffnen. Es braucht keine Installation und kein Konto.
3. Am Ende der Lektion als `.altracker`-Datei speichern, zum Beispiel in OneDrive.

| Song | Phrase |
|---|---|
| ![Song](docs/bilder/song.png) | ![Phrase](docs/bilder/phrase.png) |

## Online öffnen (GitHub Pages)
Sobald das Repository öffentlich und GitHub Pages eingeschaltet ist:

| Für wen | Adresse |
|---|---|
| Startseite (Lehrpersonen, Eltern) | https://mrprimeminister6.github.io/AL-Tracker/ |
| Direkt zur App | https://mrprimeminister6.github.io/AL-Tracker/dist/AL-Tracker.html |

Die Startseite (`index.html`) liest die Versionsnummer selbst aus `CHANGELOG.md`. Schritte zum Einschalten: [docs/veroeffentlichen.md](docs/veroeffentlichen.md).

## Was die App kann
- **Drei Ansichten:** SONG, PHRASE und INSTR.
- **4 Spuren**, 32 Phrasen mit je 16 Schritten, 16 Instrumente.
- **5 Klangerzeuger:** PULS, WELLE, FM, RAUSCHEN, TROMMEL, jeder mit eigenen Patches.
- **4 Effekte:** ARP, WDH, AUS, RUT.
- **Lernpfad mit 9 Missionen**, danach freies Studio. Lehrpersonen können mit einem Code alles freischalten.
- **Eingabe** mit Tastatur, Maus oder Finger (Tippen und Ziehen).
- **Speichern** als `.altracker`-Datei, automatisches Zwischenspeichern im Browser.
- **Zwei Looks:** M8 (dunkel) und Game Boy (grün).

## Aufbau
- `dist/AL-Tracker.html`: die ganze App in einer Datei.
- `index.html`: Startseite für GitHub Pages.
- `docs/bilder/`: Bildschirmfotos (1366×768).

## Lizenz
**Frei nutzbar für Schulen:** [CC BY-NC 4.0](LICENSE). Nutzen, weitergeben und anpassen ist erlaubt, wenn die Herkunft genannt wird und die App nicht kommerziell verwendet wird. Name und Logo des Schulhauses Altstetterstrasse sind ausgenommen.
