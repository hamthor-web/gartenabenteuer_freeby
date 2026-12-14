"""Regression test for the dragon's spelling task. Run after build.py."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

def run(page, enter):
    page.goto((Path(__file__).parent/'out/assets/index.html').resolve().as_uri())
    page.set_default_timeout(6000)
    def hit(label):
        page.get_by_role('button', name=label, exact=True).click()
    hit('Ohne Namen spielen')
    page.evaluate("""()=>{
      writeLocal(saveKey,serializeState({...gameState(),chosen:'gelb',checkpoint:{step:'finale',pot:true}}));
      showWelcome()
    }""")
    hit('Spiel fortsetzen')
    for _ in range(7): hit('Weiter')
    field=page.get_by_label('Schreibe das Wort richtig')
    assert field.input_value()==''
    assert 'Wollke' in page.locator('#story').inner_text()
    for f,z in [(0,100),(2,100),(2,55),(0,55)]:
        page.evaluate('([f,z])=>{font=f;applyFont();setScale(z);reserveGame()}',[f,z])
        for el in [field,page.get_by_role('button',name='Wort prüfen')]:
            el.scroll_into_view_if_needed()
            box=el.bounding_box()
            assert box['x']>=-1 and box['x']+box['width']<=page.viewport_size['width']+1,box
    hit('Wort prüfen')
    assert 'ganze Wort' in page.locator('#feedback').inner_text()
    field.fill('wolke')
    hit('Wort prüfen')
    assert 'groß' in page.locator('#feedback').inner_text()
    field.fill('')
    field.press_sequentially('Wolke')
    if enter: field.press('Enter')
    else: hit('Wort prüfen')
    assert 'Genau!' in page.locator('#story').inner_text()
    expected=page.evaluate('rewindSnapshot().key')
    hit('Weiter')
    hit('Zurück')
    page.wait_for_function('!rewindRunning')
    assert page.evaluate('rewindSnapshot().key')==expected
    hit('Zurück')
    page.wait_for_function('!rewindRunning')
    assert field.input_value()=='Wolke'
    field.fill('Wollke')
    hit('Wort prüfen')
    assert 'noch einmal' in page.locator('#feedback').inner_text()
    print('PASS',enter,flush=True)

if __name__=='__main__':
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
        for w,h,enter in [(360,800,True),(800,360,False),(768,1024,False),(1024,768,True)]:
            page=browser.new_page(viewport=dict(width=w,height=h))
            run(page,enter)
            page.close()
        browser.close()
