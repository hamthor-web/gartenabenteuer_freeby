"""Exercise real page restoration over HTTP, including a different earlier choice."""
import functools
import http.server
import os
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

out = Path(__file__).resolve().parent / "out"

def run(browser, url, portrait):
    page = browser.new_page(viewport={"width":412,"height":915} if portrait else {"width":960,"height":720}, reduced_motion="reduce",has_touch=True)
    page.set_default_timeout(20000)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url, timeout=60000)

    def hit(label):
        page.get_by_role("button", name=label, exact=True).click()

    def advance(label):
        for _ in range(60):
            page.wait_for_function("""label=>Array.from(document.querySelectorAll('#scene button,#actions button')).some(b=>!b.disabled&&!b.closest('[hidden],[inert]')&&b.getClientRects().length&&[label,'Weiter'].some(s=>s===b.textContent.trim()||s===b.getAttribute('aria-label')))""", arg=label)
            target=page.get_by_role("button",name=label,exact=True)
            if target.count() and target.first.is_enabled() and target.first.is_visible():
                target.first.click()
                return
            hit("Weiter")
        raise AssertionError(label)

    def signature():
        return page.evaluate("rewindSnapshot().key")

    def back(expected,swipe=False):
        expect(page.locator("#readBack")).to_be_enabled()
        origin=page.evaluate("performance.timeOrigin")
        start=page.evaluate("performance.now()")
        if swipe:
            box=page.locator('#scene').bounding_box()
            cdp=page.context.new_cdp_session(page)
            for kind,x in [('touchStart',70),('touchMove',115),('touchMove',235),('touchEnd',None)]:
                points=[] if x is None else [dict(x=x,y=box['y']+box['height']/2)]
                cdp.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=points))
        else:
            page.locator("#readBack").click()
        page.wait_for_function("typeof rewindRunning!=='undefined' && !rewindRunning && playing && !rewindOverlay",timeout=120000)
        assert not page.locator("dialog[open]").count()
        assert page.evaluate("performance.timeOrigin")==origin
        print("Zurück (ms)",round(page.evaluate("performance.now()")-start),flush=True)
        assert signature()==expected
        assert not errors, errors

    try:
        hit("Ohne Namen spielen")
        hit("Spiel beginnen")
        hit("Weiter")
        chest_page=signature()
        order=page.evaluate("order.slice()")
        page.locator(".chest").first.click()
        back(chest_page,swipe=portrait)
        assert page.evaluate("selected===-1 && chosen==='';")
        assert page.evaluate("order.slice()")==order
        page.locator(".chest").nth(1).click()
        assert page.evaluate("selected===1 && chosen===order[1]")
        hit("Weiter")
        hit("Weiter")
        door_page=signature()
        color=page.evaluate("chosen")
        page.locator('[data-door="'+color+'"]').click()
        back(door_page)
        page.locator('[data-door="'+color+'"]').click()
        advance("Sprich mit dem Häkelgeist")
        line1=signature()
        hit("Weiter")
        line2=signature()
        hit("Weiter")
        back(line2)
        back(line1)
        advance("Zum Brunnen")
        page.wait_for_function("phase==='walking-path' && document.querySelector('#actions button')")
        arrival=signature()
        hit("Weiter")
        page.wait_for_function("phase==='destination' && document.querySelector('#actions button')")
        back(arrival)
        advance("Den Häkelgeist fragen")
        question_menu=signature()
        hit("Was bedeutet „Eimer“?")
        question=signature()
        hit("Weiter")
        back(question)
        back(question_menu)
        hit("Mehr über den Häkelgeist")
        menu=signature()
        hit("Kannst du schwimmen?")
        back(menu)
        hit("Kann ich dich nicht in die Hosentasche stecken?")
        hit("Weiter")
        expect(page.locator("#scene .dialogue-balloon:not(.measure)")).to_contain_text("In welche denn?")
        assert not errors, errors
        for i,col in enumerate(('rot','gelb','blau')):
            page.evaluate("""([i,col])=>{
              chosen=col; font=i; applyFont();setScale([100,75,90][i]);
              adventure(false,{step:'wall'})
            }""",[i,col])
            for _ in range(3):hit('Weiter')
            page.locator('.doorChoices button').nth(i).click()
            assert page.locator('.brook-opening').count()==1
            assert page.locator('.brook-leaf .noteDoor').count()==1
            assert abs(page.evaluate("parseFloat(document.querySelector('.brook-opening').style.left)")-[3.7,41.55,79.8][i])<.1
            hit('Weiter')
            hit('Weiter')
            page.wait_for_function("checkpoint.step==='brook' && document.querySelector('.hero-shell canvas').dataset.direction==='links'")
            assert not errors,errors
        page.evaluate("adventure(false,{step:'tea'})")
        def table_state():
            return page.evaluate("""document.querySelector('canvas[aria-label^="Drei Filztassen"]').getContext('2d').getImageData(760,680,20,20).data.join(',')""")
        before=table_state()
        for _ in range(5):hit('Weiter')
        assert table_state()!=before
        assert 'röstet' in page.locator('#story').text_content()
        hit('Weiter')
        assert not errors,errors
        assert table_state()!=before
        print("PASS Filz-Teerunde",portrait,flush=True)
        print("PASS drei Flusstüren",portrait,flush=True)
        print("PASS interaktive Rücknavigation", "Hochformat" if portrait else "Querformat", flush=True)
    finally:
        page.close()

if __name__=="__main__":
    handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(out))
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=os.environ.get("CHROMIUM"),args=["--no-sandbox"])
            from test_install import run_install
            run_install(browser)
            for portrait in (False,True):
                run(browser,f"http://127.0.0.1:{server.server_port}/Gartenabenteuer.html",portrait)
            browser.close()
    finally:
        server.shutdown()

    import subprocess, sys
    for route in ('4','0','1'):
        subprocess.run([sys.executable,str(Path(__file__).with_name('test_game.py')),route],check=True)
