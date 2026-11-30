# AL-Podcast-Studio – Arbeitsregeln für Claude

- **Keine Emojis** – weder in der App (Knöpfe, Meldungen, Texte) noch in Doku, Changelog, Commits oder Antworten –, ausser Nic erlaubt es ausdrücklich. Auch keine Symbol-Schriftzeichen wie ✓ ✕ ✎ ⚙ ⚠ ✂ als Ersatz-Icons (Entscheid 29.11.2026).
  - Nachfragen ist erlaubt: «Darf ich hier Emojis verwenden?»
  - Sonst **eigene Icons zeichnen**: in der App über `PIC` / `pico(name)` (SVG, `viewBox 0 0 24 24`, Linien, `stroke="currentColor"`).
  - Auch erlaubt: fragen «Soll ich Icons generieren?» und darauf hinweisen, dass eigene Icons mehr Ressourcen brauchen als Emojis.
- Schweizer Rechtschreibung (ss statt ß), Sprache Deutsch.
- Arbeitsweise, Versionen und Tests: siehe `docs/versionen.md` (Abschnitt «Arbeitsweise»).
- **Speicherfunktion (Safe Manager, Entscheid 30.11.2026):** Ändert sich etwas daran, wie gespeichert wird (Projektdatei `.alpod`/`projekt.json`, Browser-Speicher IndexedDB, Einstellungen), Nic **vorher ausdrücklich darauf hinweisen**: was sich ändert und ob alte Speicherstände noch vollständig übernommen werden.
  - Alte Stände müssen immer weiter öffnen. Prüfen mit `python3 tests/altstaende.py` (muss vor jeder Auslieferung OK sein).
  - Nach jeder Format-Änderung einen neuen Teststand anlegen: `python3 tests/altstaende_erstellen.py src/app.html <version>`.
  - Lässt sich ein alter Stand nicht mehr automatisch übernehmen: einen Umwandler (Safe Manager) bauen, der alte Stände auf die neueste Version bringt – in der App beim Öffnen, damit die Kinder nichts tun müssen. Details: `docs/versionen.md`, Abschnitt «Speicherformat und Safe Manager».
