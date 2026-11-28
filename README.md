# AL-Podcast-Studio

Eine einfache Podcast-App für Schulkinder – entwickelt mit Claude am Schulhaus Altstetterstrasse, Zürich.
Aktuelle Version: **Alpha 0.19** (Änderungen: [CHANGELOG.md](CHANGELOG.md))

## Benutzen
1. [`dist/AL-Podcast-Studio.html`](dist/AL-Podcast-Studio.html) herunterladen.
2. Per Doppelklick in **Chrome oder Edge** öffnen. Es braucht kein Internet und keine Installation.
3. Projekt anlegen und die drei Schritte durchgehen: **Planen → Aufnehmen → Schneiden**.

Gespeichert wird als ZIP-Datei («Projektname_JJJJ-MM-TT_HH-MM.zip»), auf Wunsch direkt in einen gewählten Ordner (z.B. OneDrive). Fürs Mithören beim Aufnehmen braucht es ein Headset.

## Online öffnen (GitHub Pages)

Sobald GitHub Pages eingeschaltet ist, läuft die App direkt im Browser unter:

**https://mrprimeminister6.github.io/AL-Podcast-Studio/**

Einschalten: im Repo auf *Settings → Pages*, bei *Source* «Deploy from a branch» wählen, Branch `main` und Ordner `/ (root)`, dann *Save*. Die Seite `index.html` im Hauptordner leitet direkt zur App weiter. Die Datei `.nojekyll` sorgt dafür, dass GitHub die Dateien unverändert ausliefert.

## Was die App kann
- **Planen:** Notizen, Ablauf, eigene Dateien
- **Aufnehmen:** Einstellungen prüfen, Aufnahme-Studio mit Ablauf und Timer, dezente Stimm-Klänge, Stimmhöhe
- **Schneiden:** zwei Spuren, Zoom, Rückgängig, Jingles nach Themen, Loops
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
python3 tests/mobile.py   # Safari/iPhone-Fenster
```

Mehr zum Aufbau: [docs/code-aufbau.md](docs/code-aufbau.md) · Stand und offene Punkte: [docs/versionen.md](docs/versionen.md)
