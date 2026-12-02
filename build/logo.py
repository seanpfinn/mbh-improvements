import json,sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
f=TTFont(sys.argv[1]); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
hmtx=f['hmtx']
def run(text,size,x0,y0,pen,track=0):
    s=size/upm; x=x0
    for ch in text:
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,x,y0)); gs[g].draw(tp)
        x+=hmtx[g][0]*s+track
    return x
def build(parts):
    sp=SVGPathPen(gs); bp=BoundsPen(gs)
    for t,sz,x,y,tr in parts:
        run(t,sz,x,y,sp,tr); run(t,sz,x,y,bp,tr)
    return sp.getCommands(),bp.bounds
# lockup like live site: big MBH, Improvements under, shifted right
d,b=build([("MBH",100,0,100,-1),("Improvements",44,52,150,0)])
mono,mb=build([("MBH",100,0,100,-1)])
r=lambda b:[round(v,1) for v in b]
json.dump({"lockup":d,"lb":r(b),"mono":mono,"mb":r(mb)},open(sys.argv[2],'w'))
print(r(b),r(mb),len(d))
