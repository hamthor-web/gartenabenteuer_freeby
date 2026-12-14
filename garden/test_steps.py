"""Run after build.py. Measure real Web Audio starts in the walking scenes."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
 p=b.new_page(viewport=dict(width=360,height=800),reduced_motion="no-preference")
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.add_init_script("""window.runs=[];const play=AudioBufferSourceNode.prototype.start;
 AudioBufferSourceNode.prototype.start=function(...args){
  if(this.loop){const item={duration:this.buffer.duration,peak:this.buffer.getChannelData(0).reduce((a,b)=>Math.max(a,Math.abs(b)),0),ended:false};
  runs.push(item);this.addEventListener('ended',()=>item.ended=true)}
  return play.apply(this,args)
 }""")
 p.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
 p.set_default_timeout(10000)
 def hit(n):p.get_by_role('button',name=n,exact=True).click()
 def runs():return p.evaluate('runs')
 hit('Ohne Namen spielen');hit('Spiel beginnen');hit('Intro überspringen')
 p.wait_for_function('runs.length===1')
 hit('Schritte')
 p.wait_for_function('runs[0].ended')
 assert p.evaluate("readLocal('garten.schritte.v1')")== 'off'
 p.wait_for_timeout(1600)
 assert len(runs())==1
 hit('Schritte')
 for w,h in [(360,800),(800,360),(768,1024),(1024,768)]:
  p.set_viewport_size(dict(width=w,height=h))
  for f,z in [(0,100),(2,100),(2,55),(0,55)]:
   p.evaluate('([a,b])=>{font=a;applyFont();setScale(b);reserveGame()}',[f,z])
   assert p.evaluate("""()=>[...document.querySelectorAll('header>div>button,header summary')].filter(e=>e.offsetWidth).every(e=>{
    const r=e.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1&&r.height>=32})"""),(w,h)
 p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),checkpoint:{step:'fork'}}));launch(true)}""")
 p.wait_for_timeout(250);assert len(runs())==1,runs()
 hit('Zum Brunnen')
 p.wait_for_function('runs.length===3')
 p.wait_for_function('runs.at(-1).ended')
 print('Garten',runs(),flush=True)
 p.evaluate("""()=>{writeLocal(saveKey,serializeState({...gameState(),checkpoint:{step:'visit',place:'brunnen'},places:[['brunnen',{step:4,discovered:true,raised:true,route:'down',cave:{n:0}}]]}));launch(true)}""")
 p.wait_for_timeout(250);assert len(runs())==3,runs()
 n=len(runs())
 hit('Weiter')
 p.wait_for_function('n=>runs.length>=n+2 && runs.at(-1).ended',arg=n)
 print('Abstieg',runs(),errors,flush=True)
 assert all(r['peak']>.05 for r in runs())
 assert abs(runs()[-2]['duration']-2.592)<.08 and abs(runs()[-1]['duration']-1.728)<.08
 hit('Schritte')
 p.reload()
 assert p.locator('#steps').get_attribute('aria-pressed')=='false'
 assert not errors,errors
 b.close()
