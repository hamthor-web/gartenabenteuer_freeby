"""Check moving bat, rider, cargo and legibility in both orientations after build.py."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
    t=browser.new_page(has_touch=True)
    t.goto((Path(__file__).parent/'out/Gartenabenteuer.html').resolve().as_uri())
    def hit(label):
        t.get_by_role('button',name=label,exact=True).click()
    hit('Ohne Namen spielen')
    hit('Spiel beginnen');hit('Intro überspringen')
    t.evaluate('document.fonts.ready')
    for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
        t.set_viewport_size(dict(width=w,height=h))
        for font in range(3):
            for zoom in (55,100):
                t.evaluate('(z)=>setScale(z)',zoom)
                t.wait_for_timeout(80)
                assert t.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth &&
                  [...document.querySelectorAll('main button,main summary,main h1,#story')].filter(e=>e.offsetWidth)
                    .every(e=>getComputedStyle(e).fontFamily.startsWith('Andika')&&e.scrollWidth<=e.clientWidth+2)"""),(w,h,font,zoom)
            hit('Schriftgröße ändern')
    for step,pot in [('flight',True),('flight',False),('planting',False)]:
        t.evaluate("([step,pot])=>adventure(false,{step,pot,extra:[0,1,2]})",[step,pot])
        if step=='planting':hit('Weiter');hit('Weiter');hit('Zurück in den Garten')
        hit('Weiter')
        t.wait_for_function("()=>document.querySelector('.carrier')&&Math.abs(parseFloat(root.querySelector('.hero-shell').style.left)-48)<6")
        assert t.evaluate("root.querySelector('.hero-shell canvas').dataset.direction")==('links' if step=='planting' else 'rechts')
        assert t.evaluate("""()=>{
          const bat=landscape.querySelector('.carrier'),hero=root.querySelector('.hero-shell'),cargo=landscape.querySelector('.seedGlow')||landscape.querySelector('canvas');
          const x=e=>parseFloat(e.style.left);
          return Math.abs(x(bat)-x(hero))<4&&Math.abs(x(cargo)-x(hero))<9&&
            bat.getContext('2d').getImageData(0,0,320,282).data.some(v=>v)
        }""")
        if os.environ.get('SHOTS'):
            t.locator('#scene').screenshot(path=f'/tmp/{step}{pot}.png')
        t.locator('.carrier').wait_for(state='detached')
        assert t.evaluate("parseFloat(root.querySelector('.hero-shell').style.left)")== (22 if step=='planting' else 73)
        print('PASS',step,pot)
    browser.close()
