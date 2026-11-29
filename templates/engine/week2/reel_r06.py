import sys, math
sys.path.insert(0, "/home/claude/w2")
from common import FONT, A, FLAG
from audio import *
DUR = 33.0

def palm(id_, scale=1.0):
    fr = ""
    for k in range(9):
        ang = -160 + k * 40 if k < 5 else -180 + (k - 5) * 60 + 30
        a = math.radians(-170 + k * 20)
        L = 230 + (k % 3) * 30
        ex, ey = 200 + L * math.cos(a), 120 + L * math.sin(a) * 0.55 + (60 if abs(math.cos(a)) > .7 else 0)
        cx, cy = 200 + L * .55 * math.cos(a), 120 + L * .55 * math.sin(a) - 70
        col = ["#1f7a3a", "#2a9147", "#3aa655"][k % 3]
        fr += f'<path d="M200 120 Q {cx:.0f} {cy:.0f} {ex:.0f} {ey:.0f}" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
        for j in range(1, 8):
            tt = j / 8
            px = (1 - tt) ** 2 * 200 + 2 * (1 - tt) * tt * cx + tt ** 2 * ex
            py = (1 - tt) ** 2 * 120 + 2 * (1 - tt) * tt * cy + tt ** 2 * ey
            fr += f'<path d="M{px:.0f} {py:.0f} l{-14+28*(j%2):.0f} 34" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
    trunk = '<path d="M196 120 Q 170 420 214 700 L 246 700 Q 214 420 214 120 Z" fill="#8a5a2b"/>' + "".join(
        f'<path d="M{186+ i*0.6:.0f} {150+i*36} q 22 10 44 0" stroke="#5e3a17" stroke-width="5" fill="none"/>' for i in range(15))
    dates = "".join(f'<circle cx="{180+dx}" cy="{150+dy}" r="11" fill="{c}"/>' for dx, dy, c in [(0,0,"#e3a72f"),(18,6,"#c9771c"),(30,-6,"#e3a72f"),(8,20,"#b8651a"),(26,22,"#e3a72f"),(-12,14,"#c9771c")])
    return f'<svg id="{id_}" viewBox="0 0 400 720" width="{400*scale:.0f}" height="{720*scale:.0f}" style="overflow:visible">{trunk}<g class="fronds">{fr}</g>{dates}</svg>'

html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:Cairo;color:#0a2350}}
body{{background:url("file://{A}/pat_gold.svg") 0 0/150px 150px,linear-gradient(180deg,#fff8ea 0%,#fff1d6 60%,#f8ddb0 100%)}}
.n{{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#logo{{position:absolute;top:80px;right:70px}}#logo img{{height:120px}}
#timer{{position:absolute;top:80px;left:70px;width:140px;height:140px}}
.sc{{position:absolute;left:70px;right:70px;top:300px;opacity:0}}
.pill{{display:inline-block;background:#7a4b05;color:#fff;font:800 42px Cairo;padding:10px 40px;border-radius:50px}}
#s1 h1{{font:900 132px/1.2 Cairo;margin-top:24px}}#s1 h1 span{{color:#b27508}}#s1 .en{{font:800 60px Mont;color:#1677d6;direction:ltr;text-align:right;margin-top:6px}}
.card{{background:#fff;border:3px solid #f0dfb8;border-radius:40px;padding:40px 46px;box-shadow:0 20px 50px rgba(122,75,5,.12)}}
.big{{font:900 70px/1.45 Cairo}}.big span{{color:#b27508}}.md{{font:700 48px/1.5 Cairo;color:#3a5070}}
.cal{{display:flex;gap:30px;margin-top:40px}}
.mo{{flex:1;background:#fff;border-radius:36px;border:4px solid #e7d6b0;padding:20px 0 26px;text-align:center;position:relative;height:440px}}
.mo .h{{background:#0a2350;color:#fff;font:800 44px Cairo;padding:12px 0;border-radius:28px 28px 0 0;margin:-20px -4px 0}}
.mo.on{{border-color:#0e9f6e;box-shadow:0 0 0 8px rgba(14,159,110,.18)}}.mo.off{{border-color:#d64545}}
.bill{{position:absolute;width:420px;background:#fffdf6;border:3px dashed #b27508;border-radius:28px;padding:18px 24px;text-align:center;font:800 40px/1.4 Cairo;box-shadow:0 18px 40px rgba(0,0,0,.12)}}
.bill b{{display:block;font:900 58px Mont;color:#b27508}}
.mk{{position:absolute;font:900 120px Cairo;opacity:0}}
.note{{font:800 46px/1.5 Cairo;text-align:center;margin-top:30px}}
#ground{{position:absolute;left:0;right:0;top:1640px;bottom:0;background:linear-gradient(180deg,#e9c58a,#d9a960)}}
#falaj{{position:absolute;left:-20px;right:-20px;top:1700px;height:110px;background:#b58a55;border-top:14px solid #9c7444;border-bottom:14px solid #9c7444}}
#water{{position:absolute;inset:12px 0;background:repeating-linear-gradient(90deg,#1f8be0 0 60px,#4aa8f0 60px 90px,#1f8be0 90px 150px);border-radius:6px}}
#p1{{position:absolute;left:-40px;top:1240px}}#p2{{position:absolute;right:-20px;top:1350px}}
#end{{position:absolute;left:60px;right:60px;top:380px;text-align:center;opacity:0}}
#end img{{height:200px}}#end h2{{font:900 84px/1.3 Cairo;margin-top:30px}}#end h2 span{{color:#b27508}}#end p{{font:700 46px Cairo;color:#3a5070;margin-top:10px}}
#end .ph{{margin-top:44px;display:inline-block;background:#0a2350;color:#fff;font:900 76px Mont;letter-spacing:3px;padding:14px 56px;border-radius:70px;box-shadow:0 0 0 8px #e3a72f}}
.flag{{display:inline-flex;flex-direction:column;width:14px;height:34px;border-radius:3px;overflow:hidden;margin-inline-start:14px;vertical-align:middle}}.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
</style></head><body>
<div id="ground"></div>{palm("p1", 0.75)}{palm("p2", 0.6)}
<div id="falaj"><div id="water"></div></div>
<div id="logo"><img src="file://{A}/logo.png"></div>
<svg id="timer" viewBox="0 0 140 140"><circle cx="70" cy="70" r="58" fill="#fff" stroke="#f0dfb8" stroke-width="12"/><circle id="ring" cx="70" cy="70" r="58" fill="none" stroke="#b27508" stroke-width="12" stroke-linecap="round" stroke-dasharray="364.4" transform="rotate(-90 70 70)"/><text id="tn" x="70" y="86" text-anchor="middle" font-family="Mont" font-weight="900" font-size="46" fill="#0a2350">30</text></svg>
<div class="sc" id="s1"><div class="pill">مصطلح في <span class="n">30</span> ثانية</div><h1>مبدأ<br><span>الاستحقاق</span></h1><div class="en">Accrual Basis</div></div>
<div class="sc" id="s2"><div class="pill">الفكرة</div><div class="card" style="margin-top:30px"><div class="big">سجّل <span>الإيراد</span> عندما تكسبه..<br>و<span>المصروف</span> عندما يستحق</div>
 <div class="md" style="margin-top:24px">وليس عندما يدخل النقد أو يخرج من حسابك</div></div></div>
<div class="sc" id="s3"><div class="pill">مثال <span class="n">1</span> · مصروف</div>
 <div class="md" style="margin-top:20px;color:#0a2350;font-weight:800">فاتورة كهرباء ديسمبر.. دفعتها في <span class="n">10</span> يناير</div>
 <div class="cal" id="cal3"><div class="mo" id="m3a"><div class="h">ديسمبر <span class="n">2026</span></div></div><div class="mo" id="m3b"><div class="h">يناير <span class="n">2027</span></div></div></div>
 <div class="bill" id="b3">كهرباء ديسمبر<b>120</b>ر.ع.</div><div class="mk" id="x3" style="color:#d64545">✗</div><div class="mk" id="v3" style="color:#0e9f6e">✓</div>
 <div class="note" id="n3">المصروف يُسجَّل في <span style="color:#0e9f6e">ديسمبر</span>.. شهر الاستهلاك</div></div>
<div class="sc" id="s4"><div class="pill">مثال <span class="n">2</span> · إيراد</div>
 <div class="md" style="margin-top:20px;color:#0a2350;font-weight:800">خدمة في <span class="n">20</span> ديسمبر.. والدفع في <span class="n">15</span> يناير</div>
 <div class="cal"><div class="mo" id="m4a"><div class="h">ديسمبر <span class="n">2026</span></div></div><div class="mo" id="m4b"><div class="h">يناير <span class="n">2027</span></div></div></div>
 <div class="bill" id="b4" style="border-color:#1677d6">إيراد خدمة<b style="color:#1677d6">800</b>ر.ع.</div>
 <div class="note" id="n4">الإيراد في <span style="color:#0e9f6e">ديسمبر</span>، والمبلغ <span style="color:#1677d6">ذمة مدينة</span> حتى التحصيل</div></div>
<div class="sc" id="s5"><div class="card" style="text-align:center"><div class="big" style="font-size:76px">كما يُحسب التمر<br><span>لموسمه</span> 🌴</div>
 <div class="md" style="margin-top:20px">لا لليوم الذي بعته فيه</div></div>
 <div class="card" style="margin-top:30px;background:#0a2350;border-color:#e3a72f;color:#fff"><div style="font:800 50px Cairo;color:#f6c453">لماذا يهم؟</div>
 <div style="font:700 44px/1.6 Cairo;margin-top:10px">يُظهر ربح كل سنة على حقيقته، وهو الأساس الذي تُعدّ عليه القوائم المالية وفق معايير <span class="n">IFRS</span></div></div></div>
<div id="end"><img src="file://{A}/logo.png"><h2>احفظ الفيديو<br><span>وشاركه</span> مع صاحب مشروع</h2><p>نمر العالمية .. معك في كل خطوة{FLAG}</p><div class="ph" dir="ltr">91474750</div></div>
<script>
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,io=(t,a,b)=>ease(cl((t-a)/(b-a)));
const $=id=>document.getElementById(id);
function show(id,a,b,t){{const v=io(t,a,a+.5)*(1-io(t,b-.4,b));$(id).style.opacity=v;$(id).style.transform=`translateY(${{(1-io(t,a,a+.5))*50}}px)`;return v}}
function place(el,mo,k){{}}
window.seek=function(t){{
 $('water').style.backgroundPosition=(-t*120)+'px 0';
 document.querySelectorAll('.fronds').forEach((g,i)=>g.setAttribute('transform',`rotate(${{Math.sin(t*1.3+i)*2.2}} 200 120)`));
 const f=cl((t-.3)/27.7);$('ring').style.strokeDashoffset=364.4*f;$('tn').textContent=Math.max(0,Math.ceil(30*(1-f)));$('timer').style.opacity=1-io(t,28,28.5);
 show('s1',.2,3.6,t);show('s2',3.6,9.2,t);show('s3',9.2,16.6,t);show('s4',16.6,23.6,t);show('s5',23.6,28.4,t);
 // example 1 geometry (RTL: Dec on right, Jan on left). bill position absolute within .sc
 // cal top ~ 200 within s3; month boxes width ~ 455
 const decX=502, janX=17, by=405;
 let k1=io(t,10.4,11.4), k2=io(t,12.8,13.8);let x=decX+(janX-decX)*k1+(decX-janX)*k2;$('b3').style.left=x+'px';$('b3').style.top=(by-30*Math.sin(Math.PI*k1)-30*Math.sin(Math.PI*k2))+'px';
 $('x3').style.left='190px';$('x3').style.top='505px';$('x3').style.opacity=io(t,11.5,11.8)*(1-io(t,12.6,12.9));
 $('v3').style.left='680px';$('v3').style.top='505px';$('v3').style.opacity=io(t,13.9,14.2);
 $('m3b').className='mo'+(t>11.5&&t<12.8?' off':'');$('m3a').className='mo'+(t>13.9?' on':'');
 $('n3').style.opacity=io(t,14.2,14.7);
 const k3=io(t,18.0,19.0);$('b4').style.left=(decX)+'px';$('b4').style.top=(by+10-200*(1-k3))+'px';$('b4').style.opacity=k3;
 $('m4a').className='mo'+(t>19.2?' on':'');$('n4').style.opacity=io(t,19.6,20.1);
 $('end').style.opacity=io(t,28.6,29.4);$('end').style.transform=`scale(${{.94+.06*io(t,28.6,29.6)}})`;
}};
window.seek(0);
</script></body></html>'''
open("/home/claude/w2/r06.html", "w").write(html)
cues = [(0.2, chime(587)), (3.6, whoosh(.6, 400, 3000)), (9.2, whoosh(.6, 400, 3000)), (10.4, whoosh(.8, 300, 2000)), (11.5, low()),
        (12.8, whoosh(.8, 300, 2000)), (13.9, chime(880)), (16.6, whoosh(.6, 400, 3000)), (18.0, whoosh(.8, 300, 2000)), (19.2, chime(988)),
        (23.6, whoosh(.6, 400, 3000)), (24.0, shimmer(2)), (28.6, chime(1174)), (28.8, shimmer(3))]
for s in range(1, 29): cues.append((s + .3, tick() * .35))
mix(cues, DUR, "/home/claude/w2/r06.wav", padchord=(174.6, 220, 261.6), padvol=.035)
print(DUR)
