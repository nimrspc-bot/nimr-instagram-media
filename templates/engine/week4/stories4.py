# Week 4 stories (1080x1920 full resolution) over realistic 3D backgrounds / reel frames.
import json, sys
sys.path.insert(0, '/home/claude/w4')
from common import FONT, A
from week4 import PHONE, FLAG

CSS = FONT + f'''
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Cairo;color:#fff;background:#000}}
.n{{font-family:Mont;font-weight:800;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
body.blur #bg{{filter:blur(14px) brightness(.7);transform:scale(1.08)}}
#sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,18,44,.92) 0,rgba(6,18,44,.75) 560px,rgba(6,18,44,.05) 860px,rgba(6,18,44,.05) 1150px,rgba(6,18,44,.9) 1450px,rgba(6,18,44,.97) 1920px)}}
body.blur #sh{{background:linear-gradient(180deg,rgba(6,18,44,.75),rgba(6,18,44,.88))}}
body.reel #sh{{background:linear-gradient(180deg,rgba(6,18,44,.2),rgba(6,18,44,.6))}}
#grain{{position:absolute;inset:0;background:url(file:///home/claude/w4/grain.png);opacity:.06;mix-blend-mode:overlay}}
.logo{{position:absolute;top:150px;left:0;right:0;text-align:center}}.logo img{{height:96px}}
.tag{{display:inline-block;font:900 42px Cairo;padding:6px 30px 14px;border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.35)}}
.gold{{background:#f6c453;color:#0a2350}}.blue{{background:#1677d6}}.red{{background:#d62b2b}}.green{{background:#1f9d55}}
.top{{position:absolute;top:300px;left:70px;right:70px;text-align:center}}
h1{{font:900 92px/1.22 Cairo;margin-top:26px;text-shadow:0 6px 24px rgba(0,0,0,.5)}}h1 em{{font-style:normal;color:#f6c453}}
.sub{{font:700 46px/1.45 Cairo;color:#dbe6f5;margin-top:18px}}.sub b{{color:#f6c453}}
.card{{position:absolute;left:70px;right:70px;top:820px;background:rgba(8,22,52,.78);border:2px solid rgba(255,255,255,.15);border-radius:34px;padding:34px 40px}}
.card.low{{top:auto;bottom:330px}}
.q{{font-size:76px;line-height:1.3}}.card.quiz{{top:auto;bottom:400px}}
.thumb{{position:absolute;top:170px;left:50%;margin-left:-290px;width:580px;height:1031px;border-radius:40px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6);border:6px solid rgba(255,255,255,.9)}}.thumb img{{width:100%;height:100%;object-fit:cover}}
.rt{{position:absolute;left:60px;right:60px;top:1250px;text-align:center}}.rt h1{{font-size:64px;margin-top:16px}}
body.reel #bg{{filter:blur(20px) brightness(.55);transform:scale(1.1)}}body.reel .play{{top:595px}}
.card li{{list-style:none;font:800 46px/1.4 Cairo;padding:10px 46px 10px 0;position:relative}}.card li:before{{content:"";position:absolute;right:0;top:36px;width:20px;height:20px;border-radius:50%;background:#f6c453}}
.card b{{color:#f6c453}}
.opts{{display:flex;flex-direction:column;gap:22px}}.opts div{{background:#fff;color:#0a2350;border-radius:24px;font:900 54px Cairo;padding:18px 30px;display:flex;gap:20px;align-items:center}}
.opts i{{font-style:normal;flex:none;background:#1677d6;color:#fff;border-radius:14px;width:70px;height:70px;display:flex;align-items:center;justify-content:center;font:900 40px Cairo}}
.ans{{margin-top:26px;text-align:center;font:800 40px Cairo;color:#cfe0f7}}.ans b{{color:#0a2350;background:#5fd38d;border-radius:14px;padding:2px 18px 8px}}
.big{{font:900 170px/1 Mont;color:#f6c453;margin:24px 0 6px}}
.foot{{position:absolute;left:70px;right:70px;bottom:150px;text-align:center}}
.btn{{display:inline-flex;align-items:center;gap:18px;background:#f6c453;color:#0a2350;border-radius:70px;padding:12px 36px 18px 24px;font:900 44px Cairo;box-shadow:0 10px 30px rgba(246,196,83,.35);white-space:nowrap}}
.btn .ph{{display:flex;align-items:center;gap:10px;background:#0a2350;color:#fff;border-radius:50px;padding:8px 26px 10px;font:900 50px Mont}}.btn .ph svg{{width:40px;height:40px;color:#f6c453}}
.slogan{{margin-top:22px;font:700 34px Cairo;color:#cfe0f7;display:flex;justify-content:center;align-items:center;gap:12px}}
.flag{{display:inline-flex;flex-direction:column;width:12px;height:32px;border-radius:3px;overflow:hidden}}.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
.chip{{display:inline-block;margin-top:30px;font:800 40px Cairo;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.3);border-radius:40px;padding:8px 34px 14px}}
.play{{position:absolute;top:880px;left:50%;margin-left:-90px;width:180px;height:180px;border-radius:50%;background:rgba(246,196,83,.92);box-shadow:0 0 0 18px rgba(246,196,83,.25)}}
.play:after{{content:"";position:absolute;left:68px;top:50px;border-left:64px solid #0a2350;border-top:40px solid transparent;border-bottom:40px solid transparent}}
'''

def S(sid, bg, body, mode='', foot='btn', cta='للتواصل'):
    f = ''
    if foot == 'btn': f = f'<div class="foot"><span class="btn">{cta}<span class="ph">{PHONE}<span>91474750</span></span></span><div class="slogan">نمر العالمية .. معك في كل خطوة {FLAG}</div></div>'
    elif foot == 'post': f = f'<div class="foot"><span class="chip">↓ المنشور الجديد على حسابنا</span><div class="slogan">نمر العالمية .. معك في كل خطوة {FLAG}</div></div>'
    elif foot == 'reel': f = f'<div class="foot"><span class="btn">شاهد الريلز الآن<span class="ph">▶</span></span><div class="slogan">نمر العالمية .. معك في كل خطوة {FLAG}</div></div>'
    src = bg if bg.startswith('/') else f'/home/claude/w4/out/bg_{bg}_s.jpg'
    html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{mode}">
<img id="bg" src="file://{src}"><div id="sh"></div><div id="grain"></div>
{"" if mode=="reel" else f'<div class="logo"><img src="file://{A}/logo_white.png"></div>'}{body}{f}<script>window.DONE=true</script></body></html>'''
    return sid, html

def top(tag, cls, h1, sub=''): return f'<div class="top"><span class="tag {cls}">{tag}</span><h1>{h1}</h1>{f"<div class=sub>{sub}</div>" if sub else ""}</div>'
def ul(items, low=False): return f'<div class="card{" low" if low else ""}"><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>'
def reel(img, tag, cls, h1): return f'<div class="thumb"><img src="file://{img}"></div><div class="play"></div><div class="rt"><span class="tag {cls}">{tag}</span><h1>{h1}</h1></div>'
def quiz(q, opts, ans): return top('سؤال سريع', 'blue', f'<span class="q">{q}</span>') + f'<div class="card quiz"><div class="opts">{"".join(f"<div><i>{k}</i>{v}</div>" for k, v in opts)}</div><div class="ans">{"" if ans.startswith("أرسل") else "الإجابة: "}<b>{ans}</b></div></div>'

R9 = '/home/claude/w4/out/st_r09.jpg'; R10 = '/home/claude/w4/out/st_r10.jpg'; R11 = '/home/claude/w4/out/st_r11.jpg'
STORIES = [
 S('s13_1', 'calc', top('رقم اليوم', 'gold', 'مبيعاتك تجاوزت<br><em><span class="n">38,500</span> ر.ع.</em>؟', 'التسجيل في ضريبة القيمة المضافة <b>إلزامي</b>'), foot='post'),
 S('s13_2', 'calc', quiz('هل يمكنك التسجيل في الضريبة<br>قبل بلوغ الحد الإلزامي؟', [('أ', 'لا، ممنوع'), ('ب', 'نعم، اختيارياً')], 'ب · من <span class="n">19,250</span> ر.ع.'), mode='blur'),
 S('s13_3', R9, reel(R9, 'ريلز جديد', 'gold', 'تحدّي نمر: <em>5% أم صفر أم معفى؟</em>'), mode='reel', foot='reel'),
 S('s13_4', 'folders', top('نصيحة المدقق', 'blue', '5 ملفات جهّزها<br><em>قبل 31 ديسمبر</em>') + ul(['كشوف البنوك ومطابقاتها', 'سجل الأصول الثابتة', 'أعمار الذمم المدينة والدائنة', 'محضر جرد المخزون', 'العقود والإقرارات الضريبية'], low=True), cta='احجز موعدك'),
 S('s14_1', 'overdue', top('مصطلح الأسبوع 04', 'gold', 'مخصص<br><em>الخسائر الائتمانية</em>', 'الجزء المتوقع ألا يُحصَّل من ديون العملاء'), foot='post'),
 S('s14_2', 'overdue', quiz('عميل لم يسدّد منذ 18 شهراً..<br>ماذا تفعل في دفاترك؟', [('أ', 'أتركه كما هو'), ('ب', 'أقدّر مخصصاً له')], 'ب · وفق سياسة المنشأة'), mode='blur'),
 S('s14_3', 'aging', top('المثال بالأرقام', 'gold', 'كلما طال عمر الدين<br><em>ارتفع المخصص</em>'), foot='post'),
 S('s14_4', 'folders', top('قبل 31 ديسمبر', 'red', 'راجع ذممك المدينة<br><em>مع نمر العالمية</em>', 'أعمار الديون · المخصصات · المصادقات'), mode='blur', cta='اتصل الآن'),
 S('s15_1', 'vatreturn', top('تذكير نظامي', 'red', 'إقرار القيمة المضافة<br>خلال <em><span class="n">30</span> يوماً</em>', 'من نهاية فترتك الضريبية'), foot='post'),
 S('s15_2', 'taxinv', top('خطأ شائع', 'red', 'الإيصال العادي<br><em>≠ فاتورة ضريبية</em>', 'خصم ضريبة المدخلات يحتاج فاتورة ضريبية صحيحة'), cta='راجع فواتيرك'),
 S('s15_3', R10, reel(R10, 'ريلز جديد', 'red', 'ديون عمرها سنة.. <em>ما زالت في أرباحك؟</em>'), mode='reel', foot='reel'),
 S('s15_4', 'messy', top('العدّ التنازلي', 'gold', '<span class="big n">16</span><br>يوماً على نهاية 2026') + ul(['جرد المخزون', 'المطابقات البنكية', 'مخصصات الديون', 'فواتير ديسمبر كاملة'], low=True), cta='نساعدك في الإقفال'),
 S('s16_1', 'budget', top('رقم الأسبوع', 'gold', 'فائض <em><span class="n">90</span> مليون ر.ع.</em>', 'في ميزانية عُمان حتى سبتمبر 2026'), foot='post'),
 S('s16_2', 'messy', quiz('ما الذي يؤخر<br>إقفال حساباتك؟', [('أ', 'مطابقات البنك'), ('ب', 'فواتير ناقصة'), ('ج', 'جرد المخزون'), ('د', 'تحصيل الديون')], 'أرسل الحرف في الرسائل'), mode='blur'),
 S('s16_3', 'taxinv', top('نصيحة اليوم', 'blue', 'احتفظ بفواتيرك وسجلاتك<br><em><span class="n">10</span> سنوات</em>', 'و<span class="n">15</span> سنة للأنشطة العقارية · حسب قانون ضريبة القيمة المضافة'), mode='blur', cta='للاستفسار'),
 S('s16_4', 'service', top('خدماتنا', 'blue', 'كل ما تحتاجه منشأتك<br><em>في مكان واحد</em>') + ul(['المحاسبة ومسك الدفاتر', 'التدقيق والتأكيد', 'الضرائب والتقييمات الضريبية', 'الاستشارات وخدمات الشركات', 'التوظيف والخدمات المؤسسية'], low=True), cta='اتصل الآن'),
 S('s17_1', 'excise', top('تحديث ضريبي', 'red', 'التبغ: حدٌّ أدنى<br><em>للسعر المعياري</em>', 'قرار جهاز الضرائب <span class="n">206/2026</span>'), foot='post'),
 S('s17_2', 'excise', quiz('كم الضريبة الانتقائية<br>على التبغ ومشتقاته؟', [('أ', '<span class="n">50%</span>'), ('ب', '<span class="n">100%</span>')], 'ب · <span class="n">100%</span>'), mode='blur'),
 S('s17_3', R11, reel(R11, 'ريلز جديد', 'gold', 'كم فاتورة <em>ضاعت منك</em> هذا العام؟'), mode='reel', foot='reel'),
 S('s17_4', 'service', top('الضرائب والتقييمات الضريبية', 'blue', 'إقرارك القادم..<br><em>نراجعه معك</em>', 'القيمة المضافة · ضريبة الدخل · الانتقائية'), cta='اتصل الآن'),
 S('s18_1', 'branch', top('فروعنا', 'blue', 'فرع <em>البريمي</em>', 'مبنى مخبز الإقرام · قرب محطة شل · صَرة'), foot='post'),
 S('s18_2', R9, quiz('سبيكة ذهب استثماري..<br>ما نسبة ضريبتها؟', [('أ', '<span class="n">5%</span>'), ('ب', 'صفر'), ('ج', 'معفاة')], 'ب · نسبة صفرية'), mode='blur'),
 S('s18_3', 'branch', top('10 فروع في عُمان', 'gold', 'الأقرب إليك؟') + ul(['غلا (المكتب الرئيسي) · روي · الموالح', 'بركاء · صحار · البريمي', 'نزوى · عبري', 'صور · صلالة'], low=True), mode='blur', cta='للمواعيد'),
 S('s18_4', 'calc', top('تواصل معنا', 'gold', 'سؤال عن الضريبة<br>أو الحسابات؟', 'اتصل بنا ونرتّب موعدك في أقرب فرع'), mode='blur', cta='اتصل الآن'),
 S('s19_1', 'company', top('نمر العالمية بالأرقام', 'gold', 'منذ <em><span class="n">2011</span></em>', '+5,000 عميل نشط · 10 فروع · 6 دول'), foot='post'),
 S('s19_2', 'messy', top('ملخص الأسبوع', 'blue', 'ماذا تعلّمنا<br><em>هذا الأسبوع؟</em>') + ul(['حد التسجيل الإلزامي: <b><span class="n">38,500</span> ر.ع.</b>', 'الإقرار خلال <b><span class="n">30</span> يوماً</b> من نهاية الفترة', 'المخصص للديون المتعثرة', 'لا خصم بلا فاتورة ضريبية'], low=True), mode='blur', cta='احفظ واتصل'),
 S('s19_3', 'folders', top('الأسبوع القادم', 'gold', 'آخر أسبوع في 2026<br><em>نستعد معاً للإقفال</em>', 'تابعنا وفعّل التنبيهات'), cta='للاستفسار'),
 S('s19_4', 'company', top('تواصل معنا', 'gold', 'ابدأ 2027<br><em>بأرقام واضحة</em>'), mode='blur', cta='اتصل الآن'),
]
SLOT = {'1': '13:30', '2': '13:30', '3': '21:30', '4': '21:30'}
HIGHLIGHT = {'s13_1': 'ضرائب', 's14_1': 'مصطلحات', 's14_3': 'مصطلحات', 's14_4': 'تواصل معنا', 's15_1': 'ضرائب', 's16_4': 'خدماتنا', 's17_1': 'ضرائب', 's17_4': 'خدماتنا', 's18_1': 'فروعنا', 's18_3': 'فروعنا', 's19_4': 'تواصل معنا'}

if __name__ == '__main__':
    only = sys.argv[1].split(',') if len(sys.argv) > 1 else None
    jobs = []
    for sid, html in STORIES:
        if only and sid not in only: continue
        f = f'/home/claude/w4/{sid}.html'; open(f, 'w').write(html)
        jobs.append(dict(html=f, out=f'/home/claude/w4/out/{sid}.jpg', w=1080, h=1920))
    json.dump(jobs, open('/home/claude/w4/jobs_st.json', 'w')); print(len(jobs))
