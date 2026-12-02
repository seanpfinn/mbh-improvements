import sys,os,json,collections
sys.path.insert(0,os.path.dirname(__file__)); import harness
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); AXE=D+'/../node_modules/axe-core/axe.min.js'
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(1440,900),(390,844)]:
        pg=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce')
        harness.prep(pg); pg.goto('file://'+os.path.abspath(D+'/../index.html')); harness.fonts(pg); pg.wait_for_timeout(1500)
        pg.add_style_tag(content='.rev{opacity:1!important;transform:none!important;transition:none!important}')
        pg.add_script_tag(path=AXE)
        r=pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}})")
        print('==',w,'violations',len(r['violations']))
        for v in r['violations']:
            print(' ',v['id'],v['impact'],len(v['nodes']))
            if v['id']=='color-contrast':
                c=collections.Counter()
                for n in v['nodes']:
                    d=n['any'][0]['data'] if n['any'] else {}
                    c[(d.get('fgColor'),d.get('bgColor'),d.get('contrastRatio'))]+=1
                for k,n in c.most_common(): print('    ',k,n, )
            else:
                for n in v['nodes'][:3]: print('    ',n['target'],n['failureSummary'][:160].replace('\n',' '))
        # targets
        small=pg.evaluate("""()=>[...document.querySelectorAll('a,button,input,select,textarea,summary')].filter(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height)return false;if(e.closest('p'))return false;const s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none')return false;return r.width<24||r.height<24}).map(e=>e.tagName+':'+(e.textContent||e.name||'').trim().slice(0,24)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height))""")
        print(' small targets',small[:10])
        pg.close()
    b.close()
