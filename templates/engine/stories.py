import os, sys
sys.path.insert(0, "/home/claude/w1")
from common import *
O = "/home/claude/w1/out/posts"

CSS = BASE + '''
html,body{width:1080px;height:1920px}
.logo{position:absolute;top:150px;left:0;right:0;text-align:center}.logo img{height:150px}
.mid{position:absolute;top:360px;bottom:380px;left:80px;right:80px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:44px}
.pill{background:#0a2350;color:#fff;font:800 44px "Cairo";padding:12px 44px;border-radius:60px}
.bg-dark .pill{background:#e3a72f;color:#0a2350}
.big{font:900 92px/1.4 "Cairo"}
.mdt{font:700 52px/1.6 "Cairo";color:#3a5070}.bg-dark .mdt{color:#cfe0f7}
.opt{width:100%;border-radius:40px;padding:34px 0;font:800 60px "Cairo";border:4px solid #c9daef;background:#fff;color:#0a2350}
.foot{position:absolute;left:0;right:0;bottom:170px;text-align:center}
.foot b{font:800 60px "Mont";letter-spacing:2px;color:#0a2350}.bg-dark .foot b{color:#fff}
.foot span{display:block;font:700 34px "Cairo";color:#5a6f8c}.bg-dark .foot span{color:#bcd3f0}
.bar{position:absolute;bottom:0;left:0;right:0;height:16px;background:linear-gradient(90deg,#e3a72f,#f6d27c,#e3a72f)}
'''
def st(body, cls="bg-light"):
    logo = "logo_white.png" if cls == "bg-dark" else "logo.png"
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">
<div class="logo"><img src="file://{A}/{logo}"></div><div class="mid">{body}</div>
<div class="foot"><b dir="ltr">91474750</b><span>نمر العالمية .. معك في كل خطوة{FLAG}</span></div><div class="bar"></div></body></html>'''

def tip(title, text, cls="bg-light"):
    return st(f'<div class="pill">{title}</div><div class="big" style="font-size:84px">{text}</div>', cls)
def poll(q, a, b):
    return st(f'''<div class="pill">صوّت 👇</div><div class="big" style="font-size:78px">{q}</div>
<div style="width:100%;display:flex;flex-direction:column;gap:28px"><div class="opt">{a}</div><div class="opt">{b}</div></div>
<div class="mdt" style="font-size:40px">شاركنا إجابتك في الاستطلاع أو بالرسائل</div>''', "bg-sand")
def new(post, line):
    return st(f'''<div class="pill">جديد اليوم ✨</div>
<img src="file://{O}/{post}.jpg" style="width:720px;border-radius:36px;box-shadow:0 0 0 10px #fff,0 0 0 14px #e3a72f,0 30px 80px rgba(0,0,0,.35)">
<div class="mdt" style="font-size:46px;color:#fff">{line}</div>''', "bg-dark")
def branch(name, role, addr):
    return st(f'''<div class="pill">تعرّف على فروعنا</div>
<div style="width:300px;height:340px;border-radius:150px 150px 40px 40px;background:linear-gradient(160deg,#0a2350,#1f8be0);display:flex;align-items:center;justify-content:center;color:#f6c453;box-shadow:0 0 0 12px #fff,0 0 0 17px #e3a72f"><div style="width:160px;height:160px">{ic("pin",1.6)}</div></div>
<div class="big" style="font-size:120px;line-height:1.2">فرع {name}</div>
<div class="mdt" style="color:#1667c4;font-weight:800">{role}</div><div class="mdt" style="font-size:42px">{addr}</div>''')
def reel(title):
    return st(f'''<div class="pill">ريلز جديد 🎬</div><div class="big">{title}</div>
<div style="width:200px;height:200px;border-radius:100px;background:#e3a72f;display:flex;align-items:center;justify-content:center"><svg width="90" height="90" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#0a2350"/></svg></div>
<div class="mdt">شاهده الآن على حسابنا</div>''', "bg-dark")

S = {
 # Sun 22
 "s22_1": tip("معلومة الصباح", "الأصل <span class='hl'>ما تملكه</span><br>والالتزام <span class='gd'>ما عليك</span>"),
 "s22_2": new("p01_term02_1", "مصطلح الأسبوع 02: الذمم المدينة التجارية"),
 "s22_3": poll("بعت لعميل بضاعة <span class='hl'>بالأجل</span>.. المبلغ يُسجَّل في:", "الذمم المدينة", "الذمم الدائنة"),
 "s22_4": branch("غلا", "المكتب الرئيسي", "مرتفعات غلا · مسقط"),
 # Mon 23
 "s23_1": tip("معلومة الصباح", "ضريبة القيمة المضافة في عُمان<br><span class='n hl' style='font-size:140px'>5%</span><br>منذ <span class='n'>16</span> أبريل <span class='n'>2021</span>"),
 "s23_2": new("p03_vat_1", "متى يصبح التسجيل في الضريبة إلزامياً؟"),
 "s23_3": poll("هل منشأتك مسجّلة في<br>ضريبة القيمة المضافة؟", "نعم، مسجّلة", "ليس بعد"),
 "s23_4": branch("روي", "محافظة مسقط", "الحمرية · روي · مسقط"),
 # Tue 24
 "s24_1": tip("صح أم خطأ؟", "«نسبة الصفر» تعني<br>أن السلعة معفاة<br><span style='color:#d64545'>❌ خطأ</span>"),
 "s24_2": new("p05_vat_3", "الفرق بين نسبة الصفر والإعفاء"),
 "s24_3": poll("التضخم في عُمان <span class='n hl'>2.9%</span><br>هل راجعت أسعارك هذا العام؟", "نعم، راجعتها", "ليس بعد"),
 "s24_4": reel("كيف تُبنى<br><span class='gd'>الثقة؟</span>"),
 # Wed 25
 "s25_1": tip("معلومة الصباح", "احتفظ بسجلات الضريبة<br><span class='n hl' style='font-size:140px'>10</span><br>سنوات على الأقل"),
 "s25_2": new("p07_cit", "ضريبة الدخل على الشركات: 15% أم 3%؟"),
 "s25_3": poll("هل لمشروعك حساب بنكي<br><span class='hl'>منفصل</span> عن حسابك الشخصي؟", "نعم", "لا، الحساب نفسه"),
 "s25_4": branch("بركاء", "المكتب المؤسسي", "مبنى بنك صحار · بركاء"),
 # Thu 26
 "s26_1": tip("استعد مبكراً", "ضريبة الدخل على الأفراد<br>تبدأ في<br><span class='n hl' style='font-size:140px'>2028</span>"),
 "s26_2": new("p09_pit", "5% على ما يزيد عن 42,000 ر.ع. سنوياً"),
 "s26_3": poll("اختبر نفسك:<br>متى يبدأ تطبيق <span class='n hl'>IFRS 18</span>؟", "1 يناير 2027", "1 يناير 2028"),
 "s26_4": reel("الربح أم <span class='gd'>النقد؟</span><br>ما الفرق؟"),
 # Fri 27
 "s27_1": tip("قاعدة ذهبية", "سجّل كل مصروف<br><span class='hl'>في يومه</span>.. ولا تؤجله<br>لنهاية الشهر", "bg-sand"),
 "s27_2": new("p11_ifrs18", "IFRS 18 يحل محل IAS 1 من 2027"),
 "s27_3": poll("ما أكبر تحدٍّ مالي<br>في مشروعك؟", "السيولة والتدفق النقدي", "الضرائب والامتثال"),
 "s27_4": branch("صحار", "شمال الباطنة", "مبنى البنك الأهلي · سوق صحار"),
 # Sat 28
 "s28_1": tip("ملخص الأسبوع", "<span style='font-size:62px;line-height:1.8;display:block'>✔ الذمم المدينة<br>✔ ضريبة القيمة المضافة<br>✔ ضريبة الدخل <span class='n'>15%</span> و<span class='n'>3%</span><br>✔ الضريبة على الأفراد <span class='n'>2028</span><br>✔ <span class='n'>IFRS 18</span></span>"),
 "s28_2": new("p12_branches", "10 فروع في عُمان.. أيها الأقرب إليك؟"),
 "s28_3": poll("ماذا تريد أن نشرح<br>الأسبوع القادم؟", "موضوعات ضريبية", "مصطلحات محاسبية"),
 "s28_4": tip("تواصل معنا", "استشارتك المحاسبية<br>والضريبية<br><span class='n hl' style='font-size:120px'>91474750</span>", "bg-dark"),
}
os.makedirs("/home/claude/w1/html_s", exist_ok=True)
for k, v in S.items():
    open(f"/home/claude/w1/html_s/{k}.html", "w").write(v)
print(" ".join(f"/home/claude/w1/html_s/{k}.html" for k in S))
