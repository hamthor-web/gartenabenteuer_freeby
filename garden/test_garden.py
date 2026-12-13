"""Run after build.py with CHROMIUM set to the browser executable."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
    t=browser.new_page(viewport=dict(width=393,height=760),reduced_motion="reduce")
    t.set_default_timeout(10000)
    t.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
    def hit(label='Weiter'):
        t.get_by_role('button',name=label,exact=True).click()
    hit('Ohne Namen spielen');hit('Spiel beginnen');hit()
    t.locator('.chest').first.click();hit()
    for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
        t.set_viewport_size(dict(width=w,height=h))
        for f in range(3):
            for zoom in [55,100]:
                t.evaluate('(z)=>setScale(z)',zoom);t.wait_for_timeout(160)
                assert t.evaluate("floating.getBoundingClientRect().bottom<root.querySelector('.door').getBoundingClientRect().top"),(w,h,f,zoom)
            hit('Schriftgröße ändern')
    print('PASS Türen',flush=True)
    t.set_viewport_size(dict(width=393,height=760))
    for leaf in range(3):
        t.evaluate("""leaf=>begin({chosen:'rot',order:['rot','gelb','blau'],selected:0,seedQuest:true,freed:false,meetings:0,
          checkpoint:{step:'visit',place:'wiese'},places:[['wiese',{pairs:[0,1,2],open:[],deck:[],leaf,met:true}]]})""",leaf)
        hit()
        names=['Linkes Blatt','Mittleres Blatt','Rechtes Blatt']
        hit(names[(leaf+1)%3])
        assert t.locator('#feedback').inner_text()
        hit('Den Häkelgeist fragen')
        hit('Hast du dich auch schon mal unter einem Blatt versteckt?');hit()
        hit('Weitere Fragen');hit('Gibst du mir einen Tipp?');hit();hit()
        hit(names[leaf]);hit();hit()
        assert t.locator('.collectSeed').evaluate('el=>el.style.left')==['34%','62%','81%'][leaf]
        hit('Leuchtsamen aufheben')
        t.locator('#actions button').first.wait_for()
        assert t.evaluate('''()=>{
          const a=root.querySelector('.hero-shell').getBoundingClientRect()
          const b=root.querySelector('[aria-label="Schmetterling"]').getBoundingClientRect()
          return a.right<b.left||b.right<a.left||a.bottom<b.top||b.bottom<a.top
        }'''),leaf
        hit()
        assert t.evaluate('visits.get(destinations.wiese).hasSeed')
        hit();hit()
        t.wait_for_timeout(120)
        assert t.evaluate('''()=>{
            const actors=['.hero-shell','.friend','[aria-label="Schmetterling"]'].map(q=>root.querySelector(q).getBoundingClientRect())
            return actors.every((a,i)=>actors.slice(i+1).every(b=>a.right<b.left||b.right<a.left||a.bottom<b.top||b.bottom<a.top))
        }'''),leaf
        if os.environ.get('SHOTS'):t.screenshot(path=f'/tmp/meadow{leaf}.png')
        hit();hit();hit('Zurück zur Höhle');hit();hit()
        t.wait_for_function("floating.textContent=='Bist du noch da?'")
        assert t.evaluate("root.querySelector('.hero-shell canvas').dataset.direction")=='rechts'
        if os.environ.get('SHOTS'):t.screenshot(path=f'/tmp/cave{leaf}.png')
        print('PASS',names[leaf],flush=True)
    t.evaluate("adventure(false,{step:'wall'})");hit();hit();hit()
    hit('Rechte Tür');assert 'drehen' in t.locator('#feedback').inner_text()
    hit('Linke Tür');assert 'passt' in t.locator('#story').inner_text()
    print('PASS Bildauswahl')
    browser.close()
