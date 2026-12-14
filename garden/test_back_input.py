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
    field.fill('Wolke')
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
        for enter in (True,False):
            page=browser.new_page()
            run(page,enter)
            page.close()
        browser.close()
