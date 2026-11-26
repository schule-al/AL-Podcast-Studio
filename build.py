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
