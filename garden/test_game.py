"""Run after build.py. Requires Playwright and Chromium (CHROMIUM env optional)."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent/'out'
def run(browser,route,bonus=False,return_test=False):
 t=browser.new_page(viewport={'width':412,'height':915} if route else {'width':960,'height':720},reduced_motion='reduce',has_touch=True)
 errors=[]
 t.on('pageerror',lambda e: (errors.append(str(e)[:150]),print('JS',str(e)[:135])))
 t.goto((base/('assets/index.html' if route else 'Gartenabenteuer.html')).as_uri(),timeout=45000)
 t.set_default_timeout(12000)
 t.evaluate("""()=>{
   window.flights=[];
   let mid=false;
   function sample(){
     const actor=root.querySelector('.hero-shell');
     const x=parseFloat(actor?.style.left),y=parseFloat(actor?.style.bottom);
     const carrier=landscape.querySelector('.carrier')||root.querySelector('canvas[aria-label="Fledermaus"]');
     const airborne=!!carrier && x>43 && x<56 && y>32;
     if(airborne&&!mid)flights.push([x,y,carrier.className]);
     mid=airborne;
     requestAnimationFrame(sample)
   }
   sample()
 }""")
 def hit(label):
  if label=='Zurück in den Garten':
   assert t.locator('#actions button').count()==1
   assert t.evaluate('floating.textContent')=='Ich fliege schon mal vor!'
  print(label,flush=True)
  t.get_by_role('button',name=label,exact=True).click()
 def advance(label):
  for _ in range(45):
   t.wait_for_function("""label=>Array.from(document.querySelectorAll('button')).some(x=>x.offsetWidth&&!x.disabled&&(x.innerText===label||x.innerText==='Weiter'||x.getAttribute('aria-label')===label))""",arg=label)
   if t.get_by_role('button',name=label,exact=True,disabled=False).count():hit(label);return
   t.get_by_role('button',name='Weiter',exact=True).click()
  raise AssertionError(label)
 def meadow():
  advance('Rechter Weg zur Blumenwiese')
  for i in range(6):
   if t.locator('.meadowCards').count():break
   hit('Weiter')
  cards=t.evaluate("visits.get(destinations.wiese).deck")
  for i in sorted(range(6),key=lambda j:cards[j]['p']): t.locator('.meadowCards button').nth(i).click()
  hit('Weiter')
  i=t.evaluate("visits.get(destinations.wiese).leaf")
  hit(['Linkes Blatt','Mittleres Blatt','Rechtes Blatt'][i]);advance('Leuchtsamen aufheben')
  advance('Zur Weggabelung' if route else 'Zurück zur Höhle')
 try:
  hit('Ohne Namen spielen');hit('Spiel beginnen');hit('Intro überspringen')
  t.locator('.chest').first.click()
  color=t.evaluate('chosen')
  t.locator('[data-door="'+color+'"]').click()
  hit('Durch die offene Tür gehen');advance('Sprich mit dem Häkelgeist')
  if route:meadow()
  advance('Linker Weg zum Brunnen')
  advance('die');hit('das');advance('der');hit('die');hit('das');advance('die')
  if not route and not bonus:
   advance('Ich gehe in den Rankengarten.');advance('laut')
   for word,correct,a,b in [('fest','locker','laut','lang'),('eng','weit','weich','warm'),('oben','unten','vorn','hinten'),('kurz','lang','leicht','lose')]:
    for wrong in [a,b]:
     if wrong!='laut':hit(wrong)
     assert t.evaluate("floating.dataset.speaker==='derwisch' && floating.textContent==='Das scheint es nicht zu sein.'")
     hit('Weiter')
     assert '„'+wrong+'“' in t.evaluate('floating.textContent').lower(), t.evaluate('floating.textContent')
     hit('Weiter')
     assert t.evaluate('floating.dataset.speaker')=='hero' and '„'+word+'“' in t.evaluate('floating.textContent')
     if wrong=='weich':
      t.locator('#readBack').click()
      t.wait_for_function("!rewindRunning && floating.textContent.toLowerCase().includes('„weich“')")
      hit('Weiter')
     hit('Weiter')
     assert '„'+word+'“' in t.locator('#story').text_content() and not t.evaluate('freed')
    hit(correct)
   assert t.evaluate('freed')
   print('PASS alle acht Gegenteile-Hilfen',flush=True)
   advance('Zurück zur Weggabelung');advance('Linker Weg zum Brunnen')
  advance('Ich steige in den Brunnen.')
  t.wait_for_function("typeof caveEcho!=='undefined' && caveEcho && document.querySelector('#actions button')")
  hit('Weiter')
  t.wait_for_function("document.querySelector('#story').textContent.startsWith('Kurz über dem Wasser')")
  t.evaluate("window.echoStart=performance.now();window.echoCount=0;caveEcho.addEventListener('playing',()=>window.echoCount++)")
  hit('Weiter')
  t.wait_for_function("caveEcho.currentTime>0.1 && echoCount===1")
  assert t.evaluate("performance.now()-echoStart>=3500 && echoPage")
  assert t.evaluate("floating.getBoundingClientRect().bottom<=root.querySelector('.hero-shell').getBoundingClientRect().top")
  assert t.locator('.felt-cascade').is_visible()
  assert 'Ist hier unten jemand?' in t.locator('body').inner_text()
  hit('Weiter')
  assert t.evaluate("caveEcho.paused && caveEcho.currentTime===0")
  t.locator('#readBack').click()
  t.wait_for_function("!rewindRunning && echoCount===2 && caveEcho.currentTime>0.1",timeout=60000)
  assert 'Ist hier unten jemand?' in t.locator('body').inner_text()
  t.wait_for_function("caveEcho.ended")
  assert t.evaluate("echoCount===2")
  print("PASS Echo, Stopp, Rücksprung und vollständige Wiedergabe",route,flush=True)
  hit('Weiter')
  for word in ['JEMAND','Mal sehen','Truhe']:
   assert word in t.evaluate('floating.textContent')
   hit('Weiter')
  advance('Erstes Rätsel lesen')
  for correct,wrong in [('Fall',[('Rad','Wasserrad'),('Glas','Wasserglas')]),('Stein',[('Mut','Edelmut'),('Mann','Edelmann')]),('Truhe',[('Karte','Schatzkarte'),('Suche','Schatzsuche')])]:
   for part,word in wrong:
    hit(part)
    feedback=t.locator('#feedback')
    assert feedback.is_visible() and word in t.evaluate('floating.textContent') and t.locator('.friend').is_visible() and 'Passt das zum Rätsel?' in feedback.inner_text()
   hit(correct)
   if correct!='Truhe':hit('Nächstes Rätsel')
  print('PASS sechs Worthilfen',flush=True)
  hit('Truhe öffnen');advance('Genauer hinsehen');advance('Dem rosa Faden folgen')
  for i in range(12):
   if t.evaluate("floating.textContent==='Sag mal, bist du JEMAND?'"):break
   hit('Weiter')
  for expected in ["Sag mal, bist du JEMAND?","Wenn ich NIEMAND wäre, würdest du mich ja nicht sehen.","Stimmt eigentlich.","Und wie heißt du?","Lotte.","Ein schöner Name!","Bis eben jedenfalls.","Wieso?","So, wie du meinen Schal zerfleddert hast, kannst du mich jetzt auch Fledderlotte nennen!","Oh."]:
   assert t.evaluate('floating.textContent')==expected, t.evaluate('floating.textContent')
   if 'Fledderlotte' in expected and not route:
    original=t.viewport_size
    for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
     t.set_viewport_size(dict(width=w,height=h))
     for f,size in [(0,100),(2,100),(2,75),(0,75)]:
      dims=t.evaluate("""async ([f,size])=>{
       font=f;applyFont();setScale(size);reserveGame();
       await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));alignTalk();
       const rect=floating.getBoundingClientRect();
       // The decorative ::after tail intentionally extends outside the bubble.
       const text=document.createRange();text.selectNodeContents(floating);
       const bounds=text.getBoundingClientRect();
       return [rect.left,rect.right,rect.top+scrollY,Math.max(rect.left-bounds.left,bounds.right-rect.right),
               Math.max(rect.top-bounds.top,bounds.bottom-rect.bottom),root.clientWidth,getComputedStyle(floating).fontSize]
      }""",[f,size])
      assert dims[0]>=-1 and dims[1]<=w+1 and dims[2]>=-1 and max(dims[3:5])<=2,(w,h,f,size,dims)
      if f==0 and size==100:normal=dims
      if f==2 and size==100:assert normal[5]==dims[5] and normal[6]!=dims[6],(normal,dims)
      if f==0 and size==75:assert normal[6]==dims[6] and normal[5]>dims[5],(normal,dims)
     print("PASS Zoom",w,h,flush=True)
    t.set_viewport_size(original)
    t.evaluate("font=0;applyFont();setScale(0);alignTalk()")
   hit('Weiter')
  hit('Weiter')
  print('PASS Fledderlotte',flush=True)
  t.locator('.stone:visible').first.wait_for()
  hit('Den Häkelgeist fragen');hit('Kannst du den Stein anheben?');hit('Weiter')
  assert 'zu schwer' in t.evaluate('floating.textContent')
  hit('Weiter')
  for i in t.evaluate('visits.get(destinations.brunnen).cave.orderRocks'):t.locator('.stone').nth(i).click()
  advance('Lauschen');advance('Hohler Baumstamm');hit('Trommelschlägel')
  for l in ['Kurz']*3+['Lang']*2:hit(l)
  t.evaluate("window.puffs=0;snort.addEventListener('playing',()=>puffs++);snort.addEventListener('ended',()=>window.puffEnd=performance.now())")
  for i in range(15):
   if t.evaluate("floating?.textContent==='Bist du vielleicht JEMAND?'"):break
   hit('Weiter')
  hit('Weiter')
  t.wait_for_function("snorting && snort.currentTime>0.1")
  assert t.evaluate("floating.textContent==='Nicht dein Ernst!'")
  t.wait_for_function("floating.textContent==='Warum eigentlich nicht?'")
  assert t.evaluate("puffs===1 && snort.duration>2.7 && performance.now()-puffEnd>=480")
  t.locator('#readBack').click()
  t.wait_for_function("!rewindRunning && floating.textContent==='Bist du vielleicht JEMAND?'",timeout=60000)
  assert t.evaluate('puffs===1')
  hit('Weiter')
  t.wait_for_function("puffs===2 && snort.currentTime>0.1")
  assert t.evaluate("floating.textContent==='Nicht dein Ernst!'")
  t.wait_for_function("floating.textContent==='Warum eigentlich nicht?'")
  hit('Weiter')
  assert t.evaluate("floating.textContent==='Am Eingang hat JEMAND mir geantwortet.'")
  hit('Weiter')
  assert t.evaluate("floating.textContent==='Hast du vielleicht ein bisschen Licht dabei?'")
  print('PASS Drachenstimme, Antwort und Licht mit Rücksprung',flush=True)
  advance('Ins Wasser hüpfen' if route else 'Vom Ufer aus nachsehen')
  t.wait_for_function("floating.textContent==='Ganz schön tief.'")
  hit('Weiter')
  assert t.evaluate("floating.textContent")==('Und jetzt ist mein Schlafanzug nass.' if route else 'Ich will meinen Schlafanzug nicht nass machen.')
  advance('Kannst du mich hinüberfliegen?');advance('Wo bekomme ich Licht her?')
  if route:advance('Den Häkelgeist fragen')
  else:
   advance('Den Häkelgeist rufen');advance('Den Häkelgeist fragen, ob er ein Feuerzeug hat');advance('Was heißt „versengen“?');advance('Den Leuchtsamen aus dem Garten holen');advance('Zurück in den Garten')
   if return_test:
    hit("Weiter");hit("Weiter")  # Rückflug und Leiter
    t.wait_for_function("phase==='fork' && !freed && seedQuest")
    assert t.evaluate("visits.get(destinations.brunnen).route===''")
    t.evaluate("window.forkCopy=serializeState(gameState())")
    advance('Linker Weg zum Brunnen')
    advance('Ich steige in den Brunnen.')
    hit('Weiter')  # Leiter
    hit('Weiter')  # Höhleneingang
    hit("Weiter")  # Dem rosa Faden folgen
    t.wait_for_function("floating.textContent==='Kannst du mich bitte wieder hinübertragen?'")
    hit('Weiter')
    t.wait_for_function("floating.textContent==='Psst!'")
    assert t.evaluate("visits.get(destinations.brunnen).cave.n===3")
    t.evaluate("""()=>{
     const legacy=JSON.parse(window.forkCopy);
     legacy.places.find(([id])=>id==='brunnen')[1].route='down';
     begin(legacy)
    }""")
    advance('Linker Weg zum Brunnen')
    advance('Ich gehe in den Rankengarten.')
    advance('locker');hit('weit');hit('unten');hit('lang')
    assert t.evaluate("freed && seedQuest && visits.get(destinations.brunnen).cave.river==='bank'")
    advance('Zurück zur Weggabelung')
    t.wait_for_function("phase==='fork'")
    t.evaluate("visits.set(destinations.wiese,{hasSeed:true,pairs:[0,1,2],deck:[],open:[]})")
    advance('Linker Weg zum Brunnen')
    advance('Ich steige in den Brunnen.')
    advance('Wasser')
    assert t.evaluate("freed && checkpoint.step==='planting'")
    assert not errors,errors
    print('PASS Brunnen und Rankengarten nach Höhlenbesuch mit altem Spielstand',flush=True)
    return
   meadow()
  advance('Wasser');advance('Licht');advance('Erde');advance('Zurück in den Garten')
  if route:
   advance('Oben auf dem Hügel.');advance('In die Erde mitten in der Sonne.');assert not t.evaluate('freed')
  else:advance('Im Garten.');advance('Im Blumentopf.')
  advance('Mit der Gießkanne.');advance('Anhänger ansehen')
  assert color.upper() in t.locator('#feedback').text_content()
  idx=['rot','gelb','blau'].index(color)
  doors=t.locator('.doorChoices button')
  doors.nth((idx+1)%3).click()
  assert not t.locator('.brook-opening').count()
  if not route:t.emulate_media(reduced_motion='no-preference')
  doors.nth(idx).click()
  assert t.locator('.brook-leaf .noteDoor').count()==1
  assert abs(t.evaluate("parseFloat(document.querySelector('.brook-opening').style.left)")-[3.7,41.55,79.8][idx])<.1
  hit('Weiter');hit('Weiter')
  if not route:
   t.wait_for_function("document.querySelector('.hero-shell canvas').dataset.direction==='hinten' && document.querySelector('.brook-leaf').getAnimations().length===0")
  def faces_water():
   t.wait_for_function("checkpoint.step==='brook' && document.querySelector('.hero-shell canvas').dataset.direction==='links'")
   assert not t.locator('.brook-leaf').count()
  faces_water()
  t.emulate_media(reduced_motion='reduce')
  hit('Die Gießkanne ins Wasser halten.');faces_water()
  hit('Die volle Gießkanne anheben.');faces_water()
  t.locator('#readBack').click()
  t.wait_for_function("!rewindRunning && checkpoint.step==='brook' && checkpoint.extra===1")
  faces_water()
  hit('Die volle Gießkanne anheben.');faces_water()
  print('PASS Flusstür, Weg und Blickrichtung',color,flush=True)
  t.locator('#actions button').first.click()
  advance('Einen Strauß pflücken' if route else 'Den Blumentopf mitnehmen')
  t.evaluate("""()=>{
    window.sawFire=false;
    const watch=new MutationObserver(()=>{
      const f=document.querySelector('canvas[aria-label="Wollkes große Filzflamme"]')
      if(f){window.sawFire=f.getContext('2d').getImageData(730,350,1,1).data[3]>0;watch.disconnect()}
    });watch.observe(landscape,{childList:true})
  }""")
  advance('Wort prüfen')
  assert t.get_by_label('Schreibe das Wort richtig').input_value()==''
  t.get_by_label('Schreibe das Wort richtig').fill('Wolke')
  hit('Wort prüfen')
  advance('Weil er Angst vor der Fledermaus hatte.')
  assert t.evaluate('window.sawFire')
  print('PASS Filzwasserfall und Flamme',flush=True)
  assert 'Warum hat er wirklich' in t.locator('#feedback').inner_text()
  hit('Weil er einen Blumenstrauß wollte.')
  assert 'Warum hat er im Dunkeln' in t.locator('#feedback').inner_text()
  hit('Weil er sein Feuer verloren hatte.')
  flights=t.evaluate('flights')
  print('Flüge',flights,flush=True)
  assert len(flights)==(3 if route else 5),flights
  if not route:
   expected=t.evaluate("previousStep().target.key")
   origin=t.evaluate("performance.timeOrigin")
   start=t.evaluate("performance.now()")
   t.evaluate("window.gartenBack()")
   t.wait_for_function("typeof rewindRunning!=='undefined'&&!rewindRunning",timeout=90000)
   assert t.evaluate("playing && rewindSnapshot().key")==expected
   assert t.evaluate("performance.timeOrigin")==origin
   assert t.evaluate("echoCount===2 && caveEcho.paused")
   print("Zurück zur Abschlussfrage (ms)",round(t.evaluate("performance.now()")-start))
   hit('Weil er sein Feuer verloren hatte.')
  hit('Ende')
  if bonus:
   hit('Zur Weggabelung');advance('Zum Brunnen')
   advance('Ich gehe in den Rankengarten.');advance('locker');hit('weit');hit('unten');hit('lang')
   advance('Spiel beenden');t.locator('#welcome').wait_for()
   assert not errors,errors
   print('PASS Teerunde');return
  hit('Spiel beenden')
  assert 'Bis zum nächsten Mal' in t.locator('#story').text_content()
  assert not errors,errors
  print('PASS',route)
 finally:
  if not bonus:print(t.evaluate("[phase,document.querySelector('#story').textContent,document.querySelector('#actions').innerText]"))
  t.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
  for arg in sys.argv[1:] or ['0','1','2']:run(b,int(arg in ['1','3']),arg in ['2','3','4'],arg=='4')
