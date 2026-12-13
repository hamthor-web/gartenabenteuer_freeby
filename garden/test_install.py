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
        handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=tmp)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
        threading.Thread(target=server.serve_forever,daemon=True).start()
        page=browser.new_page()
        page.on('pageerror',lambda e: print('WEB ERROR',e))
        try:
            page.goto(f'http://127.0.0.1:{server.server_port}/ruecknavigation/')
            b=page.locator('#installGarden')
            b.wait_for(timeout=60000)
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
        finally:
            page.close()
            server.shutdown()
            server.server_close()
