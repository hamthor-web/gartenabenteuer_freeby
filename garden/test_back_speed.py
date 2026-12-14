"""Measure actual Back transitions and verify destination and repeated forward choices."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
 p=b.new_page(viewport=dict(width=403,height=898),reduced_motion="reduce")
 p.on('pageerror',lambda e: print('ERROR',e))
 p.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
 p.set_default_timeout(12000)
 def hit(n):p.get_by_role('button',name=n,exact=True).click()
 def back(label):
  result=p.evaluate("""async()=>{const t=performance.now(),key=previousStep().target.key;readPrevious();
    const sync=performance.now()-t;
    while(rewindRunning&&performance.now()-t<9000)await new Promise(r=>setTimeout(r,5));
    return [rewindSnapshot().key===key,Math.round(sync),Math.round(performance.now()-t)]}""")
  print(label,result,flush=True)
  assert result[0]
 hit('Ohne Namen spielen');hit('Spiel beginnen');hit('Intro überspringen')
 p.locator('.chest').first.click();back('Kiste')
 p.locator('.chest').first.click()
 c=p.evaluate('chosen')
 p.locator('[data-door="'+c+'"]').click();back('Tür')
 p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),checkpoint:{step:'fork'}}));launch(true)}""")
 hit('Zum Brunnen');hit('Weiter')
 hit('die');back('Artikel');hit('der');back('Eimer')
 hit('Den Häkelgeist fragen');hit('Was bedeutet „Eimer“?');hit('Weiter')
 back('Frage');back('Menü')
 p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),checkpoint:{step:'visit',place:'brunnen'},places:[['brunnen',{step:4,discovered:true,raised:true,route:'down',cave:{n:0}}]]}));launch(true)}""")
 for i in range(6):hit('Weiter')
 hit('Erstes Rätsel lesen');hit('Rad');hit('Glas');back('Wasserrad');back('Rätsel')
 hit('Fall');back('Truhe')
 p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),checkpoint:{step:'finale',pot:true}}));launch(true)}""")
 for i in range(6):hit('Weiter')
 for i in range(4):back('Wollke')
 b.close()
