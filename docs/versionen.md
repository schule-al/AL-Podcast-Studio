# Podcast-App: Versionen und Entwicklungsstand

Stand: 10.12.2026 · aktuelle Version: **Alpha 0.24**

## Zwei Varianten – ein Programm
Es gibt **einen gemeinsamen Programmcode**. Die beiden Varianten unterscheiden sich nur im Marken-Block (Name, Logo, angebotene Themes). Alles andere ist Byte für Byte identisch (wird beim Bauen automatisch geprüft). Details: `docs/code-aufbau.md`.

**Bis zur Beta pausiert (Entscheid 25.11.2026):** Während der Alpha wird nur die AL-Version gebaut, getestet und ausgeliefert. Die Schweiz-Version (`brands/pausiert/ch.json`) wird erst beim Beta-Start bzw. vor dem Release wieder gebaut und getestet. Das spart Rechenaufwand; der Code bleibt trotzdem für beide gleich.

| | AL-Podcast-Studio (Schule Altstetterstrasse) | Podcast-Studio (ganze Schweiz) – pausiert |
|---|---|---|
| Datei | AL-Podcast-Studio.html | Podcast-Studio-Schweiz.html |
| Name | AL-Podcast-Studio | Podcast-Studio |
| Logo | R1: Schulhaus im Mikrofon mit kleinen Funkwellen am Turm (blau/schwarz/weiss) | gelber Kreis, schwarzes Mikrofon, rote Lampe |
| Themes | Standard, Altstetten, Hoher Kontrast | Standard, Hoher Kontrast |

Projekte als ZIP lassen sich in beiden Varianten öffnen.

## GitHub
- Repository: `schule-al/AL-Podcast-Studio` (privat), seit Alpha 0.19 (26.11.2026) mit Code, fertiger Datei, Changelog und Doku.
- Jede neue Version wird dort hochgeladen (Code in `src/`, fertige Datei in `dist/`, Changelog, diese Übersicht).
- Startseite für GitHub Pages ist bereit (28.11.2026): `index.html` mit Bildern, «App öffnen» und «Herunterladen». Online erst, wenn das Repository öffentlich ist (kostenloses Konto). Schritte: `docs/veroeffentlichen.md`.
- Ob die App veröffentlicht wird, besprechen wir beim Beta-Start.

## Beim Beta-Start (Checkliste)
- **Mit Nic besprechen, ob und wie die App veröffentlicht wird.**
- Schweiz-Version wieder aktivieren, bauen, testen und ebenfalls auf GitHub hochladen.

## Zielgeräte
- **Hauptziel: Tablets/Laptops mit HD-Auflösung (1280×720, 1366×768) und eine Grösse darunter (1024×768)**, Windows, Edge und Chrome. Jedes Kind hat ein eigenes Gerät.
- Layout wird bei jeder Version automatisch geprüft für: 1920×1080, 1366×768, 1280×720, 1280×800, 1024×768 (keine seitliche Scrollleiste, Kopfzeile einzeilig, Aufnahme-Knopf ohne Scrollen sichtbar, Fenster-Knöpfe erreichbar).
- Safari/iPhone/iPad: nur Sonderregeln, die ausschliesslich in Safari gelten; das normale Layout bleibt für die Tablets ausgelegt.
- Synchronisation über OneDrive (kein Google Drive).
- Mac und Chromebook: noch nicht getestet (siehe Offene Punkte).

## Versionen
Was sich in jeder Version geändert hat, steht kurz im Changelog: `CHANGELOG.md` (dieselbe Liste in der App unter Einstellungen › «Was ist neu?»).

## Projektdatei und Dateinamen
- Projekte werden als **.alpod** gespeichert (ab 0.20, für beide Varianten gleich). Technisch ist das ein ZIP mit eigener Endung: Windows zeigt sie nicht als Ordner, die Kinder können nichts versehentlich auspacken. Umbenennen in .zip öffnet sie bei Bedarf als normales Archiv.
- Die App öffnet weiterhin auch ältere .zip-Projekte.
- Doppelklick-Öffnen geht erst mit der installierbaren Web-App (Datei-Zuordnung über Chrome/Edge) – Thema für die Beta.
- Alles, was gespeichert wird (Projektdatei, fertige WAV, WAV in der Projektdatei), heisst «Projektname_JJJJ-MM-TT_HH-MM» – Projektname zuerst, Datum und Uhrzeit am Schluss.

## Speicherformat und Safe Manager
Ziel: Kein Kind verliert Arbeit, wenn eine neue Version kommt. Bei jeder Änderung an der Speicherfunktion wird Nic vorher informiert (Regel in `CLAUDE.md`).

| Seit | Was | Alte Stände |
|---|---|---|
| 0.1 | Projektdatei als ZIP mit `projekt.json` (Plan, Spuren, Aufnahmen als WAV); Projekte zusätzlich im Browser-Speicher (IndexedDB «kinder-podcast-studio») | – |
| 0.13 | Browser-Speicher Version 2: zusätzlich Einstellungen (Speicherordner) | automatisch übernommen |
| 0.19 | Dateinamen mit Projektname und Datum | betrifft nur Dateinamen |
| 0.20 | Endung `.alpod` (innen weiterhin ZIP) | .zip öffnet weiterhin |
| 0.22 | Freiwillige Spur 3 (`track3` in projekt.json, nur wenn vorhanden) | ältere Stände ohne Spur 3 öffnen normal |
| 0.24 | Freiwillig: `cover.png` + `cover` in projekt.json, `plan.vorlage`, `duck:false` (nur wenn ausgeschaltet); Einstellung `teacherMail` im Browser | ältere Stände öffnen normal (ohne Cover, Musik weicht Sprache ist an) |

Bisher waren alle Änderungen **rückwärtskompatibel**: Neue Felder sind freiwillig, fehlende werden beim Öffnen ergänzt. Ein eigener Umwandler war darum noch nicht nötig.

**Automatischer Test (`tests/altstaende.py`):** Öffnet echte Speicherstände aus 0.13, 0.19, 0.20, 0.22 und 0.24 (Ordner `tests/altstaende/`) in der aktuellen Version – einmal als Projektdatei und einmal aus dem Browser-Speicher – und vergleicht Name, Plan, Aufnahmen samt Länge, alle Spuren mit Positionen und den WAV-Export.

**Wenn eine Änderung nicht rückwärtskompatibel ist:** Umwandler (Safe Manager) direkt in der App einbauen: `projekt.json` bekommt eine Formatnummer, beim Öffnen wird ein alter Stand Schritt für Schritt auf die neueste Form gebracht (aus Projektdatei und Browser-Speicher gleich). Das Original bleibt unverändert, bis neu gespeichert wird. Dazu neuen Teststand anlegen und den Test erweitern.

## Spuren
Spur 1 (Sprache) und Spur 2 (Jingles, Musik) sind immer da. **Spur 3 ist freiwillig** (ab 0.22): Knopf «+ Spur 3» unter den Spurnamen, entfernen mit dem x-Symbol (Rückfrage, wenn noch Teile darin liegen; Rückgängig möglich). Wird nur gespeichert, wenn sie existiert (`track3` in projekt.json).

## Funktionen ab 0.24 (Entscheid Nic, 10.12.2026)
Ausgewählt aus einem Vergleich mit Soundtrap, BandLab und Descript – bewusst ohne Cloud, Konten, Hochladen oder KI:
- Musik weicht Sprache (Ducking, Musik auf 30 %), Lautstärke angleichen beim Speichern (Ziel etwa -19 dB RMS, Spitzen max. -1 dB), Lange Pausen kürzen (ab 1,5 s).
- Geräusche-Kiste (10 selbst gerechnete Geräusche), Vorlagen beim Planen, Planung per E-Mail (mailto, öffnet das Mailprogramm), Fertig-Check, Cover zeichnen.
- Nicht umgesetzt: Hinweise der Lehrperson in der Zeitleiste (nicht gewählt).

## Klang-Grundsatz
Die App ist für Podcasts, keine Spass-Show: Stimm-Effekte bleiben dezent und angenehm (Studio-Klang, Raumklang, Sanftes Echo, Telefon), Stimmhöhe nur leicht (−4 bis +4 Halbtöne). Jingles sind kurze, angenehme Melodien, nach Themen sortiert (Allgemein, Jazz & Melodie, Wissen & News, Natur, Gaming), Lautstärke automatisch angeglichen.

**Loops (ab 0.18):** One-Shots (Intros, Outros, Akzente, alles mit Spannungsbogen) bleiben wie sie sind. Gleichmässige Melodien und Klangteppiche sind nahtlose Loops: Retro-Melodie, Sanfte Melodie, Jazz-Groove, Nachrichten-Hintergrund, Vogelgezwitscher, Bach, Wald, Regen. Beim Schneiden: + 1 Runde / − 1 Runde / «Bis zum Ende von Spur 1», Ausblenden ist standardmässig an.

## Arbeitsweise
- Jede ausgelieferte Version bekommt die nächste Nummer (Alpha 0.25, 0.26 …) und einen kurzen Changelog-Eintrag (Neu / Geändert / Behoben) – im Projekt, in der App und auf GitHub. Changelog insgesamt höchstens etwa 100 Zeilen.
- Während der Alpha: nur die AL-Version bauen und mit den automatischen Tests prüfen (Funktionen, Bildschirmgrössen, Safari-Fenster, Jingles/Klang, Loops, Dateinamen, Spur 3, alte Speicherstände, Funktionen ab 0.24). Ab Beta wieder beide Varianten. Die Benutzeroberfläche nur ab und zu von Hand kontrollieren.
- Im gemeinsamen Code keine Markennamen fest einbauen (das Build-Skript prüft das).
- Keine Emojis und keine Symbol-Schriftzeichen (Häkchen, Kreuz, Pfeile, Abspiel-Dreieck usw.) in App, Doku und Antworten, ausser Nic erlaubt es ausdrücklich (Entscheid 29.11.2026). Stattdessen gezeichnete Linien-Icons über `pico()`. Regeln für Claude auch in `CLAUDE.md`.
- Änderungen für einzelne Browser (z.B. Safari) nur gezielt für diesen Browser – nie auf Kosten der Tablets.
- Ab und zu bei Nic nachfragen: Konnte das Programm schon im Unterricht gebraucht werden? Sind wir bereit für die Beta?

## Offene Punkte
- Beta-Start: siehe Checkliste oben (Veröffentlichung, Schweiz-Version).
- MP3-Export (mit Cover im Player): braucht den Encoder «lamejs»; in der Arbeitsumgebung war das Laden von Paketen am 10.12.2026 gesperrt. Nachholen, sobald Paket-Installation erlaubt ist.
- Test auf Mac und Chromebook (Aufnahme + Speicherordner) – Test-Checkliste erstellen.
- Option: Version im Internet (installierbare Web-App) statt HTML-Datei – damit liessen sich .alpod-Dateien per Doppelklick öffnen.
- Testen auf einem Schul-Gerät: Funktioniert «Ordner wählen», wenn die App als Datei per Doppelklick geöffnet wird? Bietet Edge/Chrome «Bei jedem Besuch erlauben» an?
- Auf Tablets mit Touch testen: Ziehen von Bausteinen und Teilen in der Zeitleiste mit dem Finger (die Knöpfe +1/+2 und «früher/später» funktionieren in jedem Fall).
- Neue Jingles, Loops und Stimm-Klänge von Ohr prüfen (bisher nur technisch gemessen).
- Tutorialvideos zeigen noch einen älteren Stand (vor Alpha 0.4) und den alten Namen.
