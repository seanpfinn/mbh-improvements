import json,os
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(D+'/../og'); os.makedirs(OUT,exist_ok=True)
lg=json.load(open(D+'/logo.json'))
def vb(b,p=2): return f"{b[0]-p:.1f} {b[1]-p:.1f} {b[2]-b[0]+2*p:.1f} {b[3]-b[1]+2*p:.1f}"
tick=" · ".join(["OFFICE 718-713-2050","DIRECT 347-546-8401","STEAM HEAT","BOILERS","PLUMBING","MIRAGE® SPLIT UNITS","SELTZER MACHINES","CONTROLS","REMODELING","BLUEPRINTS","BORO PARK, BROOKLYN","SINCE 2015"])+" · "
html=f'''<!doctype html><html><head><meta charset="utf-8"><title>MBH OG video</title>
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;700&family=IBM+Plex+Mono:wght@400;500&family=Patua+One&family=Zilla+Slab:ital,wght@0,600;1,600&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#1f3350}}
#st{{position:relative;width:1200px;height:630px;overflow:hidden;font-family:'Public Sans',sans-serif}}
#left{{position:absolute;left:0;top:0;width:500px;height:580px;background:#f4f0e6;will-change:transform}}
#logo{{position:absolute;left:56px;top:44px;width:160px;color:#17202d;will-change:transform,opacity}}
.hl{{position:absolute;left:56px;font:400 54px/1.02 'Patua One',serif;color:#17202d;letter-spacing:-.015em;white-space:nowrap}}
.mask{{position:absolute;left:44px;width:450px;height:78px;overflow:hidden}}
.mask .hl{{left:12px;top:12px;will-change:transform}}
.hl em{{font:italic 600 1em/1 'Zilla Slab',serif;color:#a3242a}}
#sub{{position:absolute;left:56px;top:418px;width:400px;font:400 19px/1.5 'Public Sans',sans-serif;color:#4b5563;will-change:opacity,transform}}
#eye{{position:absolute;left:56px;top:150px;font:500 14px 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#a3242a;will-change:opacity}}
#eye::before{{content:"";display:inline-block;width:26px;height:2px;background:#a3242a;vertical-align:middle;margin-right:12px}}
#sceneW{{position:absolute;left:520px;top:6px;width:668px;will-change:transform,opacity}}
#pills{{position:absolute;left:540px;top:22px;display:flex;gap:6px}}
.pill{{display:inline-flex;align-items:center;gap:7px;font:500 13px/1 'IBM Plex Mono',monospace;letter-spacing:.08em;padding:8px 11px;border-radius:999px;background:rgba(10,20,36,.6);border:1px solid rgba(214,232,255,.25);color:rgba(255,255,255,.78)}}
.pill i{{width:9px;height:9px;border-radius:50%;background:rgba(214,232,255,.35)}}
#tick{{position:absolute;left:0;bottom:0;width:1200px;height:50px;background:#172840;border-top:1px solid rgba(214,232,255,.2);overflow:hidden}}
#tickIn{{position:absolute;top:15px;left:0;white-space:nowrap;font:500 15px 'IBM Plex Mono',monospace;letter-spacing:.08em;color:#fff;will-change:transform}}
#tickIn b{{color:#ffd27a;font-weight:500}}
#tbar{{position:absolute;left:40px;top:500px;width:420px;height:64px;border-radius:22px;background:#172840;display:flex;align-items:center;gap:4px;padding:6px;box-sizing:border-box;box-shadow:0 18px 40px -16px rgba(0,0,0,.6);will-change:transform,opacity}}
#tbar .lg{{width:52px;height:50px;border-radius:16px;background:#c02b2f;display:grid;place-items:center;color:#fff}}
#tbar .ti{{flex:1;text-align:center;font:700 12px 'Public Sans';color:rgba(255,255,255,.86)}}
#tbar .ti svg{{display:block;margin:0 auto 3px;width:22px;height:22px}}
#tbar .cta{{background:#fff;color:#1f3350;font:700 15px 'Public Sans';border-radius:16px;padding:0 16px;height:50px;display:flex;align-items:center}}
{open(D+'/scene.css').read()}
</style></head><body><div id="st">
<div id="left">
 <svg id="logo" viewBox="0 0 {lg['lb'][2]-lg['lb'][0]+4:.1f} {lg['lb'][3]-lg['lb'][1]+4:.1f}"><svg viewBox="{vb(lg['lb'])}"><path fill="currentColor" d="{lg['lockup']}"/></svg></svg>
 <div id="eye">BORO PARK, BROOKLYN · SINCE 2015</div>
 <div class="mask" style="top:166px"><div class="hl" id="l1">Drawn by an</div></div>
 <div class="mask" style="top:224px"><div class="hl" id="l2">engineer.</div></div>
 <div class="mask" style="top:282px"><div class="hl" id="l3">Built by a</div></div>
 <div class="mask" style="top:340px"><div class="hl" id="l4"><em>mechanic.</em></div></div>
 <div id="sub">Steam heat, plumbing, Mirage® split units and remodeling. Free estimates in Boro Park.</div>
 <div id="tbar"><div class="lg"><svg viewBox="{vb(lg['mb'])}" width="38"><path fill="currentColor" d="{lg['mono']}"/></svg></div>
  <div class="ti"><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M14.7 6.3a4 4 0 0 0 5 5L21 13a6 6 0 0 1-7.6 1.4l-6.7 6.7a2 2 0 0 1-2.8-2.8l6.7-6.7A6 6 0 0 1 11 4l1.7 1.3-2 2 1.4 1.4 2-2Z"/></svg>Fix</div>
  <div class="ti"><svg viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="5" width="18" height="8" rx="2"/><path d="M7 16c0 2-1 3-1 3M12 16v3M17 16c0 2 1 3 1 3M7 10h10"/></g></svg>Split</div>
  <div class="ti"><svg viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>Call</div>
  <div class="cta">Get an Estimate</div></div>
</div>
<div id="sceneW"></div>
<div id="pills"><span class="pill" id="pHeat"><i></i>HEAT</span><span class="pill" id="pWater"><i></i>WATER</span><span class="pill" id="pAir"><i></i>AIR</span></div>
<div id="tick"><div id="tickIn">{(tick.replace("OFFICE 718-713-2050","<b>OFFICE 718-713-2050</b>"))*4}</div></div>
</div>
<script>{open(D+'/scene.js').read()}</script>
<script>
var $=function(i){{return document.getElementById(i)}};
Scene.mount($('sceneW'));
function cl(x){{return x<0?0:x>1?1:x}} function ease(x){{x=cl(x);return 1-Math.pow(1-x,3)}}
function spring(x){{if(x<=0)return 0;return 1-Math.exp(-6.5*x)*Math.cos(9*x)}}
var COL={{pHeat:['#ff7a45','rgba(255,122,69,.22)'],pWater:['#5ec2ff','rgba(94,194,255,.22)'],pAir:['#a9e3ff','rgba(169,227,255,.22)']}};
function pill(id,on){{var p=$(id),i=p.querySelector('i');var k=cl(on);i.style.background=k>0?COL[id][0]:'rgba(214,232,255,.35)';i.style.opacity=(0.4+0.6*k).toFixed(2);i.style.boxShadow='0 0 0 '+(4*k).toFixed(1)+'px '+COL[id][1];p.style.color='rgba(255,255,255,'+(0.78+0.22*k).toFixed(2)+')'}}
window.render=function(t){{
 var lo=spring((t-0.15)/0.7); $('logo').style.transform='translate3d(0,'+((1-lo)*-30).toFixed(2)+'px,0)'; $('logo').style.opacity=ease((t-0.1)/0.25).toFixed(3);
 $('eye').style.opacity=ease((t-0.45)/0.3).toFixed(3);
 [['l1',0.55],['l2',0.68],['l3',0.81],['l4',0.94]].forEach(function(a){{var k=ease((t-a[1])/0.8);$(a[0]).style.transform='translate3d(0,'+((1-k)*90).toFixed(2)+'px,0)'}});
 var sb=ease((t-1.3)/0.6); $('sub').style.opacity=sb.toFixed(3); $('sub').style.transform='translate3d(0,'+((1-sb)*16).toFixed(2)+'px,0)';
 var sk=spring((t-0.2)/0.9); $('sceneW').style.opacity=ease((t-0.15)/0.25).toFixed(3); $('sceneW').style.transform='translate3d(0,'+((1-sk)*30).toFixed(2)+'px,0) scale('+(0.97+0.03*sk).toFixed(4)+')';
 var st=t-0.2; Scene.apply(Math.max(0,st));
 pill('pHeat',(st-3.0)/0.25); pill('pWater',(st-3.7)/0.25); pill('pAir',(st-4.4)/0.25);
 $('pills').style.opacity=ease((t-1.0)/0.3).toFixed(3);
 var tb=spring((t-6.55)/0.8); $('tbar').style.transform='translate3d(0,'+((1-tb)*110).toFixed(2)+'px,0)'; $('tbar').style.opacity=ease((t-6.55)/0.25).toFixed(3);
 [].forEach.call($('tbar').children,function(c,i){{c.style.opacity=ease((t-6.7-i*0.06)/0.25).toFixed(3)}});
 var f=Math.round(t*60); $('tickIn').style.transform='translate3d('+(-f)+'px,0,0)';
}};
render(0);
</script></body></html>'''
open(OUT+'/og-video.html','w').write(html)
print('og html ok')
