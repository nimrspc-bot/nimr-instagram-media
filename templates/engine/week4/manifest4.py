# Merge week-4 items into schedule/manifest.json.  usage: python3 manifest4.py [--reels <commit>] [--only-ready]
import json, sys, os
sys.path.insert(0, '/home/claude/w4')
from week4 import POSTS, SIG, BASE, TAX, EDU, SRV, YE
from stories4 import STORIES, SLOT, HIGHLIGHT
REPO = '/home/claude/nimr-instagram-media'; DIR = '2026-12/week4/'
RAW = 'https://raw.githubusercontent.com/nimrspc-bot/nimr-instagram-media/main/' + DIR
REELS = [
 dict(id='R09', file='reel_r09_silver_challenge.mp4', cover='reel_r09_cover.jpg', day='2026-12-13', time='20:30',
  cap=f"""تحدّي نمر 🥈 5 أشياء على صينية فضة عُمانية.. ضريبتها كم؟

5% أم صفر أم معفى؟ عندك 3 ثوانٍ لكل سؤال.
هاتف جديد · سبيكة ذهب استثماري · إيجار شقة سكنية · دواء معتمد · أرض فضاء غير مطوّرة

👇 اكتب نتيجتك من 5 في التعليقات، وتحدَّ صاحب محل تعرفه.

خطأ واحد في تصنيف منتجك يعني فاتورة خاطئة وإقراراً خاطئاً.
📞 راجع تصنيف منتجاتك وخدماتك مع نمر العالمية: 91474750

{SIG}
{BASE} {TAX} #تحدي"""),
 dict(id='R10', file='reel_r10_mandoos_baddebts.mp4', cover='reel_r10_cover.jpg', day='2026-12-15', time='20:30',
  cap=f"""ديون عمرها أكثر من سنة.. وما زالت في أرباحك؟ 🧾

❌ الخطأ الشائع: إبقاء ديون العملاء المتعثرة في الذمم المدينة بلا مخصص، فتظهر الأرباح والأصول أكبر من حقيقتها.

✅ التصحيح قبل إقفال السنة:
01 راجع أعمار الذمم قبل 31 ديسمبر
02 كوّن مخصصاً للخسائر الائتمانية المتوقعة
03 اشطب ما ثبت تعذّر تحصيله وفق سياستك

أرقام تقول الحقيقة = قرارات أصح.
📞 راجع ذممك المدينة قبل الإقفال مع نمر العالمية: 91474750

🔖 احفظ الفيديو وأرسله لمحاسب منشأتك.

{SIG}
{BASE} {YE} #خطأ_شائع {EDU}"""),
 dict(id='R11', file='reel_r11_dunes_invoices.mp4', cover='reel_r11_cover.jpg', day='2026-12-17', time='20:30',
  cap=f"""كم فاتورة ضاعت منك هذا العام؟ 🏜️

كل فاتورة رقم.. والأرقام المبعثرة لا تصنع قراراً.
رتّبها، وسترى الصورة كاملة: مبيعاتك ومصروفاتك وأرباحك الحقيقية.

2027 تبدأ بدفاتر مرتّبة ✨
📞 محاسبة ومسك دفاتر بدقة مع نمر العالمية: 91474750

🔖 احفظ الفيديو وشاركه مع صاحب مشروع.

{SIG}
{BASE} #محاسبة #مسك_الدفاتر #رمال_الشرقية {SRV}"""),
]

def build(cdn_commit=None):
    items = []
    for p in POSTS:
        items.append(dict(id=p['id'].split('_')[0].upper(), date=p['day'], time=p['time'], kind='image', image_url=RAW + p['id'] + '.jpg', caption=p['cap']))
    if cdn_commit:
        cdn = f'https://cdn.jsdelivr.net/gh/nimrspc-bot/nimr-instagram-media@{cdn_commit}/' + DIR
        for r in REELS:
            items.append(dict(id=r['id'], date=r['day'], time=r['time'], kind='reel', video_url=cdn + r['file'], cover_url=RAW + r['cover'], caption=r['cap']))
    for sid, _ in STORIES:
        dd = sid[1:3]; it = dict(id=sid, date=f'2026-12-{dd}', time=SLOT[sid[-1]], kind='story', image_url=RAW + sid + '.jpg')
        if sid in HIGHLIGHT: it['highlight'] = HIGHLIGHT[sid]
        items.append(it)
    return items

if __name__ == '__main__':
    commit = sys.argv[sys.argv.index('--reels') + 1] if '--reels' in sys.argv else None
    items = build(commit)
    path = REPO + '/schedule/manifest.json'; old = json.load(open(path))
    ids = {i['id'] for i in items}
    merged = [o for o in old if o['id'] not in ids] + items
    merged.sort(key=lambda x: (x['date'], x['time']))
    json.dump(merged, open(path, 'w'), ensure_ascii=False, indent=1)
    print(len(merged), 'items;', len(items), 'week-4 items')
