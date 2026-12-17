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
# Freigegebene Brunnenkulisse: Archiv bleibt unverändert; alle drei Builds nutzen dieselbe Grafik.
well=(here.parent/'assets'/'landschaften'/'brunnen-ranke.webp').read_bytes()
data['16.webp']='data:image/webp;base64,'+base64.b64encode(well).decode('ascii')
(assets/'16.webp').write_bytes(well)
# The wide fork view must show the same garden geography as the well close-up.
fork=(here.parent/'assets'/'landschaften'/'weggabelung-ranke.webp').read_bytes()
data['01.webp']='data:image/webp;base64,'+base64.b64encode(fork).decode('ascii')
(assets/'01.webp').write_bytes(fork)
source=(here/'index.html').read_text(encoding='utf8')
# Embed the cleaned question followed by the unchanged original echo.
echo=(here/'brunnen-frage-echo.mp3').read_bytes()
source=source.replace('@@cave-echo@@','data:audio/mpeg;base64,'+base64.b64encode(echo).decode('ascii'))
for file in ['start.css','start.html','start.js']:
 source=source.replace('@@'+file+'@@',(here/file).read_text(encoding='utf8'))
for name,kind in [('KoshiIntro.m4a','audio/mp4'),('Buecherwand.mp4','video/mp4'),('Buecherwand.webp','image/webp')]:
 data[name]='data:'+kind+';base64,'+base64.b64encode((here/name).read_bytes()).decode()
import shutil,json
web=out/'web'
shutil.copytree(here/'web',web,dirs_exist_ok=True)
page=source.replace('</head>',(web/'head.html').read_text()+'</head>')
(web/'head.html').unlink()
media=web/'medien'
media.mkdir(exist_ok=True)
# Explicitly cache the original recording for PWA media requests.
echo_name='jemand-echo-frage-'+hashlib.sha256(echo).hexdigest()[:12]+'.mp3'
for stale in media.glob('jemand-echo-*.mp3'):stale.unlink()
(media/echo_name).write_bytes(echo)
page=page.replace('@@cave-echo-file@@','medien/'+echo_name)
source=source.replace('@@cave-echo-file@@','')
# Version both coordinated backgrounds to avoid old PWA cache entries.
versioned={'01.webp':fork,'16.webp':well}
for name in versioned:
 (media/name).unlink(missing_ok=True)
 for stale in media.glob(Path(name).stem+'-*'+Path(name).suffix):stale.unlink()
for name,uri in data.items():
 web_name=Path(name).stem+'-'+hashlib.sha256(versioned[name]).hexdigest()[:12]+Path(name).suffix if name in versioned else name
 (media/web_name).write_bytes(base64.b64decode(uri.split(',')[1]))
 page=page.replace('@@'+name+'@@','medien/'+web_name)
for weight in ['Regular','Bold']:
 font=(here/'fonts'/f'Andika-{weight}.ttf').read_bytes()
 name=f'Andika-{weight}.ttf'
 (media/name).write_bytes(font)
 page=page.replace(f'@@font-{weight}@@','medien/'+name)
 source=source.replace(f'@@font-{weight}@@','data:font/ttf;base64,'+base64.b64encode(font).decode('ascii'))
for mode in ['android','html']:
 text=re.sub(r'@@((?:[0-9]+|Buecherwand|KoshiIntro)[.][a-z0-9]+)@@',lambda m:m[1] if mode=='android' and not m[1].endswith(('.mp4','.webm','.m4a')) else data[m[1]],source)
 assert '@@' not in text
 (assets/'index.html' if mode=='android' else out/'Gartenabenteuer.html').write_text(text,encoding='utf8')

assert '@@' not in page
(web/'index.html').write_text(page,encoding='utf8')
(web/"garten.html").write_text(page,encoding="utf8")
files=sorted(f for f in web.rglob('*') if f.is_file() and f.name!='sw.js')
worker=web/'sw.js'
digest=hashlib.sha256(worker.read_bytes())
for f in files:
 digest.update(f.read_bytes())
worker.write_text(worker.read_text().replace('@@version@@',digest.hexdigest()[:16]).replace('/*files*/',json.dumps([str(f.relative_to(web)) for f in files])))
