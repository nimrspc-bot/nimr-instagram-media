import os, sys
sys.path.insert(0, "/home/claude/w2")
from common import *

CSS = BASE + '''
html,body{width:1080px;height:1350px}
.top{position:absolute;top:52px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center}
.top img{height:132px}
.tag{background:#0a2350;color:#fff;font:800 30px "Cairo";padding:10px 30px;border-radius:40px;display:flex;align-items:center;gap:14px}
.tag b{font:800 28px "Mont";color:#f6c453}
.bg-dark .tag{background:#e3a72f;color:#0a2350}.bg-dark .tag b{color:#0a2350}
.bg-sand .tag{background:#7a4b05}
.foot{position:absolute;left:0;right:0;bottom:0;height:116px;background:linear-gradient(90deg,#0a2350,#124a9c 70%,#1a6fc4);
  display:flex;align-items:center;justify-content:space-between;padding:0 60px;color:#fff}
.foot:before{content:"";position:absolute;left:0;right:0;top:0;height:7px;background:linear-gradient(90deg,#e3a72f,#f6d27c,#e3a72f)}
.foot .ph{font:800 44px "Mont";letter-spacing:1px;display:flex;align-items:center;gap:16px}
.foot .ph svg{width:42px;height:42px;color:#f6c453}
.foot .sl{font:700 27px "Cairo";color:#dbe8fa}
.page{position:absolute;top:205px;left:60px;right:60px;bottom:140px;display:flex;flex-direction:column}
.h1{font:900 76px/1.3 "Cairo"}
.sub{font:700 34px/1.6 "Cairo";color:#3a5070}
.bg-dark .sub{color:#bcd3f0}
.src{margin-top:14px;font:600 21px/1.4 "Cairo";color:#7a8ca5;text-align:right}
.bg-dark .src{color:#8fb0d8}
.series{display:flex;gap:10px;align-items:center}
.series i{width:46px;height:10px;border-radius:6px;background:#c9daef}.series i.on{background:#e3a72f}
.row{display:flex;gap:24px}
.stat{flex:1;text-align:center;border-radius:30px;padding:28px 10px}
.arch{border-radius:200px 200px 34px 34px}
'''

def shell(body, tag, cls="bg-light", src=""):
    logo = "logo_white.png" if cls == "bg-dark" else "logo.png"
    s = ""
    if src: body = body + f'<div class="src">{src}</div>'
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}">
<div class="top"><div class="tag">{tag}</div><img src="file://{A}/{logo}"></div>
<div class="page">{body}</div>{s}
<div class="foot"><div class="ph" dir="ltr">{PHONE}91474750</div><div class="sl">معك في كل خطوة.. نحو مستقبل أكثر أماناً{FLAG}</div></div>
</body></html>'''

def series(i, n):
    return ""
    return '<div class="series">' + "".join(f'<i class="{"on" if j < i else ""}"></i>' for j in range(n)) + '</div>'

