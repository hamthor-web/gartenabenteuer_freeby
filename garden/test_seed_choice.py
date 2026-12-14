"""Replay a first cave visit followed by the meadow and an optional detour."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
 p=b.new_page(reduced_motion='reduce',has_touch=True)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
 p.set_default_timeout(12000)
 def hit(n):p.get_by_role('button',name=n,exact=True).click()
 def advance(n):
  for _ in range(24):
   p.wait_for_function("s=>Array.from(document.querySelectorAll('#actions button')).some(b=>b.textContent===s||b.textContent==='Weiter')",arg=n)
   if p.get_by_role('button',name=n,exact=True).count():hit(n);return
   hit('Weiter')
  raise AssertionError(n)
 def check():
  assert p.evaluate("visits.get(destinations.wiese).hasSeed && visits.get(destinations.brunnen).cave.n===3 && seedQuest")
 def back():
  hit('Zurück')
  p.wait_for_function('!rewindRunning && playing')
 hit('Ohne Namen spielen')
 for w,h in [(403,898),(800,360),(768,1024),(1024,768)]:
  p.set_viewport_size(dict(width=w,height=h))
  p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),freed:false,chosen:'gelb',seedQuest:true,
   checkpoint:{step:'visit',place:'wiese'},places:[['brunnen',{step:4,discovered:true,raised:true,route:'down',cave:{n:3,loops:3,orderRocks:[0,1,2],river:'bank'}}],['wiese',{pairs:[0,1,2],open:[],deck:[],leaf:1,met:true}]]}));launch(true)}""")
  hit('Mittleres Blatt');hit('Leuchtsamen aufheben')
  for i in range(5):hit('Weiter')
  check()
  for f,z in [(0,0),(2,75),(2,100)]:
   p.evaluate(f'font={f};applyFont();setScale({z});reserveGame()')
   assert p.evaluate("""()=>['Ich gehe in den Rankengarten.','Zurück zur Höhle','Zur Weggabelung'].every(s=>[...document.querySelectorAll('#actions button')].some(b=>b.textContent===s&&b.offsetWidth&&b.scrollWidth<=b.clientWidth+1))""")
  hit('Zurück zur Höhle');back();check()
  hit('Ich gehe in den Rankengarten.');back();check()
  p.evaluate("launch(true)")
  hit('Ich gehe in den Rankengarten.');advance('locker');hit('weit')
  p.evaluate("launch(true)")
  hit('unten');hit('lang')
  advance('Zurück zur Höhle');check()
  assert p.evaluate("freed && checkpoint.step==='seedTrip'")
  p.evaluate('launch(true)')
  advance('Wasser');check()
  assert p.evaluate("freed && checkpoint.step==='planting'")
  assert not errors,errors
  print('PASS',w,h,flush=True)
 b.close()
