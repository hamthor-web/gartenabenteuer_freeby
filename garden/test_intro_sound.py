"""Run after build.py. Verify autoplay, blocked playback and navigation."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 for mode in ('no-user-gesture-required','user-gesture-required'):
  b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--autoplay-policy='+mode])
  for file in ('web/index.html','assets/index.html','Gartenabenteuer.html'):
   p=b.new_page()
   errors=[]
   p.on('pageerror',lambda e: errors.append(str(e)))
   p.set_default_timeout(5000)
   p.goto((Path(__file__).parent/'out'/file).resolve().as_uri())
   if mode=='user-gesture-required':
    p.wait_for_function('chimeBlocked')
    p.click('#proNext')
   p.wait_for_function('proChime.currentTime>.2 && !proChime.paused')
   assert p.evaluate('proChime.duration>170 && proChime.loop && !proChime.muted')
   p.click('#proSound')
   p.click('#proNext')
   assert p.evaluate('proChime.paused')
   p.click('#proSound')
   p.wait_for_function('proChime.currentTime>.1')
   p.click('#proSkip')
   assert p.evaluate('!proChime.paused && !welcome.hidden')
   p.click('#welcomeSound')
   assert p.evaluate('proChime.paused')
   p.click('#welcomeSound')
   p.click('#guest')
   p.get_by_text('Spiel beginnen',exact=True).click()
   p.wait_for_function('proChime.volume<.9 && proChime.volume>0')
   p.wait_for_function('proChime.paused')
   if file=='web/index.html':
    p.locator('.chest').first.click()
    p.reload()
    for w,h in [(403,898),(898,403),(768,1024),(1024,768),(320,568),(568,320)]:
     p.set_viewport_size(dict(width=w,height=h))
     for i in range(3):
      p.click('#proFont');p.click('#proZoom')
      assert p.evaluate('document.body.scrollWidth<=innerWidth && proSound.offsetHeight>=44'),(w,h)
    p.click('#proSound') if p.evaluate('proChime.paused') else None
    p.wait_for_function('!proChime.paused')
    p.evaluate('proChime.currentTime=proChime.duration-.25')
    p.wait_for_function('proChime.currentTime<2')
    assert p.inner_text('#proSound')=='Ton aus'
    for _ in range(5):p.click('#proNext')
    assert p.evaluate('!proChime.paused && !welcome.hidden')
    p.click('#welcome .infoBtn')
    assert p.evaluate('!proChime.paused && panel.open')
    p.keyboard.press('Escape')
    p.get_by_text('Kind wechseln',exact=True).click()
    for w,h in [(403,898),(898,403),(768,1024),(1024,768),(320,568),(568,320)]:
     p.set_viewport_size(dict(width=w,height=h))
     assert p.evaluate('document.body.scrollWidth<=innerWidth && welcomeSound.offsetHeight>=44')
    p.click('#guest')
    p.get_by_text('Spiel fortsetzen',exact=True).click()
    p.wait_for_function('proChime.paused')
   assert not errors,errors
   print(mode,file,'OK',flush=True)
   p.close()
  b.close()
