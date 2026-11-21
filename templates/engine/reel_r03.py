import sys
sys.path.insert(0, "/home/claude/w1")
from common import FONT, A
from audio import *
DUR = 29.0

DALLA = '''<svg viewBox="0 0 400 520" width="400" height="520">
<defs><linearGradient id="dg" x1="0" x2="1"><stop offset="0" stop-color="#a8721a"/><stop offset=".35" stop-color="#f6d27c"/><stop offset=".6" stop-color="#e3a72f"/><stop offset="1" stop-color="#8a5c12"/></linearGradient></defs>
<g stroke="#0a2350" stroke-width="5" stroke-linejoin="round">
<path d="M200 22 l14 26 h-28z" fill="url(#dg)"/><circle cx="200" cy="18" r="10" fill="url(#dg)"/>
<path d="M150 60 q50 -18 100 0 l-8 30 h-84z" fill="url(#dg)"/>
<path d="M162 90 h76 q-6 60 10 90 q70 40 70 140 q0 110 -118 130 q-118 -20 -118 -130 q0 -100 70 -140 q16 -30 10 -90z" fill="url(#dg)"/>
<path d="M120 330 q80 22 160 0" fill="none" stroke-width="4"/><path d="M128 360 q72 20 144 0" fill="none" stroke="#0a2350" stroke-width="3" stroke-dasharray="8 8"/>
<path d="M200 230 l20 30 -20 30 -20 -30z" fill="#0a2350" stroke="none"/>
<path d="M98 270 q-60 -40 -70 -150 q-2 -16 -24 -22 q34 -6 40 18 q14 90 64 120z" fill="url(#dg)"/>
<path d="M296 200 q70 0 66 70 q-4 60 -60 80" fill="none" stroke="url(#dg)" stroke-width="20"/>
<path d="M296 200 q70 0 66 70 q-4 60 -60 80" fill="none" stroke="#0a2350" stroke-width="3"/>
<ellipse cx="200" cy="452" rx="100" ry="16" fill="url(#dg)"/>
</g></svg>'''
CUP = '''<svg viewBox="0 0 200 140" width="220" height="154"><defs><clipPath id="cc"><path d="M20 20 h160 q-8 90 -80 100 q-72 -10 -80 -100z"/></clipPath></defs>
<path d="M20 20 h160 q-8 90 -80 100 q-72 -10 -80 -100z" fill="#fff" stroke="#0a2350" stroke-width="5"/>
<g clip-path="url(#cc)"><rect id="liq" x="0" y="130" width="200" height="130" fill="#e3a72f"/></g>
<path d="M20 20 h160" stroke="#e3a72f" stroke-width="8"/><path d="M40 60 q60 22 120 0" fill="none" stroke="#1677d6" stroke-width="4" stroke-dasharray="6 6"/>
<ellipse cx="100" cy="128" rx="40" ry="8" fill="#0a2350" opacity=".15"/></svg>'''

html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Cairo;color:#0a2350;background:url("file://{A}/pat_gold.svg") 0 0/150px 150px,radial-gradient(120% 70% at 30% 0%,#fff3da 0%,#fffaf0 55%,#fff 100%)}}
.n{{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#logo{{position:absolute;top:70px;left:0;right:0;text-align:center}}#logo img{{height:120px}}
.sc{{position:absolute;top:250px;left:60px;right:60px;text-align:center;opacity:0}}
h1{{font:900 96px/1.3 Cairo}} .gd{{color:#c98a16}} .bl{{color:#1667c4}}
.meters{{display:flex;gap:30px;margin-top:40px}}
.m{{flex:1;background:#fff;border:3px solid #f0dfb8;border-radius:40px;padding:30px 20px;box-shadow:0 18px 50px rgba(120,80,10,.1)}}
.m h3{{font:800 42px Cairo}} .m .v{{font:900 88px Mont;margin:10px 0}} .m small{{font:700 32px Cairo;color:#6b7a90}}
.bar{{height:26px;border-radius:14px;background:#f3ead6;overflow:hidden;margin-top:12px}}.bar i{{display:block;height:100%;border-radius:14px}}
.def{{background:#fff;border-radius:36px;padding:30px 40px;margin-top:28px;border:3px solid #f0dfb8;text-align:right}}
.def b{{font:900 50px Cairo}} .def p{{font:700 40px/1.55 Cairo;color:#3a5070;margin-top:6px}}
.rs{{display:flex;align-items:center;gap:24px;background:#fff;border:3px solid #f0dfb8;border-radius:30px;padding:24px 32px;margin-top:22px;text-align:right;font:800 44px Cairo;opacity:0}}
.rs i{{font:900 44px Mont;font-style:normal;width:76px;height:76px;border-radius:38px;background:#0a2350;color:#f6c453;display:flex;align-items:center;justify-content:center;flex:none}}
#art{{position:absolute;left:50%;top:1150px;width:760px;margin-left:-380px;height:560px}}
#dalla{{position:absolute;left:0;top:0;transform-origin:38% 70%}}
#cup{{position:absolute;right:20px;bottom:30px}}
#stream{{position:absolute;left:0;top:0;width:760px;height:560px;pointer-events:none}}
#cap{{position:absolute;left:0;right:0;top:1690px;text-align:center;font:800 40px Cairo;color:#7a4b05;opacity:0}}
#foot{{position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(90deg,#0a2350,#124a9c 70%,#1a6fc4);display:flex;align-items:center;justify-content:center;gap:40px;color:#fff}}
#foot:before{{content:"";position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#e3a72f,#f6d27c,#e3a72f)}}
#foot b{{font:800 56px Mont;letter-spacing:2px}}#foot span{{font:700 32px Cairo;color:#dbe8fa}}
</style></head><body>
<div id="logo"><img src="file://{A}/logo.png"></div>
<div class="sc" id="s0"><div style="display:inline-block;background:#0a2350;color:#fff;font:800 42px Cairo;padding:10px 40px;border-radius:50px">الربح أم النقد؟</div>
 <h1 style="margin-top:30px">شركتك <span class="bl">رابحة</span>..<br>فلماذا الحساب <span class="gd">فارغ؟</span></h1></div>
<div class="sc" id="s1"><h1 style="font-size:70px">بعت بضاعة بـ <span class="n bl">10,000</span> ر.ع.<br><span class="gd">بالأجل</span> (السداد بعد 90 يوماً)</h1>
 <div class="meters"><div class="m"><h3>الربح في الدفاتر</h3><div class="v bl" id="pv">0</div><small>ر.ع. مبيعات مسجّلة</small><div class="bar"><i id="pb" style="background:#1667c4;width:0"></i></div></div>
 <div class="m"><h3>النقد في البنك</h3><div class="v gd" id="cv">0</div><small>ر.ع. لم يُحصَّل شيء بعد</small><div class="bar"><i style="background:#e3a72f;width:2%"></i></div></div></div></div>
<div class="sc" id="s2"><h1 style="font-size:84px"><span class="bl">الربح</span> ≠ <span class="gd">النقد</span></h1>
 <div class="def"><b class="bl">الربح</b><p>الإيرادات ناقص المصروفات، وتُسجَّل عند استحقاقها ولو لم تُدفع.</p></div>
 <div class="def"><b class="gd">النقد</b><p>ما دخل حسابك وخرج منه فعلاً.</p></div></div>
<div class="sc" id="s3"><h1 style="font-size:80px">لماذا <span class="gd">يختلفان؟</span></h1>
 <div class="rs" id="r1"><i>1</i>مبيعات آجلة لم تُحصَّل بعد</div><div class="rs" id="r2"><i>2</i>مخزون اشتريته ولم يُبع</div>
 <div class="rs" id="r3"><i>3</i>سداد أصل القروض</div><div class="rs" id="r4"><i>4</i>شراء معدات وأصول</div></div>
<div class="sc" id="s4"><div style="display:inline-block;background:#e3a72f;color:#0a2350;font:800 42px Cairo;padding:10px 40px;border-radius:50px">نصيحة نمر</div>
 <h1 style="font-size:76px;margin-top:26px">راقب <span class="gd">التدفقات النقدية</span><br>مع <span class="bl">قائمة الدخل</span><br>كل شهر</h1></div>
<div class="sc" id="s5"><h1 style="font-size:88px">احفظ الفيديو 🔖<br><span class="gd">وشاركه</span> مع صاحب مشروع</h1>
 <p style="font:700 48px/1.6 Cairo;color:#3a5070;margin-top:20px">ولاستشارتك المالية والمحاسبية<br>تواصل مع نمر العالمية</p></div>
<div id="art"><div id="dalla"><div style="transform:scaleX(-1)">{DALLA}</div></div><div id="cup">{CUP}</div>
 <svg id="stream" viewBox="0 0 760 560"><path id="sp" d="M455 215 C 540 215, 610 300, 630 440" fill="none" stroke="#e3a72f" stroke-width="16" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/></svg></div>
<div id="cap">الربح وعدٌ في الدفاتر.. والنقد ما في فنجانك فعلاً</div>
<div id="foot"><b dir="ltr">91474750</b><span>نمر العالمية .. معك في كل خطوة</span></div>
<script>
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2,io=(t,a,b)=>ease(cl((t-a)/(b-a)));
const $=i=>document.getElementById(i);
const S=[[0,3.2],[3.2,9],[9,15],[15,21.5],[21.5,26],[26,29.2]];
window.seek=function(t){{
 S.forEach(([a,b],i)=>{{const o=io(t,a,a+.5)*(1-io(t,b-.4,b));$('s'+i).style.opacity=o;$('s'+i).style.transform=`translateY(${{(1-o)*40}}px)`}});
 const k=io(t,4.4,6.8);$('pv').textContent=Math.round(10000*k).toLocaleString('en-US');$('pb').style.width=(k*100)+'%';
 for(let i=1;i<=4;i++){{const o=io(t,15.8+i*.9,16.3+i*.9);$('r'+i).style.opacity=o;$('r'+i).style.transform=`translateX(${{(1-o)*-60}}px)`}}
 // dalla pour: small tease at 1.5-3 (empty), main pour 22.4-25
 const tilt=Math.max(io(t,1.2,1.8)*(1-io(t,2.6,3.1))*.5, io(t,22,22.8)*(1-io(t,25.2,25.9)));
 $('dalla').style.transform=`rotate(${{38*tilt}}deg)`;
 const flow=io(t,22.6,23.2)*(1-io(t,25,25.4));$('sp').style.strokeDashoffset=400*(1-flow);$('sp').style.opacity=flow>0.01?1:0;
 const fill=io(t,23,25.2);$('liq').setAttribute('y',130-95*fill);
 $('cap').style.opacity=io(t,10,10.6)*(1-io(t,14.6,15))+io(t,22.4,23)*(1-io(t,25.6,26));
 $('cap').textContent=t<16?'الربح وعدٌ في الدفاتر.. والنقد ما في فنجانك فعلاً':'حين تُحصِّل.. يمتلئ الفنجان';
 $('art').style.transform=`translateY(${{Math.sin(t*1.2)*6}}px) scale(${{1-.1*io(t,26,26.8)}})`;
}};
</script></body></html>'''
open("/home/claude/w1/r03.html", "w").write(html)
cues = [(0, whoosh(.8)), (0.6, chime(659)), (3.2, whoosh(.6))]
cues += [(4.4 + i * .3, tick()) for i in range(8)] + [(6.9, chime(880)), (7.4, add(low(), tone(150, .4, .2) * .3))]
cues += [(9, whoosh(.6)), (9.6, chime(587)), (11.2, chime(784) * .7), (15, whoosh(.6))]
cues += [(16.7 + i * .9, tick() * 1.4) for i in range(4)]
cues += [(21.5, whoosh(.6)), (22.6, whoosh(2.6, 200, 1400) * .6), (25.2, chime(1046)), (25.3, shimmer(2.2)), (26, whoosh(.7)), (26.6, chime(784))]
mix(cues, DUR, "/home/claude/w1/r03.wav", padchord=(174.6, 220, 261.6), padvol=.035)
print(DUR)
