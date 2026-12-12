import json, sys
sys.path.insert(0,'/home/claude/w4')
from common import FONT
scenes = sys.argv[1].split(',')
sizes = [(s, 1080, 1350) for s in scenes] + [(s, 1080, 1920) for s in scenes] if len(sys.argv) < 3 else [(s, 1080, int(sys.argv[2])) for s in scenes]
jobs = []
for s, w, h in sizes:
    tag = 'p' if h == 1350 else 's'
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONT}
*{{margin:0}}body{{width:{w}px;height:{h}px;overflow:hidden;background:#000}}</style></head><body>
<script>window.CFG={{scene:"{s}",W:{w},H:{h}}};</script>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module" src="stills.js"></script></body></html>'''
    p = f'/home/claude/w4/bg_{s}_{tag}.html'; open(p, 'w').write(html)
    jobs.append(dict(html=p, out=f'/home/claude/w4/out/bg_{s}_{tag}.jpg', w=w, h=h))
json.dump(jobs, open('/home/claude/w4/jobs_bg.json', 'w'))
