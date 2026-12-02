/* MBH blueprint scene — a section drawing of a Brooklyn row house whose systems come online.
   Deterministic: Scene.mount(el) then Scene.apply(t) (seconds). Shared by the site and the OG video. */
(function(){
var T_END = 6.4;
// drawable linework, in drawing order: [d, cls]
var L = [
 // ground + street
 ["M8 360H632","g"],
 // house shell: party walls, floors, roof
 ["M110 470V150M118 470V150","w"],["M500 470V150M492 470V150","w"],
 ["M110 470H500","w"],["M110 360H500","w"],["M118 262H492M118 258H492","w"],
 ["M104 150H506M104 138H506M104 138V150M506 138V150","w"],
 ["M112 150V104H128V150","w"],
 // cornice dentils
 ["M130 138V132H146V138M160 138V132H176V138M190 138V132H206V138M220 138V132H236V138M250 138V132H266V138M280 138V132H296V138M310 138V132H326V138M340 138V132H356V138M370 138V132H386V138M400 138V132H416V138M430 138V132H446V138M460 138V132H476V138","t"],
 // stoop
 ["M110 360H96V348H82V336H68V324H110","t"],
 // basement: boiler, flue, water heater
 ["M140 400H200V462H140Z","e"],["M150 446H190V456H150Z","t"],
 ["M168 400V384H122","e"],
 ["M252 404Q252 398 258 398H280Q286 398 286 404V462H252Z","e"],
 // meter
 ["M296 464m-9 0a9 9 0 1 0 18 0a9 9 0 1 0 -18 0","e"],
 // floor 1: radiator, stairs, kitchen counter + seltzer tap + machine
 ["M226 322H276V352H226Z","e"],["M234 322V352M242 322V352M250 322V352M258 322V352M266 322V352","t"],
 ["M300 360L370 262M300 360H312L320 348H330L338 336H348L356 324H364L372 312","e"],
 ["M378 326H484V360M378 326V360","e"],["M418 326V336H448V326","t"],
 ["M466 326V306Q466 300 472 300H476","e"],["M452 336H480V356H452Z","t"],
 // floor 2: radiator, tub, toilet, new partition
 ["M226 220H276V250H226Z","e"],["M234 220V250M242 220V250M250 220V250M258 220V250M266 220V250","t"],
 ["M398 232H488V258M398 232V258","e"],
 ["M356 244H380V258H356ZM360 244V234H378V244","e"],
 // split unit: indoor head, line set, outdoor unit on bracket
 ["M288 162H362V178H288Z","e"],
 ["M362 172H492","t"],
 ["M500 222H560V180H500","e"],["M520 222L500 236","t"],
 ["M532 201m-13 0a13 13 0 1 0 26 0a13 13 0 1 0 -26 0","e"],
 // drain stack
 ["M474 258V470M474 466H560","d"]
];
// pipe overlays (revealed by flow)
var STEAM = "M200 404H214V214M214 336H226M214 234H226";
var WATER = "M20 464H287M305 464H440V240M440 330H434V326M440 240H420V232";
var REMODEL = "M388 152V256";
var CALL = [ // n, balloon x,y, target x,y, t
 [1,70,412,140,425,4.9],[2,580,290,446,290,5.05],[3,330,112,325,160,5.2],
 [4,580,338,482,330,5.35],[5,340,404,330,348,5.5],[6,294,506,318,500,5.65]
];
var NS="http://www.w3.org/2000/svg", el, parts={};
function svg(){
 var s='<svg viewBox="0 0 640 540" xmlns="'+NS+'" role="img" aria-labelledby="scnT scnD" class="scene">'
 +'<title id="scnT">Section drawing of a Brooklyn row house</title>'
 +'<desc id="scnD">A blueprint section of a row house from basement to roof. The linework draws itself, then the steam boiler fires and heat rises to the radiators, water runs up the supply riser to the kitchen and bath, and the split unit starts blowing. Six numbered callouts mark the boiler, the water lines, the split unit, the seltzer line, the stairs and new partition, and the drawing’s title block.</desc>'
 +'<defs><pattern id="bpg" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="rgba(214,232,255,.07)" stroke-width="1"/></pattern>'
 +'<pattern id="bpg5" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100 0H0V100" fill="none" stroke="rgba(214,232,255,.11)" stroke-width="1"/></pattern>'
 +'<pattern id="earth" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V10" stroke="rgba(214,232,255,.14)" stroke-width="1"/></pattern></defs>'
 +'<rect width="640" height="540" fill="url(#bpg)"/><rect width="640" height="540" fill="url(#bpg5)"/>'
 +'<g id="scFill" opacity="0"><rect x="8" y="360" width="102" height="110" fill="url(#earth)"/><rect x="500" y="360" width="132" height="110" fill="url(#earth)"/>'
 +'<rect x="118" y="262" width="374" height="98" fill="rgba(214,232,255,.035)"/><rect x="118" y="150" width="374" height="108" fill="rgba(214,232,255,.05)"/><rect x="118" y="360" width="374" height="110" fill="rgba(214,232,255,.025)"/>'
 +'<text x="128" y="276" class="sc-lab">PARLOR FLOOR</text><text x="128" y="166" class="sc-lab">2ND FLOOR</text><text x="128" y="398" class="sc-lab">CELLAR</text>'
 +'<text x="392" y="168" class="sc-lab sc-new">NEW</text></g>'
 +'<g id="scRad1" opacity="0"><rect x="226" y="322" width="50" height="30" fill="#ff7a45" opacity=".55"/></g>'
 +'<g id="scRad2" opacity="0"><rect x="226" y="220" width="50" height="30" fill="#ff7a45" opacity=".55"/></g>'
 +'<g fill="none" stroke-linecap="round" stroke-linejoin="round">';
 L.forEach(function(p,i){ s+='<path class="ln ln-'+p[1]+'" d="'+p[0]+'" pathLength="1"/>'; });
 s+='<path id="scSteam" class="flow flow-steam" d="'+STEAM+'" pathLength="1"/>'
  +'<path id="scWater" class="flow flow-water" d="'+WATER+'" pathLength="1"/>'
  +'<path id="scRemodel" class="ln-new" d="'+REMODEL+'" pathLength="1"/>'
  +'</g>'
  +'<g id="scFlame" transform="translate(170 451)"><path d="M0 4C-7 4-8-3-4-8C-4-4-1-4-1-6C-1-10 2-12 3-15C4-10 8-7 8-1C8 3 4 4 0 4Z" fill="#ff7a45"/><path d="M0 4C-3 4-3 0-1-3C0-1 1-1 1-2C2 0 3 1 3 2C3 4 1 4 0 4Z" fill="#ffd27a"/></g>'
  +'<g id="scFan" transform="translate(532 201)"><path d="M0 0L0-11M0 0L9.5 5.5M0 0L-9.5 5.5" stroke="#d6e8ff" stroke-width="2.4" stroke-linecap="round"/></g>'
  +'<g id="scAir" fill="none" stroke="#a9e3ff" stroke-width="1.6" stroke-linecap="round" opacity="0">'
  +'<path d="M296 186Q300 196 296 206Q292 216 296 226" stroke-dasharray="5 7"/><path d="M325 186Q329 196 325 206Q321 216 325 226" stroke-dasharray="5 7"/><path d="M354 186Q358 196 354 206Q350 216 354 226" stroke-dasharray="5 7"/></g>'
  +'<g id="scBubbles" fill="#a9e3ff" opacity="0"><circle cx="472" cy="306" r="1.6"/><circle cx="476" cy="312" r="1.2"/><circle cx="470" cy="316" r="1.4"/></g>';
 CALL.forEach(function(c){
  s+='<g class="callout" id="co'+c[0]+'"><path d="M'+c[1]+' '+c[2]+'L'+c[3]+' '+c[4]+'" stroke="#ffd9cf" stroke-width="1.2" stroke-dasharray="3 3"/><circle cx="'+c[3]+'" cy="'+c[4]+'" r="2.6" fill="#ffd9cf"/>'
   +'<g class="cb" transform="translate('+c[1]+' '+c[2]+')"><circle r="12" fill="#c02b2f" stroke="#ffd9cf" stroke-width="1.5"/><text y="4.6" text-anchor="middle" class="sc-num">'+c[0]+'</text></g></g>';
 });
 // title block
 s+='<g id="scTB" class="tb"><path d="M318 482H632V532H318ZM318 498H632M496 482V532M574 498V532" fill="none" stroke="#d6e8ff" stroke-width="1.2"/>'
  +'<text x="326" y="494" class="tb-t">MBH HOME IMPROVEMENTS CORP.</text><text x="504" y="494" class="tb-s">1245 59TH ST, BKLYN</text>'
  +'<text x="326" y="512" class="tb-s">HEAT · WATER · AIR</text><text x="326" y="526" class="tb-s">NOT TO SCALE</text>'
  +'<text x="504" y="512" class="tb-s">DRAWN</text><text x="504" y="526" class="tb-s">AND BUILT</text>'
  +'<text x="582" y="512" class="tb-s">SHEET</text><text x="582" y="528" class="tb-big">M-1</text></g>'
  +'<g id="scLeg" class="tb"><text x="12" y="498" class="tb-s">SECTION A–A · LOOKING NORTH</text><path d="M12 512H132M12 508V516M42 508V516M72 508V516M102 508V516M132 508V516" stroke="#d6e8ff" stroke-width="1.2" fill="none"/><text x="12" y="530" class="tb-s">0   4   8   12   16 FT</text></g>'
  +'</svg>';
 return s;
}
function clamp(x){return x<0?0:x>1?1:x}
function ease(x){x=clamp(x);return 1-Math.pow(1-x,3)}
function spring(x){ if(x<=0) return 0; return 1-Math.exp(-6.5*x)*Math.cos(9*x); }
var lines=[], N=0;
function mount(host){
 host.innerHTML=svg(); el=host.querySelector('svg');
 lines=[].slice.call(el.querySelectorAll('.ln')); N=lines.length;
 ['scFill','scRad1','scRad2','scSteam','scWater','scRemodel','scFlame','scFan','scAir','scBubbles','scTB','scLeg'].forEach(function(id){parts[id]=el.querySelector('#'+id)});
 parts.callouts=CALL.map(function(c){var g=el.querySelector('#co'+c[0]);return {g:g,b:g.querySelector('.cb'),x:c[1],y:c[2],t:c[5],lead:g.querySelector('path')}});
 lines.forEach(function(p){p.style.strokeDasharray='1 1'});
 ['scSteam','scWater','scRemodel'].forEach(function(k){parts[k].style.strokeDasharray='1 1'});
 return el;
}
function state(t){ return {heat: t>=3.0, water: t>=3.7, air: t>=4.4}; }
function apply(t){
 if(!el) return;
 lines.forEach(function(p,i){ var st=.15+ i/N*1.75; var k=ease((t-st)/.6); p.style.strokeDashoffset=(1-k).toFixed(4); p.style.opacity=k>0.002?1:0; });
 var f=ease((t-2.1)/.6); parts.scFill.setAttribute('opacity',f.toFixed(3));
 parts.scTB.setAttribute('opacity',ease((t-.9)/.8).toFixed(3)); parts.scLeg.setAttribute('opacity',ease((t-1.1)/.8).toFixed(3));
 // remodel partition
 var rk=ease((t-2.2)/.7); parts.scRemodel.style.strokeDashoffset=(1-rk).toFixed(4); parts.scRemodel.style.opacity=rk>0.002?1:0;
 // flame ignites at 2.8
 var fl=spring((t-2.75)/.55); var flick= t>3.3? 1+0.06*Math.sin(t*7.3)+0.04*Math.sin(t*11.1):1;
 parts.scFlame.setAttribute('transform','translate(170 451) scale('+Math.max(0,fl*flick).toFixed(3)+')');
 // steam rises
 var sk=ease((t-3.0)/.9); parts.scSteam.style.strokeDashoffset=(1-sk).toFixed(4); parts.scSteam.style.opacity=sk>0.002?1:0;
 parts.scRad1.setAttribute('opacity',ease((t-3.45)/.5).toFixed(3));
 parts.scRad2.setAttribute('opacity',ease((t-3.75)/.5).toFixed(3));
 // water
 var wk=ease((t-3.7)/.9); parts.scWater.style.strokeDashoffset=(1-wk).toFixed(4); parts.scWater.style.opacity=wk>0.002?1:0;
 var bub=ease((t-4.5)/.4); parts.scBubbles.setAttribute('opacity',bub.toFixed(3));
 if(bub>0){ [].forEach.call(parts.scBubbles.children,function(c,i){ var ph=((t*0.9+i*.33)%1); c.setAttribute('transform','translate(0 '+(-ph*10).toFixed(2)+')'); c.setAttribute('opacity',(1-ph).toFixed(2)); }); }
 // air
 var a=ease((t-4.4)/.5); parts.scAir.setAttribute('opacity',a.toFixed(3));
 var off=-(Math.round(Math.max(0,t-4.4)*24*10)/10); [].forEach.call(parts.scAir.children,function(p){p.setAttribute('stroke-dashoffset',off)});
 var spin=Math.max(0,t-4.3); var ang=spin<1? 360*spin*spin*1.2 : 360*(1.2+ (spin-1)*2.4);
 parts.scFan.setAttribute('transform','translate(532 201) rotate('+(ang%360).toFixed(1)+')'); parts.scFan.setAttribute('opacity',ease((t-1.75)/.4).toFixed(3));
 // callouts
 parts.callouts.forEach(function(c){ var k=Math.max(0,spring((t-c.t)/.6)); var l=ease((t-c.t+.05)/.35);
  c.b.setAttribute('transform','translate('+c.x+' '+c.y+') scale('+k.toFixed(3)+')');
  c.lead.style.opacity=l.toFixed(3); c.g.querySelector('circle').style.opacity=l.toFixed(3); });
 return state(t);
}
window.Scene={mount:mount,apply:apply,state:state,END:T_END};
})();
