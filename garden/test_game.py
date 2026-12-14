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
 t.set_default_timeout(12000)
 def hit(label):
  print(label,flush=True)
  t.get_by_role('button',name=label,exact=True).click()
 def advance(label):
  for _ in range(45):
   t.wait_for_function("""label=>Array.from(document.querySelectorAll('button')).some(x=>x.offsetWidth&&!x.disabled&&(x.innerText===label||x.innerText==='Weiter'||x.getAttribute('aria-label')===label))""",arg=label)
   if t.get_by_role('button',name=label,exact=True,disabled=False).count():hit(label);return
   t.get_by_role('button',name='Weiter',exact=True).click()
  raise AssertionError(label)
 def meadow():
  advance('Zur Blumenwiese')
  for i in range(6):
   if t.locator('.meadowCards').count():break
   hit('Weiter')
  cards=t.evaluate("visits.get(destinations.wiese).deck")
  for i in sorted(range(6),key=lambda j:cards[j]['p']): t.locator('.meadowCards button').nth(i).click()
  advance('Mittleres Blatt');advance('Leuchtsamen aufheben')
  advance('Zur Weggabelung' if route else 'Zurück zur Höhle')
 try:
  hit('Ohne Namen spielen');hit('Spiel beginnen');hit('Weiter')
  t.locator('.chest').first.click();hit('Weiter');hit('Weiter')
  color=t.evaluate('chosen')
  t.locator('[data-door="'+color+'"]').click()
  advance('Sprich mit dem Häkelgeist')
  if route:meadow()
  advance('Zum Brunnen')
  advance('die');hit('das');advance('der');hit('die');hit('das');advance('die')
  if not route:
   advance('Ich gehe in den Rankengarten.');advance('locker');hit('weit');hit('unten');hit('lang')
   advance('Zurück zur Weggabelung');advance('Zum Brunnen')
  advance('Ich steige in den Brunnen.');advance('Erstes Rätsel lesen')
  hit('Fall');hit('Nächstes Rätsel');hit('Stein');hit('Nächstes Rätsel');hit('Truhe');hit('Truhe öffnen');advance('Genauer hinsehen');advance('Dem rosa Faden folgen')
  for i in range(8):
   hit('Weiter')
  t.locator('.stone:visible').first.wait_for()
  for i in t.evaluate('visits.get(destinations.brunnen).cave.orderRocks'):t.locator('.stone').nth(i).click()
  advance('Lauschen');advance('Hohler Baumstamm');hit('Trommelschlägel')
  for l in ['Kurz']*3+['Lang']*2:hit(l)
  advance('Kannst du mich hinüberfliegen?');advance('Wo bekomme ich Licht her?')
  if route:advance('Den Häkelgeist fragen')
  else:
   advance('Den Häkelgeist rufen');advance('Den Leuchtsamen aus dem Garten holen');advance('Zurück in den Garten');meadow()
  advance('Wasser');advance('Licht');advance('Erde')
  if route:
   advance('Oben auf dem Hügel.');advance('locker');hit('weit');hit('unten');hit('lang');advance('In die Erde mitten in der Sonne.')
  else:advance('Im Garten.');advance('Im Blumentopf.')
  advance('Mit der Gießkanne.');advance('Anhänger ansehen')
  assert color.upper() in t.locator('#feedback').text_content()
  t.locator('.doorChoices button').nth(['rot','gelb','blau'].index(color)).click()
  advance('Die Gießkanne ins Wasser halten.');hit('Die volle Gießkanne anheben.');t.locator('#actions button').first.click()
  advance('Einen Strauß pflücken' if route else 'Den Blumentopf mitnehmen')
  advance('Weil es sein Feuer verloren hatte.');hit('Ende');hit('Spiel beenden')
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
