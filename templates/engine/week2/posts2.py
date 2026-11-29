import os, sys
sys.path.insert(0, "/home/claude/w2")
from postlib import *

P = {}
def li(icon, title, body, col="#1677d6", last=False):
    bd = "" if last else "border-bottom:2px dashed #dbe6f3;"
    return f'''<div style="display:flex;gap:26px;align-items:flex-start;padding:16px 0;{bd}">
  <div style="width:80px;height:80px;flex:none;border-radius:24px;background:{col}1a;display:flex;align-items:center;justify-content:center"><div style="width:48px;height:48px">{ic(icon, color=col)}</div></div>
  <div><div style="font:800 37px 'Cairo'">{title}</div><div style="font:600 27px/1.5 'Cairo';color:#3a5070;margin-top:2px">{body}</div></div></div>'''

# ---------- P13 term 03 part 1 (light)
P["p13_term03_1"] = shell(f'''
<div style="display:flex;align-items:center;gap:40px;margin-top:6px">
  <div class="arch" style="width:160px;height:195px;flex:none;background:linear-gradient(160deg,#0a2350,#1f8be0);display:flex;align-items:center;justify-content:center;color:#fff;box-shadow:0 0 0 10px #fff,0 0 0 14px #e3a72f">
    <div style="width:110px;height:110px"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4v16h16"/><path d="M7 7h3v10H7zM12 10h3v7h-3zM17 13h3v4h-3z"/></svg></div></div>
  <div><div class="h1" style="font-size:86px">الإهلاك</div>
  <div style="font:800 46px 'Mont';color:#12284a;direction:ltr;text-align:right">Depreciation</div></div>
</div>
<div class="card" style="margin-top:28px;padding:28px 42px">
  <div class="lbl">{ic("bulb")}المعنى</div>
  <p style="font:700 38px/1.6 'Cairo'">توزيع تكلفة <span class="hl">الأصل الثابت</span> (سيارة، جهاز، أثاث) على <span class="hl">سنوات استخدامه</span>، بدل تحميلها كلها مصروفاً في سنة الشراء.</p>
  <p class="en" style="margin-top:10px">Spreading a fixed asset's cost over its <b>useful life</b>.</p>
</div>
<div class="card" style="margin-top:20px;padding:26px 40px;background:#fff6e3;border-color:#f3dca6">
  <div class="lbl" style="font-size:34px;margin-bottom:10px">{ic("pen")}مثال: جهاز بقيمة <span class="n">&nbsp;6,000&nbsp;</span> ر.ع.</div>
  <div style="display:flex;justify-content:space-between;text-align:center;gap:12px">
   {"".join(f'<div style="flex:1;background:#fff;border-radius:22px;padding:14px 6px"><div class="n" style="font-size:44px;color:{c}">{v}</div><div style="font:700 24px \'Cairo\';color:#5a6f8c">{t}</div></div>' for v,t,c in [("6,000","التكلفة","#0a2350"),("1,000","القيمة المتبقية","#0a2350"),("5","سنوات العمر","#0a2350"),("1,000","إهلاك سنوي","#b27508")])}
  </div>
  <div style="font:800 32px 'Cairo';text-align:center;margin-top:14px;direction:rtl">( <span class="n">6,000</span> − <span class="n">1,000</span> ) ÷ <span class="n">5</span> = <span class="n" style="color:#b27508">1,000</span> ر.ع. كل سنة</div>
</div>
<div style="margin-top:auto;font:800 32px 'Cairo';color:#1677d6">التتمة: القيد وطرق الإهلاك ←</div>
''', 'مصطلح الأسبوع <b>03 · 1/2</b>')

# ---------- P14 term 03 part 2 (light)
rows = [("من ح/ مصروف الإهلاك", "1,000", ""), ("إلى ح/ مجمع الإهلاك", "", "1,000")]
tr = "".join(f'<tr><td style="padding:12px 8px;border-bottom:2px solid #edf2f8">{a}</td><td class="n" style="display:table-cell;text-align:center;color:#0e7e7a">{d}</td><td class="n" style="display:table-cell;text-align:center;color:#1667c4">{c}</td></tr>' for a, d, c in rows)
P["p14_term03_2"] = shell(f'''
<div class="h1" style="font-size:58px">الإهلاك: <span class="hl">القيد والطرق</span></div>
<div class="card" style="margin-top:16px;padding:20px 40px">
  <div style="font:800 30px 'Cairo';color:#5a6f8c;margin-bottom:4px">القيد السنوي (المثال السابق)</div>
  <table style="width:100%;border-collapse:collapse;font:700 31px 'Cairo'">
    <tr style="font:700 24px 'Cairo';color:#7a8ca5"><td style="padding-bottom:8px;border-bottom:4px solid #e3a72f">الحساب</td><td style="text-align:center;border-bottom:4px solid #e3a72f">مدين (ر.ع.)</td><td style="text-align:center;border-bottom:4px solid #e3a72f">دائن (ر.ع.)</td></tr>{tr}
  </table>
  <p style="font:600 25px/1.5 'Cairo';color:#5a6f8c;margin-top:12px">مجمع الإهلاك يُطرح من تكلفة الأصل في الميزانية ← <b style="color:#0a2350">صافي القيمة الدفترية</b></p>
</div>
<div class="row" style="margin-top:16px">
  <div class="card" style="flex:1;padding:20px 28px"><div style="font:800 34px 'Cairo';color:#1677d6">القسط الثابت</div>
    <div style="font:600 27px/1.55 'Cairo';color:#3a5070;margin-top:6px">المبلغ نفسه كل سنة. الأبسط والأكثر استخداماً.</div>
    <div style="display:flex;gap:10px;align-items:flex-end;height:70px;margin-top:10px">{"".join(f'<i style="flex:1;height:{h}%;background:#1677d6;border-radius:8px 8px 0 0"></i>' for h in [70,70,70,70,70])}</div></div>
  <div class="card" style="flex:1;padding:20px 28px"><div style="font:800 34px 'Cairo';color:#b27508">القسط المتناقص</div>
    <div style="font:600 27px/1.55 'Cairo';color:#3a5070;margin-top:6px">أكبر في السنوات الأولى ثم يقل، للأصول التي تفقد قيمتها بسرعة.</div>
    <div style="display:flex;gap:10px;align-items:flex-end;height:70px;margin-top:10px">{"".join(f'<i style="flex:1;height:{h}%;background:#e3a72f;border-radius:8px 8px 0 0"></i>' for h in [100,70,48,32,22])}</div></div>
</div>
<div class="card" style="margin-top:16px;padding:20px 40px;background:url('file://{A}/pat_dark.svg') 0 0/110px 110px,linear-gradient(135deg,#0a2350,#124a9c);border:none;color:#fff">
  <div class="lbl" style="font-size:32px;margin-bottom:6px">{ic("search", color="#f6c453")}نصيحة المدقق</div>
  <p style="font:700 29px/1.5 'Cairo'"><span style="color:#f6c453">الأرض لا تُهلك.</span> وحدّث سجل الأصول قبل إقفال السنة: ما بيع أو تلف يُستبعد من الدفاتر.</p>
</div>
''', 'مصطلح الأسبوع <b>03 · 2/2</b>')

SRC_EINV = "المصدر: قرار جهاز الضرائب 189/2026 بتعديل لائحة قانون ضريبة القيمة المضافة (الجريدة الرسمية 1660)"
# ---------- P15 e-invoicing 1/2 (dark)
P["p15_einv_1"] = shell(f'''
<div style="font:800 38px 'Cairo';color:#f6c453">الفوترة الإلكترونية في عُمان</div>
<div class="h1" style="font-size:74px">متى تصبح <span style="color:#f6c453">إلزامية</span><br>على منشأتك؟</div>
<div style="position:relative;margin-top:34px;padding-right:70px">
  <div style="position:absolute;right:24px;top:20px;bottom:20px;width:6px;border-radius:4px;background:linear-gradient(#e3a72f,#1f8be0)"></div>
  <div style="position:relative;margin-bottom:34px">
    <div style="position:absolute;right:-62px;top:24px;width:42px;height:42px;border-radius:50%;background:#e3a72f;box-shadow:0 0 0 8px rgba(227,167,47,.25)"></div>
    <div class="card" style="padding:26px 36px"><div style="font:900 64px 'Cairo';color:#f6c453"><span class="n">1</span> أبريل <span class="n">2027</span></div>
      <div style="font:700 31px/1.5 'Cairo'">المكلفون الذين تتجاوز توريداتهم السنوية <span class="n" style="color:#f6c453">5</span> ملايين ر.ع.</div></div></div>
  <div style="position:relative">
    <div style="position:absolute;right:-62px;top:24px;width:42px;height:42px;border-radius:50%;background:#1f8be0;box-shadow:0 0 0 8px rgba(31,139,224,.25)"></div>
    <div class="card" style="padding:26px 36px"><div style="font:900 64px 'Cairo';color:#8cc4ff"><span class="n">1</span> أكتوبر <span class="n">2027</span></div>
      <div style="font:700 31px/1.5 'Cairo'">المكلفون الذين لا تتجاوز توريداتهم السنوية <span class="n" style="color:#8cc4ff">5</span> ملايين ر.ع.</div></div></div>
</div>
<div style="margin-top:28px;border-right:8px solid #e3a72f;padding:4px 26px;font:700 29px/1.5 'Cairo';color:#dbe8fa">الفاتورة تصدر عبر <span style="color:#f6c453">نظام إلكتروني معتمد ومؤمَّن</span>. التتمة: ماذا يتغير وكيف تستعد ←</div>
''', 'تحديث ضريبي <b>1/2</b>', cls="bg-dark", src=SRC_EINV)

# ---------- P16 e-invoicing 2/2 (light)
P["p16_einv_2"] = shell(f'''
<div class="h1" style="font-size:56px">الفوترة الإلكترونية:<br><span class="hl">ماذا يتغير؟ وكيف تستعد؟</span></div>
<div class="card" style="margin-top:14px;padding:0 36px">
 {li("cal", "خلال <span class='n'>15</span> يوماً", "حد أقصى لإصدار الفاتورة من تاريخ التوريد أو استلام المقابل")}
 {li("shield", "مزوّد معتمد", "الجهاز يعلن الشركات المرخّص لها بتقديم الخدمة")}
 {li("doc", "أمن واستمرارية", "حماية من الاختراق، وخطة للأعطال واسترجاع البيانات")}
 {li("check", "استثناء مؤقت بشروط", "بطلب مسبّب، لمن يلتزم بإقراراته وسداد ضريبته في مواعيدها", "#0e9f6e", True)}
</div>
<div style="margin-top:14px;background:#fff6e3;border:2px solid #f3dca6;border-radius:30px;padding:16px 36px">
  <div style="font:800 32px 'Cairo';color:#b27508">ابدأ الآن</div>
  <div style="font:700 28px/1.6 'Cairo'">راجع نظامك المحاسبي ← نظّم بيانات العملاء والأصناف ← اختر مزوّداً معتمداً عند إعلانهم</div></div>
''', 'تحديث ضريبي <b>2/2</b>', src=SRC_EINV)

# ---------- Year-end close series
def countdown(n_label="31", sub="ديسمبر 2026"):
    return f'''<div style="width:200px;flex:none;border-radius:100px 100px 30px 30px;background:linear-gradient(160deg,#7a4b05,#e3a72f);color:#fff;text-align:center;padding:26px 0 18px;box-shadow:0 0 0 8px #fff,0 0 0 12px #e3a72f">
<div class="n" style="font-size:96px;line-height:1">{n_label}</div><div style="font:800 28px 'Cairo'">{sub.replace('2026','<span class="n">2026</span>')}</div></div>'''

def step(num, title, items, col="#b27508"):
    it = "".join(f'<div style="display:flex;gap:16px;align-items:flex-start;margin-top:8px"><div style="width:36px;height:36px;flex:none;margin-top:6px;color:#0e9f6e">{ic("check")}</div><div style="font:600 29px/1.5 \'Cairo\'">{x}</div></div>' for x in items)
    return f'''<div class="card" style="padding:20px 36px;margin-top:16px"><div style="display:flex;gap:18px;align-items:center"><div class="n" style="width:62px;height:62px;border-radius:18px;background:{col};color:#fff;font-size:34px;line-height:62px;text-align:center;flex:none">{num}</div>
<div style="font:800 38px 'Cairo'">{title}</div></div>{it}</div>'''

P["p17_close_1"] = shell(f'''
<div style="display:flex;gap:36px;align-items:center">{countdown()}
 <div><div style="font:800 34px 'Cairo';color:#b27508">قائمة إقفال السنة المالية</div><div class="h1" style="font-size:66px">قبل <span style="color:#b27508">31 ديسمبر</span><br>ابدأ من هنا</div></div></div>
{step("01", "جرد المخزون والأصول", ["حدّد يوم الجرد الفعلي وفريقه، وقارن الكميات بالدفاتر", "سجّل الفروقات والأصناف التالفة أو الراكدة", "تحقق من وجود الأصول الثابتة وحالتها"])}
{step("02", "المطابقات البنكية", ["طابق كشف كل حساب بنكي مع الدفاتر حتى آخر يوم في السنة", "تابع الشيكات المعلّقة والإيداعات غير المسجّلة", "اجمع شهادات أرصدة البنوك كما في 31 ديسمبر"])}
<div style="margin-top:auto;font:800 30px 'Cairo';color:#b27508">التتمة: الذمم والمستحقات ←</div>
''', 'إقفال السنة <b>1/3</b>', cls="bg-sand")

P["p18_close_2"] = shell(f'''
<div style="display:flex;gap:36px;align-items:center">{countdown()}
 <div><div style="font:800 34px 'Cairo';color:#1677d6">قائمة إقفال السنة المالية</div><div class="h1" style="font-size:66px">الذمم<br><span class="hl">والمستحقات</span></div></div></div>
{step("03", "العملاء والموردون", ["أرسل مصادقات أرصدة لأهم العملاء والموردين", "راجع أعمار الديون، وكوّن مخصصاً للمشكوك في تحصيله"], "#1677d6")}
{step("04", "المستحقات والمقدمات", ["سجّل مصروفات ديسمبر التي لم تصل فواتيرها بعد", "افصل المدفوع مقدماً عن سنة 2027 (إيجار، تأمين)"], "#1677d6")}
{step("05", "فصل الفترات (Cut-off)", ["كل بيع أو شراء يُسجَّل في سنة حدوثه، ولو جاءت الفاتورة في يناير"], "#1677d6")}
''', 'إقفال السنة <b>2/3</b>')

P["p19_close_3"] = shell(f'''
<div style="display:flex;gap:36px;align-items:center">{countdown("30", "أبريل 2027".replace("2027","<span class='n'>2027</span>"))}
 <div><div style="font:800 34px 'Cairo';color:#b27508">قائمة إقفال السنة المالية</div><div class="h1" style="font-size:62px">من الإقفال<br>إلى <span style="color:#b27508">الإقرار الضريبي</span></div></div></div>
{step("06", "الإهلاك وسجل الأصول", ["احسب إهلاك السنة، واستبعد ما بيع أو تلف"])}
{step("07", "القوائم المالية والتدقيق", ["أعدّ القوائم وفق المعايير الدولية IFRS", "رتّب موعد المدقق مبكراً: الإقرار يُرفق بقوائم مالية مدققة"])}
{step("08", "إقرار ضريبة الدخل", ["يُقدَّم وتُسدَّد الضريبة خلال <span class='n'>4</span> أشهر من نهاية السنة، أي حتى <b>30 أبريل 2027</b> للسنة المنتهية في 31 ديسمبر"])}
''', 'إقفال السنة <b>3/3</b>', cls="bg-sand", src="المصدر: قانون ضريبة الدخل ولائحته وملخصات PwC الضريبية لعُمان (مراجعة يوليو 2026) · taxoman.gov.om")

# ---------- P20 number: tax revenue 2025 (dark)
bars = [("ضريبة الدخل", 658), ("ضريبة القيمة المضافة", 631), ("الضريبة الانتقائية", 84)]
bh = "".join(f'''<div style="display:flex;align-items:center;gap:20px;margin:10px 0">
  <div style="width:340px;font:700 30px 'Cairo';color:#dbe8fa;white-space:nowrap">{n}</div>
  <div style="flex:1;height:44px;background:rgba(255,255,255,.08);border-radius:22px;overflow:hidden"><div style="width:{v/700*100:.0f}%;height:100%;border-radius:22px;background:linear-gradient(270deg,#e3a72f,#f6d27c)"></div></div>
  <div class="n" style="width:110px;font-size:40px;color:#f6c453;text-align:left">{v}</div></div>''' for n, v in bars)
P["p20_taxrev"] = shell(f'''
<div style="font:800 40px 'Cairo';color:#bcd3f0">الإيرادات الضريبية في عُمان · <span class="n">2025</span></div>
<div style="display:flex;align-items:flex-end;gap:26px;margin-top:4px">
  <div style="font:900 190px/1 'Mont';color:#f6c453;letter-spacing:-6px" dir="ltr">1.373</div>
  <div style="font:800 46px/1.35 'Cairo';color:#fff;padding-bottom:26px">مليار<br>ر.ع.</div></div>
<div style="font:700 32px 'Cairo';color:#dbe8fa;margin-top:6px">متجاوزةً تقديرات الموازنة بنسبة <span class="n" style="color:#f6c453">2.7%</span></div>
<div class="card" style="margin-top:20px;padding:18px 36px">
  <div style="font:800 32px 'Cairo';margin-bottom:4px">التوزيع (مليون ر.ع.)</div>{bh}</div>
<div class="row" style="margin-top:18px">
  <div class="stat" style="background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.16);padding:18px 6px"><div style="font:700 26px 'Cairo';color:#bcd3f0">في <span class="n">2021</span></div><div class="n" style="font-size:54px;color:#fff">850</div><div style="font:700 26px 'Cairo';color:#bcd3f0">مليون ر.ع.</div></div>
  <div class="stat" style="background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.16);padding:18px 6px"><div style="font:700 26px 'Cairo';color:#bcd3f0">الإقرارات المقدّمة</div><div class="n" style="font-size:54px;color:#f6c453">+37%</div><div style="font:700 26px 'Cairo';color:#bcd3f0">مقارنة بـ <span class="n">2024</span></div></div>
</div>
''', 'رقم الأسبوع', cls="bg-dark", src="المصدر: جهاز الضرائب – الإحاطة الإعلامية (5 فبراير 2026) كما نشرتها جريدة عُمان")

# ---------- P21 zero-rate expansion (light)
def zc(icon, title, body, cond, col):
    return f'''<div class="card" style="padding:18px 34px;margin-top:14px;display:flex;gap:26px;align-items:flex-start">
<div style="width:96px;height:96px;flex:none;border-radius:28px;background:{col}1a;display:flex;align-items:center;justify-content:center"><div style="width:58px;height:58px">{ic(icon, 1.8, col)}</div></div>
<div><div style="font:800 38px 'Cairo'">{title}</div><div style="font:600 27px/1.55 'Cairo';color:#3a5070;margin-top:4px">{body}</div>{f'<div style="font:700 25px \'Cairo\';color:{col};margin-top:6px">{cond}</div>' if cond else ''}</div></div>'''
P["p21_zero"] = shell(f'''
<div style="font:800 36px 'Cairo';color:#0e9f6e">ضريبة القيمة المضافة · من <span class="n">1</span> أكتوبر <span class="n">2026</span></div>
<div class="h1" style="font-size:60px">قائمة <span class="n" style="color:#0e9f6e;font-size:76px">0%</span> أصبحت <span class="hl">أوسع</span></div>
<div class="sub" style="font-size:31px">3 قرارات جديدة من جهاز الضرائب</div>
{zc("coin", "السلع الغذائية الأساسية", "اللحوم والدواجن والأسماك، الألبان والأجبان والبيض، الفواكه والخضروات والبقوليات، القهوة والشاي والبهارات", "", "#0e9f6e")}
{zc("shield", "الأدوية والمعدات الطبية", "ومنها العشبية والمستحضرات الحيوية وأغذية الأغراض الطبية الخاصة", "بشرط تصريح فسح من وزارة الصحة", "#1677d6")}
{zc("check", "الأدوية البيطرية ومستلزماتها", "أصناف محددة وفق رموز التعريفة الجمركية", "بشرط تصريح من وزارة الثروة الزراعية والسمكية وموارد المياه", "#b27508")}
<div style="margin-top:16px;border-right:8px solid #0e9f6e;padding:4px 24px;font:700 27px/1.5 'Cairo'">إذا كنت تبيع هذه الأصناف: حدّث تصنيفها في نظام الفواتير والأسعار.</div>
''', 'تحديث ضريبي', src="المصدر: بوابة جهاز الضرائب tms.taxoman.gov.om – خبر 28 سبتمبر 2026")

# ---------- P22 mistake: fake refund links (sand)
P["p22_refund_scam"] = shell(f'''
<div class="h1" style="font-size:62px">رسالة: «تمت الموافقة على<br><span style="color:#c43a3a">استرداد ضريبي</span> لك»</div>
<div style="margin-top:20px;background:#fff;border:2px solid #eadcc0;border-radius:36px;padding:26px 34px;box-shadow:0 14px 40px rgba(10,35,80,.08)">
  <div style="background:#eef2f7;border-radius:26px 26px 26px 6px;padding:18px 26px;font:600 28px/1.55 'Cairo';color:#3a5070;max-width:780px">طلب استردادك جاهز ✅ أكّد بياناتك البنكية خلال <span class="n">48</span> ساعة عبر الرابط وإلا يُلغى الطلب: <span style="color:#1677d6;text-decoration:underline">رابط مجهول ••••</span></div>
  <div style="font:700 24px 'Cairo';color:#c43a3a;margin-top:10px">مثال توضيحي لرسالة احتيالية</div></div>
<div class="card" style="margin-top:20px;padding:24px 40px;border-color:#f4c9c5;background:#fdf1f0">
  <div class="lbl" style="color:#c43a3a">{ic("x", color="#d64545")}الخطأ</div>
  <p style="font:700 33px/1.5 'Cairo'">فتح الرابط وإدخال بيانات البطاقة أو الحساب بسبب الاستعجال والتهديد.</p></div>
<div class="card" style="margin-top:18px;padding:24px 40px;border-color:#a8e0c9;background:#effaf5">
  <div class="lbl" style="color:#0b7d57">{ic("check", color="#0e9f6e")}التصحيح</div>
  <p style="font:700 31px/1.6 'Cairo'">لا تفتح الروابط المجهولة ولا تشارك بياناتك. الخدمات الضريبية الرسمية عبر الموقع <span class="n" style="color:#0b7d57">taxoman.gov.om</span> فقط.</p></div>
''', 'خطأ وتصحيح', cls="bg-sand")

# ---------- P23 private sector numbers (light)
cats = [("صغيرة", 31521, "#1677d6"), ("متوسطة", 1972, "#0e9f6e"), ("كبيرة", 751, "#b27508")]
ch = "".join(f'<div class="stat card" style="padding:22px 6px"><div class="n" style="font-size:58px;color:{c}">{v:,}</div><div style="font:800 30px \'Cairo\'">مؤسسة {n}</div></div>' for n, v, c in cats)
P["p23_private"] = shell(f'''
<div style="font:800 38px 'Cairo';color:#1677d6">القطاع الخاص العُماني بالأرقام</div>
<div style="font:900 190px/1.05 'Mont';color:#0a2350;direction:ltr;text-align:right;margin-top:6px">268,286</div>
<div class="h1" style="font-size:52px">مؤسسة خاصة نشطة بنهاية <span class="n">2025</span></div>
<div class="row" style="margin-top:28px">{ch}</div>
<div style="font:700 28px 'Cairo';color:#5a6f8c;margin-top:12px">والباقي مؤسسات صغرى تشكّل الأغلبية الكبرى</div>
<div style="margin-top:26px;background:linear-gradient(135deg,#0a2350,#1667c4);color:#fff;border-radius:30px;padding:26px 36px;display:flex;align-items:center;gap:26px;border:3px solid #e3a72f">
  <div style="width:76px;height:76px;flex:none;color:#f6c453">{ic("users",1.8)}</div>
  <div><div class="n" style="font-size:60px;color:#f6c453">1,824,477</div><div style="font:700 30px 'Cairo'">عاملاً في هذه المؤسسات</div></div></div>
<div style="margin-top:auto;font:800 32px 'Cairo';color:#1677d6">مؤسستك صغيرة أم متوسطة؟ أخبرنا في التعليقات 👇</div>
''', 'رقم وقصة', src="المصدر: بيانات المركز الوطني للإحصاء والمعلومات (الربع الرابع 2025) كما نشرتها صحيفة التأمل")

# ---------- P24 services for year-end (light)
srv = [("doc", "المحاسبة ومسك الدفاتر", "إقفال الدفاتر والمطابقات وسجل الأصول"),
       ("search", "التدقيق والتأكيد", "قوائم مالية مدققة وفق IFRS"),
       ("coin", "الضرائب والتقييمات الضريبية", "إقرار ضريبة الدخل والقيمة المضافة والاستعداد للفوترة الإلكترونية"),
       ("chart", "الاستشارات وخدمات الشركات", "موازنة 2027 وقرارات النمو"),
       ("users", "التوظيف والخدمات المؤسسية", "فريق مؤهل يدعم إدارتك المالية")]
sh = "".join(f'''<div style="display:flex;gap:24px;align-items:center;padding:10px 0;{'' if i==4 else 'border-bottom:2px dashed #dbe6f3;'}">
<div class="n" style="font-size:40px;color:#e3a72f;width:60px">0{i+1}</div><div style="width:64px;height:64px;flex:none;border-radius:20px;background:#1677d61a;display:flex;align-items:center;justify-content:center"><div style="width:40px;height:40px">{ic(a)}</div></div>
<div><div style="font:800 35px 'Cairo'">{b}</div><div style="font:600 26px 'Cairo';color:#5a6f8c">{c}</div></div></div>''' for i, (a, b, c) in enumerate(srv))
P["p24_services"] = shell(f'''
<div class="h1" style="font-size:62px">من إقفال <span class="n">2026</span><br>إلى <span class="hl">بداية أقوى في <span class="n">2027</span></span></div>
<div class="card" style="margin-top:16px;padding:2px 40px">{sh}</div>
<div style="margin-top:16px;background:linear-gradient(90deg,#0a2350,#124a9c);border-radius:30px;padding:16px 36px;color:#fff;display:flex;justify-content:space-between;align-items:center;border:3px solid #e3a72f">
  <div style="font:800 30px/1.5 'Cairo'">نمر العالمية<br><span style="color:#f6c453;font-size:26px">منذ <span class="n">2011</span> · <span class="n">10</span> فروع في عُمان</span></div>
  <div style="font:800 30px 'Cairo'">احجز موعدك ←</div></div>
''', 'خدماتنا')

os.makedirs("/home/claude/w2/html", exist_ok=True)
for k, v in P.items():
    open(f"/home/claude/w2/html/{k}.html", "w").write(v)
print(" ".join(f"/home/claude/w2/html/{k}.html" for k in P))
