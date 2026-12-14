from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':1024,'height':768},reduced_motion='reduce',has_touch=True)
 errors=[]
 t.on('pageerror',lambda e: (errors.append(str(e)[:100]),print(str(e)[:110])))
 t.goto((Path(__file__).parent/'out'/'Gartenabenteuer.html').resolve().as_uri())
 t.set_default_timeout(12000)
 def click(s): t.get_by_role('button',name=s,exact=True).click()
 def snap(s):
  t.wait_for_timeout(150)
 def a(n):
  for i in range(n):click('Weiter')
 def profile(n):
  t.locator('#nickname').fill(n);click('Profil erstellen')
 def room(step,pot=True):
  t.evaluate("([step,pot])=>{chosen='gelb';adventure(false,{step,pot})}",[step,pot])
 def back():
  click('Zur Startseite'); t.locator('#panel button').last.click();t.wait_for_selector('#welcome')
 snap('home1');click('Informationen und Kontakt');snap('information');click('Weitere Spiele und Website für Eltern');t.locator('dialog input').fill('0');click('Weiter');assert t.locator('dialog a').count()==0
 t.locator('dialog input').fill(str(eval(t.locator('dialog label').inner_text().split('ist ')[1].replace('mal','*').replace('?',''))));click('Weiter');assert t.locator('dialog a').count()==2;click('Schließen')
 profile('Fuchs');snap('home2');click('Spiel beginnen');click('Intro überspringen');t.locator('.chest').first.click();click('Neu');click('Weiterspielen');assert t.evaluate("phase")=='door'
 back();click('Kind wechseln');profile('Eule');click('Spiel beginnen');click('Intro überspringen');room('wall');a(2);snap('newwall')
 click('Schriftgröße ändern');click('Schriftgröße ändern')
 for w,h in [(360,800),(320,640),(800,360),(1024,768)]:
  t.set_viewport_size(dict(width=w,height=h));snap('w'+str(w));print(w,t.evaluate("""()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight,document.querySelector('.copy').scrollHeight,document.querySelector('.copy').clientHeight,document.querySelector('#actions').getBoundingClientRect().bottom]"""))
 back();click('Kind wechseln');click('Fuchs');click('Spiel fortsetzen');assert t.evaluate('phase')=='door'
 back();click('Kind wechseln');click('Eule');click('Spiel fortsetzen');a(2);click('Mitte · Wie eine Zitrone');a(2)
 for i in [1,1,0]:t.locator('#actions button').nth(i).click()
 a(4);click('Den Blumentopf mitnehmen')
 def until(label):
  for _ in range(35):
   if t.get_by_role('button',name=label,exact=True).is_visible():return
   click('Weiter')
  raise AssertionError(label)
 until('Wort prüfen')
 t.get_by_label('Schreibe das Wort richtig').fill('Wolke')
 click('Wort prüfen')
 until('Weil er Angst vor der Fledermaus hatte.');snap('lastQ')
 click('Weil er Angst vor der Fledermaus hatte.');click('Weil er sein Feuer verloren hatte.');click('Ende');click('Spiel beenden');click('Zurück zum Start');t.wait_for_selector('#welcome');click('Zum Spielende');click('Neu spielen');click('Neu anfangen');click('Intro überspringen');assert t.evaluate('phase')=='intro'
 back();click('Profil löschen');click('Abbrechen');click('Profil löschen');t.locator('dialog .destructive').click()
 assert t.get_by_text('Eule',exact=True).count()==0
 click('Fuchs');click('Spiel fortsetzen');assert t.evaluate('phase')=='door'
 assert not errors,errors
 print('PASS')
