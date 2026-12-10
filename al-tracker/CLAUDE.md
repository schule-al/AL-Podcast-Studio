# AL-Tracker – Arbeitsregeln für Claude

- **Keine Emojis** – weder in der App (Knöpfe, Meldungen, Texte) noch in Doku, Changelog, Commits oder Antworten –, ausser Nic erlaubt es ausdrücklich. Auch keine Symbol-Schriftzeichen als Ersatz-Icons (Entscheid 29.11.2026, gilt für alle AL-Apps).
  - Nachfragen ist erlaubt: «Darf ich hier Emojis verwenden?»
  - Sonst **eigene Icons zeichnen**: Inline-SVG (`viewBox="0 0 24 24"`, `stroke="currentColor"`, Linien, ohne Füllung).
  - Offen (Stand 30.11.2026): Die App enthält noch Emojis aus der Zeit vor diesem Entscheid. Beim nächsten Update durch eigene Icons ersetzen.
- Schweizer Rechtschreibung (ss statt ß), Sprache Deutsch.
- Jede ausgelieferte Version: nächste Nummer (x.y.z-alpha), kurzer Eintrag in `CHANGELOG.md` und im `CHANGELOG` in der App, fertige Datei nach `dist/AL-Tracker.html`, danach auf GitHub hochladen.
- Die App ist eine einzige HTML-Datei (`dist/AL-Tracker.html`), es gibt keinen Build-Schritt.
