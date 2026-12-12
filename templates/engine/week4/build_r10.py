import sys, numpy as np
sys.path.insert(0, "/home/claude/w4")
from common import FONT, A
from audio import *

DUR = 25.0
CSS = FONT + '''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Cairo;color:#fff}
canvas{position:absolute;inset:0}
.n{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}
.ov{position:absolute;left:0;right:0;text-align:center;opacity:0}
#vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.6) 0,rgba(0,0,0,.1) 620px,transparent 900px,transparent 1250px,rgba(0,0,0,.6) 1920px),radial-gradient(130% 90% at 50% 50%,transparent 50%,rgba(0,0,0,.55));}
#grain{position:absolute;inset:0;background:url(grain.png);opacity:.08;mix-blend-mode:overlay}
#dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,14,36,.85),rgba(5,14,36,.95));opacity:0}
#top{position:absolute;top:70px;left:60px;right:60px;opacity:0}
#bars{display:flex;gap:10px;direction:ltr}#bars div{flex:1;height:8px;border-radius:6px;background:rgba(255,255,255,.3);overflow:hidden;direction:rtl}#bars i{display:block;height:100%;width:0;background:#fff}
#tagrow{display:flex;align-items:center;justify-content:space-between;margin-top:26px}
.live{display:inline-flex;align-items:center;gap:12px;background:#d62b2b;color:#fff;font:900 38px Cairo;padding:6px 26px 10px;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.brand img{height:62px}
.sh{text-shadow:0 6px 30px rgba(0,0,0,.8),0 2px 6px rgba(0,0,0,.6)}
#hook{top:330px}#hook .a{display:block;font:900 112px/1.15 Cairo}#hook .a b{color:#f6c453}#hook .b{display:inline-block;margin-top:24px;background:#f6c453;color:#0a2350;font:900 80px/1.3 Cairo;padding:4px 40px 16px;border-radius:20px;transform:rotate(-2deg);text-shadow:none}
.card{position:absolute;top:250px;left:60px;right:60px;opacity:0;text-align:right}
.card .box{background:rgba(6,18,44,.8);border-radius:28px;padding:26px 36px 34px;border-right:12px solid #d62b2b}
.card .lbl{display:inline-block;font:900 46px Cairo;padding:2px 24px 8px;border-radius:14px;margin-bottom:14px}
.card h2{font:900 70px/1.25 Cairo}.card p{font:800 44px/1.45 Cairo;color:#f6d27c;margin-top:10px}
#mis .lbl{background:#d62b2b}#fix .box{border-right-color:#1f9d55}#fix .lbl{background:#1f9d55}
.step{display:flex;align-items:center;gap:22px;margin-top:18px;opacity:0}.step b{flex:none;font:900 50px Mont;color:#0a2350;background:#f6c453;border-radius:16px;padding:0 18px}.step span{font:800 50px/1.35 Cairo}
#cap{position:absolute;top:1450px;left:90px;right:90px;text-align:center;font:900 70px/1.3 Cairo;color:#fff;
 text-shadow:0 0 1px #000,0 4px 0 #000,0 -2px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 10px 30px rgba(0,0,0,.8);opacity:0}
#cap .cur{color:#f6c453}
#cta{top:560px}#cta img{height:180px}#cta h2{font:900 92px/1.25 Cairo;margin-top:40px}#cta h3{font:800 58px/1.4 Cairo;color:#cfe0f7;margin-top:22px}#cta .gd{color:#f6c453}
#pill{position:absolute;top:1240px;left:0;right:0;text-align:center;opacity:0}
#pill span{display:inline-flex;background:#f6c453;color:#0a2350;font:900 92px Mont;letter-spacing:2px;padding:14px 60px 18px;border-radius:90px;box-shadow:0 0 60px rgba(246,196,83,.45)}
#pill small{display:block;font:800 44px Cairo;color:#fff;margin-top:26px}
#fade{position:absolute;inset:0;background:#000}
'''
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="vig"></div><div id="dim"></div>
<div id="top"><div id="bars">{''.join(f'<div><i id="pg{i}"></i></div>' for i in range(3))}</div>
 <div id="tagrow"><span class="live">خطأ شائع · قبل إقفال السنة</span><span class="brand"><img src="file://{A}/logo_white.png"></span></div></div>
<div class="ov sh" id="hook"><span class="a">ديون عمرها <b>سنة..</b></span><span class="b">ما زالت في أرباحك؟</span></div>
<div class="card sh" id="mis"><div class="box"><span class="lbl">❌ الخطأ</span><h2>إبقاء الديون المتعثرة<br>في الذمم المدينة بلا مخصص</h2><p>فتظهر الأرباح والأصول أكبر من حقيقتها</p></div></div>
<div class="card sh" id="fix"><div class="box"><span class="lbl">✅ التصحيح</span>
 <div class="step" id="s0"><b>01</b><span>راجع أعمار الذمم قبل 31 ديسمبر</span></div>
 <div class="step" id="s1"><b>02</b><span>كوّن مخصصاً للخسائر الائتمانية المتوقعة</span></div>
 <div class="step" id="s2"><b>03</b><span>اشطب ما ثبت تعذّر تحصيله وفق سياستك</span></div></div></div>
<div id="cap"></div>
<div class="ov sh" id="cta"><img src="file://{A}/logo_white.png"><h2>أرقام تقول <span class="gd">الحقيقة</span></h2><h3>راجع ذممك المدينة قبل الإقفال<br>مع نمر العالمية</h3></div>
<div id="pill"><span dir="ltr">91474750</span><small>نمر العالمية .. معك في كل خطوة</small></div>
<div id="grain"></div><div id="fade"></div>
<script>window.DUR={DUR};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="r10.js"></script></body></html>'''
open("/home/claude/w4/r10.html", "w").write(html)

def kick():
    t = t_(.35); return np.sin(2 * np.pi * (48 + 110 * np.exp(-t * 30)) * t) * np.exp(-t * 9) * .9
def hat():
    n = int(.05 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[fr < 7000] = 0
    return np.fft.irfft(X, n) / 6 * np.exp(-np.arange(n) / SR * 60)
def snap():
    n = int(.18 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 1500) | (fr > 7000)] = 0
    return np.fft.irfft(X, n) / 3 * np.exp(-np.arange(n) / SR * 22) + tone(190, .18, .05, (1,)) * .3
def rustle(d=.5):
    n = int(d * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 2000) | (fr > 9000)] = 0
    y = np.fft.irfft(X, n); y /= np.abs(y).max(); return y * (np.random.rand(n) > .7) * np.sin(np.pi * np.linspace(0, 1, n)) * .12
def buzz(): return tone(110, .4, .2, (1, .8, .6, .4)) * .35
def ding(): return add(tone(1046, .7, .3, (1, .3)), np.pad(tone(1568, .7, .3, (1, .3)), (int(.08 * SR), 0))) * .3
def thud(): t = t_(.6); return np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 25)) * t) * np.exp(-t * 10) * .9
bpm = 96; beat = 60 / bpm
cues = [(0, boom() * .6), (.25, snap()), (1.2, snap() * .7), (2.2, creak(1.2) * 1.4)]
for i in range(6): cues.append((2.8 + i * .22, rustle(.6)))
t = 3.0
while t < 19.2:
    k = round((t - 3.0) / beat); cues.append((t, kick() * .7 if k % 2 == 0 else snap() * .45)); cues.append((t + beat / 2, hat())); t += beat
cues += [(7.1, whoosh(.5, 200, 2000)), (7.2, buzz()), (12.0, whoosh(.5, 300, 3000)), (12.6, ding()), (14.4, ding()), (16.2, ding())]
for i in range(6): cues.append((16.2 + i * .15, rustle(.5)))
cues += [(18.2, thud() * 1.2), (19.2, riser(1.0)), (20.1, boom() * .8), (20.2, chime(784)), (21.0, ding()), (21.1, shimmer(2.2))]
mix(cues, DUR, "/home/claude/w4/r10.wav", padchord=(98, 130.8, 196, 233.1), padvol=.03)
print("ok", DUR)
