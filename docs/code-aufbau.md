# Code-Aufbau: ein Programm, zwei Marken

Stand: Alpha 0.19 · Code in `src/app.html`, fertige Datei in `dist/`, Schweiz-Marke pausiert in `brands/pausiert/`

## Prinzip
- **Ein gemeinsamer Code** (`src/app.html`): HTML, CSS, JavaScript und die eingebetteten Tutorialvideos. Er enthält keinen Markennamen und kein Logo.
- **Marken-Dateien** (`brands/al.json`, `brands/pausiert/ch.json`): Name, Dateiname, angebotene Themes, Logo (SVG mit Platzhalter `{ID}` für eindeutige IDs).
- **Build** (`build.py`): setzt pro Marke nur den Block zwischen `<!-- BRAND:START -->` und `<!-- BRAND:END -->` ein (`window.BRAND={…}`) und prüft, dass alle Varianten ausserhalb dieses Blocks identisch sind.
- **Test** (`tests/smoke.py`): headless Chrome prüft je Variante Start, Marke, Themes, Speicherordner, Aufnahme, Schnitt, Rückgängig, Hilfe-Modus, ZIP speichern und wieder öffnen.

Der gemeinsame Code liest zur Laufzeit `window.BRAND`: Titel, Name (`[data-brand-name]`), Logos (`[data-brand-logo]`), Favicon, erlaubte Themes. Version steht in `window.APP` (gemeinsam).

## Wiederherstellen ohne diese Arbeitsumgebung
Jede ausgelieferte HTML-Datei enthält den kompletten gemeinsamen Code. Um die andere Variante zu erzeugen, genügt es, den Block zwischen `<!-- BRAND:START … -->` und `<!-- BRAND:END -->` durch den Block der anderen Marke zu ersetzen:

```
<script>window.BRAND={"id":…,"name":…,"themes":[…],"logo":"<svg …>"};</script>
```

## brands/al.json
```json
{"id": "al", "name": "AL-Podcast-Studio", "file": "AL-Podcast-Studio.html", "themes": ["standard", "altstetten", "kontrast"]}
```
Logo AL (R1):
```svg
<svg viewBox="0 0 250 250"><circle cx="125" cy="125" r="118" fill="#1f4fa6"/><rect x="68" y="22" width="114" height="160" rx="57" fill="#111318"/><rect x="77" y="31" width="96" height="142" rx="48" fill="#fff"/><clipPath id="{ID}"><rect x="77" y="31" width="96" height="142" rx="48"/></clipPath><g clip-path="url(#{ID})"><svg x="70" y="60" width="112" height="110" viewBox="0 0 220 215">
   <g fill="#1f4fa6">
    <path d="M8 101H46V123H10Z"/><path d="M210 103L160 161L170 167L211 120Z"/>
    <path d="M98 166H152L162 180H78L90 172Z"/><path d="M107 182a13 13 0 0 1 26 0Z"/>
   </g>
   <g fill="none" stroke="#111318" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round">
    <path d="M75 20V31M75 31L57 77M75 31L90 75"/><path d="M45 87Q46 77 75 76Q103 77 104 89"/>
    <path d="M47 87V183M101 90V166"/><path d="M90 75L131 28L208 97"/><path d="M16 145H46"/>
    <path d="M78 180V206M162 180V197"/><path d="M107 206V182a13 13 0 0 1 26 0V206"/>
   </g>
   <g fill="#111318">
    <rect x="52" y="85" width="6" height="12" rx="1"/><rect x="66" y="84" width="9" height="12" rx="1"/><rect x="88" y="85" width="6" height="12" rx="1"/>
    <rect x="52" y="111" width="6" height="14" rx="1"/><rect x="66" y="110" width="9" height="14" rx="1"/><rect x="88" y="111" width="6" height="14" rx="1"/>
    <rect x="52" y="143" width="6" height="15" rx="1"/><rect x="66" y="142" width="9" height="15" rx="1"/><rect x="88" y="143" width="6" height="15" rx="1"/>
    <path d="M116 80v-6a3.5 3.5 0 0 1 7 0v6z"/><path d="M137 80v-6a3.5 3.5 0 0 1 7 0v6z"/>
    <path d="M103 104v-7a5 5 0 0 1 10 0v7z"/><path d="M125 104v-7a5 5 0 0 1 10 0v7z"/><path d="M148 104v-7a5 5 0 0 1 10 0v7z"/>
    <rect x="103" y="118" width="10" height="13" rx="1"/><rect x="125" y="118" width="10" height="13" rx="1"/><rect x="148" y="118" width="10" height="13" rx="1"/>
    <rect x="103" y="148" width="10" height="13" rx="1"/><rect x="125" y="148" width="10" height="13" rx="1"/><rect x="148" y="148" width="10" height="13" rx="1"/>
    <rect x="62" y="185" width="10" height="9" rx="1"/>
   </g>
   <path stroke="#fff" stroke-width="1.2" d="M108 118v13M130 118v13M153 118v13M108 148v13M130 148v13M153 148v13M70.5 84v12M70.5 110v14M70.5 142v15M103 124.5h10M125 124.5h10M148 124.5h10M103 154.5h10M125 154.5h10M148 154.5h10"/>
  </svg><path d="M113.0 65.9A6.5 6.5 0 0 1 113.0 74.6" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><path d="M103.4 74.6A6.5 6.5 0 0 1 103.4 65.9" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><path d="M116.4 62.9A11 11 0 0 1 116.4 77.6" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><path d="M100.0 77.6A11 11 0 0 1 100.0 62.9" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><path d="M119.7 59.9A15.5 15.5 0 0 1 119.7 80.6" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><path d="M96.7 80.6A15.5 15.5 0 0 1 96.7 59.9" fill="none" stroke="#1f4fa6" stroke-width="2.8" stroke-linecap="round"/><circle cx="108.2" cy="70.2" r="3.2" fill="#1f4fa6"/></g><path d="M48 128a77 77 0 0 0 154 0" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/><rect x="118" y="204" width="14" height="20" fill="#fff"/><rect x="88" y="221" width="74" height="12" rx="6" fill="#fff"/></svg>
```

## brands/ch.json
```json
{"id": "ch", "name": "Podcast-Studio", "file": "Podcast-Studio-Schweiz.html", "themes": ["standard", "kontrast"]}
```
Logo Schweiz:
```svg
<svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="58" fill="#ffd23f"/><rect x="44" y="18" width="32" height="54" rx="16" fill="#231c33"/><rect x="49" y="24" width="8" height="40" rx="4" fill="#4a3f63"/><path d="M34 56a26 26 0 0 0 52 0" fill="none" stroke="#231c33" stroke-width="7" stroke-linecap="round"/><rect x="56" y="82" width="8" height="16" fill="#231c33"/><rect x="40" y="96" width="40" height="8" rx="4" fill="#231c33"/><circle cx="94" cy="30" r="6" fill="#e2373f"/></svg>
```

## build.py
```python
"""Baut beide Versionen aus EINEM gemeinsamen Code.

src/app.html     gemeinsamer Programmcode (für alle Versionen gleich)
brands/*.json    Marke: Name, Logo, erlaubte Themes, Dateiname
dist/            fertige Dateien

Nur der Block zwischen <!-- BRAND:START --> und <!-- BRAND:END --> wird
pro Version ausgetauscht. Alles andere ist Byte für Byte identisch.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).parent
src = (ROOT / 'src' / 'app.html').read_text()
m = re.search(r'(<!-- BRAND:START[^>]*-->\n)(.*?)(<!-- BRAND:END -->)', src, re.S)
assert m, 'Marken-Block fehlt in src/app.html'

# Schutz: im gemeinsamen Code darf kein Markenname fest stehen
common = re.sub(r'<script type="text/plain" id="tutData\d">.*?</script>', '', src, flags=re.S)
for word in ['AL-Podcast']:
    assert word not in common, f'«{word}» steht fest im gemeinsamen Code'

out = []
for f in sorted((ROOT / 'brands').glob('*.json')):
    b = json.loads(f.read_text())
    block = '<script>window.BRAND=' + json.dumps(
        {k: b[k] for k in ('id', 'name', 'themes', 'logo')}, ensure_ascii=False
    ).replace('</', '<\\/') + ';</script>\n'
    html = src[:m.start(2)] + block + src[m.end(2):]
    target = ROOT / 'dist' / b['file']
    target.write_text(html)
    out.append((b['file'], len(html)))

# Kontrolle: ausserhalb des Marken-Blocks sind alle Dateien identisch
def strip(h):
    return re.sub(r'<!-- BRAND:START.*?<!-- BRAND:END -->', '', h, flags=re.S)
files = [(ROOT / 'dist' / n).read_text() for n, _ in out]
assert all(strip(x) == strip(files[0]) for x in files), 'Versionen weichen ausserhalb des Marken-Blocks ab!'
for n, size in out:
    print(f'{n:32s} {size/1e6:5.1f} MB')
print('OK: Gemeinsamer Code ist in allen Versionen identisch.')

```
