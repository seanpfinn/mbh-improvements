import json,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(D+'/..')
lg=json.load(open(D+'/logo.json'))
b=lg['lb']; p=2; W=b[2]-b[0]+2*p; H=b[3]-b[1]+2*p
open(OUT+'/logo.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-p:.1f} {b[1]-p:.1f} {W:.1f} {H:.1f}"><path fill="#17202d" d="{lg["lockup"]}"/></svg>')
m=lg['mb']; mw=m[2]-m[0]; mh=m[3]-m[1]; S=64; sc=44/mw; tx=(S-mw*sc)/2-m[0]*sc; ty=(S-mh*sc)/2-m[1]*sc
fav=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#c02b2f"/><g transform="translate({tx:.2f} {ty:.2f}) scale({sc:.4f})"><path fill="#fff" d="{lg["mono"]}"/></g></svg>'
open(OUT+'/favicon.svg','w').write(fav)
full=fav.replace('rx="14"','rx="0"')
with sync_playwright() as pw:
    br=pw.chromium.launch(); pg=br.new_page()
    for n,s in [('apple-touch-icon.png',180),('icon-192.png',192),('icon-512.png',512)]:
        pg.set_viewport_size({'width':s,'height':s}); pg.set_content(f'<html><body style="margin:0">{full.replace("<svg ",f"<svg width=\"{s}\" height=\"{s}\" ")}</body></html>'); pg.screenshot(path=f'{OUT}/{n}')
    br.close()
json.dump({"name":"MBH Home Improvements","short_name":"MBH","start_url":"./","display":"standalone","background_color":"#f4f0e6","theme_color":"#1f3350","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]},open(OUT+'/site.webmanifest','w'),indent=1)
print('icons ok')
