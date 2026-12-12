# Build the week-4 review page (single self-contained HTML with embedded downscaled images).
import base64, io, sys, html, json
sys.path.insert(0, '/home/claude/w4')
from PIL import Image
from week4 import POSTS
from stories4 import STORIES, SLOT, HIGHLIGHT
from manifest4 import REELS
COMMIT = sys.argv[1]
OUT = '/home/claude/w4/out/'
CDN = f'https://cdn.jsdelivr.net/gh/nimrspc-bot/nimr-instagram-media@{COMMIT}/2026-12/week4/'
RAW = 'https://raw.githubusercontent.com/nimrspc-bot/nimr-instagram-media/main/2026-12/week4/'
def uri(path, w):
    im = Image.open(path).convert('RGB'); h = round(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=78); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
DAYS = [('2026-12-13', 'الأحد 13 ديسمبر'), ('2026-12-14', 'الاثنين 14 ديسمبر'), ('2026-12-15', 'الثلاثاء 15 ديسمبر'), ('2026-12-16', 'الأربعاء 16 ديسمبر'),
        ('2026-12-17', 'الخميس 17 ديسمبر'), ('2026-12-18', 'الجمعة 18 ديسمبر'), ('2026-12-19', 'السبت 19 ديسمبر')]
RINFO = {'R09': ('تحدّي نمر: 5% أم صفر أم معفى؟', 'صينية فضة عُمانية منقوشة (نقوش الفضة) على قماش عُماني', 'تحدّي'),
         'R10': ('ديون عمرها سنة.. ما زالت في أرباحك؟', 'المندوس العُماني بمساميره النحاسية على حصير سعف', 'خطأ شائع'),
         'R11': ('كم فاتورة ضاعت منك هذا العام؟ (إبهار)', 'كثبان رمال الشرقية وقت الغروب', 'إبهار: مئات الفواتير تتحول رسماً بيانياً')}
e = html.escape
rows, days = [], []
for d, label in DAYS:
    its = [(p['time'], 'بوست', p['title'], p) for p in POSTS if p['day'] == d] + [(r['time'], 'ريلز', RINFO[r['id']][0], r) for r in REELS if r['day'] == d]
    its.sort(key=lambda x: x[0])
    for t, k, ti, _ in its: rows.append(f'<tr><td>{label}</td><td class="t">{t}</td><td><span class="k {"r" if k == "ريلز" else ""}">{k}</span></td><td>{e(ti)}</td></tr>')
    rows.append(f'<tr class="st"><td>{label}</td><td class="t">13:30 · 21:30</td><td><span class="k s">ستوري</span></td><td>4 ستوري (2 + 2)</td></tr>')
    cards = []
    for t, k, ti, o in its:
        if k == 'بوست':
            src = ''.join(f'<li><a href="{e(u)}">{e(u)}</a></li>' for u in o['src'])
            cards.append(f'''<article class="card"><img src="{uri(OUT + o['id'] + '.jpg', 540)}" alt="{e(ti)}" loading="lazy"><div class="tx"><p class="meta"><b>{t}</b> · بوست · {o['id'].split('_')[0].upper()}</p><h3>{e(ti)}</h3>
<pre>{e(o['cap'])}</pre>{f'<p class="srcl">المصادر (للمراجعة):</p><ul class="src">{src}</ul>' if src else ''}<p class="lnk"><a href="{RAW + o['id']}.jpg">الملف النهائي 1080×1350</a></p></div></article>''')
        else:
            info = RINFO[o['id']]
            cards.append(f'''<article class="card reel"><img src="{uri(OUT + o['cover'], 360)}" alt="{e(ti)}" loading="lazy"><div class="tx"><p class="meta"><b>{t}</b> · ريلز · {o['id']}</p><h3>{e(ti)}</h3>
<p class="note">القالب: {info[2]} · العنصر العُماني: {info[1]}</p><p class="lnk"><a href="{CDN + o['file']}">▶ مشاهدة الفيديو (MP4)</a></p><pre>{e(o['cap'])}</pre></div></article>''')
    sts = [s for s, _ in STORIES if s[1:3] == d[-2:]]
    strip = ''.join(f'<figure><img src="{uri(OUT + s + ".jpg", 220)}" alt="{s}" loading="lazy"><figcaption>{s} · {SLOT[s[-1]]}{" · هايلايت: " + HIGHLIGHT[s] if s in HIGHLIGHT else ""}</figcaption></figure>' for s in sts)
    days.append(f'<section class="day"><h2>{label}</h2>{"".join(cards)}<div class="strip">{strip}</div></section>')

page = f'''<title>Instagram week 4 package</title>
<meta name="claude:search" content="صفحة مراجعة حزمة إنستغرام الأسبوع الرابع لنمر العالمية: جدول النشر، التصاميم، الريلز، الستوري، الكابشن والمصادر. Weekly Instagram content package review page with schedule, post images, reels and story thumbnails.">
<meta name="claude:viewport-fit-sides" content="cover">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE work · IDEA the company's own weekly content brief · PICTURE schedule table + actual designs · COLOUR navy/gold brand · TYPE IBM Plex Sans Arabic · LAYOUT header band, schedule, day sections */
:root{{color-scheme:light dark;--bg:light-dark(#f6f8fc,#0b1220);--card:light-dark(#fff,#121c30);--ink:light-dark(#0a2350,#e8eef8);--mut:light-dark(#5a6f8c,#9fb2cc);--line:light-dark(#dfe6f1,#24324b);--gold:#e3a72f;--blue:#1677d6}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.6 "IBM Plex Sans Arabic",system-ui,sans-serif;overflow-x:clip;direction:rtl}}
.band{{padding-block:clamp(24px,4vw,48px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1180px;margin:0 auto}}
header.band{{background:#0a2350;color:#fff;margin-top:calc(-1*env(safe-area-inset-top,0px));padding-top:calc(env(safe-area-inset-top,0px) + 2.5rem)}}
h1{{font-size:clamp(30px,4vw,44px);line-height:1.15;margin:0 0 10px}}
.lead{{font-size:18px;color:#dbe6f5;margin:0 0 14px;max-width:70ch}}
.ok{{display:inline-block;background:var(--gold);color:#0a2350;font-weight:700;border-radius:10px;padding:6px 14px}}
.kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(9em,1fr));gap:12px;margin-top:22px}}
.kpis div{{background:rgba(255,255,255,.08);border-radius:14px;padding:12px 16px}}.kpis b{{display:block;font-size:34px;color:var(--gold);line-height:1.1}}
h2{{font-size:26px;margin:0 0 14px;border-bottom:3px solid var(--gold);display:inline-block;padding-bottom:4px}}
.scroll{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;background:var(--card);border-radius:14px;overflow:hidden}}
th,td{{text-align:right;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}}th{{background:light-dark(#eef3fa,#17233a);font-weight:700}}
td.t{{white-space:nowrap;font-variant-numeric:tabular-nums;direction:ltr;text-align:right}}tr.st td{{color:var(--mut)}}
.k{{display:inline-block;border-radius:8px;padding:1px 10px;background:light-dark(#e6effb,#1b2c4a);color:var(--blue);font-weight:700;white-space:nowrap}}.k.r{{background:var(--gold);color:#0a2350}}.k.s{{background:transparent;border:1px solid var(--line);color:var(--mut)}}
.day{{margin-top:34px}}
.card{{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:22px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:16px;margin-bottom:16px}}
.card img{{width:100%;border-radius:12px;display:block}}.card.reel{{grid-template-columns:minmax(0,220px) minmax(0,1fr)}}
.meta{{margin:0;color:var(--mut)}}.meta b{{color:var(--ink)}}h3{{margin:2px 0 8px;font-size:20px;line-height:1.35}}
pre{{white-space:pre-wrap;font:15px/1.7 "IBM Plex Sans Arabic",system-ui,sans-serif;background:light-dark(#f6f8fc,#0e1729);border-radius:12px;padding:12px 14px;margin:8px 0;overflow-wrap:anywhere}}
.srcl{{margin:6px 0 0;font-weight:700;font-size:14px}}.src{{margin:0;padding-inline-start:18px;font-size:13px;overflow-wrap:anywhere}}a{{color:var(--blue)}}
.lnk{{margin:6px 0 0;font-weight:700}}.note{{margin:0;color:var(--mut)}}
.strip{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}}.strip figure{{margin:0}}.strip img{{width:100%;border-radius:10px;display:block}}.strip figcaption{{font-size:13px;color:var(--mut);margin-top:4px}}
ul.plain{{margin:0;padding-inline-start:20px}}
@media(max-width:700px){{.card,.card.reel{{grid-template-columns:1fr}}.card img{{max-width:360px}}.strip{{grid-template-columns:repeat(2,minmax(0,1fr))}}th,td{{padding:6px 6px;font-size:13px}}}}
</style>
<header class="band"><div class="wrap">
<h1>حزمة إنستغرام – الأسبوع 4</h1>
<p class="lead">نمر العالمية · nimr.international.auditing · من الأحد 13 إلى السبت 19 ديسمبر 2026 (توقيت مسقط)</p>
<span class="ok">معتمدة ضمن الاعتماد الشهري، ومجدولة للنشر</span>
<div class="kpis"><div><b>12</b>بوست 1080×1350</div><div><b>3</b>ريلز واقعية (21–28 ث)</div><div><b>28</b>ستوري 1080×1920</div><div><b>43</b>عنصراً في جدول النشر</div></div>
</div></header>
<main class="band"><div class="wrap">
<section><h2>جدول النشر</h2><div class="scroll"><table><thead><tr><th>اليوم</th><th>الوقت</th><th>النوع</th><th>المنشور</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></section>
<section class="day"><h2>اتجاه التصميم هذا الأسبوع</h2><ul class="plain">
<li>كل البوستات والستوري على مشاهد ثلاثية الأبعاد واقعية (مكتب، فواتير، آلة حاسبة، أختام، هاتف، قهوة عُمانية وتمر) بدل الخلفيات المسطحة، مع عنوان خطّافي وزر دعوة بالرقم 91474750.</li>
<li>الريلز الثلاثة بقوالب جديدة وعناصر عُمانية لم تُستخدم من قبل: صينية الفضة المنقوشة (R09)، المندوس (R10)، رمال الشرقية (R11). ترجمة نصية كلمة بكلمة، شريط تقدم، إيقاع ومؤثرات مولّدة صناعياً.</li>
<li>لا مناسبات في تقويم الأسبوع. فرع البريمي يُعرض لأول مرة (الجمعة).</li></ul></section>
{''.join(days)}
<section class="day"><h2>المصادر الرئيسية</h2><ul class="plain">
<li>حدود التسجيل وموعد الإقرار ونِسَب الانتقائية: PwC Worldwide Tax Summaries – Oman, Other taxes</li>
<li>قانون ضريبة القيمة المضافة (الإعفاءات، النسبة الصفرية، الفاتورة الضريبية، حفظ السجلات): ملخص PwC للقانون المنشور في الجريدة الرسمية</li>
<li>قرار جهاز الضرائب 206/2026: qanoon.om</li>
<li>بيانات الميزانية حتى سبتمبر 2026: وزارة المالية عبر Oman Observer (11 نوفمبر 2026)</li>
<li>الخسائر الائتمانية المتوقعة: معيار IFRS 9 (ifrs.org)</li></ul></section>
</div></main>'''
open('/home/claude/w4/package_week4.html', 'w').write(page)
print(len(page) // 1024, 'KB')
