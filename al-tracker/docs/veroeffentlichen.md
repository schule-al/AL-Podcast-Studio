# Veröffentlichen – Checkliste

Stand: 30.11.2026. Alles ist vorbereitet; veröffentlicht wird erst nach Nics Entscheid.

## Was schon bereit ist
- `index.html`: Startseite mit «App öffnen», «Herunterladen», Bildern und Hinweisen. Liest die Version automatisch aus `CHANGELOG.md`.
- `dist/AL-Tracker.html`: die App selbst, direkt verlinkbar.
- `.nojekyll`: GitHub liefert alle Dateien unverändert aus.
- `docs/bilder/`: Bildschirmfotos für Startseite und README.
- `LICENSE`: CC BY-NC 4.0 (frei nutzbar für Schulen).

## Vor dem Veröffentlichen klären
- **Lehrpersonen-Code:** Er steht im Code der App. In einem öffentlichen Repository kann ihn jedes Kind nachlesen und den Lernpfad überspringen. Lösung besprechen (z.B. Code in den Einstellungen selbst festlegen).
- **Emojis** durch eigene Icons ersetzen (siehe `CLAUDE.md`).

## Wenn wir veröffentlichen (ca. 5 Minuten)
1. GitHub: **Settings → General → Danger Zone → Change visibility → Make public** (falls noch privat).
2. **Settings → Pages**: *Source* «Deploy from a branch», Branch `main`, Ordner `/ (root)`, *Save*.
3. 1–2 Minuten warten, dann https://mrprimeminister6.github.io/AL-Tracker/ öffnen und testen.
4. Optional: rechts beim Zahnrad neben «About» die Website-Adresse eintragen.
