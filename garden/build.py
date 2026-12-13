"""Build offline HTML and the asset folder used by Android. No third-party modules."""
from pathlib import Path
import re,base64,hashlib,sys
here=Path(__file__).resolve().parent
archive=here.parent/'prototypen/2026-12-12-spielende'
base=Path(sys.argv[1]) if len(sys.argv)>1 else None
original=base.read_bytes() if base else b''.join((archive/f'spiel-{i:02}').read_bytes() for i in range(9))+(archive/'voll').read_bytes()
assert hashlib.sha256(original).hexdigest()=='e275b4a1f77005c6903801235aa389ff7d897980c98501fcab9883daff1b9588'
out=here/'out'
assets=out/'assets'
assets.mkdir(parents=True,exist_ok=True)
data={}
for i,m in enumerate(re.finditer(rb'data:(?:image|video)/([a-z0-9]+);base64,([A-Za-z0-9+/=]+)',original)):
 name=f'{i:02}.'+m[1].decode()
 data[name]=m[0].decode()
 if name.endswith(('.webm','.mp4')):(assets/name).unlink(missing_ok=True)
 else:(assets/name).write_bytes(base64.b64decode(m[2]))
assert len(data)==29
source=(here/'index.html').read_text(encoding='utf8')
# Embed Heike's approved cave echo in both offline builds.
source=source.replace('@@cave-echo@@','data:audio/mpeg;base64,'+base64.b64encode((here/'jemand-echo.mp3').read_bytes()).decode('ascii'))
for file in ['start.css','start.html','start.js']:
 source=source.replace('@@'+file+'@@',(here/file).read_text(encoding='utf8'))
for weight in ['Regular','Bold']:
 font=(here/'fonts'/f'Andika-{weight}.ttf').read_bytes()
 source=source.replace(f'@@font-{weight}@@','data:font/ttf;base64,'+base64.b64encode(font).decode('ascii'))
for mode in ['android','html']:
 text=re.sub(r'@@([0-9]+[.][a-z0-9]+)@@',lambda m:m[1] if mode=='android' and not m[1].endswith(('.mp4','.webm')) else data[m[1]],source)
 assert '@@' not in text
 (assets/'index.html' if mode=='android' else out/'Gartenabenteuer.html').write_text(text,encoding='utf8')
