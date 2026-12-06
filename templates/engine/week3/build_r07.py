import sys, numpy as np
sys.path.insert(0, "/home/claude/w3")
from common import FONT, A
from audio import *
from PIL import Image

DUR = 24.0
# film grain tile
g = (np.random.rand(300, 300) * 255).astype(np.uint8)
Image.fromarray(g, 'L').save("/home/claude/w3/grain.png")

CSS = FONT + '''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Cairo;color:#fff}
canvas{position:absolute;inset:0}
.n{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}
.ov{position:absolute;left:0;right:0;text-align:center;opacity:0;will-change:transform}
#vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55) 0,rgba(0,0,0,.15) 700px,transparent 900px,transparent 1300px,rgba(0,0,0,.45) 1920px),radial-gradient(130% 90% at 50% 45%,transparent 50%,rgba(0,0,0,.5));}
#grain{position:absolute;inset:0;background:url(grain.png);opacity:.07;mix-blend-mode:overlay}
#dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,14,36,.85),rgba(5,14,36,.95));opacity:0}
#top{position:absolute;top:70px;left:60px;right:60px;opacity:0}
#bars{display:flex;gap:10px;direction:ltr}#bars div{flex:1;height:8px;border-radius:6px;background:rgba(255,255,255,.3);overflow:hidden}#bars i{display:block;height:100%;width:0;background:#fff;margin-left:auto}
#bars div{direction:rtl}
#tagrow{display:flex;align-items:center;justify-content:space-between;margin-top:26px}
.live{display:inline-flex;align-items:center;gap:12px;background:#d62b2b;color:#fff;font:900 36px Cairo;padding:6px 24px 10px;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.live i{width:14px;height:14px;border-radius:50%;background:#fff;display:inline-block}
.brand{display:flex;align-items:center;gap:14px;font:800 32px Cairo;text-shadow:0 2px 12px rgba(0,0,0,.6)}.brand img{height:62px}
.shadowtxt{text-shadow:0 6px 30px rgba(0,0,0,.75),0 2px 6px rgba(0,0,0,.6)}
#hook1{top:380px}#hook1 .k{font:800 58px Cairo}#hook1 .big{display:block;font:900 150px/1.05 Mont;color:#f6c453;margin:6px 0}#hook1 .l2{font:900 84px/1.25 Cairo}
#hook2{top:620px}#hook2 span{display:inline-block;background:#f6c453;color:#0a2350;font:900 104px/1.25 Cairo;padding:6px 46px 22px;border-radius:26px;transform:rotate(-3deg);box-shadow:0 20px 60px rgba(0,0,0,.45)}
.card{position:absolute;top:250px;left:60px;right:60px;opacity:0;text-align:right}
.card{display:flex;flex-direction:column;align-items:flex-start}.card .num{display:inline-block;font:900 64px Mont;color:#0a2350;background:#f6c453;border-radius:18px;padding:0 22px;margin-bottom:14px}
.card h2{font:900 78px/1.22 Cairo}.card p{font:800 44px/1.4 Cairo;color:#f6d27c;margin-top:12px}
.card .box{display:inline-block;background:rgba(6,18,44,.72);backdrop-filter:blur(6px);border-right:10px solid #f6c453;border-radius:22px;padding:22px 34px 30px}
#cap{position:absolute;top:1400px;left:90px;right:90px;text-align:center;font:900 70px/1.3 Cairo;color:#fff;
 text-shadow:0 0 1px #000,0 4px 0 #000,0 -2px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 10px 30px rgba(0,0,0,.8);opacity:0}
#cap .cur{color:#f6c453}
#cta{top:430px}#cta img{height:190px}#cta h2{font:900 96px/1.2 Cairo;margin-top:40px}#cta h3{font:800 60px/1.35 Cairo;color:#cfe0f7;margin-top:22px}
#cta .gd{color:#f6c453}
#pill{position:absolute;top:1130px;left:0;right:0;text-align:center;opacity:0}
#pill span{display:inline-flex;align-items:center;gap:20px;background:#f6c453;color:#0a2350;font:900 92px Mont;letter-spacing:2px;padding:14px 60px 18px;border-radius:90px;box-shadow:0 0 60px rgba(246,196,83,.45)}
#pill small{display:block;font:800 44px Cairo;color:#fff;margin-top:26px;letter-spacing:0}
#fade{position:absolute;inset:0;background:#000}
'''
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="vig"></div><div id="dim"></div>
<div id="top"><div id="bars"><div><i id="pg0"></i></div><div><i id="pg1"></i></div><div><i id="pg2"></i></div></div>
 <div id="tagrow"><span class="live"><i></i>عاجل · خبر الأسبوع الضريبي</span><span class="brand"><img src="file://{A}/logo_white.png"></span></div></div>
<div class="ov shadowtxt" id="hook1"><span class="k">من</span><span class="big">1.1.2027</span><span class="l2">3 تغييرات تمسّ<br>منشأتك</span></div>
<div class="ov" id="hook2"><span>هل أنت جاهز؟</span></div>
<div class="card shadowtxt" id="c1"><span class="num">01</span><div class="box"><h2>خصم مصروفات<br>القرارات الحكومية</h2><p>قرار <span class="n" style="font-weight:800">180/2026</span> · بثلاثة شروط</p></div></div>
<div class="card shadowtxt" id="c2"><span class="num">02</span><div class="box"><h2>الفوترة الإلكترونية<br>إلزامية</h2><p>1 أبريل 2027 للكبار ← 1 أكتوبر للبقية</p></div></div>
<div class="card shadowtxt" id="c3"><span class="num">03</span><div class="box"><h2>معيار IFRS للمنشآت<br>الصغيرة والمتوسطة</h2><p>الإصدار الثالث · من 1 يناير 2027</p></div></div>
<div id="cap"></div>
<div class="ov shadowtxt" id="cta"><img src="file://{A}/logo_white.png"><h2>لا تنتظر <span class="gd">يناير</span></h2><h3>راجع جاهزية منشأتك لـ 2027<br>مع نمر العالمية</h3></div>
<div id="pill"><span dir="ltr">91474750</span><small>نمر العالمية .. معك في كل خطوة</small></div>
<div id="grain"></div><div id="fade"></div>
<script>window.DUR={DUR};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="r07.js"></script></body></html>'''
open("/home/claude/w3/r07.html", "w").write(html)

# ---- sound: synthetic beat + foley ----
def kick():
    t = t_(.35); return np.sin(2 * np.pi * (48 + 110 * np.exp(-t * 30)) * t) * np.exp(-t * 9) * .9
def hat():
    n = int(.05 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[fr < 7000] = 0
    return np.fft.irfft(X, n) / 6 * np.exp(-np.arange(n) / SR * 60)
def snap():
    n = int(.18 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 1500) | (fr > 7000)] = 0
    return np.fft.irfft(X, n) / 3 * np.exp(-np.arange(n) / SR * 22) + tone(190, .18, .05, (1,)) * .3
def thud(): t = t_(.6); _x = np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 25)) * t) * np.exp(-t * 10) * .9; return add(_x, whoosh(.12, 100, 900) * .8)
def ping(): return add(tone(1760, .5, .18, (1, .3)), np.pad(tone(2349, .5, .2, (1, .2)), (int(.09 * SR), 0))) * .25
bpm = 104; beat = 60 / bpm
cues = [(0, boom() * .6), (0, whoosh(.5, 400, 5000)), (2.55, riser(.0001) * 0), (2.6, snap()), (2.62, kick())]
t = 4.2
while t < 20.0:
    k = round((t - 4.2) / beat)
    cues.append((t, kick() * .8 if k % 2 == 0 else snap() * .55))
    cues.append((t + beat / 2, hat())); t += beat
for i in range(14): cues.append((.5 + i * .26 if i < 7 else 0, tick() * .25)) if i < 7 else None
cues += [(3.6, whoosh(.7, 300, 3500)), (4.8, whoosh(.5, 200, 1500) * .6), (6.15, thud() * 1.2), (9.5, whoosh(.7, 300, 3500)), (10.6, ping()),
         (14.9, whoosh(.6, 300, 3000)), (15.7, thud()), (18.6, riser(1.6)), (20.2, boom() * .8), (20.3, chime(784)), (21.3, ping()), (21.4, shimmer(2.5))]
mix(cues, DUR, "/home/claude/w3/r07.wav", padchord=(98, 146.8, 196, 233.1), padvol=.03)
print("ok", DUR)
