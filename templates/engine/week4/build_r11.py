import sys, numpy as np
sys.path.insert(0, "/home/claude/w4")
from common import FONT, A
from audio import *

DUR = 21.0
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
CSS += '''#bars div{background:rgba(255,255,255,.35)}#bars i{background:#f6c453}
.live{background:#0a2350;border:2px solid #f6c453}
#mid{top:300px}#mid .a{display:block;font:900 150px/1 Mont;color:#f6c453}#mid .b{display:block;font:900 84px/1.3 Cairo;margin-top:10px}
'''
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="vig"></div><div id="dim"></div>
<div id="top"><div id="bars"><div><i id="pg0"></i></div></div>
 <div id="tagrow"><span class="live">✦ محاسبة ومسك دفاتر</span><span class="brand"><img src="file://{A}/logo_white.png"></span></div></div>
<div class="ov sh" id="hook"><span class="a">كم فاتورة <b>ضاعت</b><br>منك هذا العام؟</span></div>
<div class="ov sh" id="mid"><span class="a">2027</span><span class="b">تبدأ بدفاتر مرتّبة</span></div>
<div id="cap"></div>
<div class="ov sh" id="cta"><img src="file://{A}/logo_white.png"><h2>دفاتر مرتّبة <span class="gd">= قرار أوضح</span></h2><h3>محاسبة ومسك دفاتر بدقة<br>مع نمر العالمية</h3></div>
<div id="pill"><span dir="ltr">91474750</span><small>نمر العالمية .. معك في كل خطوة</small></div>
<div id="grain"></div><div id="fade"></div>
<script>window.DUR={DUR};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="r11.js"></script></body></html>'''
open("/home/claude/w4/r11.html", "w").write(html)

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
bpm = 104; beat = 60 / bpm
cues = [(0, whoosh(2.5, 200, 1500) * 1.4), (0, boom() * .5), (.3, snap()), (1.4, snap() * .7)]
for i in range(16): cues.append((.4 + i * .5, rustle(.7)))
cues += [(2.6, riser(2.8)), (5.5, whoosh(1.2, 300, 2500)), (6.5, boom() * .5)]
t = 3.0
while t < 16.2:
    k = round((t - 3.0) / beat); cues.append((t, kick() * .7 if k % 2 == 0 else snap() * .45)); cues.append((t + beat / 2, hat())); t += beat
for b in range(5):
    for i in range(6): cues.append((8.8 + b * .45 + i * .15, rustle(.4)))
    cues.append((10.0 + b * .45, thud() * .7))
cues += [(12.2, riser(2.4) * .8), (12.6, chime(659)), (14.6, ding()), (16.2, boom() * .8), (16.8, chime(784)), (17.8, ding()), (17.9, shimmer(2.5))]
mix(cues, DUR, "/home/claude/w4/r11.wav", padchord=(110, 146.8, 220, 277.2), padvol=.03)
print("ok", DUR)
