"""Resume at a fork, revisit a shuffled task and change the route."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

def run(page, url, w,h):
    page.set_viewport_size(dict(width=w,height=h))
    page.set_default_timeout(16000)
    page.goto(url)
    def hit(label):
        page.get_by_role('button',name=label,exact=True).click()
    hit('Ohne Namen spielen')
    page.evaluate("""()=>{
      writeLocal(saveKey,serializeState({...gameState(),chosen:'gelb',checkpoint:{step:'fork'}}));
      showWelcome()
    }""")
    hit('Spiel fortsetzen')
    origin=page.evaluate('performance.timeOrigin')
    def key():
        return page.evaluate("rewindSnapshot().key")
    def back(target):
        page.locator('#readBack').click()
        page.wait_for_function('!rewindRunning && playing && !rewindOverlay',timeout=5500)
        assert page.evaluate('performance.timeOrigin')==origin
        assert target==key()
    hit('Weiter')
    fork=key()
    hit('Linker Weg zum Brunnen')
    hit('Weiter')
    hit('Weiter')
    page.get_by_role('button',name='der',exact=True).wait_for()
    task=key()
    hit('die')
    page.evaluate('font=2;applyFont();setScale(75);reserveGame()')
    back(task)
    hit('der')
    back(task)
    page.locator("#readBack").click()
    page.wait_for_function("!rewindRunning && phase==='destination'")
    page.locator('#readBack').click()
    page.wait_for_function("!rewindRunning && phase==='walking-path'")
    back(fork)
    hit('Rechter Weg zur Blumenwiese')
    hit('Weiter')
    page.wait_for_function("checkpoint.place==='wiese'")
    print('PASS',w,h,url[-32:],flush=True)

if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
            page=browser.new_page(has_touch=True,reduced_motion='reduce' if w!=768 else 'no-preference')
            run(page,(Path(__file__).parent/'out/assets/index.html').resolve().as_uri(),w,h)
            page.close()
        browser.close()
