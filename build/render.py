import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__)); import harness
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__)); OG=os.path.abspath(D+'/../og')
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1200,'height':630})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    harness.prep(pg); pg.goto('file://'+OG+'/og-video.html'); harness.fonts(pg); pg.wait_for_timeout(300)
    if errs: print(errs)
    if mode=='frames':
        for t in [0.9,3.6,5.6,8.0]:
            pg.evaluate(f'render({t})'); pg.screenshot(path=f'{D}/../shots/og_{t}.png')
    else:
        N=8*60; tmp=OG+'/og-video.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','60','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(N+1):
            pg.evaluate(f'render({i/60})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait()
        if ff.returncode==0: os.replace(tmp,OG+'/og-video.mp4')
        pg.evaluate('render(8)'); pg.screenshot(path=OG+'/og-image.jpg',type='jpeg',quality=90)
        print('rc',ff.returncode)
    b.close()
