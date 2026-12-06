import sys, numpy as np
sys.path.insert(0, "/home/claude/w3")
from common import FONT, A
from audio import *
DUR = 22.0
CSS = FONT + '''
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:Cairo;color:#fff}
canvas{position:absolute;inset:0}
.n{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}
.ov{position:absolute;left:0;right:0;text-align:center;opacity:0}
.sh{text-shadow:0 6px 30px rgba(0,0,0,.7),0 2px 6px rgba(0,0,0,.55)}
#vig{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,30,.5) 0,transparent 750px,transparent 1250px,rgba(0,0,0,.5) 1920px),radial-gradient(130% 90% at 50% 45%,transparent 55%,rgba(0,0,0,.45))}
#dim{position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,14,36,.9),rgba(5,14,36,.75));opacity:0}
#grain{position:absolute;inset:0;background:url(grain.png);opacity:.07;mix-blend-mode:overlay}
#logo{position:absolute;top:80px;left:0;right:0;text-align:center;opacity:0}#logo img{height:96px}
#hook{top:300px}#hook .k{font:900 76px/1.2 Cairo}
#pct{display:block;font:900 250px/1 Mont;color:#f6c453;direction:ltr;text-shadow:0 0 60px rgba(246,196,83,.45),0 10px 40px rgba(0,0,0,.6);margin-top:10px}
#hook .s{font:800 44px Cairo;color:#ffe9c4;margin-top:6px}
.lb{position:absolute;text-align:center;opacity:0;white-space:nowrap}
.lb b{display:block;font:900 84px/1 Mont;text-shadow:0 0 30px rgba(0,0,0,.6),0 4px 14px rgba(0,0,0,.7)}.lb span{font:800 38px Cairo;text-shadow:0 4px 18px #000}
#lb0 b{color:#d4e5ff}#lb1 b{color:#f6c453}
#split{top:1040px;left:60px;right:60px;text-align:right;display:flex;gap:24px;justify-content:center}
#split div{background:rgba(6,18,44,.72);border-radius:26px;padding:20px 36px 26px;border-top:8px solid #f6c453;text-align:center;min-width:420px}
#split b{display:block;font:900 96px/1.1 Mont;color:#f6c453}#split span{font:800 42px Cairo}
#split div:last-child{border-top-color:#7fb6ff}#split div:last-child b{color:#9fc7ff}
#pivot{top:560px}#pivot h2{font:900 128px/1.2 Cairo}#pivot h2 i{font-style:normal;color:#f6c453}
#cap{position:absolute;top:1400px;left:90px;right:90px;text-align:center;font:900 70px/1.3 Cairo;color:#fff;opacity:0;
 text-shadow:0 0 1px #000,0 4px 0 #000,0 -2px 0 #000,3px 0 0 #000,-3px 0 0 #000,0 10px 30px rgba(0,0,0,.8)}
#cap .cur{color:#f6c453}
#src{position:absolute;bottom:250px;left:0;right:0;text-align:center;font:700 28px Cairo;color:rgba(255,255,255,.8);opacity:0;text-shadow:0 2px 8px #000}
#cta{top:400px}#cta img{height:190px}#cta h2{font:900 100px/1.2 Cairo;margin-top:40px}#cta h2 i{font-style:normal;color:#f6c453}
#cta h3{font:800 54px/1.4 Cairo;color:#cfe0f7;margin-top:24px}
#pill{position:absolute;top:1150px;left:0;right:0;text-align:center;opacity:0}
#pill span{display:inline-block;background:#f6c453;color:#0a2350;font:900 92px Mont;letter-spacing:2px;padding:14px 60px 18px;border-radius:90px;box-shadow:0 0 60px rgba(246,196,83,.45)}
#pill small{display:block;font:800 44px Cairo;color:#fff;margin-top:26px}
#fade{position:absolute;inset:0;background:#000}
'''
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div id="vig"></div><div id="dim"></div>
<div id="logo"><img src="file://{A}/logo_white.png"></div>
<div class="ov sh" id="hook"><div class="k">اقتصاد عُمان نما</div><span id="pct">0.0%</span><div class="s">النصف الأول 2026 · بالأسعار الثابتة</div></div>
<div class="lb" id="lb0"><b>18.835</b><span>النصف الأول 2025</span></div>
<div class="lb" id="lb1"><b>19.543</b><span>النصف الأول 2026</span></div>
<div class="ov" id="split"><div><b>+9.7%</b><span>الأنشطة النفطية</span></div><div><b>+1.3%</b><span>غير النفطية</span></div></div>
<div class="ov sh" id="pivot"><h2>وأرباح<br><i>منشأتك؟</i></h2></div>
<div id="cap"></div>
<div id="src">مليار ر.ع. · المصدر: المركز الوطني للإحصاء والمعلومات</div>
<div class="ov sh" id="cta"><img src="file://{A}/logo_white.png"><h2>أرقام دقيقة<br><i>قرارات أقوى</i></h2><h3>تدقيق · محاسبة · استشارات</h3></div>
<div id="pill"><span dir="ltr">91474750</span><small>نمر العالمية .. معك في كل خطوة</small></div>
<div id="grain"></div><div id="fade"></div>
<script>window.DUR={DUR};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="r08.js"></script></body></html>'''
open("/home/claude/w3/r08.html", "w").write(html)

def wind(d):
    n = int(d * SR); x = np.random.randn(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 80) | (fr > 700)] = 0
    y = np.fft.irfft(X, n); y /= np.abs(y).max(); tt = np.arange(n) / SR
    return y * (.5 + .5 * np.sin(2 * np.pi * tt / 5.5)) * .22
def kick():
    t = t_(.35); return np.sin(2 * np.pi * (48 + 110 * np.exp(-t * 30)) * t) * np.exp(-t * 9) * .9
def rumble(d=2.2):
    t = t_(d); return (np.sin(2 * np.pi * 42 * t) + .5 * np.sin(2 * np.pi * 63 * t)) * np.minimum(1, t / .4) * np.exp(-np.maximum(0, t - 1.6) * 3) * .35
cues = [(0, wind(DUR)), (0, boom() * .6), (.5, riser(1.9)), (2.45, boom()), (2.5, chime(880)), (2.5, shimmer(2.5))]
beat = 60 / 96; t = 3.0
while t < 15.3: cues.append((t, kick() * .55)); t += beat
cues += [(5.2, rumble()), (6.1, rumble()), (7.3, chime(659) * .7), (8.2, chime(988) * .8), (9.0, whoosh(.6)), (12.6, riser(.5)), (13.0, boom() * .8),
         (15.3, whoosh(.8, 300, 3000)), (15.8, boom() * .7), (15.9, chime(784)), (17.0, chime(1175) * .6), (17.0, shimmer(3))]
mix(cues, DUR, "/home/claude/w3/r08.wav", padchord=(110, 164.8, 220, 261.6), padvol=.04)
print("ok")
