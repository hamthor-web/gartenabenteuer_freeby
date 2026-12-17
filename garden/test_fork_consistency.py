"""Regression: the wide garden and well close-up use matching versioned art, even offline."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os, threading, functools, http.server, hashlib, re
garden=Path(__file__).parent
root=garden/'out/web'
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
    expected={}
    for n,name in [('01','weggabelung-ranke.webp'),('16','brunnen-ranke.webp')]:
        art=(garden.parent/'assets/landschaften'/name).read_bytes()
        digest=hashlib.sha256(art).hexdigest()
        filename=f'medien/{n}-{digest[:12]}.webp'
        assert (root/filename).read_bytes()==art
        assert (garden/f'out/assets/{n}.webp').read_bytes()==art
        assert filename in (root/'index.html').read_text()
        expected[filename]=digest
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
        c=b.new_context(viewport={'width':412,'height':915},has_touch=True,reduced_motion='reduce')
        p=c.new_page(); errors=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.goto(f'http://127.0.0.1:{server.server_port}/')
        p.evaluate('navigator.serviceWorker.ready.then(r=>r.scope)')
        p.wait_for_function("navigator.serviceWorker.controller!==null",timeout=60000)
        for filename,digest in expected.items():
            got=p.evaluate("""async path=>{const r=await caches.match(new URL(path,location.href));if(!r)return null;return [...new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer()))].map(x=>x.toString(16).padStart(2,'0')).join('')}""",filename)
            assert got==digest
        c.set_offline(True)
        p.reload(wait_until='domcontentloaded')
        p.get_by_role('button',name='Intro überspringen',exact=True).click()
        p.get_by_role('button',name='Ohne Namen spielen',exact=True).click()
        p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),chosen:'blau',checkpoint:{step:'fork'},places:[]}));launch(true)}""")
        def background(number):
            p.wait_for_function("""n=>{const im=landscape.querySelector('img.layer');return im?.naturalWidth===1672&&im.getAttribute('src').startsWith('medien/'+n+'-')}""",arg=number,timeout=20000)
        background('01')
        p.screenshot(path='/tmp/garden-fork-mobile.png')
        p.get_by_role('button',name='Linker Weg zum Brunnen',exact=True).click()
        p.get_by_role('button',name='Weiter',exact=True).click()
        background('16')
        p.get_by_role('button',name='Zur Weggabelung',exact=True).click()
        background('01')
        p.get_by_role('button',name='Rechter Weg zur Blumenwiese',exact=True).click()
        p.get_by_role('button',name='Weiter',exact=True).click()
        p.wait_for_function("landscape.querySelector('img.layer')?.getAttribute('src')==='medien/17.webp'")
        assert not errors, errors
        print('PASS: beide versionierten Kulissen offline geladen; Weggabelung → Brunnen → zurück → Blumenwiese, keine JS-Fehler')
        b.close()
finally:
    server.shutdown();server.server_close()
