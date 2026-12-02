import base64,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS={'Patua One':('PatuaOne-Regular.ttf',400,'normal'),'Zilla Slab':[('ZillaSlab-SemiBold.ttf',600,'normal'),('ZillaSlab-SemiBoldItalic.ttf',600,'italic')],
 'Public Sans':[('PublicSans.ttf','100 900','normal')],
 'IBM Plex Mono':[('IBMPlexMono-Regular.ttf',400,'normal'),('IBMPlexMono-Medium.ttf',500,'normal')]}
def fontcss():
    out=''
    for fam,v in FONTS.items():
        for fn,w,st in (v if isinstance(v,list) else [v]):
            b=base64.b64encode(open(f'{S}/fonts/{fn}','rb').read()).decode()
            out+=f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b}) format('truetype');font-weight:{w};font-style:{st};font-display:block}}\n"
    return out
FCSS=fontcss()
STAND=None
def standin():
    global STAND
    if STAND is None:
        from PIL import Image,ImageDraw
        import io
        im=Image.new('RGB',(800,600),(120,110,95)); d=ImageDraw.Draw(im)
        for i in range(0,800,40): d.line([(i,0),(i-300,600)],fill=(135,124,108),width=14)
        d.rectangle([250,200,550,400],fill=(90,82,70))
        buf=io.BytesIO(); im.save(buf,'JPEG',quality=70); STAND=buf.getvalue()
    return STAND
def prep(page):
    page.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(status=200,content_type='text/css',body=''))
    page.route('**/fonts.gstatic.com/**',lambda r:r.fulfill(status=404,body=''))
    page.route('**/mbhimprovements.com/**',lambda r:r.fulfill(status=200,content_type='image/jpeg',body=standin()))
def fonts(page):
    page.add_style_tag(content=FCSS)
    page.evaluate("document.fonts.ready")
