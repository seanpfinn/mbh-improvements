import json,os,html,sys
D=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1] if len(sys.argv)>1 else D+'/..'
BASE=os.environ.get('BASE','https://mbh-improvements.vercel.app/')
os.makedirs(OUT,exist_ok=True)
lg=json.load(open(D+'/logo.json'))
def wh(b,p=2): return f"0 0 {b[2]-b[0]+2*p:.1f} {b[3]-b[1]+2*p:.1f}"
def vb(b,p=2): return f"{b[0]-p:.1f} {b[1]-p:.1f} {b[2]-b[0]+2*p:.1f} {b[3]-b[1]+2*p:.1f}"
G='https://mbhimprovements.com/'
gal=[('gallery/plumbing.jpg','The owner in a basement pit at the water meter, giving a thumbs-up with a new valve in hand','Water service','Cellar',True),
('gallery/ChimineMantenanceNy.jpg','The owner in a boiler room pointing at the chimney flue connection beside yellow gas piping','Boiler room','Flue',False),
('images/IMG_20231101_185512502.jpg','The owner kneeling on a cellar floor, wiring a control board with tools laid out around him','Controls','Fault finding',False),
('images/Electromechanic1.jpg','The owner testing an electric panel with a clamp meter beside a motor','Electric','Panels',False),
('gallery/cafeteria.jpg','A marble counter with a steel sink and two chrome beverage taps over a drip tray','Kitchen','Seltzer taps',False),
('gallery/par-de-ba-os.jpg','A bathroom wall opened above two toilets to show new copper supply lines','Bath','Copper lines',False),
('gallery/loseta.jpg','A worker setting large marble-look tiles on a bathroom wall','Tile','Bath walls',False),
('gallery/TilesandPlumbingwalls.jpg','A glossy marble tile floor in a room whose walls are framed and open for plumbing','Floors','Marble tile',False),
('gallery/RedOakBookShelves-Custommade.jpg','Custom red oak bookshelves with glass doors in a study','Woodwork','Red oak',False),
('gallery/herreria.jpg','Two workers installing a black iron railing at a brick house stoop','Iron work','Stoop rail',False),
('gallery/Skyligth.jpg','A worker framing a large glass skylight over a rooftop room','Roof','Skylight',False),
('images/IMG_20221212_162053398.jpg','Two workers laying a new wood floor in an attic room','Floors','Attic',False)]
gh=''
for i,(p,alt,a,b,big) in enumerate(gal):
    w,h=(456,668) if 'IMG_20231101' in p else (449,337) if 'IMG_20221212' in p else (505,379) if 'Electromechanic' in p else (1440,1080)
    gh+=f'   <figure class="sheet{" big" if big else ""}"><div class="ph"><img src="{G}{p}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{html.escape(alt)}"></div><figcaption><span>{a} · {b}</span><b>M-{i+2:02d}</b></figcaption></figure>\n'
svc=[
('heat','1','No heat','Steam &amp; hydronic','Heating, done by a mechanic.','Steam systems repaired, serviced and installed, plus the boilers, hot water tanks and controls that run them.',
 ['Steam heating systems','Boilers and burners','Hydronic heating','Radiator replacement','Hot water tanks','Circulator pumps','Thermostats and aquastats','Burner controls'],
 'Heating','Before Brooklyn','Hospital heating','From 2008 to 2015 the owner ran SERVITE, an industrial contractor doing pump systems and hospital heating in Tijuana.'),
('plumb','2','A leak or new line','Water, drain, steam','Plumbing, from the meter up.','Pipeline replacement and new lines for water, drains, steam and air, with the fixtures on the end of them.',
 ['Pipeline replacement','Water supply lines','Steam and drain lines','Air supply lines','Faucets and toilets','Hot water tanks','Machine hookups','Iron work'],
 'Plumbing','Estimate','Free in Boro Park','A minimum fee applies in other parts of the city. Call and we’ll tell you before we come.'),
('split','3','Window unit to split','Mirage® distributor','Split units, supplied and installed.','We’ve installed split units since 2015 and now supply Mirage®, with the most popular capacities and line-set lengths in stock.',
 ['Mirage® split units','Window-unit replacements','110 V or 220 V units','Supply only, or installed','Popular sizes in stock','Service and maintenance'],
 'Split unit','12,000 BTU','$800','Single unit, indoor and outdoor, supply only. Ask for installation prices and current availability.'),
('ctrl','4','A machine or control','Electric &amp; controls','Machines, motors and the controls behind them.','Electric control and fault finding for 24 V, 110 V and 240 V systems, plus the machines we install and connect.',
 ['Sensors, relays, contactors','Mikveh door controls','Automated machines','Seltzer machines (Crisally®)','Soda and beverage systems','Motor connections','Dedicated 110 V and 220 V lines','Solenoids and elements'],
 'Electric &amp; controls','Trained in','Electro-mechanics','Electric technician, aviation mechanic and electro-mechanical engineer before the first Brooklyn job.'),
('remodel','5','A remodel','Interiors','Remodeling, from partition to finish.','Wall partitions, extensions and full remodels, with the wood and iron work to finish them.',
 ['Wall partitions','Extensions','Interior remodeling','Wood work and shelving','Iron steps and railings','Tile and floors'],
 'Remodeling','A customer says','A new third floor','“We enjoy the new third floor and luxury dinette.” A Boro Park homeowner, on a remodel planned and run by MBH.'),
('plans','6','Plans first','Blueprints','Drawings before demolition.','We read and contribute to architectural and mechanical blueprints, and draw in AutoCAD® and SketchUp®.',
 ['Preliminary drafts','Executive projects','Architectural blueprints','Mechanical blueprints','AutoCAD® drawings','SketchUp® models'],
 'Drawings','Software','AutoCAD® · SketchUp®','Collaborate on your architect’s set, or start from a preliminary draft.')]
tabs='';pan=''
for i,(k,n,lab,sub,h3,lede,items,pre,sk,sv,sp) in enumerate(svc):
    on=i==0
    tabs+=f'    <button class="tab" role="tab" id="tab-{k}" aria-controls="pan-{k}" aria-selected="{str(on).lower()}" tabindex="{0 if on else -1}"><b aria-hidden="true">{n}</b><span>{lab}<small>{sub}</small></span></button>\n'
    lis=''.join(f'<li>{x}</li>' for x in items)
    extra=' <a class="btn btn-ghost" href="#split">See the swap</a>' if k=='split' else ''
    pan+=f'    <div class="panel" role="tabpanel" id="pan-{k}" aria-labelledby="tab-{k}" tabindex="0"{"" if on else " hidden"}><div><h3>{h3}</h3><p class="p-lede">{lede}</p><ul class="ticks">{lis}</ul><div class="p-cta"><a class="btn btn-red" href="#estimate" data-pre="{html.unescape(pre)}">Get an estimate<svg aria-hidden="true"><use href="#i-arrow"/></svg></a>{extra}</div></div><div class="spec dark"><p class="k" style="margin:0;color:var(--gold)">{sk}</p><p class="v" style="color:#fff">{sv}</p><p>{sp}</p></div></div>\n'
faq=[('Is the estimate free?','Yes, in the Boro Park neighborhood. For other parts of the city there’s a minimum fee. Call and we’ll tell you before we come.'),
('Where do you work?','Boro Park, Flatbush, Williamsburg, Staten Island, Queens and Upstate New York.'),
('When can I reach you?','The office is open Monday to Friday, 9:00am to 5:00pm. Call 718-713-2050, or the contractor directly at 347-546-8401.'),
('Can I buy a split unit without installation?','Yes. A 12,000 BTU Mirage single unit, indoor and outdoor, 110 V or 220 V, is $800 for the unit alone. Installation is quoted separately, so ask for installation prices and current stock.'),
('What warranty comes with a Mirage split?','Five years on the compressor.'),
('Can you draw the plans too?','Yes. We read and contribute to architectural and mechanical blueprints and work in AutoCAD and SketchUp, from a preliminary draft to a full executive project.'),
('How can I pay?','PayPal, Visa, Mastercard, American Express and Discover.')]
fh=''.join(f'   <details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q,a in faq)
elev=open(D+'/elev.svg').read()
jl={"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":"MBH Home Improvements","inLanguage":"en-US"},
 {"@type":"WebPage","@id":BASE+"#webpage","url":BASE,"name":"MBH Home Improvements · Plumbing, Steam Heat & Split Units · Boro Park, Brooklyn","isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#business"},"primaryImageOfPage":{"@id":BASE+"#ogimage"},"video":{"@id":BASE+"#ogvideo"}},
 {"@type":"ImageObject","@id":BASE+"#ogimage","url":BASE+"og/og-image.jpg","contentUrl":BASE+"og/og-image.jpg","width":1200,"height":630},
 {"@type":"VideoObject","@id":BASE+"#ogvideo","name":"MBH Home Improvements: drawn by an engineer, built by a mechanic","description":"A blueprint section of a Brooklyn row house draws itself, then the boiler fires, heat rises to the radiators, water runs to the kitchen and bath and a split unit starts blowing.","thumbnailUrl":BASE+"og/og-image.jpg","contentUrl":BASE+"og/og-video.mp4","uploadDate":"2026-12-01","duration":"PT8S","width":1200,"height":630},
 {"@type":["HomeAndConstructionBusiness","Plumber","HVACBusiness"],"@id":BASE+"#business","name":"MBH Home Improvements","legalName":"MBH Home Improvements Corp.","url":BASE,"image":BASE+"og/og-image.jpg","logo":BASE+"logo.svg","telephone":"+1-718-713-2050","email":"Ariel@MBHimprovements.com",
  "address":{"@type":"PostalAddress","streetAddress":"1245 59th Street","addressLocality":"Brooklyn","addressRegion":"NY","addressCountry":"US"},
  "hasMap":"https://www.google.com/maps/search/?api=1&query=1245+59th+Street+Brooklyn+NY","foundingDate":"2015",
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"}],
  "areaServed":[{"@type":"Place","name":n} for n in ["Borough Park, Brooklyn","Flatbush, Brooklyn","Williamsburg, Brooklyn","Staten Island","Queens","Upstate New York"]],
  "paymentAccepted":"PayPal, Visa, Mastercard, American Express, Discover","sameAs":["https://twitter.com/MBHMechanic"],
  "hasOfferCatalog":{"@type":"OfferCatalog","name":"Services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":x}} for x in ["Steam and hydronic heating","Plumbing","Split unit supply and installation","Electric controls and machine installation","Interior remodeling","Architectural and mechanical drawings"]]}},
 {"@type":"FAQPage","@id":BASE+"#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
t=open(D+'/template.html').read()
rep={'{{BASE}}':BASE,'{{JSONLD}}':json.dumps(jl,ensure_ascii=False).replace('</','<\\/'),'{{SCENE_CSS}}':open(D+'/scene.css').read(),'{{SCENE_JS}}':open(D+'/scene.js').read(),
 '{{LOGO_VB}}':vb(lg['lb']),'{{LOGO_D}}':lg['lockup'],'{{MONO_VB}}':vb(lg['mb']),'{{LOGO_WH}}':wh(lg['lb']),'{{MONO_WH}}':wh(lg['mb']),'{{MONO_D}}':lg['mono'],'{{GALLERY}}':gh,'{{TABS}}':tabs,'{{PANELS}}':pan,'{{FAQ}}':fh,'{{ELEV}}':elev}
for k,v in rep.items():
    assert k in t,k; t=t.replace(k,v)
assert '{{' not in t
open(OUT+'/index.html','w').write(t)
json.loads(jl and json.dumps(jl))
print('built',len(t))
