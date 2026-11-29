import sys
sys.path.insert(0, "/home/claude/w2")
from common import FONT, A, FLAG
from audio import *
DUR = 33.0
QS = [
 ("ما نسبة ضريبة القيمة المضافة<br>في سلطنة عُمان؟", ["<span class='n'>5%</span>", "<span class='n'>10%</span>"], 0),
 ("إقرار ضريبة الدخل للشركات<br>(للسنة المنتهية في 31 ديسمبر)<br>يُقدَّم حتى:", ["<span class='n'>31</span> يناير", "<span class='n'>30</span> أبريل"], 1),
 ("هل تُهلك الأرض<br>في الدفاتر المحاسبية؟", ["نعم، كل سنة", "لا تُهلك"], 1),
 ("متى تبدأ الفوترة الإلكترونية<br>لمن تتجاوز توريداتهم<br><span class='n'>5</span> ملايين ر.ع.؟", ["<span class='n'>1</span> أبريل <span class='n'>2027</span>", "<span class='n'>1</span> يناير <span class='n'>2027</span>"], 0),
 ("كم سنة تحتفظ بسجلات<br>ضريبة القيمة المضافة؟", ["<span class='n'>3</span> سنوات", "<span class='n'>10</span> سنوات"], 1),
]
T0, QL = 3.0, 5.0   # question i starts at T0+i*QL
qhtml = ""
for i, (q, opts, c) in enumerate(QS):
    o = "".join(f'<div class="opt" id="o{i}_{j}"><b>{"أب"[j]}</b><span>{t}</span></div>' for j, t in enumerate(opts))
    qhtml += f'''<div class="q" id="q{i}"><div class="qn">السؤال <span class="n">{i+1}</span> / <span class="n">5</span></div><div class="qt">{q}</div><div class="opts">{o}</div></div>'''

DHOW = '''<svg id="dhow" viewBox="0 0 300 260" width="440" height="381">
 <defs><linearGradient id="sail" x1="0" x2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#f3e2bd"/></linearGradient>
 <linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a5b1c"/><stop offset="1" stop-color="#5e3410"/></linearGradient></defs>
 <path d="M150 30 L150 190" stroke="#5e3410" stroke-width="6"/>
 <path d="M150 34 Q 60 90 40 176 L150 176 Z" fill="url(#sail)" stroke="#c99a4a" stroke-width="3"/>
 <path d="M150 34 L 92 20" stroke="#5e3410" stroke-width="5" stroke-linecap="round"/>
 <path d="M158 70 Q 215 120 222 176 L158 176 Z" fill="url(#sail)" stroke="#c99a4a" stroke-width="3"/>
 <path d="M18 182 L282 176 Q 270 214 236 226 L 70 228 Q 40 214 18 182 Z" fill="url(#hull)"/>
 <path d="M282 176 L298 150" stroke="#5e3410" stroke-width="7" stroke-linecap="round"/>
 <path d="M30 192 L272 188" stroke="#e3a72f" stroke-width="4"/>
 <g fill="#e3a72f">''' + "".join(f'<circle cx="{60+i*30}" cy="208" r="5"/>' for i in range(7)) + '''</g>
 <rect x="146" y="8" width="26" height="18" fill="#db161b"/><rect x="152" y="8" width="20" height="6" fill="#fff"/><rect x="152" y="20" width="20" height="6" fill="#008000"/>
</svg>'''

html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Cairo;color:#0a2350}}
body{{background:linear-gradient(180deg,#bfe0ff 0%,#e9f4ff 38%,#fff6e3 62%,#ffe2a8 74%)}}
.n{{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#sun{{position:absolute;left:540px;width:300px;height:300px;margin-left:-150px;border-radius:50%;background:radial-gradient(circle,#fff3c4 0%,#f6c453 45%,rgba(246,196,83,0) 70%)}}
#sea{{position:absolute;left:0;right:0;top:1420px;bottom:0;background:linear-gradient(180deg,#1f8be0,#0b3d8a 60%,#0a2350)}}
.wave{{position:absolute;left:-200px;width:1480px;height:60px;background:repeating-radial-gradient(circle at 50% -20px,transparent 0 40px,rgba(255,255,255,.35) 41px 45px,transparent 46px 80px);background-size:120px 60px}}
#dhow{{position:absolute;top:1090px;filter:drop-shadow(0 18px 20px rgba(0,0,0,.25))}}
#track{{position:absolute;top:1700px;left:90px;right:90px;height:16px;border-radius:10px;background:rgba(255,255,255,.25)}}
#prog{{position:absolute;right:0;top:0;bottom:0;border-radius:10px;background:linear-gradient(270deg,#e3a72f,#f6d27c)}}
.dot{{position:absolute;top:-14px;width:44px;height:44px;border-radius:50%;background:#0a2350;border:4px solid #fff;color:#fff;font:900 22px Mont;text-align:center;line-height:36px}}
#logo{{position:absolute;top:80px;left:0;right:0;text-align:center}}#logo img{{height:120px}}
#intro{{position:absolute;top:330px;left:60px;right:60px;text-align:center}}
#intro .pill{{display:inline-block;background:#0a2350;color:#f6c453;font:800 46px Cairo;padding:10px 46px;border-radius:60px}}
#intro h1{{font:900 150px/1.15 Cairo;margin-top:20px}}#intro h1 span{{color:#1677d6}}#intro p{{font:800 56px Cairo;color:#b27508;margin-top:10px}}
.q{{position:absolute;top:290px;left:70px;right:70px;opacity:0}}
.qn{{display:inline-block;background:#0a2350;color:#fff;font:800 38px Cairo;padding:8px 34px;border-radius:40px}}
.qt{{font:900 66px/1.45 Cairo;margin-top:24px;min-height:300px}}
.opts{{display:flex;flex-direction:column;gap:26px;margin-top:20px}}
.opt{{display:flex;align-items:center;gap:26px;background:#fff;border:5px solid #c9daef;border-radius:36px;padding:22px 34px;font:800 58px Cairo;box-shadow:0 12px 30px rgba(10,35,80,.08)}}
.opt b{{width:78px;height:78px;border-radius:24px;background:#e9f2fc;color:#1677d6;font:900 46px Cairo;display:flex;align-items:center;justify-content:center;flex:none}}
.opt.ok{{border-color:#0e9f6e;background:#effaf5}}.opt.ok b{{background:#0e9f6e;color:#fff}}.opt.no{{opacity:.35}}
#timer{{position:absolute;top:300px;left:70px;width:120px;height:120px}}
#end{{position:absolute;top:300px;left:60px;right:60px;text-align:center;opacity:0}}
#end h2{{font:900 96px/1.3 Cairo}}#end h2 span{{color:#1677d6}}#end p{{font:800 52px/1.5 Cairo;color:#3a5070;margin-top:20px}}
#end .ph{{margin-top:50px;display:inline-block;background:#0a2350;color:#fff;font:900 78px Mont;letter-spacing:3px;padding:16px 60px;border-radius:70px;box-shadow:0 0 0 8px #e3a72f}}
#end .sl{{font:800 44px Cairo;color:#b27508;margin-top:30px}}
.flag{{display:inline-flex;flex-direction:column;width:14px;height:34px;border-radius:3px;overflow:hidden;margin-inline-start:14px;vertical-align:middle}}.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
</style></head><body>
<div id="sun"></div>
<div id="logo"><img src="file://{A}/logo.png"></div>
<div id="intro"><div class="pill">تحدّي نمر</div><h1><span class="n">5</span> أسئلة<br><span>ضريبية</span></h1><p>عندك <span class="n">3</span> ثوانٍ لكل سؤال ⏱️</p></div>
{qhtml}
<svg id="timer" viewBox="0 0 120 120"><circle cx="60" cy="60" r="50" fill="#fff" stroke="#e3ecf7" stroke-width="12"/><circle id="ring" cx="60" cy="60" r="50" fill="none" stroke="#e3a72f" stroke-width="12" stroke-linecap="round" stroke-dasharray="314" transform="rotate(-90 60 60)"/><text id="tnum" x="60" y="76" text-anchor="middle" font-family="Mont" font-weight="900" font-size="46" fill="#0a2350">3</text></svg>
<div id="end"><h2>كم إجابة<br><span>صحيحة</span> من <span class="n">5</span>؟</h2><p>اكتب نتيجتك في التعليقات 👇<br>وتحدَّ صديقاً يعرف في الضرائب</p><div class="ph" dir="ltr">91474750</div><div class="sl">نمر العالمية .. معك في كل خطوة{FLAG}</div></div>
<div id="sea"><div class="wave" id="w1" style="top:-30px"></div><div class="wave" id="w2" style="top:40px;opacity:.6"></div><div class="wave" id="w3" style="top:140px;opacity:.4"></div>
</div>
{DHOW}
<div id="track"><div id="prog"></div>{"".join(f'<div class="dot" style="right:calc({(i+1)*20}% - 22px)">{i+1}</div>' for i in range(5))}</div>
<script>
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,io=(t,a,b)=>ease(cl((t-a)/(b-a)));
const $=id=>document.getElementById(id);const T0={T0},QL={QL},ANS={[c for _,_,c in QS]};
window.seek=function(t){{
 $('sun').style.top=(1400-420*io(t,0,6))+'px';
 for(let k=1;k<=3;k++)$('w'+k).style.transform=`translateX(${{((t*(40+k*25))%120)}}px)`;
 // dhow progress: starts off right, sails to start, then advances per correct answer
 let pos=-0.25+0.25*io(t,0,2.5);
 for(let i=0;i<5;i++)pos+=0.19*io(t,T0+i*QL+3.9,T0+i*QL+4.8);
 pos+=0.1*io(t,28,31);
 const x=1080-440-pos*900+120;$('dhow').style.left=x+'px';
 $('dhow').style.transform=`translateY(${{Math.sin(t*2.2)*8}}px) rotate(${{Math.sin(t*1.7)*2}}deg) scaleX(-1)`;
 $('prog').style.width=(cl(pos/0.95)*100)+'%';
 const ia=io(t,.3,1.1)*(1-io(t,2.5,3));$('intro').style.opacity=ia;$('intro').style.transform=`scale(${{.9+.1*io(t,.3,1.1)}})`;
 let ta=0,frac=0;
 for(let i=0;i<5;i++){{const s=T0+i*QL,q=$('q'+i);const a=io(t,s,s+.4)*(1-io(t,s+QL-.35,s+QL));q.style.opacity=a;q.style.transform=`translateX(${{(1-io(t,s,s+.4))*-60}}px)`;
  const rev=t>=s+3.4;for(let j=0;j<2;j++){{const o=$('o'+i+'_'+j);o.className='opt'+(rev?(j===ANS[i]?' ok':' no'):'');o.style.transform=rev&&j===ANS[i]?`scale(${{1+.05*Math.sin(cl((t-s-3.4)/.4)*Math.PI)}})`:'none'}}
  if(t>=s+.4&&t<s+3.4){{ta=1;frac=(t-s-.4)/3}} }}
 $('timer').style.opacity=ta;$('ring').style.strokeDashoffset=314*frac;$('tnum').textContent=Math.max(1,Math.ceil(3-frac*3));
 $('end').style.opacity=io(t,28.2,29);$('end').style.transform=`translateY(${{(1-io(t,28.2,29.2))*40}}px)`;
}};
window.seek(0);
</script></body></html>'''
open("/home/claude/w2/r04.html", "w").write(html)
cues = [(0.2, whoosh(1.2, 200, 1500)), (0.6, chime(659))]
for i in range(5):
    s = T0 + i * QL
    cues += [(s, whoosh(.4, 600, 3000))]
    for k in range(3): cues += [(s + .4 + k, tick())]
    cues += [(s + 3.4, chime([784, 880, 988, 1046, 1174][i])), (s + 3.9, whoosh(.9, 150, 900) * .7)]
cues += [(28.2, chime(1318)), (28.4, shimmer(3))]
mix(cues, DUR, "/home/claude/w2/r04.wav", padchord=(196, 246.9, 293.7), padvol=.035)
print(DUR)
