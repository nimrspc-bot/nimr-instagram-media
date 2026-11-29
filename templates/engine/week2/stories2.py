import os, sys
sys.path.insert(0, "/home/claude/w2")
from common import *
O = "/home/claude/w2/out/posts"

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
 "s29_1": tip("معلومة الصباح", "الإهلاك لا يُخرج نقداً<br>من خزينتك..<br><span class='hl'>لكنه مصروف حقيقي</span>"),
 "s29_2": new("p13_term03_1", "مصطلح الأسبوع 03: الإهلاك"),
 "s29_3": poll("جهاز بـ <span class='n hl'>6,000</span> ر.ع. عمره <span class='n'>5</span> سنوات<br>بلا قيمة متبقية.. الإهلاك السنوي؟", "1,200 ر.ع.", "6,000 ر.ع."),
 "s29_4": reel("تحدّي نمر<br><span class='gd'>5 أسئلة</span> ضريبية"),
 "s30_1": tip("استعد مبكراً", "الفوترة الإلكترونية<br>تبدأ مرحلتها الأولى<br><span class='hl'><span class='n'>1</span> أبريل <span class='n'>2027</span></span>"),
 "s30_2": new("p15_einv_1", "الفوترة الإلكترونية: متى تصبح إلزامية؟"),
 "s30_3": poll("هل نظامك المحاسبي جاهز<br>لـ<span class='hl'>الفوترة الإلكترونية</span>؟", "نعم، جاهز", "ليس بعد"),
 "s30_4": branch("صلالة", "محافظة ظفار", "مبنى البنك الوطني العُماني · صلالة"),
 "s01_1": tip("العد التنازلي", "<span class='n hl' style='font-size:190px'>30</span><br>يوماً على نهاية<br>السنة المالية"),
 "s01_2": new("p17_close_1", "قائمة إقفال السنة 1/3: الجرد والمطابقات"),
 "s01_3": poll("متى تجرد مخزونك<br>عادةً؟", "نهاية كل سنة", "لا أجرده فعلياً"),
 "s01_4": reel("دخان اللبان..<br><span class='gd'>يعدّ لسنة جديدة</span>"),
 "s02_1": tip("قاعدة الاستحقاق", "مصروف ديسمبر يُسجَّل<br>في <span class='hl'>ديسمبر</span><br>ولو دفعته في يناير"),
 "s02_2": new("p20_taxrev", "1.373 مليار ر.ع. إيرادات ضريبية في 2025"),
 "s02_3": poll("أكبر مصدر للإيرادات الضريبية<br>في عُمان عام <span class='n'>2025</span>؟", "ضريبة الدخل", "ضريبة القيمة المضافة"),
 "s02_4": branch("صور", "جنوب الشرقية", "مبنى الرصاصي · سوق صور"),
 "s03_1": tip("تنبيه", "لا يوجد <span style='color:#c43a3a'>استرداد ضريبي</span><br>عبر رابط في رسالة<br><span class='n hl' style='font-size:64px'>taxoman.gov.om</span>", "bg-sand"),
 "s03_2": new("p21_zero", "قائمة 0% أصبحت أوسع من 1 أكتوبر 2026"),
 "s03_3": poll("هل وصلتك رسالة مشبوهة<br>عن <span class='hl'>استرداد ضريبي</span>؟", "نعم، وصلتني", "لا"),
 "s03_4": reel("مبدأ الاستحقاق<br><span class='gd'>في 30 ثانية</span>"),
 "s04_1": tip("قاعدة ذهبية", "اطلب <span class='hl'>فاتورة ضريبية</span><br>لكل مشترياتك..<br>بدونها لا تسترد ضريبة المدخلات", "bg-sand"),
 "s04_2": new("p23_private", "268,286 مؤسسة خاصة نشطة في عُمان"),
 "s04_3": poll("ما حجم مؤسستك؟", "صغرى أو صغيرة", "متوسطة أو كبيرة"),
 "s04_4": branch("الموالح", "محافظة مسقط", "مقابل جهاز الضرائب · الموالح"),
 "s05_1": tip("ملخص الأسبوع", "<span style='font-size:60px;line-height:1.8;display:block'>✔ الإهلاك<br>✔ الفوترة الإلكترونية <span class='n'>2027</span><br>✔ قائمة إقفال السنة<br>✔ الإيرادات الضريبية <span class='n'>2025</span><br>✔ قائمة <span class='n'>0%</span> الجديدة</span>"),
 "s05_2": new("p24_services", "من إقفال 2026 إلى بداية أقوى في 2027"),
 "s05_3": poll("ماذا تريد أن نشرح<br>الأسبوع القادم؟", "موضوعات ضريبية", "نصائح إقفال السنة"),
 "s05_4": branch("عبري", "محافظة الظاهرة", "الطابق الأول · عبري"),
}
os.makedirs("/home/claude/w2/html_s", exist_ok=True)
for k, v in S.items():
    open(f"/home/claude/w2/html_s/{k}.html", "w").write(v)
print(" ".join(f"/home/claude/w2/html_s/{k}.html" for k in S))
