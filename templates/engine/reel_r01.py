import sys, json
sys.path.insert(0, "/home/claude/w1")
from common import FONT, A
from audio import *

Q = [
 ("كل منشأة في عُمان يجب أن تسجّل في ضريبة القيمة المضافة", False,
  "التسجيل <b>إلزامي</b> عند تجاوز التوريدات السنوية <b class='n'>38,500</b> ر.ع.، واختياري من <b class='n'>19,250</b> ر.ع."),
 ("السلعة الخاضعة بنسبة <span class='n'>0%</span> تُعامَل مثل السلعة المعفاة", False,
  "في نسبة الصفر <b>يحق لك استرداد</b> ضريبة المدخلات، أما المعفى فلا يحق."),
 ("إقرار ضريبة القيمة المضافة يُقدَّم كل <span class='n'>3</span> أشهر", True,
  "ويُقدَّم وتُسدَّد الضريبة خلال <b class='n'>30</b> يوماً من نهاية الفترة الضريبية."),
 ("ضريبة الدخل على الأفراد في عُمان تبدأ في <span class='n'>2028</span>", True,
  "بنسبة <b class='n'>5%</b> بعد طرح <b class='n'>42,000</b> ر.ع. من إجمالي الدخل السنوي."),
]
HOOK, SEG, CTA = 3.2, 6.6, 4.4
DUR = HOOK + SEG * len(Q) + CTA

def studs(x0, y0, cols, rows, dx, dy):
    return "".join(f'<circle cx="{x0+i*dx}" cy="{y0+j*dy}" r="7" fill="url(#gold)"/>' for i in range(cols) for j in range(rows))
def leaf():
    # one door leaf 300x760 (navy with carved gold motifs and brass studs)
    ros = "".join(f'<ellipse cx="150" cy="150" rx="14" ry="52" fill="none" stroke="#e3a72f" stroke-width="3" transform="rotate({a} 150 150)"/>' for a in range(0, 180, 30))
    return f'''<svg viewBox="0 0 300 760" width="100%" height="100%" preserveAspectRatio="none">
<defs><linearGradient id="wood" x1="0" x2="1"><stop offset="0" stop-color="#0b2654"/><stop offset=".5" stop-color="#143f86"/><stop offset="1" stop-color="#0a2350"/></linearGradient>
<radialGradient id="gold" cx=".35" cy=".35"><stop offset="0" stop-color="#fff3c4"/><stop offset=".5" stop-color="#f0bf4f"/><stop offset="1" stop-color="#a8721a"/></radialGradient></defs>
<rect x="0" y="0" width="300" height="760" fill="url(#wood)" stroke="#e3a72f" stroke-width="6"/>
<rect x="26" y="26" width="248" height="248" rx="10" fill="none" stroke="#e3a72f" stroke-width="3"/>
<circle cx="150" cy="150" r="88" fill="none" stroke="#e3a72f" stroke-width="3"/>
<circle cx="150" cy="150" r="70" fill="none" stroke="#e3a72f" stroke-opacity=".5" stroke-width="2" stroke-dasharray="6 6"/>
{ros}<circle cx="150" cy="150" r="16" fill="url(#gold)"/>
<rect x="26" y="300" width="248" height="430" rx="10" fill="none" stroke="#e3a72f" stroke-width="3"/>
<path d="M60 340 h180 M60 690 h180" stroke="#e3a72f" stroke-width="2" stroke-opacity=".6"/>
<path d="M150 360 l40 60 -40 60 -40 -60z M150 500 l40 60 -40 60 -40 -60z" fill="none" stroke="#e3a72f" stroke-width="3"/>
{studs(60, 380, 2, 5, 180, 70)}
{studs(45, 45, 1, 1, 0, 0)}{studs(255, 45, 1, 1, 0, 0)}{studs(45, 255, 1, 1, 0, 0)}{studs(255, 255, 1, 1, 0, 0)}
</svg>'''

qs = json.dumps([[q, v, e] for q, v, e in Q], ensure_ascii=False)
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{font-family:Cairo;color:#0a2350;background:url("file://{A}/pat_light.svg") 0 0/130px 130px,radial-gradient(120% 70% at 80% 0%,#d9ecff 0%,#f4f9ff 55%,#fff 100%)}}
.n{{font-family:Mont;font-weight:800;unicode-bidi:isolate;direction:ltr;display:inline-block}}
#logo{{position:absolute;top:70px;left:0;right:0;text-align:center}}#logo img{{height:130px}}
#hook{{position:absolute;top:250px;left:60px;right:60px;text-align:center}}
#hook h1{{font:900 150px/1.15 Cairo}}#hook p{{font:700 50px/1.5 Cairo;color:#3a5070;margin-top:18px}}
#card{{position:absolute;top:250px;left:60px;right:60px;background:#fff;border:3px solid #dfe9f5;border-radius:44px;padding:34px 46px 40px;box-shadow:0 20px 60px rgba(10,35,80,.12);text-align:center}}
#cnt{{display:inline-block;background:#0a2350;color:#fff;font:800 36px Cairo;padding:6px 30px;border-radius:40px}}
#qt{{font:800 62px/1.45 Cairo;margin-top:18px;min-height:270px;padding-top:8px}}
#chips{{display:flex;gap:26px;justify-content:center;margin-top:14px}}
.chip{{font:800 46px Cairo;padding:10px 46px;border-radius:40px;border:4px solid #c9daef;color:#7a8ca5;background:#fff}}
#stage{{position:absolute;top:800px;left:50%;width:680px;margin-left:-340px;height:880px;perspective:1800px}}
#frame{{position:absolute;inset:0;border-radius:340px 340px 0 0;background:linear-gradient(#e3a72f,#b67d17);padding:18px 18px 0}}
#inner{{position:absolute;left:18px;right:18px;top:18px;bottom:0;border-radius:322px 322px 0 0;overflow:hidden;background:#fff}}
#behind{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:330px 40px 30px}}
#vd{{font:900 96px/1.1 Cairo}}#ex{{font:700 40px/1.5 Cairo;color:#23395c;margin-top:16px}}#ex b{{color:#1667c4}}
#arch{{position:absolute;left:0;right:0;top:0;height:322px;background:radial-gradient(circle at 50% 100%,#1667c4 0,#0a2350 70%);border-radius:322px 322px 0 0;z-index:3;display:flex;align-items:flex-end;justify-content:center;padding-bottom:22px}}
.lf{{position:absolute;top:310px;bottom:0;width:50%;z-index:4;transform-style:preserve-3d}}
#L{{right:50%;transform-origin:left center}} #R{{left:50%;transform-origin:right center}}
/* note: dir=rtl so right:50% puts L on left side */
#L{{left:0;right:auto;transform-origin:0 50%}} #R{{right:0;left:auto;transform-origin:100% 50%}}
#cta{{position:absolute;top:300px;left:60px;right:60px;text-align:center}}
#foot{{position:absolute;left:0;right:0;bottom:0;height:170px;background:linear-gradient(90deg,#0a2350,#124a9c 70%,#1a6fc4);display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff}}
#foot:before{{content:"";position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#e3a72f,#f6d27c,#e3a72f)}}
#foot b{{font:800 58px Mont;letter-spacing:2px}}#foot span{{font:700 30px Cairo;color:#dbe8fa}}
</style></head><body>
<div id="logo"><img src="file://{A}/logo.png"></div>
<div id="hook"><h1>خرافة<br>أم <span style="color:#e3a72f">حقيقة؟</span></h1><p>4 معلومات ضريبية في عُمان..<br>خمّن قبل أن يُفتح الباب</p></div>
<div id="card"><div id="cnt">1 / 4</div><div id="qt"></div>
 <div id="chips"><div class="chip" id="cM">خرافة</div><div class="chip" id="cT">حقيقة</div></div></div>
<div id="cta"><h1 style="font:900 120px/1.2 Cairo">كم مرة<br><span style="color:#e3a72f">خمّنت صح؟</span></h1>
 <p style="font:700 54px/1.6 Cairo;color:#3a5070;margin-top:26px">اكتب نتيجتك في التعليقات 👇<br>واحفظ الفيديو للرجوع إليه</p></div>
<div id="stage"><div id="frame"></div><div id="inner">
  <div id="behind"><div id="vd"></div><div id="ex"></div></div>
  <div id="arch"><svg width="230" height="230" viewBox="0 0 64 64"><g fill="none" stroke="#e3a72f" stroke-width="1.6"><rect x="20" y="20" width="24" height="24"/><rect x="20" y="20" width="24" height="24" transform="rotate(45 32 32)"/><circle cx="32" cy="32" r="6"/></g></svg></div>
  <div class="lf" id="L">{leaf()}</div><div class="lf" id="R"><div style="width:100%;height:100%;transform:scaleX(-1)">{leaf()}</div></div>
</div></div>
<div id="foot"><b dir="ltr">91474750</b><span>نمر العالمية .. معك في كل خطوة</span></div>
<script>
const Q={qs}, HOOK={HOOK}, SEG={SEG}, DUR={DUR}, CTA={CTA};
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ease=x=>x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;
const io=(t,a,b)=>ease(cl((t-a)/(b-a)));
window.seek=function(t){{
  // hook
  const hk = 1-io(t,HOOK-.4,HOOK);
  $('hook').style.opacity=hk*io(t,0,.5); $('hook').style.transform=`translateY(${{(1-io(t,0,.6))*40}}px)`;
  let open=0, cardA=0, qi=-1, lt=0;
  if(t>=HOOK && t<HOOK+SEG*Q.length){{ qi=Math.floor((t-HOOK)/SEG); lt=t-HOOK-qi*SEG; }}
  if(qi>=0){{
    const q=Q[qi]; $('cnt').textContent=(qi+1)+' / '+Q.length; $('qt').innerHTML='«'+q[0]+'»';
    cardA=io(lt,0,.45)*(1-io(lt,SEG-.4,SEG));
    open=io(lt,2.7,3.5)*(1-io(lt,SEG-.7,SEG-.1));
    const rev=lt>3.1 && lt<SEG-.3;
    $('vd').innerHTML=q[1]?'<span style="color:#0e9f6e">✅ حقيقة</span>':'<span style="color:#d64545">❌ خرافة</span>';
    $('ex').innerHTML=q[2];
    const pulse=(lt>.5&&lt<2.7)?(1+.05*Math.sin(lt*9)):1;
    for(const [id,isT] of [['cM',false],['cT',true]]){{const c=$(id); c.style.transform=`scale(${{pulse}})`;
      if(rev && q[1]===isT){{c.style.background=isT?'#0e9f6e':'#d64545';c.style.borderColor=c.style.background;c.style.color='#fff'}}
      else if(rev){{c.style.background='#fff';c.style.borderColor='#e5ecf5';c.style.color='#c3cfdf'}}
      else {{c.style.background='#fff';c.style.borderColor='#c9daef';c.style.color='#5a6f8c'}} }}
  }}
  $('card').style.opacity=cardA; $('card').style.transform=`translateY(${{(1-cardA)*-60}}px)`;
  $('behind').style.opacity=cl(open*1.6);
  $('L').style.transform=`rotateY(${{-112*open}}deg)`; $('R').style.transform=`rotateY(${{112*open}}deg)`;
  const ce=io(t,DUR-CTA,DUR-CTA+.6);
  $('cta').style.opacity=ce; $('cta').style.transform=`scale(${{.9+.1*ce}})`;
  $('stage').style.transform=`translateY(${{ce*120}}px) scale(${{1-ce*.12}})`;
  // closing: door opens fully at end revealing logo
  if(t>DUR-CTA+.8){{ const o=io(t,DUR-CTA+.8,DUR-CTA+1.8); $('L').style.transform=`rotateY(${{-112*o}}deg)`; $('R').style.transform=`rotateY(${{112*o}}deg)`;
     $('behind').style.opacity=o; $('vd').innerHTML='<img src="file://{A}/logo.png" style="height:150px">'; $('ex').innerHTML='نفتح لك أبواب الامتثال بثقة'; }}
}};
</script></body></html>'''
open("/home/claude/w1/r01.html", "w").write(html)

cues = [(0.0, whoosh(.9)), (0.2, boom() * .6)]
for i in range(len(Q)):
    s = HOOK + i * SEG
    cues += [(s, whoosh(.6)), (s + 0.9, tick()), (s + 1.5, tick()), (s + 2.1, tick()), (s + 2.7, creak(.8)),
             (s + 3.2, chime(1046) if Q[i][1] else add(low(), chime(523) * .4))]
cues += [(DUR - CTA, whoosh(.8)), (DUR - CTA + .8, creak(1.0)), (DUR - CTA + 1.6, chime(784)), (DUR - CTA + 1.6, shimmer(2.5))]
mix(cues, DUR, "/home/claude/w1/r01.wav", padchord=(196, 246.9, 293.7), padvol=.035)
print(DUR)
