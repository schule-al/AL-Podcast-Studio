# Veröffentlichen – Checkliste

Stand: 28.11.2026 (Alpha 0.19). Das Repository ist **privat**. Alles ist vorbereitet; veröffentlicht wird erst nach dem Entscheid beim Beta-Start.

## Warum es jetzt noch nicht online geht
Mit einem kostenlosen GitHub-Konto funktioniert GitHub Pages nur bei **öffentlichen** Repositories. Solange das Repository privat ist, ist die Online-Adresse nicht erreichbar. (Mit GitHub Pro ginge Pages auch privat – die Seite selbst wäre dann trotzdem für alle mit dem Link sichtbar.)

## Was schon bereit ist
- `index.html` – Startseite mit Logo, «App öffnen», «Herunterladen», drei Schritten mit Bildern und Hinweisen (Browser, Headset, Speichern, offline). Liest die Version automatisch aus `CHANGELOG.md`.
- `dist/AL-Podcast-Studio.html` – die App selbst, direkt verlinkbar.
- `.nojekyll` – GitHub liefert alle Dateien unverändert aus.
- `docs/bilder/` – Bildschirmfotos (1366×768) für Startseite und README.
- README mit beiden Adressen und Bildern.
- `LICENSE`: CC BY-NC 4.0 (frei nutzbar für Schulen, nicht kommerziell, Herkunft nennen).
- Geprüft: keine E-Mail-Adressen, Namen von Kindern oder anderen persönlichen Daten im Code; die Git-Geschichte enthält nur Programm-Dateien und Doku.

## Wenn wir veröffentlichen (ca. 5 Minuten)
1. Lizenz ist entschieden (28.11.2026): «frei nutzbar für Schulen», CC BY-NC 4.0, siehe `LICENSE`. Schullogo und -name sind ausgenommen.
2. Auf GitHub im Repository: **Settings › General**, ganz unten «Danger Zone», dann **Change visibility › Make public**.
3. **Settings › Pages**: bei *Source* «Deploy from a branch», Branch `main`, Ordner `/ (root)`, *Save*.
4. 1–2 Minuten warten, dann https://mrprimeminister6.github.io/AL-Podcast-Studio/ öffnen und testen: Startseite, «App öffnen», Mikrofon-Freigabe, Aufnahme, Projekt speichern.
5. Optional: Auf der Startseite des Repositorys rechts beim Zahnrad (*About*) die Website-Adresse eintragen und «Use your GitHub Pages website» anhaken.

## Gut zu wissen
- Sichtbar wird beim Öffentlichmachen **alles** im Repository, auch alte Versionen und die Commit-Absender (GitHub-Name, Apple-Relay-Adresse).
- Online (https) funktionieren Mikrofon und «Ordner wählen» oft zuverlässiger als beim Öffnen per Doppelklick.
- Die App lädt die Schrift «Fredoka» von Google Fonts. Ohne Internet wird automatisch eine Systemschrift verwendet. Falls der Datenschutz der Schule das verlangt, kann die Schrift eingebettet werden.
- Schweiz-Version: Beim Beta-Start wieder bauen und in `dist/` legen; dann auf der Startseite einen zweiten Knopf ergänzen.
