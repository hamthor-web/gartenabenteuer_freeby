"""Serve the Pages loader with the real game and check the installation UI."""
from pathlib import Path
import tempfile,shutil,base64,threading,functools,http.server
def run_install(browser):
    src=Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)
        web=base/'ruecknavigation'
        shutil.copytree(src/'web',web)
        (web/'garden').mkdir()
        for f in ['start.css','start.html','start.js']:
            shutil.copy(src/f,web/'garden'/f)
        (web/'garden/index.html').write_text((src/'index.html').read_text().replace('@@cave-echo@@','data:audio/mpeg;base64,'+base64.b64encode((src/'jemand-echo.mp3').read_bytes()).decode()))
        (base/'garden').mkdir()
        (base/'garden/fonts').symlink_to(src/'fonts')
        (base/'prototypen').symlink_to(src.parent/'prototypen')
        recovered=[]
        class Handler(http.server.SimpleHTTPRequestHandler):
            def do_GET(self):
                path=self.path.split('?')[0]
                name=path.split('/')[-1]
                if path.startswith('/prototypen/') and name in ('spiel-01','voll'):
                    self.send_response(200)
                    self.send_header('Content-Length','0')
                    self.end_headers()
                    return
                if path.startswith('/backup/'):
                    recovered.append(name)
                    self.path=path.replace('/backup/','/',1)
                super().do_GET()
        loader=web/'index.html'
        loader.write_text(loader.read_text().replace('https://raw.githubusercontent.com/hamthor-web/gartenabenteuer_freeby/cb7c346a76714c87f963ce0cc2b6faf9026b3c44/','/backup/'))
        handler=functools.partial(Handler,directory=tmp)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        page=browser.new_page()
        page.on('pageerror',lambda e: print('WEB ERROR',e))
        try:
            page.goto(f'http://127.0.0.1:{server.server_port}/ruecknavigation/')
            b=page.locator('#installGarden')
            b.wait_for(timeout=60000)
            assert sorted(recovered)==['spiel-01','voll'],recovered
            print('PASS Wiederherstellung zweier leerer Medienteile',flush=True)
            page.evaluate('navigator.serviceWorker.ready.then(r=>r.scope)')
            session=page.context.new_cdp_session(page)
            assert not session.send('Page.getAppManifest')['errors']
            print('Installability',session.send('Page.getInstallabilityErrors'),flush=True)
            for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
                page.set_viewport_size(dict(width=w,height=h))
                b.scroll_into_view_if_needed()
                assert b.evaluate('el=>el.offsetHeight>=44 && el.getBoundingClientRect().right<=innerWidth && el.getBoundingClientRect().left>=0')
            page.evaluate('window.gardenPrompt=null')
            b.click()
            page.locator('#panelBody button').last.click()
            page.evaluate("""()=>{const e=new Event('beforeinstallprompt',{cancelable:true});e.prompt=async()=>window.called=true;e.userChoice=Promise.resolve({outcome:'accepted'});window.dispatchEvent(e)}""")
            b.click()
            b.wait_for(state='hidden')
            assert page.evaluate('window.called')
            print('PASS Installieren',flush=True)
            def hit(name):
                page.get_by_role('button',name=name,exact=True).click()
            hit('Ohne Namen spielen')
            hit('Spiel beginnen')
            hit('Weiter')
            page.locator('.chest').first.click()
            hit('Weiter')
            hit('Weiter')
            page.evaluate('document.fonts.ready')
            for w,h in [(393,780),(780,393),(360,800),(800,360),(768,1024),(1024,768)]:
                page.set_viewport_size(dict(width=w,height=h))
                for font in range(3):
                    for zoom in (0,55,100):
                        page.evaluate('z=>setScale(z)',zoom)
                        page.wait_for_timeout(160)
                        assert page.evaluate('''()=>{
                          const b=floating.getBoundingClientRect(),r=root.getBoundingClientRect();
                          return floating.textContent==='Welche Tür öffnet mein Schlüssel?' &&
                           b.width>0 && b.bottom<=r.top && b.left>=0 && b.right<=innerWidth &&
                           root.querySelectorAll('.door').length===3 &&
                           [...root.querySelectorAll('.door')].every(d=>d.getBoundingClientRect().top>b.bottom)
                        }'''),(w,h,font,zoom)
                    hit('Schriftgröße ändern')
            print('PASS Denkblase über dem Bild, 54 Kombinationen',flush=True)
        finally:
            page.close()
            server.shutdown()
            server.server_close()
