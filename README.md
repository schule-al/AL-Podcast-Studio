# AL-Podcast-Studio

![Titelbild](docs/bilder/titelbild.jpg)

Eine einfache Podcast-App für Schulkinder – entwickelt mit Claude am Schulhaus Altstetterstrasse, Zürich.
Aktuelle Version: **Alpha 0.24** (Änderungen: [CHANGELOG.md](CHANGELOG.md))

## Benutzen
1. [`dist/AL-Podcast-Studio.html`](dist/AL-Podcast-Studio.html) herunterladen.
2. Per Doppelklick in **Chrome oder Edge** öffnen. Es braucht kein Internet und keine Installation.
3. Projekt anlegen und die drei Schritte durchgehen: **Planen, Aufnehmen, Schneiden**.

Gespeichert wird als Projektdatei «Projektname_JJJJ-MM-TT_HH-MM.alpod» (innen ein ZIP; ältere .zip-Projekte gehen auch), auf Wunsch direkt in einen gewählten Ordner (z.B. OneDrive). Fürs Mithören beim Aufnehmen braucht es ein Headset.

## Online öffnen (GitHub Pages)

![Startseite des AL-Podcast-Studio](docs/bilder/start.png)

Sobald das Repository öffentlich und GitHub Pages eingeschaltet ist, gibt es zwei Adressen:

| Für wen | Adresse |
|---|---|
| Startseite (Lehrpersonen, Eltern) – mit Bildern, «App öffnen» und «Herunterladen» | https://schule-al.github.io/AL-Podcast-Studio/ |
| Direkt zur App (z.B. für die Kinder) | https://schule-al.github.io/AL-Podcast-Studio/dist/AL-Podcast-Studio.html |

Die Startseite (`index.html`) liest die Versionsnummer selbst aus `CHANGELOG.md` – sie muss bei neuen Versionen nicht angepasst werden. Die Datei `.nojekyll` sorgt dafür, dass GitHub alles unverändert ausliefert. Schritte zum Einschalten: [docs/veroeffentlichen.md](docs/veroeffentlichen.md).

| Planen | Aufnehmen | Schneiden |
|---|---|---|
| ![Planen](docs/bilder/planen.png) | ![Aufnehmen](docs/bilder/aufnehmen.png) | ![Schneiden](docs/bilder/schneiden.png) |

## Was die App kann
- **Planen:** Vorlagen, Ablauf, Notizen, eigene Dateien, Cover zeichnen, Planung per E-Mail an die Lehrperson
- **Aufnehmen:** Einstellungen prüfen, Aufnahme-Studio mit Ablauf und Timer, dezente Stimm-Klänge, Stimmhöhe
- **Schneiden:** zwei Spuren (bei Bedarf eine dritte), Zoom, Rückgängig, Jingles und Geräusche nach Themen, Loops, Musik weicht Sprache, lange Pausen kürzen, Fertig-Check, Lautstärke angleichen
- Hilfe-Modus, Tutorials, Themes (Standard, Altstetten, Hoher Kontrast)

## Zwei Varianten, ein Programm
Der gemeinsame Code liegt in `src/app.html`. Die Varianten unterscheiden sich nur im Marken-Block (Name, Logo, Themes):

| Variante | Marke | Status |
|---|---|---|
| AL-Podcast-Studio (Schule Altstetterstrasse) | `brands/al.json` | aktiv |
| Podcast-Studio (ganze Schweiz) | `brands/pausiert/ch.json` | pausiert bis zur Beta |

```
python3 build.py          # baut dist/<Variante>.html und prüft, dass der Code identisch ist
python3 tests/smoke.py    # Funktionstest (headless Chrome, Playwright)
python3 tests/screens.py  # Bildschirmgrössen
python3 tests/audio.py    # Jingles und Stimmhöhe
python3 tests/loops.py    # Loops
python3 tests/tracks.py   # freiwillige Spur 3
python3 tests/features.py # Geräusche, Vorlagen, E-Mail, Pausen, Ducking, Lautstärke, Fertig-Check, Cover
python3 tests/altstaende.py  # alte Speicherstände (0.13 bis heute) öffnen noch richtig
python3 tests/mobile.py   # Safari/iPhone-Fenster
```

Mehr zum Aufbau: [docs/code-aufbau.md](docs/code-aufbau.md) · Stand und offene Punkte: [docs/versionen.md](docs/versionen.md) · Veröffentlichen: [docs/veroeffentlichen.md](docs/veroeffentlichen.md)

## Lizenz
**Frei nutzbar für Schulen:** [CC BY-NC 4.0](LICENSE). Nutzen, weitergeben und anpassen ist erlaubt, wenn die Herkunft genannt wird und die App nicht kommerziell verwendet wird. Name und Logo des Schulhauses Altstetterstrasse sind davon ausgenommen.
