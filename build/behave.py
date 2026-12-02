import sys,os
sys.path.insert(0,os.path.dirname(__file__)); import harness
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); URL='file://'+os.path.abspath(D+'/../index.html')
with sync_playwright() as p:
    b=p.chromium.launch()
    for rm in ['no-preference','reduce']:
        pg=b.new_page(viewport={'width':390,'height':844},reduced_motion=rm); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        harness.prep(pg); pg.goto(URL); harness.fonts(pg); pg.wait_for_timeout(3200)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        res=[]
        for sel in ['top','#services','#split','#faq','footer']:
            if sel=='top': pg.evaluate('scrollTo(0,0)')
            elif sel=='footer': pg.evaluate('scrollTo(0,document.body.scrollHeight)')
            else: pg.evaluate(f"scrollTo(0,document.querySelector('{sel}').offsetTop+60)")
            pg.wait_for_timeout(400)
            r=pg.evaluate("(()=>{const t=document.getElementById('tbar');const b=t.getBoundingClientRect();return [getComputedStyle(t).transform, Math.round(b.bottom)<=innerHeight, [...t.querySelectorAll('.on')].map(x=>x.textContent.trim())]})()")
            res.append((sel,r))
        print(rm,errs,res)
        pg.close()
    pg=b.new_page(viewport={'width':1440,'height':900}); harness.prep(pg); pg.goto(URL); harness.fonts(pg); pg.wait_for_timeout(500)
    print('tbar desktop',pg.evaluate("getComputedStyle(document.getElementById('tbar')).display"))
    pg.keyboard.press('Tab'); print('first tab',pg.evaluate("document.activeElement.className"))
    pg.focus('#tab-heat'); pg.keyboard.press('ArrowDown'); print('arrow',pg.evaluate("document.activeElement.id"), pg.evaluate("document.getElementById('pan-plumb').hidden"))
    pg.keyboard.press('End'); print('end',pg.evaluate("document.activeElement.id")); pg.keyboard.press('Home'); print('home',pg.evaluate("document.activeElement.id"))
    hs=[]; 
    for k in ['heat','plumb','split','ctrl','remodel','plans']:
        pg.click(f'#tab-{k}'); hs.append(pg.evaluate("[Math.round(document.getElementById('panels').getBoundingClientRect().height), Math.round(document.getElementById('split').getBoundingClientRect().top+scrollY)]"))
    print('panel heights',hs)
    pg.close()
    pg=b.new_page(viewport={'width':390,'height':844}); harness.prep(pg); pg.goto(URL); harness.fonts(pg); pg.wait_for_timeout(500)
    pg.click('.burger'); print('menu focus',pg.evaluate("document.activeElement.textContent")); pg.keyboard.press('Escape'); print('esc',pg.evaluate("document.activeElement.className"), pg.evaluate("document.querySelector('.burger').getAttribute('aria-expanded')"))
    pg.wait_for_timeout(2500); pg.click('#callBtn'); print('sheet',pg.evaluate("document.getElementById('callSheet').classList.contains('open')")); pg.keyboard.press('Escape'); print('sheet esc',pg.evaluate("document.activeElement.id"))
    for s in ['1','2','3']:
        pg.evaluate(f"document.querySelector('.step[data-s=\"{s}\"]').click()"); print('ro h',s,pg.evaluate("Math.round(document.getElementById('readout').getBoundingClientRect().height)"))
    b.close()
