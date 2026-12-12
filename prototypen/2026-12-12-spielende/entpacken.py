"""Erzeugt beide HTML-Dateien und trennt bei Bedarf die eingebetteten Medien."""
import hashlib
import pathlib
import re
import sys
import base64

folder = pathlib.Path(__file__).resolve().parent
parts = b''.join((folder / f'spiel-{i:02}').read_bytes() for i in range(9))
for suffix, name, checksum in [
    ('voll','Spielende','e275b4a1f77005c6903801235aa389ff7d897980c98501fcab9883daff1b9588'),
    ('ende','Nur-Ende','21e0e54f912bd950305fe1f8eb1f18d8ca8e7965e94a2c265d631d2cab708b3b')]:
    content = parts + (folder / suffix).read_bytes()
    if hashlib.sha256(content).hexdigest() != checksum:
        raise ValueError(f'Prüfsumme für {name} stimmt nicht.')
    target = folder / f'Gartenprobe-{name}.html'
    if target.exists() and target.read_bytes() != content:
        raise FileExistsError(target)
    target.write_bytes(content)
    print(target.name)
    if '--medien' in sys.argv and suffix == 'voll':
        media = folder / 'medien'
        media.mkdir(exist_ok=True)
        for i,(ext,data) in enumerate(re.findall(rb'data:(?:image|video)/([a-z0-9]+);base64,([A-Za-z0-9+/=]+)',content)):
            path = media / f'{i:02}.{ext.decode()}'
            if not path.exists():
                path.write_bytes(base64.b64decode(data))
