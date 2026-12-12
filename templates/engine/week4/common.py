A = "/home/claude/w1/assets"
FONTS = "/home/claude/fonts/node_modules/@fontsource"

def ff(fam, pkg, subsets, weights):
    out = ""
    for s, rng in subsets:
        for w in weights:
            out += f'@font-face{{font-family:"{fam}";src:url("file://{FONTS}/{pkg}/files/{pkg}-{s}-{w}-normal.woff2");font-weight:{w};unicode-range:{rng};}}\n'
    return out

FONT = ff("Cairo", "cairo", [("arabic", "U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+060C"), ("latin", "U+0000-00FF,U+2000-206F,U+2190-21FF")], [400, 600, 700, 800, 900]) + \
       ff("Mont", "montserrat", [("latin", "U+0000-00FF,U+2000-206F")], [400, 500, 600, 700, 800, 900])

PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>'

I = {
 "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "pen": '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
 "book": '<path d="M4 4h6a3 3 0 0 1 2 1 3 3 0 0 1 2-1h6v15h-6a2 2 0 0 0-2 2 2 2 0 0 0-2-2H4z"/><path d="M12 5v16"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "warn": '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17v.1"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4M8 13v-2M11 13V9M14 13v-3"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
 "x": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6M15 9l-6 6"/>',
 "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "doc": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h5"/>',
 "coin": '<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/>',
 "chart": '<path d="M4 20V4M4 20h16"/><path d="m7 15 4-4 3 3 5-6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14a5 5 0 0 1 5.5 5"/>',
 "bank": '<path d="M3 10 12 4l9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
 "wallet": '<rect x="3" y="6" width="18" height="14" rx="2"/><path d="M3 10h18M16 15h2"/>',
 "q": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6V14M12 17v.1"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
}
def ic(n, sw=2, color="currentColor"):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'

FLAG = '<span class="flag"><i></i><i></i><i></i></span>'

BASE = FONT + f'''
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:"Cairo";color:#0a2350;position:relative;overflow:hidden}}
.n{{font-family:"Mont";font-weight:800;unicode-bidi:isolate;direction:ltr;display:inline-block}}
.hl{{color:#1667c4}} .gd{{color:#e3a72f}}
.flag{{display:inline-flex;flex-direction:column;width:14px;height:34px;border-radius:3px;overflow:hidden;margin-inline-start:14px;box-shadow:0 0 0 2px rgba(255,255,255,.6);vertical-align:middle}}
.flag i{{flex:1}}.flag i:nth-child(1){{background:#fff}}.flag i:nth-child(2){{background:#db161b}}.flag i:nth-child(3){{background:#008000}}
.bg-light{{background:url("file://{A}/pat_light.svg") 0 0/120px 120px, radial-gradient(120% 80% at 80% 0%,#d9ecff 0%,#f4f9ff 55%,#fff 100%)}}
.bg-dark{{color:#fff;background:url("file://{A}/pat_dark.svg") 0 0/120px 120px, linear-gradient(160deg,#071735 0%,#0b2b62 55%,#1458a8 100%)}}
.bg-sand{{background:url("file://{A}/pat_gold.svg") 0 0/140px 140px, radial-gradient(120% 80% at 20% 0%,#fff3da 0%,#fffaf0 55%,#fff 100%)}}
.card{{background:#fff;border:2px solid #dfe9f5;border-radius:34px;padding:38px 46px;box-shadow:0 14px 40px rgba(10,35,80,.08)}}
.bg-dark .card{{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.16);box-shadow:none}}
.lbl{{display:flex;align-items:center;gap:14px;font:800 40px "Cairo";margin-bottom:14px}}
.lbl svg{{width:44px;height:44px;color:#1677d6;flex:none}}
.en{{font:500 28px/1.5 "Mont";color:#5a6f8c;direction:ltr;text-align:left}}
.en b{{color:#1667c4}}
'''
