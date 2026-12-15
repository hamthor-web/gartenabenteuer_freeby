"""Build first. Test the film, navigation, independent controls and resume."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
 p=b.new_page(viewport=dict(width=390,height=844),reduced_motion='no-preference')
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(7000)
 def hit(label):p.get_by_role('button',name=label,exact=True).click()
 p.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
 assert p.locator('#welcome').is_hidden()
 p.wait_for_function('proFilm.currentTime>.25')
 p.screenshot(path='/tmp/first.jpg')
 p.wait_for_function('proFilm.ended',timeout=23000)
 hit('Weiter')
 p.screenshot(path='/tmp/gaze.jpg')
 hit('Weiter')
 assert p.evaluate("""()=>{
  const leaf=document.querySelector('#proLeaf'),anim=leaf.getAnimations()[0];
  const mid=document.querySelector('#proBook').getBoundingClientRect();
  const centre=mid.left+mid.width/2;
  anim.pause();anim.currentTime=100;
  const right=leaf.getBoundingClientRect().right;
  anim.currentTime=970;
  const left=leaf.getBoundingClientRect().left;
  anim.play();return right>centre+25 && left<centre-25;
 }""")
 p.wait_for_timeout(1250);p.screenshot(path='/tmp/book.jpg')
 for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
  p.set_viewport_size(dict(width=w,height=h))
  for f in range(3):
   width=p.locator('#proArt').bounding_box()['width']
   hit('Schriftgröße ändern')
   assert abs(width-p.locator('#proArt').bounding_box()['width'])<1
   for z in range(3):
    hit('Bildgröße ändern')
    assert p.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth+1&&[...prologue.querySelectorAll('button')].every(el=>el.offsetHeight>=44)""")
  print(w,h,'OK',flush=True)
 hit('Weiter');p.wait_for_timeout(1800);hit('Weiter')
 p.screenshot(path='/tmp/final.jpg')
 hit('Zurück');hit('Weiter');hit('Na klar!')
 def check_doors():
  assert p.evaluate('''() => {
   const layers = id => Array.from(document.querySelectorAll(id+' img'), i=>i.getAttribute('src'));
   const intro = layers('#proGarden'), welcome = layers('#welcomeGarden');
   return intro.length===5 && intro.every((url,i)=>welcome[i]===url)
     && welcome.filter(url=>url===A.closed).length===3
     && document.body.scrollWidth<=innerWidth;
  }''')
 check_doors()
 hit('Ohne Namen spielen');hit('Kind wechseln');check_doors()
 hit('Ohne Namen spielen');check_doors();hit('Spiel beginnen')
 p.locator('.chest').first.click()
 assert p.evaluate("phase==='door'&&prologue.hidden")
 p.reload();hit('Intro überspringen');hit('Spiel fortsetzen')
 assert p.evaluate("phase==='door'&&prologue.hidden")
 hit('Informationen und Kontakt')
 p.get_by_text('Warum eigentlich ein Würstchen?').click()
 assert 'Reinhard Mey' in p.locator('#panel').inner_text()
 assert not errors,errors
 print('PASS intro')
 b.close()
