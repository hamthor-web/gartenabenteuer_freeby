"""Run after build.py. Requires Playwright and Chromium (CHROMIUM env optional)."""
import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent/'out'
def run(browser,route):
 t=browser.new_page(viewport={'width':412,'height':915} if route else {'width':960,'height':720},reduced_motion='reduce',has_touch=True)
 errors=[]
 t.on('pageerror',lambda e: (errors.append(str(e)[:150]),print('JS',str(e)[:135])))
 t.goto((base/('assets/index.html' if route else 'Gartenabenteuer.html')).as_uri(),timeout=45000)
 t.set_default_timeout(15000)
 position=None
 t.evaluate("""()=>{

  window.inspectPage=()=>{
    const bubble=root.querySelector(':scope > .dialogue-balloon:not(.measure)');
    const speaker=bubble?.dataset.speaker||'';
    const words=bubble?.textContent||'';
    const f=root.querySelector('.friend:not([hidden]),#derwisch-figure');
    const hero=root.querySelector('.hero-shell');
    const c=hero?.querySelector('canvas');
    const boxes=[hero,f,root.querySelector('[aria-label="Schmetterling"]'),root.querySelector('.seedEyes'),root.querySelector('[aria-label="Tüdelino"]')].filter(el=>el&&el.offsetWidth)
    for(const [i,el] of boxes.entries())for(const other of boxes.slice(i+1)){
      const a=el.getBoundingClientRect(),b=other.getBoundingClientRect();
      const dx=Math.min(a.right,b.right)-Math.max(a.left,b.left),dy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
      if(dx>Math.min(a.width,b.width)*.22&&dy>Math.min(a.height,b.height)*.18)
        console.log('CHECK',el.className,other.className,words,checkpoint?.step)
    }
    const x=hero?.offsetLeft||0;
    const fx=f?.offsetLeft||0;
    const dir=(c?.dataset.direction==='rechts'?1:c?.dataset.direction==='links'?-1:0)*(c?.style.scale.startsWith('-')?-1:1);
    const fd=f?.style.scale.startsWith('-')?1:-1;
    return [speaker,words,!!f,x,fx,dir,fd,checkpoint?.step,root.className,root.getBoundingClientRect().top+scrollY,root.clientWidth]
  }
 }""")
 t.on('console',lambda msg:print(msg.text,flush=True) if msg.text.startswith('CHECK') else None)
 def check():
  sp,words,f,x,fx,d,fd,step,cls,y,width=t.evaluate("inspectPage()")
  if words and f and sp in ['hero','derwisch'] and (d*(fx-x)<=0 or fd*(x-fx)<=0):
   raise AssertionError((words,x,fx,d,fd))
  nonlocal position
  if width:
   position=position or (round(y),width)
   assert position==(round(y),width),(words,position,y,width)

 def hit(label):
  check();print(label,flush=True)
  t.get_by_role('button',name=label,exact=True).click()
 def advance(label):
  for _ in range(45):
   t.wait_for_function("""label=>Array.from(document.querySelectorAll('button')).some(x=>x.offsetWidth&&!x.disabled&&(x.innerText===label||x.innerText==='Weiter'||x.getAttribute('aria-label')===label))""",arg=label)
   if t.get_by_role('button',name=label,exact=True,disabled=False).count():hit(label);return
   check();t.get_by_role('button',name='Weiter',exact=True).click()
  raise AssertionError(label)
 def meadow():
  advance('Zur Blumenwiese')
  for i in range(6):
   if t.locator('.meadowCards').count():break
   hit('Weiter')
  cards=t.evaluate("visits.get(destinations.wiese).deck")
  for i in sorted(range(6),key=lambda j:cards[j]['p']): t.locator('.meadowCards button').nth(i).click()
  hit('Weiter');hit('Weiter')
  i=t.evaluate("visits.get(destinations.wiese).leaf")
  hit(['Linkes Blatt','Mittleres Blatt','Rechtes Blatt'][i]);advance('Leuchtsamen aufheben')
  advance('Zur Weggabelung' if route else 'Zurück zur Höhle')
 try:
  hit('Ohne Namen spielen');hit('Spiel beginnen');hit('Weiter')
  t.locator('.chest').first.click();hit('Weiter');hit('Weiter')
  color=t.evaluate('chosen')
  t.locator('[data-door="'+color+'"]').click()
  advance('Sprich mit dem Häkelgeist')
  if route:meadow()
  advance('Zum Brunnen')
  advance('Den Häkelgeist fragen');hit('Was bedeutet „Eimer“?');hit('Weiter')
  assert 'Eimer' in t.locator('#scene .dialogue-balloon:not(.measure)').inner_text()
  assert t.locator('#readBack').is_enabled()  # actual replay exercised by test_rewind.py
  hit('Weitere Fragen');hit('Danke, ich versuche es noch mal.');hit('Weiter')
  hit('die');hit('das');advance('der');hit('die');hit('das');advance('die')
  if not route:
   advance('Ich gehe in den Rankengarten.');advance('locker');hit('weit');hit('unten');hit('lang')
   advance('Zurück zur Weggabelung');advance('Zum Brunnen')
  advance('Ich steige in den Brunnen.');advance('Erstes Rätsel lesen')
  hit('Den Häkelgeist fragen');hit('Gibst du mir einen Tipp?');hit('Weiter');hit('Weiter zum Rätsel')
  hit('Fall');hit('Nächstes Rätsel');hit('Stein');hit('Nächstes Rätsel');hit('Truhe');hit('Truhe öffnen');advance('Genauer hinsehen');advance('Dem rosa Faden folgen')
  for i in range(8):
   hit('Weiter')
  t.locator('.stone:visible').first.wait_for()
  hit('Den Häkelgeist fragen');hit('Kannst du den Stein anheben?');hit('Weiter')
  assert 'zu schwer' in t.evaluate('floating.textContent')
  hit('Weiter')
  hit('Den Häkelgeist fragen');hit('Zurück zur Aufgabe')
  for i in t.evaluate('visits.get(destinations.brunnen).cave.orderRocks'):t.locator('.stone').nth(i).click()
  advance('Lauschen');advance('Hohler Baumstamm');hit('Trommelschlägel')
  for l in ['Kurz']*3+['Lang']*2:hit(l)
  if route and os.environ.get('SHOTS'):t.emulate_media(reduced_motion='no-preference')
  advance('Ins Wasser hüpfen' if route else 'Vom Ufer aus nachsehen')
  if route and os.environ.get('SHOTS'):
   t.locator('.splash').wait_for()
   t.wait_for_timeout(810);t.screenshot(path='/tmp/dip.png')
  t.wait_for_function("floating.textContent==='Ganz schön tief.'")
  hit('Weiter')
  if route and os.environ.get('SHOTS'):
   t.screenshot(path='/tmp/wet.png');t.emulate_media(reduced_motion='reduce')
  assert t.evaluate("root.querySelector('.hero-shell canvas').dataset.direction")==('links' if route else 'rechts')
  assert t.evaluate("floating.textContent")==('Und jetzt ist mein Schlafanzug nass.' if route else 'Ich will meinen Schlafanzug nicht nass machen.')
  advance('Kannst du schwimmen?');advance('Kannst du mich hinüberfliegen?');advance('Wo bekomme ich Licht her?')
  if route:advance('Den Häkelgeist fragen')
  else:
   advance('Den Häkelgeist rufen');advance('Den Leuchtsamen aus dem Garten holen');advance('Zurück in den Garten');meadow()
  advance('Wasser');advance('Licht');advance('Erde');advance('Zurück in den Garten')
  if route:
   advance('Oben auf dem Hügel.');advance('In die Erde mitten in der Sonne.');assert not t.evaluate('freed')
  else:advance('Im Garten.');advance('Im Blumentopf.')
  advance('Mit der Gießkanne.');advance('Anhänger ansehen')
  assert color.upper() in t.locator('#feedback').text_content()
  hit('Den Häkelgeist fragen');hit('Gibst du mir einen Tipp?');hit('Weiter');hit('Weiter')
  t.locator('.doorChoices button').nth(['rot','gelb','blau'].index(color)).click()
  hit('Weiter');hit('Weiter');hit('Den Häkelgeist fragen');hit('Gibst du mir einen Tipp?');hit('Weiter');hit('Weiter');advance('Die Gießkanne ins Wasser halten.');hit('Die volle Gießkanne anheben.');t.locator('#actions button').first.click()
  advance('Einen Strauß pflücken' if route else 'Den Blumentopf mitnehmen')
  advance('Weil er sein Feuer verloren hatte.');hit('Ende');hit('Spiel beenden')
  assert 'Bis zum nächsten Mal' in t.locator('#story').text_content()
  assert not errors,errors
  print('PASS',route)
 finally:
  print(t.evaluate("[phase,document.querySelector('#story').textContent,document.querySelector('#actions').innerText]"))
  t.close()
if __name__=='__main__':
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox'])
  for arg in sys.argv[1:] or ['0','1']:run(b,int(arg))
