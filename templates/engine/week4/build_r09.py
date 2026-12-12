import sys, numpy as np
sys.path.insert(0, "/home/claude/w4")
from common import FONT, A
from audio import *

DUR = 28.0
CSS = FONT + '''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Cairo;color:#fff}
canvas{position:absolute;inset:0}
.n{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}
.ov{position:absolute;left:0;right:0;text-align:center;opacity:0}
#vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.6) 0,rgba(0,0,0,.1) 620px,transparent 900px,transparent 1250px,rgba(0,0,0,.55) 1920px),radial-gradient(130% 90% at 50% 50%,transparent 50%,rgba(0,0,0,.55));}
#grain{position:absolute;inset:0;background:url(grain.png);opacity:.07;mix-blend-mode:overlay}
#dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,14,36,.85),rgba(5,14,36,.95));opacity:0}
#top{position:absolute;top:70px;left:60px;right:60px;opacity:0}
#bars{display:flex;gap:10px;direction:ltr}#bars div{flex:1;height:8px;border-radius:6px;background:rgba(255,255,255,.3);overflow:hidden;direction:rtl}#bars i{display:block;height:100%;width:0;background:#f6c453}
#tagrow{display:flex;align-items:center;justify-content:space-between;margin-top:26px}
.live{display:inline-flex;align-items:center;gap:12px;background:#f6c453;color:#0a2350;font:900 38px Cairo;padding:6px 26px 10px;border-radius:12px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
.brand img{height:62px}
.sh{text-shadow:0 6px 30px rgba(0,0,0,.75),0 2px 6px rgba(0,0,0,.6)}
#hook{top:330px}#hook .a{display:block;font:900 150px/1.1 Cairo;color:#fff}#hook .a b{color:#f6c453}#hook .b{display:inline-block;margin-top:20px;background:#d62b2b;font:900 76px/1.3 Cairo;padding:4px 40px 16px;border-radius:20px;transform:rotate(-2deg)}
#q{position:absolute;top:250px;left:60px;right:60px;opacity:0;text-align:center}
#q .n2{display:inline-block;font:900 46px Mont;color:#0a2350;background:#f6c453;border-radius:14px;padding:2px 20px;margin-bottom:16px}
#q .box{background:rgba(6,18,44,.78);border:2px solid rgba(246,196,83,.5);border-radius:28px;padding:22px 30px 30px}
#q .box small{display:block;font:800 40px Cairo;color:#f6d27c}#q .box h2{font:900 72px/1.25 Cairo}
#opts{position:absolute;top:1330px;left:60px;right:60px;display:flex;gap:22px;opacity:0;direction:rtl}
.opt{flex:1;text-align:center;background:rgba(255,255,255,.95);color:#0a2350;border-radius:26px;padding:18px 0 24px;font:900 64px Cairo;box-shadow:0 14px 40px rgba(0,0,0,.4);transition:none}
.opt .n{font-size:64px}
.opt.ok{background:#1f9d55;color:#fff;transform:scale(1.08);box-shadow:0 0 60px rgba(31,157,85,.8)}
.opt.no{opacity:.35}
#cd{position:absolute;top:640px;left:70px;width:170px;height:170px;opacity:0}
#cd svg{position:absolute;inset:0}#cdn{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:900 84px Mont;color:#fff}
#ans{position:absolute;top:1520px;left:0;right:0;text-align:center;opacity:0}
#ans b{display:inline-block;font:900 62px Cairo;padding:6px 40px 16px;border-radius:20px;background:#fff;color:#0a2350;box-shadow:0 14px 40px rgba(0,0,0,.4)}
#ans.a0 b{background:#1677d6;color:#fff}#ans.a1 b{background:#f6c453}#ans.a2 b{background:#fff}
#cap,#cap2{position:absolute;top:1430px;left:90px;right:90px;text-align:center;font:900 70px/1.3 Cairo;color:#fff;
 text-shadow:0 0 1px #000,0 4px 0 #000,0 -2px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 10px 30px rgba(0,0,0,.8);opacity:0}
#cap2{top:330px;z-index:5}
#cap .cur,#cap2 .cur{color:#f6c453}
#cta{top:600px}#cta img{height:180px}#cta h2{font:900 88px/1.25 Cairo;margin-top:40px}#cta h3{font:800 58px/1.4 Cairo;color:#cfe0f7;margin-top:22px}#cta .gd{color:#f6c453}
#pill{position:absolute;top:1240px;left:0;right:0;text-align:center;opacity:0}
#pill span{display:inline-flex;background:#f6c453;color:#0a2350;font:900 92px Mont;letter-spacing:2px;padding:14px 60px 18px;border-radius:90px;box-shadow:0 0 60px rgba(246,196,83,.45)}
#pill small{display:block;font:800 44px Cairo;color:#fff;margin-top:26px}
#fade{position:absolute;inset:0;background:#000}
'''
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="vig"></div><div id="dim"></div>
<div id="top"><div id="bars">{''.join(f'<div><i id="pg{i}"></i></div>' for i in range(5))}</div>
 <div id="tagrow"><span class="live">تحدّي نمر · 5 أسئلة</span><span class="brand"><img src="file://{A}/logo_white.png"></span></div></div>
<div class="ov sh" id="hook"><span class="a">ضريبته <b>كم؟</b></span><span class="b">5% · صفر · معفى</span></div>
<div id="q" class="sh"><span class="n2" id="qn">1/5</span><div class="box"><small>ما حكم ضريبة القيمة المضافة على:</small><h2 id="qt"></h2></div></div>
<div id="cd"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="45" fill="rgba(6,18,44,.6)" stroke="rgba(255,255,255,.25)" stroke-width="7"/><circle id="ringp" cx="50" cy="50" r="45" fill="none" stroke="#f6c453" stroke-width="7" stroke-linecap="round" stroke-dasharray="283" transform="rotate(-90 50 50)"/></svg><div id="cdn">3</div></div>
<div id="opts"><div class="opt" id="o0"><span class="n">5%</span></div><div class="opt" id="o1">صفر</div><div class="opt" id="o2">معفى</div></div>
<div id="ans"><b></b></div>
<div id="cap"></div><div id="cap2"></div>
<div class="ov sh" id="cta"><img src="file://{A}/logo_white.png"><h2>كم إجابة <span class="gd">صحيحة؟</span></h2><h3>راجع تصنيف منتجاتك وخدماتك<br>مع نمر العالمية</h3></div>
<div id="pill"><span dir="ltr">91474750</span><small>نمر العالمية .. معك في كل خطوة</small></div>
<div id="grain"></div><div id="fade"></div>
<script>window.DUR={DUR};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="r09.js"></script></body></html>'''
open("/home/claude/w4/r09.html", "w").write(html)

def kick():
    t = t_(.35); return np.sin(2 * np.pi * (48 + 110 * np.exp(-t * 30)) * t) * np.exp(-t * 9) * .9
def hat():
    n = int(.05 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[fr < 7000] = 0
    return np.fft.irfft(X, n) / 6 * np.exp(-np.arange(n) / SR * 60)
def snap():
    n = int(.18 * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 1500) | (fr > 7000)] = 0
    return np.fft.irfft(X, n) / 3 * np.exp(-np.arange(n) / SR * 22) + tone(190, .18, .05, (1,)) * .3
def clink():  # metal on silver
    return add(tone(2637, .8, .35, (1, .4, .2)), tone(3951, .6, .25, (1,)) * .5, tone(1760, .5, .2, (1,)) * .4) * .25
def ding(): return add(tone(1046, .7, .3, (1, .3)), np.pad(tone(1568, .7, .3, (1, .3)), (int(.08 * SR), 0))) * .3
bpm = 112; beat = 60 / bpm
cues = [(0, boom() * .6), (0, whoosh(.5, 400, 5000)), (.3, snap()), (1.2, snap()), (2.4, riser(.4) * 0)]
t = 2.6
while t < 23.4:
    k = round((t - 2.6) / beat); cues.append((t, kick() * .7 if k % 2 == 0 else snap() * .45)); cues.append((t + beat / 2, hat())); t += beat
T0, RD = 2.6, 4.2
for i in range(5):
    a = T0 + i * RD
    cues += [(a, whoosh(.45, 300, 3000)), (a + .45, clink()), (a + .48, kick() * .5)]
    for k in range(3): cues.append((a + .6 + k * .8, tick() * .6))
    cues += [(a + 3.0, ding()), (a + 3.0, snap() * .6)]
cues += [(23.5, riser(1.4)), (24.9, boom() * .8), (25.0, chime(784)), (25.7, ding()), (25.8, shimmer(2.2))]
mix(cues, DUR, "/home/claude/w4/r09.wav", padchord=(110, 164.8, 220, 261.6), padvol=.025)
print("ok", DUR)
