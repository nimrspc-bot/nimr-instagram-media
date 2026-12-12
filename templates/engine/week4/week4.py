# Week 4 (13–19 Dec 2026): posts + stories content, captions and HTML overlays over realistic 3D backgrounds.
import json, sys
sys.path.insert(0, '/home/claude/w4')
from common import FONT, A

SIG = "نمر العالمية .. معك في كل خطوة · للتواصل: 91474750"
BASE = "#نمر_العالمية #عمان #مسقط"
TAX = "#ضرائب_عمان #ضريبة_القيمة_المضافة #VAT_Oman"
EDU = "#محاسبة #محاسبة_مالية #طلاب_المحاسبة #Accounting"
SRV = "#تدقيق_حسابات #ريادة_الأعمال #شركات_عمان"
YE = "#إقفال_السنة #نهاية_السنة_المالية"
S_VAT = "https://taxsummaries.pwc.com/oman/corporate/other-taxes"
S_LAW = "https://www.pwc.com/m1/en/tax/documents/2020/oman-vat-law-published-in-official-gazette-updated.pdf"
S_206 = "https://qanoon.om/p/2026/ta20260206/"
S_BUD = "https://omanobserver.om/article/1199497/business/economy/oman-records-ro-90-million-budget-surplus-gas-revenues-surge-61"
S_IFRS9 = "https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/"

def li(items): return ''.join(f'<li>{x}</li>' for x in items)

POSTS = [
 dict(id="p33_vat_threshold", day="2026-12-13", time="13:00", scene="calc", src=[S_VAT, S_LAW],
  title="رقم اليوم: 38,500 ر.ع. – حد التسجيل الإلزامي في ضريبة القيمة المضافة",
  tag=("رقم اليوم", "gold"), h1='مبيعاتك تجاوزت<br><em><span class="n">38,500</span> ر.ع.</em>؟',
  sub="خلال 12 شهراً؟ التسجيل في ضريبة القيمة المضافة <b>إلزامي</b>",
  panel=li(['التسجيل الإلزامي: توريدات سنوية تتجاوز <b><span class="n">38,500</span> ر.ع.</b>', 'التسجيل الاختياري: من <b><span class="n">19,250</span> ر.ع.</b>', 'العبرة بآخر 12 شهراً أو المتوقع خلال الأشهر القادمة']),
  cta="تحقق من منشأتك", pos="bottom",
  cap=f"""مبيعات منشأتك تجاوزت 38,500 ر.ع. خلال آخر 12 شهراً؟ 🧮

هذا هو حد التسجيل الإلزامي في ضريبة القيمة المضافة في سلطنة عُمان:
• إلزامي: إذا تجاوزت توريداتك السنوية 38,500 ر.ع. أو يُتوقع أن تتجاوزها.
• اختياري: إذا تجاوزت توريداتك أو مصروفاتك 19,250 ر.ع.

التأخر في التسجيل بعد تجاوز الحد قد يعرّضك لغرامات، ولضريبة تتحملها من جيبك عن فترة لم تحصّلها من عملائك.

📞 تحقق من وضع منشأتك مع نمر العالمية: 91474750

{SIG}
{BASE} {TAX}"""),
 dict(id="p34_audit_files", day="2026-12-13", time="17:30", scene="folders", src=[],
  title="نصيحة: 5 ملفات يطلبها المدقق في أول يوم",
  tag=("نصيحة المدقق", "blue"), h1='5 ملفات يطلبها المدقق<br><em>في أول يوم</em>',
  sub="جهّزها قبل 31 ديسمبر.. ووفّر أسابيع من المراسلات",
  panel=li(['كشوف البنوك ومطابقاتها كما في 31 ديسمبر', 'سجل الأصول الثابتة والإهلاك', 'أعمار الذمم المدينة والدائنة', 'محضر جرد المخزون', 'العقود المهمة والإقرارات الضريبية']),
  cta="احجز موعدك مبكراً", pos="bottom", ol=True,
  cap=f"""5 ملفات يطلبها المدقق في أول يوم 📂

جهّزها قبل 31 ديسمبر وستختصر التدقيق كثيراً:
01 كشوف البنوك ومطابقاتها كما في آخر يوم من السنة
02 سجل الأصول الثابتة مع حساب الإهلاك
03 أعمار الذمم المدينة والدائنة
04 محضر جرد المخزون موقّعاً
05 العقود المهمة والإقرارات الضريبية المقدَّمة

كلما كانت ملفاتك جاهزة، كان التدقيق أسرع وأقل تكلفة على وقتك.

📞 احجز موعد التدقيق مبكراً قبل ازدحام الموسم: 91474750
🔖 احفظ المنشور وأرسله لمحاسب منشأتك.

{SIG}
{BASE} {SRV} {YE}"""),
 dict(id="p35_term04_1", day="2026-12-14", time="13:00", scene="overdue", src=[S_IFRS9],
  title="المصطلح 04 – 1/2: مخصص الخسائر الائتمانية (الديون المشكوك في تحصيلها)",
  tag=("مصطلح الأسبوع 04 · 1/2", "gold"), h1='فاتورة عمرها<br><em>420 يوماً</em>.. هل ستُحصَّل؟',
  sub="هنا يأتي دور <b>مخصص الخسائر الائتمانية</b>",
  panel='<p class="def"><b>المخصص:</b> مبلغ تقدّره المنشأة للجزء الذي يُتوقع ألا يُحصَّل من ديون العملاء، ويُخصم من الذمم المدينة في الميزانية.</p><p class="en">Allowance for <b>Expected Credit Losses</b> · IFRS 9</p>',
  cta="التتمة 5:30 مساءً", pos="bottom", nophone=True,
  cap=f"""عندك فواتير لعملاء تجاوزت السنة ولم تُحصَّل؟ 🧾

مصطلح الأسبوع 04: مخصص الخسائر الائتمانية (ويُعرف أيضاً بمخصص الديون المشكوك في تحصيلها).
هو مبلغ تقدّره المنشأة للجزء من ديون العملاء الذي يُتوقع ألا يُحصَّل، فيُسجَّل مصروفاً في قائمة الدخل، ويُطرح من الذمم المدينة في الميزانية.

ومعيار IFRS 9 يطلب تقدير الخسائر الائتمانية المتوقعة، لا انتظار وقوع الخسارة فعلاً.

📌 التتمة اليوم 5:30 مساءً: مثال بالأرقام والقيد.

{SIG}
{BASE} #مصطلح_الأسبوع {EDU}"""),
 dict(id="p36_term04_2", day="2026-12-14", time="17:30", scene="aging", src=[S_IFRS9],
  title="المصطلح 04 – 2/2: جدول أعمار الذمم والقيد",
  tag=("مصطلح الأسبوع 04 · 2/2", "gold"), h1='كيف تحسب المخصص؟<br><em>جدول الأعمار</em>',
  sub="كلما طال عمر الدين.. ارتفعت نسبة المخصص",
  panel='', cta="نراجع ذممك معك", pos="top", note="الأرقام والنسب في المثال توضيحية؛ كل منشأة تقدّر نسبها من خبرتها وتوقعاتها",
  cap=f"""كيف يُحسب مخصص الخسائر الائتمانية؟ 📊

الطريقة العملية الشائعة: جدول أعمار الذمم.
تقسّم أرصدة العملاء حسب عمرها، وتطبّق على كل فئة نسبة خسارة متوقعة. مثال توضيحي:
• حتى 90 يوماً: 10,000 × 1% = 100
• من 91 إلى 180: 4,000 × 10% = 400
• من 181 إلى 365: 2,000 × 30% = 600
• أكثر من سنة: 1,000 × 80% = 800
الإجمالي: 1,900 ر.ع.

القيد: من ح/ مصروف الخسائر الائتمانية 1,900 إلى ح/ مخصص الخسائر الائتمانية 1,900

⚠️ النسب هنا للتوضيح فقط؛ كل منشأة تقدّر نسبها من تاريخ تحصيلها وتوقعاتها.

🔖 احفظ المنشور قبل إقفال السنة.

{SIG}
{BASE} #مصطلح_الأسبوع {EDU}"""),
 dict(id="p37_vat_return", day="2026-12-15", time="13:00", scene="vatreturn", src=[S_VAT],
  title="تذكير نظامي: إقرار ضريبة القيمة المضافة خلال 30 يوماً من نهاية الفترة",
  tag=("تذكير نظامي", "red"), h1='فترتك الضريبية تنتهي<br><em>31 ديسمبر</em>؟',
  sub="أمامك <b>30 يوماً</b> فقط للإقرار والسداد",
  panel=li(['الإقرار ربع سنوي ويُقدَّم ويُسدَّد خلال <b><span class="n">30</span> يوماً</b> من نهاية الفترة', 'إذا وافق آخر يوم عطلة: يُرحَّل إلى أول يوم عمل', 'ابدأ الآن: طابق المبيعات والمشتريات والفواتير']),
  cta="نجهّز إقرارك معك", pos="bottom",
  cap=f"""فترتك الضريبية تنتهي في 31 ديسمبر؟ ⏳

تذكير بموعد إقرار ضريبة القيمة المضافة في عُمان:
• الإقرار ربع سنوي، ويُقدَّم وتُسدَّد الضريبة خلال 30 يوماً من نهاية الفترة الضريبية.
• إذا وافق آخر يوم عطلة نهاية أسبوع أو عطلة رسمية، يُرحَّل الموعد إلى أول يوم عمل.

ابدأ من الآن ولا تنتظر يناير:
✔️ طابق فواتير المبيعات مع الدفاتر
✔️ تأكد من فواتير المشتريات التي ستخصم ضريبتها
✔️ راجع التصنيف: 5% أم صفر أم معفى

📞 نجهّز إقرارك ونراجعه معك: 91474750

{SIG}
{BASE} {TAX}"""),
 dict(id="p38_input_vat", day="2026-12-15", time="17:30", scene="taxinv", src=[S_LAW],
  title="خطأ شائع وتصحيحه: خصم ضريبة المدخلات بإيصال عادي",
  tag=("خطأ شائع وتصحيحه", "red"), h1='خصمت ضريبة مشترياتك<br>بـ<em>إيصال عادي</em>؟',
  sub="قد تُرفض عند المراجعة.. وتدفعها مرتين",
  panel='<div class="xv"><div class="x"><b>❌ الخطأ</b>خصم ضريبة المدخلات بإيصال استلام أو فاتورة ناقصة البيانات</div><div class="v"><b>✅ التصحيح</b>اطلب فاتورة ضريبية صحيحة من المورد، واحتفظ بسجلاتك 10 سنوات</div></div>',
  cta="راجع فواتيرك معنا", pos="bottom",
  cap=f"""دفعت ضريبة على مشترياتك.. وخصمتها في إقرارك بإيصال عادي؟ 🧾

❌ الخطأ: خصم ضريبة المدخلات استناداً إلى إيصال استلام أو فاتورة لا تحمل بيانات الفاتورة الضريبية.
✅ التصحيح: قانون ضريبة القيمة المضافة يربط خصم ضريبة المدخلات بوجود فاتورة ضريبية صحيحة. اطلبها من المورد المسجّل عند كل شراء، وراجع بياناتها قبل الدفع.

💡 احتفظ بسجلاتك وفواتيرك 10 سنوات (15 سنة للأنشطة العقارية).

💬 هل تطلب الفاتورة الضريبية من كل مورد؟

📞 نراجع فواتير مشترياتك قبل الإقرار: 91474750

{SIG}
{BASE} {TAX} #خطأ_شائع"""),
 dict(id="p39_budget", day="2026-12-16", time="13:00", scene="budget", src=[S_BUD],
  title="رقم الأسبوع: فائض 90 مليون ر.ع. في الميزانية حتى سبتمبر 2026",
  tag=("رقم الأسبوع", "gold"), h1='فائض <em><span class="n">90</span> مليون ر.ع.</em><br>في ميزانية عُمان',
  sub="يناير – سبتمبر 2026 · بيانات وزارة المالية",
  panel='<div class="stats"><div><b class="n">9.828</b><span>مليار ر.ع. إيرادات<br><i>+16%</i></span></div><div><b class="n">9.738</b><span>مليار ر.ع. إنفاق<br><i>+9%</i></span></div><div><b class="n">+61%</b><span>صافي إيرادات<br>الغاز</span></div></div>',
  cta="اعرف أرقام منشأتك", pos="bottom", srcline="المصدر: وزارة المالية، كما نشرته صحيفة عُمان أوبزرفر (11 نوفمبر 2026)",
  cap=f"""رقم الأسبوع: فائض 90 مليون ر.ع. 📊

بحسب بيانات وزارة المالية للأشهر التسعة الأولى من 2026:
• الإيرادات العامة: 9.828 مليار ر.ع. (+16%)
• الإنفاق العام: 9.738 مليار ر.ع. (+9%)
• صافي إيرادات الغاز: +61%
• مقارنة بعجز 433 مليون ر.ع. في الفترة نفسها من 2025

الدولة تتابع أرقامها شهراً بشهر.. فهل تعرف أرقام منشأتك بهذه الدقة؟

📞 قوائم مالية شهرية واضحة مع نمر العالمية: 91474750

{SIG}
{BASE} #اقتصاد_عمان #رقم_الأسبوع"""),
 dict(id="p40_question", day="2026-12-16", time="17:30", scene="messy", src=[],
  title="سؤال للمتابعين: ما الذي يؤخر إقفال حساباتك؟",
  tag=("سؤالك اليوم", "blue"), h1='15 يوماً على نهاية السنة..<br><em>ما الذي يؤخر إقفالك؟</em>',
  sub="اختر حرفاً واكتبه في التعليقات 👇",
  panel='<div class="abcd"><div><b>أ</b>مطابقات البنك</div><div><b>ب</b>فواتير ناقصة</div><div><b>ج</b>جرد المخزون</div><div><b>د</b>تحصيل الديون</div></div>',
  cta="شاركنا إجابتك", pos="bottom",
  cap=f"""15 يوماً فقط على نهاية 2026 ⏳ ما الذي يؤخر إقفال حساباتك؟

أ) مطابقات البنك
ب) فواتير ناقصة أو ضائعة
ج) جرد المخزون
د) تحصيل الديون من العملاء

👇 اكتب الحرف في التعليقات، وسنشارك نصيحة عملية لأكثر إجابة تكراراً.

📞 وإذا أردت من يساعدك في الإقفال: 91474750

{SIG}
{BASE} {YE}"""),
 dict(id="p41_excise_tobacco", day="2026-12-17", time="13:00", scene="excise", src=[S_206],
  title="تحديث ضريبي: السعر المعياري للتبغ – قرار 206/2026",
  tag=("تحديث ضريبي", "red"), h1='تبيع التبغ في محلك؟<br><em>حدٌّ أدنى للسعر المعياري</em>',
  sub="قرار جهاز الضرائب <span class=\"n\">206/2026</span> · الضريبة الانتقائية",
  panel=li(['علبة <span class="n">20</span> سيجارة: لا يقل السعر المعياري عن <b><span class="n">1.000</span> ر.ع.</b>', 'كل <span class="n">250</span> غراماً من الشيشة أو التبغ الجاهز: لا يقل عن <b><span class="n">2.500</span> ر.ع.</b>', 'يُعمل به من <b>1 أكتوبر 2026</b> · ويُحسب الباقي بالتناسب']),
  cta="راجع التزاماتك معنا", pos="bottom",
  cap=f"""تبيع منتجات التبغ في محلك أو تستوردها؟ 📢

أصدر جهاز الضرائب القرار رقم 206/2026 بتحديد السعر المعياري للتبغ ومنتجاته لأغراض الضريبة الانتقائية، ويُعمل به من 1 أكتوبر 2026:
• علبة السجائر (20 سيجارة): لا يقل السعر المعياري عن 1 ر.ع.
• الشيشة والتبغ الجاهز للاستخدام وما يماثلها: لا يقل عن 2.500 ر.ع. لكل 250 غراماً.
• ويُحسب الحد الأدنى لبقية المنتجات بالنسبة والتناسب.

والضريبة الانتقائية على التبغ ومشتقاته 100%، فأي خطأ في السعر المعياري ينعكس مباشرة على الضريبة المستحقة.

📞 راجع التزاماتك الانتقائية مع نمر العالمية: 91474750

{SIG}
{BASE} #الضريبة_الانتقائية #ضرائب_عمان"""),
 dict(id="p42_tax_service", day="2026-12-17", time="17:30", scene="service", src=[],
  title="خدماتنا: الضرائب والتقييمات الضريبية",
  tag=("خدماتنا", "blue"), h1='إقرارك الضريبي القادم..<br><em>من يراجعه قبل الجهاز؟</em>',
  sub="خدمة <b>الضرائب والتقييمات الضريبية</b> في نمر العالمية",
  panel=li(['ضريبة القيمة المضافة', 'ضريبة الدخل على الشركات', 'الضريبة الانتقائية', 'المتابعة مع جهاز الضرائب']),
  cta="اتصل الآن", pos="bottom", grid=True,
  cap=f"""إقرارك الضريبي القادم.. من يراجعه قبل أن يراجعه جهاز الضرائب؟ 🔍

في نمر العالمية نقدّم خدمة «الضرائب والتقييمات الضريبية» لمساعدتك في التزاماتك:
• ضريبة القيمة المضافة
• ضريبة الدخل على الشركات
• الضريبة الانتقائية
• المتابعة مع جهاز الضرائب

ومعها: المحاسبة ومسك الدفاتر، والتدقيق والتأكيد، والاستشارات وخدمات الشركات، والتوظيف والخدمات المؤسسية.

📞 اتصل الآن: 91474750
منذ 2011 · 10 فروع في سلطنة عُمان

{SIG}
{BASE} {TAX} {SRV}"""),
 dict(id="p43_buraimi", day="2026-12-18", time="17:30", scene="branch", src=[],
  title="فروعنا: فرع البريمي",
  tag=("فروعنا", "blue"), h1='في البريمي؟<br><em>فرعنا قريب منك</em>',
  sub="نمر العالمية · فرع البريمي",
  panel='<p class="addr">📍 مكتب رقم 1، الطابق الأول، مبنى مخبز الإقرام<br>قرب محطة شل، صَرة، البريمي</p><p class="tel">هاتف الفرع: <span class="n">+968 7814 1221</span></p>',
  cta="للمواعيد", pos="bottom",
  cap=f"""في البريمي؟ فرعنا قريب منك 📍

نمر العالمية – فرع البريمي
مكتب رقم 1، الطابق الأول، مبنى مخبز الإقرام، قرب محطة شل، صَرة، البريمي.
هاتف الفرع: 78141221

خدماتنا: المحاسبة ومسك الدفاتر · التدقيق والتأكيد · الضرائب والتقييمات الضريبية · الاستشارات وخدمات الشركات · التوظيف والخدمات المؤسسية.

📞 للمواعيد: 91474750
10 فروع في سلطنة عُمان، والمكتب الرئيسي في غلا.

{SIG}
{BASE} #البريمي {SRV}"""),
 dict(id="p44_company", day="2026-12-19", time="17:30", scene="company", src=[],
  title="رقم عن الشركة: 15 عاماً وأكثر من 5,000 عميل نشط",
  tag=("نمر العالمية بالأرقام", "gold"), h1='منذ <em><span class="n">2011</span></em><br>نبني الثقة رقماً بعد رقم',
  sub="",
  panel='<div class="stats four"><div><b class="n">2011</b><span>سنة التأسيس</span></div><div><b class="n">+5,000</b><span>عميل نشط</span></div><div><b class="n">10</b><span>فروع في عُمان</span></div><div><b class="n">6</b><span>دول</span></div></div>',
  cta="انضم إلى عملائنا", pos="top",
  cap=f"""منذ 2011.. نبني الثقة رقماً بعد رقم 🤝

• أكثر من 5,000 عميل نشط
• 10 فروع في سلطنة عُمان، والمكتب الرئيسي في غلا
• حضور في 6 دول في الخليج والهند

شكراً لكل عميل وضع أرقامه بين أيدينا. ومع اقتراب 2027، نحن جاهزون لنبدأ معك سنة أوضح وأقوى.

📞 91474750

{SIG}
{BASE} {SRV}"""),
]

# ---------------------------------------------------------------- post overlay
POST_CSS = FONT + f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Cairo;color:#fff;background:#000}}
.n{{font-family:Mont;font-weight:800;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,18,44,.94) 0,rgba(6,18,44,.82) 330px,rgba(6,18,44,.15) 520px,rgba(6,18,44,0) 640px,rgba(6,18,44,.1) 760px,rgba(6,18,44,.9) 980px,rgba(6,18,44,.97) 1350px),radial-gradient(120% 80% at 50% 50%,transparent 60%,rgba(0,0,0,.35))}}
body.top #sh{{background:linear-gradient(180deg,rgba(6,18,44,.95) 0,rgba(6,18,44,.85) 380px,rgba(6,18,44,0) 560px,rgba(6,18,44,0) 1000px,rgba(6,18,44,.9) 1160px)}}
#grain{{position:absolute;inset:0;background:url(file:///home/claude/w4/grain.png);opacity:.06;mix-blend-mode:overlay}}
.head{{position:absolute;top:54px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}}
.logo{{height:84px}}
.tag{{font:900 34px Cairo;padding:6px 26px 12px;border-radius:14px;box-shadow:0 8px 24px rgba(0,0,0,.35)}}
.tag.gold{{background:#f6c453;color:#0a2350}}.tag.blue{{background:#1677d6;color:#fff}}.tag.red{{background:#d62b2b;color:#fff}}
h1{{position:absolute;top:175px;left:60px;right:60px;font:900 74px/1.25 Cairo;text-shadow:0 6px 24px rgba(0,0,0,.5)}}
h1 em{{font-style:normal;color:#f6c453}}
.sub{{position:absolute;top:378px;left:60px;right:60px;font:700 38px/1.45 Cairo;color:#dbe6f5}}
.sub b{{color:#fff}}
.panel{{position:absolute;left:60px;right:60px;bottom:182px;background:rgba(8,22,52,.72);backdrop-filter:blur(10px);border:2px solid rgba(255,255,255,.14);border-right:10px solid #f6c453;border-radius:28px;padding:24px 34px 26px}}
.panel ul,.panel ol{{list-style:none}}.panel li{{font:700 36px/1.45 Cairo;padding:6px 34px 6px 0;position:relative}}
.panel ul li:before{{content:"";position:absolute;right:0;top:26px;width:16px;height:16px;border-radius:50%;background:#f6c453}}
.panel ol{{counter-reset:k}}.panel ol li{{counter-increment:k}}.panel ol li{{padding-right:70px}}.panel ol li:before{{content:counter(k,decimal-leading-zero);position:absolute;right:0;top:12px;font:900 28px Mont;color:#0a2350;background:#f6c453;border-radius:10px;padding:2px 10px}}
.panel b{{color:#f6c453}}
.panel .def{{font:700 38px/1.5 Cairo}}.panel .en{{font:600 28px Mont;color:#9fb6d6;direction:ltr;text-align:left;margin-top:10px}}.panel .en b{{color:#f6c453}}
.grid ul{{display:grid;grid-template-columns:1fr 1fr;gap:4px 24px}}
.xv{{display:flex;flex-direction:column;gap:14px}}.xv div{{font:700 35px/1.45 Cairo;border-radius:18px;padding:12px 20px}}.xv b{{display:block;font:900 36px Cairo;color:#fff}}
.xv .x{{background:rgba(214,43,43,.25)}}.xv .v{{background:rgba(31,157,85,.3)}}
.stats{{display:flex;gap:18px}}.stats div{{flex:1;text-align:center}}.stats b{{display:block;font:900 64px Mont;color:#f6c453}}.stats span{{display:block;font:700 30px/1.35 Cairo;color:#e6eefa}}.stats i{{font-style:normal;font-family:Mont;font-weight:800;color:#5fd38d}}
.stats.four b{{font-size:56px}}
.abcd{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}.abcd div{{background:rgba(255,255,255,.95);color:#0a2350;border-radius:18px;font:800 38px Cairo;padding:10px 18px;display:flex;gap:16px;align-items:center}}.abcd b{{color:#fff!important;background:#1677d6;border-radius:12px;width:56px;height:56px;display:flex;align-items:center;justify-content:center;font:900 34px Cairo}}
.addr{{font:700 36px/1.55 Cairo}}.tel{{font:700 32px Cairo;color:#cfe0f7;margin-top:8px}}.tel .n{{color:#f6c453}}
.note{{position:absolute;left:60px;right:60px;bottom:150px;font:600 22px Cairo;color:#9fb6d6;text-align:center}}
.src{{position:absolute;left:60px;right:60px;bottom:150px;font:600 22px Cairo;color:#9fb6d6;text-align:right}}
.cta{{position:absolute;left:60px;right:60px;bottom:52px;display:flex;align-items:center;justify-content:space-between;gap:20px}}
.btn{{display:flex;align-items:center;gap:16px;background:#f6c453;color:#0a2350;border-radius:60px;padding:10px 30px 14px 22px;font:900 32px Cairo;white-space:nowrap;box-shadow:0 10px 30px rgba(246,196,83,.35)}}
.btn .ph{{display:flex;align-items:center;gap:10px;background:#0a2350;color:#fff;border-radius:40px;padding:6px 22px 8px;font:900 40px Mont}}
.btn .ph svg{{width:34px;height:34px;color:#f6c453}}
.slogan{{white-space:nowrap;font:700 26px Cairo;color:#cfe0f7;display:flex;align-items:center;gap:12px}}
.flag{{display:inline-flex;flex-direction:column;width:12px;height:30px;border-radius:3px;overflow:hidden}}.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
body.top .panel{{top:440px;bottom:auto}}
'''
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'
FLAG = '<span class="flag"><i></i><i></i><i></i></span>'

def post_html(p):
    body_cls = 'top' if p['pos'] == 'top' else ''
    panel = p['panel']
    if panel.startswith('<li>'): panel = (f'<ol>{panel}</ol>' if p.get('ol') else f'<ul>{panel}</ul>')
    pcls = 'panel grid' if p.get('grid') else 'panel'
    extra = ''
    if p.get('note'): extra += f'<div class="note">{p["note"]}</div>'
    if p.get('srcline'): extra += f'<div class="src">{p["srcline"]}</div>'
    pan = f'<div class="{pcls}">{panel}</div>' if panel else ''
    if p['id'] == 'p44_company':  # numbers panel at the bottom over coins? keep at top area under headline
        pan = f'<div class="{pcls}" style="top:400px;bottom:auto">{panel}</div>'
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{POST_CSS}</style></head><body class="{body_cls}">
<img id="bg" src="file:///home/claude/w4/out/bg_{p['scene']}_p.jpg"><div id="sh"></div><div id="grain"></div>
<div class="head"><span class="tag {p['tag'][1]}">{p['tag'][0]}</span><img class="logo" src="file://{A}/logo_white.png"></div>
<h1>{p['h1']}</h1>{f'<div class="sub">{p["sub"]}</div>' if p['sub'] else ''}
{pan}{extra}
<div class="cta"><div class="btn">{p['cta']}<span class="ph">{PHONE}<span>91474750</span></span></div><div class="slogan">معك في كل خطوة {FLAG}</div></div>
<script>window.DONE=true</script></body></html>'''

if __name__ == '__main__':
    only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
    jobs = []
    for p in POSTS:
        if only and p['id'] not in only: continue
        f = f"/home/claude/w4/{p['id']}.html"; open(f, 'w').write(post_html(p))
        jobs.append(dict(html=f, out=f"/home/claude/w4/out/{p['id']}.jpg", w=1080, h=1350))
    json.dump(jobs, open('/home/claude/w4/jobs_posts.json', 'w'))
    print(len(jobs))
