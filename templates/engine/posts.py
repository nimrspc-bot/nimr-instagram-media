import os, sys
sys.path.insert(0, "/home/claude/w1")
from common import *

CSS = BASE + '''
html,body{width:1080px;height:1350px}
.top{position:absolute;top:52px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}
.top img{height:132px}
.tag{background:#0a2350;color:#fff;font:800 30px "Cairo";padding:10px 30px;border-radius:40px;display:flex;align-items:center;gap:14px}
.tag b{font:800 28px "Mont";color:#f6c453}
.bg-dark .tag{background:#e3a72f;color:#0a2350}.bg-dark .tag b{color:#0a2350}
.bg-sand .tag{background:#7a4b05}
.foot{position:absolute;left:0;right:0;bottom:0;height:116px;background:linear-gradient(90deg,#0a2350,#124a9c 70%,#1a6fc4);
  display:flex;align-items:center;justify-content:space-between;padding:0 60px;color:#fff}
.foot:before{content:"";position:absolute;left:0;right:0;top:0;height:7px;background:linear-gradient(90deg,#e3a72f,#f6d27c,#e3a72f)}
.foot .ph{font:800 44px "Mont";letter-spacing:1px;display:flex;align-items:center;gap:16px}
.foot .ph svg{width:42px;height:42px;color:#f6c453}
.foot .sl{font:700 27px "Cairo";color:#dbe8fa}
.page{position:absolute;top:205px;left:60px;right:60px;bottom:140px;display:flex;flex-direction:column}
.h1{font:900 76px/1.3 "Cairo"}
.sub{font:700 34px/1.6 "Cairo";color:#3a5070}
.bg-dark .sub{color:#bcd3f0}
.src{margin-top:14px;font:600 21px/1.4 "Cairo";color:#7a8ca5;text-align:right}
.bg-dark .src{color:#8fb0d8}
.series{display:flex;gap:10px;align-items:center}
.series i{width:46px;height:10px;border-radius:6px;background:#c9daef}.series i.on{background:#e3a72f}
.row{display:flex;gap:24px}
.stat{flex:1;text-align:center;border-radius:30px;padding:28px 10px}
.arch{border-radius:200px 200px 34px 34px}
'''

def shell(body, tag, cls="bg-light", src=""):
    logo = "logo_white.png" if cls == "bg-dark" else "logo.png"
    s = ""
    if src: body = body + f'<div class="src">{src}</div>'
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">
<div class="top"><div class="tag">{tag}</div><img src="file://{A}/{logo}"></div>
<div class="page">{body}</div>{s}
<div class="foot"><div class="ph" dir="ltr">{PHONE}91474750</div><div class="sl">معك في كل خطوة.. نحو مستقبل أكثر أماناً{FLAG}</div></div>
</body></html>'''

def series(i, n):
    return ""
    return '<div class="series">' + "".join(f'<i class="{"on" if j < i else ""}"></i>' for j in range(n)) + '</div>'

P = {}

# P01 term 02 part 1
P["p01_term02_1"] = shell(f'''
<div style="display:flex;align-items:center;gap:40px;margin-top:10px">
  <div class="arch" style="width:160px;height:195px;flex:none;background:linear-gradient(160deg,#0a2350,#1f8be0);display:flex;align-items:center;justify-content:center;color:#fff;box-shadow:0 0 0 10px #fff,0 0 0 14px #e3a72f">
    <div style="width:110px;height:110px">{ic("wallet",1.6)}</div></div>
  <div><div class="h1" style="font-size:74px">الذمم المدينة<br><span class="hl">التجارية</span></div>
  <div style="font:800 44px 'Mont';color:#12284a;direction:ltr;text-align:right">Trade Receivables</div></div>
</div>
<div class="card" style="margin-top:30px;padding:30px 42px">
  <div class="lbl">{ic("bulb")}المعنى</div>
  <p style="font:700 40px/1.65 'Cairo'">المبالغ <span class="hl">المستحقة لشركتك على عملائها</span> مقابل بضائع أو خدمات بعتها لهم <span class="hl">بالأجل</span>.</p>
  <p class="en" style="margin-top:14px">Money <b>customers owe the business</b> for goods or services sold on credit.</p>
</div>
<div class="row" style="margin-top:22px">
  <div class="card" style="flex:1;padding:24px 30px"><div class="lbl" style="font-size:32px;margin:0 0 6px">{ic("pen")}مثال</div>
   <p style="font:700 32px/1.6 'Cairo'">بعت بضاعة بـ <span class="n hl">3,000</span> ر.ع. والسداد بعد <span class="n">60</span> يوماً</p></div>
  <div class="card" style="flex:1;padding:24px 30px;background:#fff6e3;border-color:#f3dca6"><div class="lbl" style="font-size:32px;margin:0 0 6px">{ic("book")}في الميزانية</div>
   <p style="font:800 34px/1.6 'Cairo'">ضمن <span style="color:#b27508">الأصول المتداولة</span></p></div>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center">
  <div style="font:800 32px 'Cairo';color:#1677d6">التتمة: القيد ونصيحة المدقق ←</div>{series(1,2)}</div>
''', 'مصطلح الأسبوع <b>02 · 1/2</b>')

# P02 term 02 part 2
rows = [("من ح/ الذمم المدينة", "3,000", ""), ("إلى ح/ المبيعات", "", "3,000"), ("عند التحصيل: من ح/ النقدية", "3,000", ""), ("إلى ح/ الذمم المدينة", "", "3,000")]
tr = "".join(f'<tr><td style="padding:10px 8px;border-bottom:2px solid #edf2f8">{a}</td><td class="n" style="display:table-cell;text-align:center;color:#0e7e7a">{d}</td><td class="n" style="display:table-cell;text-align:center;color:#1667c4">{c}</td></tr>' for a, d, c in rows)
P["p02_term02_2"] = shell(f'''
<div class="h1" style="font-size:64px">الذمم المدينة التجارية: <span class="hl">القيد</span></div>
<div class="card" style="margin-top:26px;padding:32px 40px">
  <table style="width:100%;border-collapse:collapse;font:700 30px 'Cairo'">
    <tr style="font:700 25px 'Cairo';color:#7a8ca5"><td style="padding-bottom:10px;border-bottom:4px solid #e3a72f">الحساب</td><td style="text-align:center;border-bottom:4px solid #e3a72f">مدين (ر.ع.)</td><td style="text-align:center;border-bottom:4px solid #e3a72f">دائن (ر.ع.)</td></tr>
    {tr}
  </table>
  <p style="font:600 24px 'Cairo';color:#7a8ca5;margin-top:14px">مثال مبسّط قبل احتساب ضريبة القيمة المضافة</p>
</div>
<div class="card" style="margin-top:22px;padding:30px 42px;background:url('file://{A}/pat_dark.svg') 0 0/110px 110px,linear-gradient(135deg,#0a2350,#124a9c);border:none;color:#fff">
  <div class="lbl">{ic("search", color="#f6c453")}نصيحة المدقق</div>
  <p style="font:700 34px/1.6 'Cairo'">راجع <span style="color:#f6c453">أعمار الديون</span> كل شهر: الفاتورة التي تجاوزت موعدها تحتاج متابعة فورية، والدين المشكوك في تحصيله يُكوَّن له <span style="color:#f6c453">مخصص</span>.</p>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center">
  <div style="font:800 32px 'Cairo'">احفظ المنشور 🔖 للمراجعة</div>{series(2,2)}</div>
''', 'مصطلح الأسبوع <b>02 · 2/2</b>')

SRC_VAT = "المصدر: قانون ضريبة القيمة المضافة (المرسوم السلطاني 121/2020) وملخصات PwC الضريبية · taxoman.gov.om"

# P03 VAT 1/3
P["p03_vat_1"] = shell(f'''
<div class="h1">ضريبة القيمة المضافة:<br><span class="hl">هل يجب أن تسجّل؟</span></div>
<div class="sub" style="margin-top:10px">النسبة الأساسية <span class="n hl">5%</span> مطبّقة في عُمان منذ <span class="n">16</span> أبريل <span class="n">2021</span></div>
<div class="row" style="margin-top:40px">
  <div class="stat" style="background:linear-gradient(160deg,#0a2350,#1667c4);color:#fff">
    <div style="font:800 32px 'Cairo';color:#f6c453">تسجيل إلزامي</div>
    <div style="font:900 82px 'Mont';margin:8px 0">38,500</div>
    <div style="font:700 30px 'Cairo'">ر.ع. توريدات سنوية</div>
    <div style="font:600 26px/1.5 'Cairo';color:#bcd3f0;margin-top:12px">إذا تجاوزتها<br>أو يُتوقع أن تتجاوزها</div></div>
  <div class="stat card" style="padding:28px 10px">
    <div style="font:800 32px 'Cairo';color:#1677d6">تسجيل اختياري</div>
    <div style="font:900 82px 'Mont';margin:8px 0;color:#0a2350">19,250</div>
    <div style="font:700 30px 'Cairo'">ر.ع. توريدات أو مصروفات</div>
    <div style="font:600 26px/1.5 'Cairo';color:#5a6f8c;margin-top:12px">إذا تجاوزتها<br>ولم تبلغ حد الإلزام</div></div>
</div>
<div class="card" style="margin-top:34px;background:#fff6e3;border-color:#f3dca6;padding:28px 40px">
  <div class="lbl" style="font-size:34px;margin-bottom:6px">{ic("bulb")}نصيحة</div>
  <p style="font:700 34px/1.6 'Cairo'">تابع مبيعاتك شهرياً حتى تعرف مبكراً متى تقترب من حد التسجيل.</p></div>
<div style="margin-top:auto;display:flex;justify-content:flex-end">{series(1,3)}</div>
''', 'ضرائب عُمان <b>1/3</b>', src=SRC_VAT)

# P04 VAT 2/3
def li(icon, title, body, col="#1677d6"):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;padding:16px 0;border-bottom:2px dashed #dbe6f3">
  <div style="width:84px;height:84px;flex:none;border-radius:24px;background:{col}1a;display:flex;align-items:center;justify-content:center"><div style="width:50px;height:50px">{ic(icon, color=col)}</div></div>
  <div><div style="font:800 40px 'Cairo'">{title}</div><div style="font:600 28px/1.5 'Cairo';color:#3a5070;margin-top:2px">{body}</div></div></div>'''
P["p04_vat_2"] = shell(f'''
<div class="h1" style="font-size:60px">إقرار ضريبة القيمة المضافة:<br><span class="hl">المواعيد والغرامات</span></div>
<div class="card" style="margin-top:22px;padding:6px 40px">
 {li("cal", "كل <span class='n'>3</span> أشهر", "الإقرار ربع سنوي، ويُقدَّم وتُسدَّد الضريبة خلال <span class='n'>30</span> يوماً من نهاية الفترة الضريبية")}
 {li("coin", "التأخر في السداد", "ضريبة إضافية <span class='n'>1%</span> عن كل شهر تأخير أو جزء منه", "#d64545")}
 {li("warn", "التأخر في تقديم الإقرار", "غرامة إدارية من <span class='n'>500</span> إلى <span class='n'>5,000</span> ر.ع.", "#d64545")}
 <div style="border:none">{li("doc", "احتفظ بسجلاتك", "<span class='n'>10</span> سنوات (و<span class='n'>15</span> سنة للعقارات)", "#0e9f6e").replace("border-bottom:2px dashed #dbe6f3","")}</div>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font:800 30px 'Cairo';color:#1677d6">ضع موعد إقرارك في التقويم الآن 📅</div>{series(2,3)}</div>
''', 'ضرائب عُمان <b>2/3</b>', src=SRC_VAT)

# P05 VAT 3/3 zero vs exempt
P["p05_vat_3"] = shell(f'''
<div class="h1" style="font-size:72px"><span class="n" style="font-size:84px">0%</span> لا تعني <span class="hl">«معفى»</span></div>
<div class="sub">الفرق الحقيقي في استرداد ضريبة المدخلات</div>
<div class="row" style="margin-top:28px">
  <div class="card" style="flex:1;border-color:#a8e0c9;background:#effaf5;padding:34px 34px">
    <div style="font:900 64px 'Mont';color:#0e9f6e">0%</div>
    <div style="font:800 38px 'Cairo';margin:4px 0 14px">خاضع بنسبة الصفر</div>
    <div style="font:600 29px/1.7 'Cairo';color:#3a5070">• تصدير السلع والخدمات خارج عُمان<br>• النقل الدولي<br>• السلع الغذائية الأساسية</div>
    <div style="margin-top:20px;background:#0e9f6e;color:#fff;border-radius:20px;padding:14px 18px;font:800 30px 'Cairo';display:flex;gap:10px;align-items:center"><div style="width:38px;height:38px">{ic("check")}</div>يحق لك الاسترداد</div>
  </div>
  <div class="card" style="flex:1;border-color:#f4c9c5;background:#fdf1f0;padding:34px 34px">
    <div style="font:900 56px 'Cairo';color:#d64545;line-height:1.3">معفى</div>
    <div style="font:800 38px 'Cairo';margin:4px 0 14px">خارج نطاق الخصم</div>
    <div style="font:600 29px/1.7 'Cairo';color:#3a5070">• بعض الخدمات المالية<br>• النقل المحلي للركاب<br>• التعليم<br>• تأجير العقارات السكنية</div>
    <div style="margin-top:20px;background:#d64545;color:#fff;border-radius:20px;padding:14px 18px;font:800 30px 'Cairo';display:flex;gap:10px;align-items:center"><div style="width:38px;height:38px">{ic("x")}</div>لا يحق لك الاسترداد</div>
  </div>
</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="font:800 30px 'Cairo'">تفاصيل كل بند تحددها اللائحة التنفيذية</div>{series(3,3)}</div>
''', 'ضرائب عُمان <b>3/3</b>', src=SRC_VAT)

# P06 number of the week: inflation (dark)
bars = [("الأغذية والمشروبات", 7.6), ("النقل", 5.6), ("التبغ", 4.7), ("المطاعم والفنادق", 3.4), ("الصحة", 1.8)]
bh = "".join(f'''<div style="display:flex;align-items:center;gap:20px;margin:8px 0">
  <div style="width:290px;font:700 29px 'Cairo';color:#dbe8fa">{n}</div>
  <div style="flex:1;height:34px;background:rgba(255,255,255,.08);border-radius:18px;overflow:hidden" dir="rtl"><div style="width:{v/8*100:.0f}%;height:100%;border-radius:18px;background:linear-gradient(270deg,#e3a72f,#f6d27c)"></div></div>
  <div class="n" style="width:110px;font-size:34px;color:#f6c453;text-align:left">{v}%</div></div>''' for n, v in bars)
P["p06_inflation"] = shell(f'''
<div style="font:800 40px 'Cairo';color:#bcd3f0">التضخم السنوي في عُمان · أكتوبر <span class="n">2026</span></div>
<div style="display:flex;align-items:flex-end;gap:24px;margin-top:6px">
  <div style="font:900 200px/1 'Mont';color:#f6c453;letter-spacing:-6px" dir="ltr">2.9<span style="font-size:130px">%</span></div>
  <div style="font:700 32px/1.5 'Cairo';color:#dbe8fa;padding-bottom:30px">مقارنةً<br>بأكتوبر <span class="n">2025</span></div></div>
<div class="card" style="margin-top:16px;padding:20px 36px">
  <div style="font:800 32px 'Cairo';margin-bottom:6px">أعلى المجموعات ارتفاعاً</div>{bh}
  <div style="font:600 26px 'Cairo';color:#9fc2ea;margin-top:8px">ومن داخل الأغذية: الخضروات <span class="n">17.0%</span> والفواكه <span class="n">16.9%</span></div>
</div>
<div style="margin-top:18px;border-right:8px solid #e3a72f;padding:4px 26px">
  <div style="font:800 34px 'Cairo';color:#f6c453">ماذا يعني لصاحب العمل؟</div>
  <div style="font:600 29px/1.55 'Cairo';color:#fff">راجع تكلفة مدخلاتك وأسعارك كل ربع سنة، ولا تبنِ موازنة <span class="n">2027</span> على أسعار العام الماضي.</div></div>
''', 'رقم الأسبوع', cls="bg-dark", src="المصدر: المركز الوطني للإحصاء والمعلومات (الرقم القياسي لأسعار المستهلكين)")

# P07 corporate income tax 15% / 3%
conds = [("coin", "رأس المال لا يتجاوز <span class='n'>60,000</span> ر.ع. في بداية السنة"),
         ("chart", "الإيراد الإجمالي لا يتجاوز <span class='n'>150,000</span> ر.ع. في السنة"),
         ("users", "متوسط عدد الموظفين لا يتجاوز <span class='n'>25</span>"),
         ("warn", "ألا يكون النشاط مستثنى: كالبنوك والتأمين والخدمات المالية، والنقل الجوي والبحري، واستخراج الموارد الطبيعية")]
ch = "".join(f'<div style="display:flex;gap:20px;align-items:center;padding:11px 0;border-bottom:2px dashed #dbe6f3"><div style="width:46px;height:52px;flex:none">{ic(a)}</div><div style="font:700 28px/1.5 \'Cairo\'">{b}</div></div>' for a, b in conds)
P["p07_cit"] = shell(f'''
<div class="h1" style="font-size:60px">ضريبة الدخل على الشركات:<br><span class="n hl" style="font-size:84px">15%</span> أم <span class="n gd" style="font-size:84px">3%</span>؟</div>
<div class="row" style="margin-top:28px">
  <div class="stat" style="background:#0a2350;color:#fff;flex:.8;padding:20px 10px"><div class="n" style="font-size:76px">15%</div><div style="font:700 28px/1.5 'Cairo'">النسبة العامة<br>لأغلب الشركات</div></div>
  <div class="stat" style="background:linear-gradient(160deg,#e3a72f,#f6d27c);flex:1.2;padding:20px 10px"><div class="n" style="font-size:76px">3%</div><div style="font:700 28px/1.5 'Cairo'">للمؤسسات الفردية العُمانية<br>والشركات محدودة المسؤولية</div></div>
</div>
<div class="card" style="margin-top:20px;padding:6px 40px">
  <div style="font:800 32px 'Cairo';padding-top:12px;color:#b27508">بشرط تحقق الشروط كلها:</div>{ch}
</div>
''', 'ضرائب عُمان', src="المصدر: قانون ضريبة الدخل في عُمان وملخصات PwC الضريبية (مراجعة يوليو 2026) · taxoman.gov.om")

# P08 common mistake (sand)
P["p08_mistake"] = shell(f'''
<div class="h1" style="font-size:64px">خطأ شائع<br>عند <span style="color:#b27508">أصحاب المشاريع</span></div>
<div class="card" style="margin-top:22px;padding:28px 42px;border-color:#f4c9c5;background:#fdf1f0">
  <div class="lbl" style="color:#c43a3a">{ic("x", color="#d64545")}الخطأ</div>
  <p style="font:700 36px/1.55 'Cairo'">الدفع من حساب المنشأة لمصاريف شخصية، أو العكس، دون تسجيل.</p></div>
<div class="card" style="margin-top:18px;padding:28px 42px;border-color:#a8e0c9;background:#effaf5">
  <div class="lbl" style="color:#0b7d57">{ic("check", color="#0e9f6e")}التصحيح</div>
  <p style="font:700 36px/1.55 'Cairo'">حساب بنكي مستقل للمنشأة، وكل ما تسحبه لنفسك يُسجَّل في <span style="color:#0b7d57">«المسحوبات الشخصية»</span> أو <span style="color:#0b7d57">«جاري الشريك»</span>.</p></div>
<div style="margin-top:20px;font:800 32px 'Cairo'">لماذا يهم؟</div>
<div style="display:flex;gap:16px;margin-top:12px">
  {"".join(f'<div style="flex:1;background:#fff;border:2px solid #f0dfb8;border-radius:24px;padding:18px 14px;text-align:center;font:700 27px/1.45 \'Cairo\'">{t}</div>' for t in ["أرباح تظهر<br>بغير حقيقتها","إقرار ضريبي<br>أصعب","تدقيق أطول<br>وأسئلة أكثر"])}
</div>
''', 'خطأ وتصحيح', cls="bg-sand")

# P09 personal income tax
P["p09_pit"] = shell(f'''
<div style="font:800 36px 'Cairo';color:#1677d6">استعد مبكراً</div>
<div class="h1" style="font-size:70px">ضريبة الدخل على الأفراد<br>في عُمان من <span class="n hl" style="font-size:82px">2028</span></div>
<div class="row" style="margin-top:30px">
  <div class="stat card" style="padding:26px 6px"><div class="n" style="font-size:78px;color:#1667c4">5%</div><div style="font:700 27px/1.4 'Cairo'">على الدخل<br>الخاضع للضريبة</div></div>
  <div class="stat" style="background:#0a2350;color:#fff;padding:26px 6px"><div class="n" style="font-size:66px;color:#f6c453;margin-top:8px">42,000</div><div style="font:700 27px/1.4 'Cairo';margin-top:6px">ر.ع. تُطرح من<br>إجمالي الدخل السنوي</div></div>
  <div class="stat card" style="padding:26px 6px"><div class="n" style="font-size:78px;color:#1667c4">6</div><div style="font:700 27px/1.4 'Cairo'">أشهر بعد نهاية<br>السنة لتقديم الإقرار</div></div>
</div>
<div class="card" style="margin-top:26px;padding:26px 40px">
  <div class="lbl" style="font-size:34px">{ic("doc")}أبرز ما يُخصم أو يُعفى (بشروط)</div>
  <div style="font:600 29px/1.75 'Cairo';color:#3a5070">• مصروفات التعليم والصحة للمكلّف وأسرته<br>• التبرعات لجهات محددة حتى <span class="n">5%</span> من إجمالي الدخل<br>• فوائد قرض المسكن الأول (مرة واحدة)</div></div>
<div style="margin-top:22px;font:700 27px/1.5 'Cairo';color:#5a6f8c">السنة الضريبية هي السنة الميلادية، والتفاصيل تحددها اللائحة التنفيذية.</div>
''', 'ضرائب عُمان', src="المصدر: قانون ضريبة الدخل على الأفراد (المرسوم السلطاني 56/2025)، تنبيهات KPMG وPwC · taxoman.gov.om")

# P10 audit service
needs = [("bank", "عند طلب تمويل", "البنك يطلب قوائم مالية موثوقة"), ("users", "دخول شريك أو مستثمر", "ليعرف القيمة الحقيقية للشركة"),
         ("doc", "الإقرار الضريبي", "قوائم مدققة عند اشتراطها"), ("shield", "حماية أموالك", "اكتشاف الأخطاء والثغرات مبكراً")]
nh = "".join(f'''<div class="card" style="padding:26px 26px;text-align:center"><div style="width:70px;height:70px;margin:0 auto 10px;color:#1677d6">{ic(a,1.8)}</div>
<div style="font:800 32px 'Cairo'">{b}</div><div style="font:600 25px/1.45 'Cairo';color:#5a6f8c;margin-top:6px">{c}</div></div>''' for a, b, c in needs)
P["p10_audit"] = shell(f'''
<div style="font:800 36px 'Cairo';color:#1677d6">التدقيق والتأكيد</div>
<div class="h1" style="font-size:76px">متى تحتاج شركتك<br><span class="hl">مدققاً خارجياً؟</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px">{nh}</div>
<div style="margin-top:28px;background:linear-gradient(90deg,#0a2350,#124a9c);border-radius:30px;padding:26px 36px;color:#fff;display:flex;justify-content:space-between;align-items:center;border:3px solid #e3a72f">
  <div style="font:800 32px/1.5 'Cairo'">نمر العالمية<br><span style="color:#f6c453;font-size:28px">منذ <span class="n">2011</span> · <span class="n">10</span> فروع في عُمان</span></div>
  <div style="font:800 32px 'Cairo'">تواصل معنا ←</div></div>
''', 'خدماتنا')

# P11 IFRS 18 (dark)
P["p11_ifrs18"] = shell(f'''
<div style="font:800 38px 'Cairo';color:#f6c453">معايير IFRS</div>
<div style="font:900 150px/1.05 'Mont';direction:ltr;text-align:right">IFRS 18</div>
<div class="h1" style="font-size:60px;margin-top:8px">يحل محل <span class="n" style="color:#9fc2ea">IAS 1</span> ابتداءً من<br><span style="color:#f6c453"><span class="n">1</span> يناير <span class="n">2027</span></span></div>
<div class="card" style="margin-top:30px;padding:24px 40px">
  <div style="font:800 34px 'Cairo';margin-bottom:8px">أبرز التغييرات في قائمة الربح أو الخسارة</div>
  {"".join(f'<div style="display:flex;gap:18px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(255,255,255,.15)"><div class="n" style="width:56px;height:56px;border-radius:16px;background:#e3a72f;color:#0a2350;font-size:30px;line-height:56px;text-align:center;flex:none">{i}</div><div style="font:700 30px/1.5 \'Cairo\'">{t}</div></div>' for i, t in enumerate(["مجموعان فرعيان جديدان: <span style='color:#f6c453'>الربح التشغيلي</span>، و<span style='color:#f6c453'>الربح قبل التمويل والضرائب</span>", "الإفصاح عن <span style='color:#f6c453'>مقاييس الأداء التي تحددها الإدارة</span>", "مبادئ جديدة لتجميع البنود وتفصيلها"], 1))}
</div>
<div style="margin-top:24px;font:700 30px/1.55 'Cairo';color:#dbe8fa">ابدأ الآن بمراجعة تبويب بنود قائمة الدخل في نظامك المحاسبي.</div>
''', 'تحديث المعايير', cls="bg-dark", src="المصدر: IFRS Foundation – ifrs.org (IFRS 18 Presentation and Disclosure in Financial Statements)")

# P12 branches
br = ["روي", "بركاء", "صحار", "صلالة", "صور", "الموالح", "عبري", "البريمي", "نزوى"]
bh = "".join(f'<div style="background:#fff;border:2px solid #dfe9f5;border-radius:22px;padding:18px 10px;display:flex;gap:10px;align-items:center;justify-content:center;font:800 32px \'Cairo\'"><div style="width:34px;height:34px;color:#1677d6">{ic("pin")}</div>{b}</div>' for b in br)
P["p12_branches"] = shell(f'''
<div class="h1" style="font-size:80px">فروعنا <span class="n hl" style="font-size:92px">10</span><br>في سلطنة عُمان</div>
<div class="sub">أقرب فرع إليك.. وفريق واحد بخبرة واحدة</div>
<div style="margin-top:30px;background:linear-gradient(135deg,#0a2350,#1667c4);color:#fff;border-radius:30px;padding:28px 36px;display:flex;align-items:center;gap:24px;border:3px solid #e3a72f">
  <div style="width:80px;height:80px;flex:none;color:#f6c453">{ic("star",1.8)}</div>
  <div><div style="font:900 50px 'Cairo'">غلا · مسقط</div><div style="font:700 30px 'Cairo';color:#f6c453">المكتب الرئيسي</div></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;margin-top:22px">{bh}</div>
<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;font:800 30px 'Cairo'">
  <div style="font-size:26px">ولنا مكاتب في قطر والبحرين والسعودية والإمارات والهند</div><div style="color:#1677d6;white-space:nowrap">اتصل لتعرف أقرب فرع ←</div></div>
''', 'فروعنا')

os.makedirs("/home/claude/w1/html", exist_ok=True)
for k, v in P.items():
    open(f"/home/claude/w1/html/{k}.html", "w").write(v)
print(" ".join(f"/home/claude/w1/html/{k}.html" for k in P))
