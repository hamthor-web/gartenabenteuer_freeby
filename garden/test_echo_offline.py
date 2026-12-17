"""Verify the delayed question-and-echo sequence offline, including an autoplay rejection."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib, os, threading, functools, http.server
garden=Path(__file__).parent
root=garden/'out/web'
original=(garden/'brunnen-frage-echo.mp3').read_bytes()
digest=hashlib.sha256(original).hexdigest()
url='medien/jemand-echo-frage-'+digest[:12]+'.mp3'
assert (root/url).read_bytes()==original
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
        for reject in (False,True):
            c=b.new_context(viewport={'width':412,'height':915},has_touch=True,is_mobile=True,reduced_motion='reduce')
            p=c.new_page(); errors=[]
            p.on('pageerror',lambda e: errors.append(str(e)))
            p.goto(f'http://127.0.0.1:{server.server_port}/')
            p.evaluate('navigator.serviceWorker.ready.then(r=>r.scope)')
            p.wait_for_function('navigator.serviceWorker.controller!==null',timeout=60000)
            got=p.evaluate("""async path=>{const r=await caches.match(new URL(path,location.href));return [...new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer()))].map(x=>x.toString(16).padStart(2,'0')).join('')}""",url)
            assert got==digest
            c.set_offline(True)
            p.reload(wait_until='domcontentloaded')
            p.get_by_role('button',name='Intro überspringen',exact=True).click()
            p.get_by_role('button',name='Ohne Namen spielen',exact=True).click()
            p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),chosen:'gelb',checkpoint:{step:'visit',place:'brunnen'},places:[['brunnen',{step:4,discovered:true,raised:true,route:''}]]}));launch(true)}""")
            p.get_by_role('button',name='Ich steige in den Brunnen.',exact=True).click()
            p.get_by_role('button',name='Weiter',exact=True).click()
            p.wait_for_function("document.querySelector('#story').textContent.startsWith('Kurz über dem Wasser')")
            p.evaluate("""reject=>{window.echoCount=0;window.echoStarted=-1; caveEcho.addEventListener('playing',()=>{echoCount++;echoStarted=performance.now()}); if(reject){let first=true;const play=caveEcho.play.bind(caveEcho);caveEcho.play=()=>{if(first){first=false;return Promise.reject(new DOMException('Autoplay test','NotAllowedError'))}return play()}}}""",reject)
            p.get_by_role('button',name='Weiter',exact=True).click()
            p.wait_for_function("echoPage && floating.textContent.includes('Ist da jemand?')")
            # The question is visible and the echo remains silent during the reading pause.
            assert p.evaluate("caveEcho.paused && echoCount===0")
            p.wait_for_timeout(1500)
            assert p.evaluate("caveEcho.paused && echoCount===0")
            retry=p.get_by_role('button',name='Echo anhören',exact=True)
            assert not retry.is_visible()
            if reject:
                retry.wait_for(timeout=7000)
                assert p.evaluate('echoCount===0')
                before=p.evaluate('rewindJournal.length')
                retry.click()
                p.wait_for_function('caveEcho.currentTime>.1&&!caveEcho.paused')
                assert p.evaluate('rewindJournal.length')==before
            else:
                p.wait_for_function('caveEcho.currentTime>.1&&!caveEcho.paused',timeout=9000)
                assert not retry.is_visible()
            assert p.evaluate('echoCount===1')
            assert p.evaluate('caveEcho.duration')>6.0
            p.wait_for_function('caveEcho.currentTime>2.0 && !caveEcho.paused',timeout=8000)
            assert p.evaluate('echoCount===1') # same continuous recording into the echo
            assert p.evaluate('caveEcho.src.includes("jemand-echo-")')
            p.get_by_role('button',name='Weiter',exact=True).click()
            assert p.evaluate('caveEcho.paused && caveEcho.currentTime===0')
            p.get_by_role('button',name='Zurück',exact=True).click()
            p.wait_for_function("echoPage && !rewindRunning && caveEcho.currentTime>.1",timeout=60000)
            assert p.evaluate('echoCount===2')
            assert not errors,errors
            print('PASS offline: spoken question, immediate echo, reading pause, '+('blocked autoplay recovery' if reject else 'automatic playback')+', stop and replay on Back',flush=True)
            c.close()
        b.close()
finally:
    server.shutdown();server.server_close()
