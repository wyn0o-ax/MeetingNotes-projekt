from playwright.sync_api import sync_playwright
from pathlib import Path
import json, mimetypes,os
root=Path(__file__).resolve().parents[1]
a="A csapat pénteken mutatja be az új felületet.\n\nA próba 10 órakor kezdődik a tárgyalóban. A jegyzőkönyvet Anna küldi el."
b="A csapat hétfőn mutatja be az új felületet.\n\nA próba 14 órakor kezdődik online. A jegyzőkönyvet Márk küldi el."
evil='<img src=x onerror="window.executed=1">'
rows=[dict(id=str(i),title='Projektindító' if i==1 else 'Heti egyeztetés',createdAtUtc=f'2026-12-0{i}T09:00:00Z') for i in [1,2]]
def handler(r):
    url=r.request.url
    if url.startswith('http://localhost:5500/'):
        f=root/(url.split('5500/')[1].split('?')[0] or 'index.html')
        return r.fulfill(path=f) if f.is_file() else r.abort()
    key=url.split('/api/')[-1]
    data={'auth/me':dict(client='Tesztelő',email='demo@example.org'),'health/omegaai':dict(omegaAiOnline=True,ready=True),'meetings':rows,'people':[]}.get(key,{})
    code=200
    if key.endswith(('/summary','/transcript')):
        data=a if '/1/' in key else second
        if data is None:code=404
    r.fulfill(status=code,body=json.dumps(data),content_type='application/json',headers={'Access-Control-Allow-Origin':'http://localhost:5500','Access-Control-Allow-Credentials':'true'})
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--no-sandbox'])
    p=browser.new_page(viewport=dict(width=1440,height=900),timezone_id='Europe/Budapest')
    p.set_default_timeout(3000)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.route('**/*',handler)
    p.goto('http://localhost:5500/')
    p.wait_for_selector('#loginBackdrop',state='hidden')
    p.click('[data-nav=compare]')
    p.select_option('#cmpA','1')
    p.select_option('#cmpB','1')
    assert p.is_disabled('#cmpRun')
    p.select_option('#cmpB','2')
    for i,second in enumerate([a,b,evil,None],1):
        p.click('#cmpRun')
        p.wait_for_selector('#cmpRun:enabled')
        if i==1:assert p.locator('#cmpOut mark').count()==0 and 'azonos' in p.inner_text('#cmpMsg')
        if i==2:assert p.inner_text('#cmpTextA mark:first-of-type')=='pénteken' and p.inner_text('#cmpTextB mark:first-of-type')=='hétfőn'
        if i==3:assert p.text_content('#cmpTextB')==evil and not p.locator('#cmpTextB img').count() and not p.evaluate('Boolean(window.executed)')
        if i==4:assert p.is_hidden('#cmpOut') and 'nem érhető' in p.inner_text('#cmpMsg')
        p.wait_for_timeout(250)
        if i<4:p.screenshot(path=root/'tesztek'/f'T0{i}.png',full_page=True)
        print('T0',i,'OK')
    second=b
    p.click('#cmpTranscript')
    p.wait_for_selector('#cmpOut')
    p.set_viewport_size(dict(width=390,height=844))
    p.wait_for_timeout(300)
    assert p.evaluate('document.documentElement.scrollWidth<=390')
    print('Mobile OK',errors)
    assert not errors
    browser.close()
