import sys,os,json
sys.path.insert(0,os.path.dirname(__file__)); import harness
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); SITE=os.path.abspath(D+'/..'); SH=os.path.abspath(D+'/../shots'); os.makedirs(SH,exist_ok=True)
url='file://'+SITE+'/index.html'
mode=sys.argv[1] if len(sys.argv)>1 else 'basic'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(1440,900),(390,844),(360,780)]:
        ctx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1, reduced_motion='reduce' if mode=='rm' else 'no-preference')
        pg=ctx.new_page(); errs=[]; pg.on('pageerror',lambda e,errs=errs:errs.append(str(e))); pg.on('console',lambda m,errs=errs:errs.append('console:'+m.text) if m.type=='error' else None)
        harness.prep(pg); pg.goto(url); harness.fonts(pg); pg.wait_for_timeout(3500)
        pg.add_style_tag(content='html{scroll-behavior:auto!important}')
        sw=pg.evaluate('document.documentElement.scrollWidth')
        over=pg.evaluate('''()=>{const W=innerWidth;return [...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>W+1&&r.width>0&&!e.closest('svg')&&getComputedStyle(e).position!=='fixed'}).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right))}''')
        print(w,'errs',errs,'scrollW',sw,'over',over if sw>w else '')
        pg.screenshot(path=f'{SH}/hero_{w}.png')
        if mode=='full':
            pg.add_style_tag(content='.rev{transition:none!important}'); pg.evaluate("document.querySelectorAll('.rev').forEach(r=>r.classList.add('in'))"); pg.wait_for_timeout(200)
            pg.screenshot(path=f'{SH}/full_{w}.png',full_page=True)
            print(w,'height',pg.evaluate('document.documentElement.scrollHeight'))
        ctx.close()
    b.close()
