import sys
sys.path.insert(0, "/home/claude/w2")
from common import FONT, A, FLAG
from audio import *
DUR = 30.0

BURNER = '''<svg id="burner" viewBox="0 0 400 420" width="400" height="420">
<defs>
 <linearGradient id="wd" x1="0" x2="1"><stop offset="0" stop-color="#3b2208"/><stop offset=".5" stop-color="#7a4b16"/><stop offset="1" stop-color="#3b2208"/></linearGradient>
 <linearGradient id="gl" x1="0" x2="1"><stop offset="0" stop-color="#a8741c"/><stop offset=".5" stop-color="#f6d27c"/><stop offset="1" stop-color="#a8741c"/></linearGradient>
 <radialGradient id="ember" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff2c0"/><stop offset=".4" stop-color="#ff9a2a"/><stop offset="1" stop-color="#ff5a00" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="200" cy="96" rx="150" ry="40" fill="url(#ember)" id="glow" opacity=".7"/>
<!-- bowl -->
<path d="M80 92 L320 92 L300 170 L100 170 Z" fill="url(#wd)" stroke="#e3a72f" stroke-width="4"/>
<path d="M80 92 L100 62 L120 92 L140 62 L160 92 L180 62 L200 92 L220 62 L240 92 L260 62 L280 92 L300 62 L320 92" fill="url(#gl)" stroke="#e3a72f" stroke-width="3"/>
<ellipse cx="200" cy="92" rx="110" ry="10" fill="#1a0d03"/>
<circle cx="170" cy="88" r="9" fill="#ffb347"/><circle cx="210" cy="86" r="11" fill="#ffd27a"/><circle cx="240" cy="90" r="8" fill="#ff9a2a"/>
<!-- carving band -->
<g fill="none" stroke="#f6d27c" stroke-width="3">''' + "".join(f'<path d="M{112+i*30} 110 l15 22 l15 -22"/>' for i in range(6)) + '''</g>
<circle cx="200" cy="148" r="10" fill="#cfe0f7" stroke="#e3a72f" stroke-width="3"/><circle cx="140" cy="148" r="7" fill="#cfe0f7"/><circle cx="260" cy="148" r="7" fill="#cfe0f7"/>
<!-- waist -->
<path d="M100 170 L300 170 L250 250 L150 250 Z" fill="url(#wd)" stroke="#e3a72f" stroke-width="4"/>
<path d="M150 190 L250 190 M165 215 L235 215" stroke="#f6d27c" stroke-width="3"/>
<!-- base -->
<path d="M150 250 L250 250 L320 330 L80 330 Z" fill="url(#wd)" stroke="#e3a72f" stroke-width="4"/>
<path d="M80 330 L320 330 L320 360 L80 360 Z" fill="url(#gl)"/>
<g fill="#0a2350">''' + "".join(f'<path d="M{110+i*45} 300 l12 -16 l12 16 l-12 16z"/>' for i in range(5)) + '''</g>
<ellipse cx="200" cy="372" rx="200" ry="16" fill="#000" opacity=".45"/>
</svg>'''

html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Cairo;color:#fff;background:#030916}}
#bg{{position:absolute;inset:0;background:url("file://{A}/pat_dark.svg") 0 0/140px 140px,radial-gradient(90% 60% at 50% 72%,#0d2a5e 0%,#061430 55%,#030916 100%);opacity:.9}}
#cv{{position:absolute;inset:0}}
#burner{{position:absolute;left:340px;top:1480px;filter:drop-shadow(0 0 40px rgba(246,160,60,.35))}}
.n{{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}}
.cap{{position:absolute;left:60px;right:60px;top:1300px;text-align:center;font:800 54px/1.4 Cairo;color:#f6e3b4;text-shadow:0 4px 24px #000;opacity:0}}
#t0{{top:300px;font:900 84px/1.35 Cairo;color:#fff}}#t0 span{{color:#f6c453}}
#logo{{position:absolute;top:80px;left:0;right:0;text-align:center}}#logo img{{height:110px}}
#end{{position:absolute;left:60px;right:60px;top:1230px;text-align:center;opacity:0}}
#end h2{{font:900 80px/1.3 Cairo}}#end h2 span{{color:#f6c453}}#end p{{font:700 44px Cairo;color:#cfe0f7;margin-top:12px}}
#end .ph{{margin-top:40px;display:inline-block;background:#e3a72f;color:#0a2350;font:900 76px Mont;letter-spacing:3px;padding:14px 56px;border-radius:70px}}
.flag{{display:inline-flex;flex-direction:column;width:14px;height:34px;border-radius:3px;overflow:hidden;margin-inline-start:14px;vertical-align:middle}}.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
#vig{{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 50%,transparent 55%,rgba(0,0,0,.6));pointer-events:none}}
#fade{{position:absolute;inset:0;background:#030916;pointer-events:none}}
</style></head><body>
<div id="bg"></div><canvas id="cv" width="1080" height="1920"></canvas>{BURNER}<div id="vig"></div>
<div id="logo"><img src="file://{A}/logo_white.png"></div>
<div class="cap" id="t0">من دخان اللبان..<br><span>تُكتب السنة الجديدة</span></div>
<div class="cap" id="c1">سنة تقترب من نهايتها</div>
<div class="cap" id="c2">جرد المخزون والأصول</div>
<div class="cap" id="c3">مطابقة البنوك والذمم</div>
<div class="cap" id="c4">إقفال الدفاتر بثقة</div>
<div class="cap" id="c5">ابدأ <span class="n">2027</span> بدفاتر نظيفة</div>
<div id="end"><h2>نمر العالمية<br><span>نُقفل سنتك بثقة</span></h2><p>محاسبة · تدقيق · ضرائب{FLAG}</p><div class="ph" dir="ltr">91474750</div></div>
<div id="fade"></div>
<script>
const W=1080,H=1920,N=7000,NS=900,DUR={DUR};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,io=(t,a,b)=>ease(cl((t-a)/(b-a)));
let s=7;const R=()=>{{s=(s*16807)%2147483647;return s/2147483647}};
const P=[];for(let i=0;i<N+NS;i++)P.push({{b:R(),sw:(R()-.5)*2,ph:R()*6.28,d:R(),nx:R()-.5,ny:R()-.5,sz:.55+R()*.9,c:R()}});
const cv=document.getElementById('cv'),ctx=cv.getContext('2d');
function sprite(col){{const c=document.createElement('canvas');c.width=c.height=32;const x=c.getContext('2d');const g=x.createRadialGradient(16,16,0,16,16,16);
 g.addColorStop(0,col);g.addColorStop(.25,col.replace('1)','.55)'));g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,32,32);return c}}
const SPR=[sprite('rgba(255,214,120,1)'),sprite('rgba(255,244,214,1)'),sprite('rgba(120,180,255,1)')];
const T={{}};
function sample(draw){{const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');x.fillStyle='#fff';x.strokeStyle='#fff';draw(x);
 const d=x.getImageData(0,0,W,H).data,pts=[];for(let y=0;y<H;y+=3)for(let X=0;X<W;X+=3)if(d[(y*W+X)*4+3]>140)pts.push([X,y]);
 for(let i=pts.length-1;i>0;i--){{const j=Math.floor(R()*(i+1));[pts[i],pts[j]]=[pts[j],pts[i]]}}
 const out=[];for(let i=0;i<N;i++){{const p=pts[i%pts.length];out.push([p[0]+(R()-.5)*2.5,p[1]+(R()-.5)*2.5])}}return out}}
function txt(str,font,cy){{return sample(x=>{{x.font=font;x.textAlign='center';x.textBaseline='middle';x.direction='rtl';x.fillText(str,W/2,cy)}})}}
function star(){{return sample(x=>{{const cx=W/2,cy=800,r=330;x.lineWidth=26;x.lineJoin='round';
 for(const rot of [0,Math.PI/4]){{x.beginPath();for(let k=0;k<4;k++){{const a=rot+k*Math.PI/2+Math.PI/4;x.lineTo(cx+r*Math.cos(a),cy+r*Math.sin(a))}}x.closePath();x.stroke()}}
 x.beginPath();x.arc(cx,cy,120,0,7);x.stroke();x.beginPath();x.arc(cx,cy,40,0,7);x.fill();
 for(let k=0;k<8;k++){{const a=k*Math.PI/4;x.beginPath();x.arc(cx+200*Math.cos(a),cy+200*Math.sin(a),14,0,7);x.fill()}}}})}}
window.ready=async function(){{
 await document.fonts.load('900 300px Mont','2026');await document.fonts.load('900 300px Cairo','جرد مطابقة إقفال');
 T.y26=txt('2026','900 330px Mont',820);T.w1=txt('جرد','900 360px Cairo',800);T.w2=txt('مطابقة','900 290px Cairo',800);
 T.w3=txt('إقفال','900 330px Cairo',800);T.y27=txt('2027','900 340px Mont',820);T.st=star();window.seek(0)}};
function smoke(p,t,i){{const L=4.2,age=((t/L+p.b)%1);const y=1560-age*1250;const x=540+Math.sin(p.ph+t*.9+age*5)*(18+age*90)+p.sw*age*age*320;return [x,y,Math.sin(Math.PI*age)]}}
// keyframes: [start,end,fromKey,toKey,mode]
const K=[[3.0,5.4,'smoke','y26'],[7.6,9.0,'y26','w1'],[10.6,12.0,'w1','w2'],[13.6,15.0,'w2','w3'],[16.6,19.2,'w3','y27','burst'],[21.8,23.6,'y27','st'],[25.6,27.6,'st','up']];
function at(key,p,i,t){{if(key==='smoke')return smoke(p,t,i);const q=T[key][i];
 const sh=1.6;return [q[0]+Math.sin(t*2+p.ph)*sh,q[1]+Math.cos(t*1.7+p.ph)*sh,1]}}
window.seek=function(t){{
 ctx.globalCompositeOperation='source-over';ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation='lighter';
 document.getElementById('cv').style.transform=`scale(${{1+.035*t/DUR}})`;
 // stage
 let st=null;for(const k of K){{if(t>=k[0])st=k}}
 for(let i=0;i<N;i++){{const p=P[i];let x,y,a;
  if(!st||!T.y26){{[x,y,a]=smoke(p,t,i);a*=io(t,0,1.5)}}
  else{{const [s0,s1,f,to,mode]=st;const k=io(t,s0+p.d*.5,s1-.5+p.d*.5);
   const A=at(f,p,i,t);
   if(to==='up'){{x=A[0]+p.nx*260*k+Math.sin(t*2+p.ph)*30*k;y=A[1]-700*k*k*(0.6+p.d);a=1-k}}
   else{{const B=at(to,p,i,t);x=A[0]+(B[0]-A[0])*k;y=A[1]+(B[1]-A[1])*k;a=A[2]+(B[2]-A[2])*k;
    const sw=Math.sin(Math.PI*k);
    if(mode==='burst'){{const dx=A[0]-540,dy=A[1]-800,dl=Math.hypot(dx,dy)+1;x+=dx/dl*520*sw*(0.4+p.d)+p.nx*260*sw;y+=dy/dl*520*sw*(0.4+p.d)+p.ny*260*sw}}
    else{{x+=p.nx*230*sw;y+=p.ny*230*sw-80*sw}}}}}}
  if(a<=0.01)continue;const sz=(st&&st[3]!=='up'&&t>st[1]?7:9)*p.sz;
  ctx.globalAlpha=Math.min(1,a)*.85;ctx.drawImage(SPR[p.c<.8?0:(p.c<.95?1:2)],x-sz,y-sz,sz*2,sz*2)}}
 // persistent smoke from burner
 for(let i=N;i<N+NS;i++){{const p=P[i];const [x,y,a]=smoke(p,t*1.1,i);if(y<900)continue;ctx.globalAlpha=a*.35*(1-io(t,26,28));ctx.drawImage(SPR[1],x-10,y-10,20,20)}}
 ctx.globalAlpha=1;
 const o=(id,v)=>{{const e=document.getElementById(id);e.style.opacity=v;e.style.transform=`translateY(${{(1-Math.min(1,v*1.5))*20}}px)`}};
 o('t0',io(t,.5,1.4)*(1-io(t,2.8,3.4)));o('c1',io(t,5.2,5.9)*(1-io(t,7.3,7.8)));o('c2',io(t,8.8,9.3)*(1-io(t,10.4,10.8)));
 o('c3',io(t,11.8,12.3)*(1-io(t,13.4,13.8)));o('c4',io(t,14.8,15.3)*(1-io(t,16.4,16.8)));o('c5',io(t,19.2,19.9)*(1-io(t,21.6,22.1)));
 o('end',io(t,24.2,25.2));
 document.getElementById('glow').setAttribute('opacity',.55+.25*Math.sin(t*3.1)+.1*Math.sin(t*7.3));
 document.getElementById('burner').style.opacity=1-io(t,23.4,24.4);
 document.getElementById('fade').style.opacity=Math.max(1-io(t,0,1),io(t,29,30));
}};
</script></body></html>'''
open("/home/claude/w2/r05.html", "w").write(html)
cues = [(0, boom() * .5), (0.4, whoosh(2.5, 100, 800) * .8), (3.0, riser(2.2)), (5.0, chime(523)), (5.1, shimmer(2.5)),
        (7.6, whoosh(1.2, 300, 3000)), (8.9, chime(659)), (10.6, whoosh(1.2, 300, 3000)), (11.9, chime(784)),
        (13.6, whoosh(1.2, 300, 3000)), (14.9, chime(880)), (16.2, riser(1.6)), (17.6, boom()), (17.7, shimmer(3)), (19.0, chime(1046)),
        (21.8, whoosh(1.6, 200, 2500)), (23.4, chime(1318) * .8), (23.5, shimmer(3)), (24.4, chime(784)), (25.6, whoosh(2.0, 150, 1500) * .7)]
mix(cues, DUR, "/home/claude/w2/r05.wav", padchord=(110, 146.8, 220, 261.6), padvol=.05)
print(DUR)
