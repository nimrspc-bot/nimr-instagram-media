import sys
sys.path.insert(0, "/home/claude/w1")
from common import FONT, A
from audio import *
DUR = 27.0
html = f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>{FONT}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#040b1c;font-family:Cairo;color:#fff}}
canvas{{position:absolute;inset:0}}
.ov{{position:absolute;left:60px;right:60px;text-align:center;opacity:0}}
.n{{font-family:Mont;font-weight:900;direction:ltr;unicode-bidi:isolate;display:inline-block}}
#t1{{top:300px}}#t1 h1{{font:900 120px/1.2 Cairo;text-shadow:0 10px 40px rgba(0,0,0,.6)}}#t1 p{{font:700 46px Cairo;color:#bcd3f0;margin-top:16px}}
#t2{{top:240px}}#t2 h1{{font:900 82px/1.35 Cairo;text-shadow:0 8px 30px rgba(0,0,0,.7)}}
.st{{top:270px}}.st b{{display:block;font:900 190px/1.05 Mont;color:#f6c453;text-shadow:0 0 50px rgba(246,196,83,.5)}}.st span{{font:800 62px Cairo;text-shadow:0 6px 24px #000}}
.lb{{position:absolute;transform:translate(-50%,-100%);text-align:center;opacity:0;white-space:nowrap}}
.lb b{{display:block;font:900 92px/1 Mont;color:#f6c453;text-shadow:0 0 30px rgba(246,196,83,.55)}}.lb span{{font:800 40px Cairo;color:#fff;text-shadow:0 4px 18px #000}}
#end{{top:560px}}#end img{{height:250px}}#end h2{{font:900 76px/1.3 Cairo;margin-top:30px}}#end p{{font:700 44px Cairo;color:#f6c453;margin-top:10px}}
#end .ph{{margin-top:60px;display:inline-block;background:#e3a72f;color:#0a2350;font:900 74px Mont;letter-spacing:3px;padding:16px 56px;border-radius:70px}}
#logo{{position:absolute;top:70px;left:0;right:0;text-align:center}}#logo img{{height:120px}}
#vig{{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 45%,transparent 55%,rgba(0,0,0,.55));pointer-events:none}}
#fade{{position:absolute;inset:0;background:#040b1c;pointer-events:none}}
</style></head><body>
<div id="vig"></div>
<div id="logo"><img src="file://{A}/logo_white.png"></div>
<div class="ov" id="t1"><h1>كيف تُبنى<br><span style="color:#f6c453">الثقة؟</span></h1><p>بالأرقام.. خطوة بعد خطوة</p></div>
<div class="ov" id="t2"><h1>أرقامٌ تُبنى كما تُبنى<br><span style="color:#f6c453">القلاع العُمانية</span><br><span style="font-size:60px;color:#cfe0f7">حجراً على حجر</span></h1></div>
<div class="ov st" id="l0"><b>2011</b><span>بداية الرحلة</span></div>
<div class="ov st" id="l1"><b dir="ltr">+5,000</b><span>عميل يثقون بنا</span></div>
<div class="ov st" id="l2"><b>6</b><span>دول</span></div>
<div class="ov st" id="l3"><b>10</b><span>فروع في سلطنة عُمان</span></div>
<div class="ov" id="end"><img src="file://{A}/logo_white.png"><h2>نمر العالمية</h2><p>منذ <span class="n">2011</span> · معك في كل خطوة</p><div class="ph" dir="ltr">91474750</div></div>
<div id="fade"></div>
<script type="importmap">{{"imports":{{"three":"file:///home/claude/fonts/node_modules/three/build/three.module.js","three/addons/":"file:///home/claude/fonts/node_modules/three/examples/jsm/"}}}}</script>
<script type="module">
import * as THREE from 'three';import {{EffectComposer}} from 'three/addons/postprocessing/EffectComposer.js';import {{RenderPass}} from 'three/addons/postprocessing/RenderPass.js';
import {{UnrealBloomPass}} from 'three/addons/postprocessing/UnrealBloomPass.js';import {{OutputPass}} from 'three/addons/postprocessing/OutputPass.js';
const W=1080,H=1920,DUR={DUR};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, io=(t,a,b)=>ease(cl((t-a)/(b-a)));
const lerp=(a,b,k)=>a+(b-a)*k;
let rnd=1;const R=()=>{{rnd=(rnd*16807)%2147483647;return rnd/2147483647}};
const cam=new THREE.PerspectiveCamera(48,W/H,.1,400);
const ren=new THREE.WebGLRenderer({{antialias:true,preserveDrawingBuffer:true}});ren.setSize(W,H);ren.setPixelRatio(1);
ren.outputColorSpace=THREE.SRGBColorSpace;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.15;
document.body.insertBefore(ren.domElement,document.body.firstChild);
const sc=new THREE.Scene();sc.background=new THREE.Color(0x040b1c);sc.fog=new THREE.FogExp2(0x061430,0.012);
const comp=new EffectComposer(ren);comp.setSize(W,H);comp.addPass(new RenderPass(sc,cam));const bloom=new UnrealBloomPass(new THREE.Vector2(W/2,H/2),.9,.55,.62);comp.addPass(bloom);comp.addPass(new OutputPass());
sc.add(new THREE.HemisphereLight(0x8fbaff,0x0a1630,.9));
const sun=new THREE.DirectionalLight(0xffe2a8,1.6);sun.position.set(-20,30,15);sc.add(sun);
const rim=new THREE.DirectionalLight(0x3d8bff,1.2);rim.position.set(25,10,-25);sc.add(rim);
const glow=new THREE.PointLight(0xf6c453,40,40,1.6);glow.position.set(0,6,4);sc.add(glow);
// ground + grid
const g=new THREE.Mesh(new THREE.PlaneGeometry(400,400),new THREE.MeshStandardMaterial({{color:0x07142e,roughness:.55,metalness:.25}}));g.rotation.x=-Math.PI/2;sc.add(g);
const grid=new THREE.GridHelper(160,80,0xe3a72f,0x1a4f9c);grid.material.transparent=true;grid.material.opacity=.55;grid.position.y=.01;sc.add(grid);
// stars
const sg=new THREE.BufferGeometry(),sp=[];for(let i=0;i<1500;i++){{const th=R()*Math.PI*2,ph=R()*Math.PI*.42,r=150;sp.push(r*Math.cos(th)*Math.sin(ph),r*Math.cos(ph)*.9+10,r*Math.sin(th)*Math.sin(ph))}}
sg.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));const stars=new THREE.Points(sg,new THREE.PointsMaterial({{color:0xcfe0ff,size:.55,transparent:true,opacity:0,fog:false}}));sc.add(stars);
// phase B: 4 hero bars
const barMat=new THREE.MeshStandardMaterial({{color:0x1667c4,metalness:.55,roughness:.25,emissive:0x0b3d8a,emissiveIntensity:.35}});
const capMat=new THREE.MeshStandardMaterial({{color:0xf6c453,metalness:.8,roughness:.25,emissive:0xe3a72f,emissiveIntensity:1.1}});
const edgeMat=new THREE.LineBasicMaterial({{color:0xf6d27c,transparent:true,opacity:.9}});
const HB=[4,9,6,7.5],bars=[];
HB.forEach((h,i)=>{{const grp=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(2.4,1,2.4),barMat);b.position.y=.5;grp.add(b);
 const c=new THREE.Mesh(new THREE.BoxGeometry(2.6,.25,2.6),capMat);const ed=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(2.4,1,2.4)),edgeMat);b.add(ed);grp.add(c);grp.position.set((i-1.5)*3.3,0,0);sc.add(grp);bars.push({{grp,b,c,h}})}});
// phase C: fort made of chart bars (instanced)
const pieces=[];const add=(x,z,h,kind)=>pieces.push({{x,z,h,kind}});
const S=11; // half size of walls
for(let i=-S;i<=S;i+=1.1){{ for(const [x,z] of [[i,-S],[i,S],[-S,i],[S,i]]){{ if(z===S && Math.abs(x)<2.4) continue; const k=Math.round(i/1.1); add(x,z,4.2+(k%2===0?0.9:0),'wall') }} }}
const ring=(cx,cz,r,h,n)=>{{for(let a=0;a<n;a++){{const th=a/n*Math.PI*2;add(cx+r*Math.cos(th),cz+r*Math.sin(th),h+(a%2?0:.8),'tower')}}}};
for(const [x,z] of [[-S,-S],[S,-S],[-S,S],[S,S]]){{ring(x,z,2.2,7,14);ring(x,z,1.1,7.5,7)}}
ring(0,-3,4.2,10.5,26);ring(0,-3,2.8,11,18);ring(0,-3,1.3,11.5,9);
// gate pillars
add(-2.4,S,6.2,'gate');add(2.4,S,6.2,'gate');
const N=pieces.length;
const geo=new THREE.BoxGeometry(.95,1,.95);geo.translate(0,.5,0);
const im=new THREE.InstancedMesh(geo,new THREE.MeshStandardMaterial({{metalness:.45,roughness:.3,emissive:0x0a2a66,emissiveIntensity:.25}}),N);
const col=new THREE.Color();pieces.forEach((p,i)=>{{col.set(p.kind==='wall'?0x124a9c:p.kind==='gate'?0xe3a72f:(Math.hypot(p.x,p.z+3)<5?0x2a80d8:0x1a62b8));im.setColorAt(i,col);p.d=Math.hypot(p.x,p.z-S)}});
sc.add(im);const dm=new THREE.Object3D();
const caps=new THREE.InstancedMesh(new THREE.BoxGeometry(1.05,.18,1.05),capMat,N);sc.add(caps);
// gate arch (gold torus half)
const arch=new THREE.Mesh(new THREE.TorusGeometry(2.4,.28,16,48,Math.PI),capMat);arch.position.set(0,4.6,S);sc.add(arch);
// flag on keep
const pole=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,3.2),capMat);pole.position.set(0,13.1,-3);sc.add(pole);
const fc=document.createElement('canvas');fc.width=96;fc.height=64;const fx=fc.getContext('2d');
fx.fillStyle='#fff';fx.fillRect(0,0,96,21);fx.fillStyle='#db161b';fx.fillRect(0,21,96,22);fx.fillStyle='#008000';fx.fillRect(0,43,96,21);fx.fillStyle='#db161b';fx.fillRect(0,0,28,64);
const flag=new THREE.Mesh(new THREE.PlaneGeometry(1.8,1.2,12,1),new THREE.MeshBasicMaterial({{map:new THREE.CanvasTexture(fc),side:THREE.DoubleSide}}));flag.position.set(.95,14.1,-3);sc.add(flag);
const fp=flag.geometry.attributes.position;const fp0=fp.array.slice();
// gold dust
const dg=new THREE.BufferGeometry(),dp=[],dd=[];for(let i=0;i<900;i++){{dp.push((R()-.5)*40,R()*22,(R()-.5)*40);dd.push(R())}}
dg.setAttribute('position',new THREE.Float32BufferAttribute(dp,3));const dust=new THREE.Points(dg,new THREE.PointsMaterial({{color:0xf6c453,size:.16,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false}}));sc.add(dust);const dp0=dp.slice();
const v=new THREE.Vector3();
function label(id,obj,y,a){{const e=document.getElementById(id);v.set(obj.position.x,y,obj.position.z).project(cam);
 e.style.left=((v.x+1)/2*W)+'px';e.style.top=((1-v.y)/2*H-20)+'px';e.style.opacity=a;e.style.transform=`translate(-50%,-100%) scale(${{.8+.2*a}})`}}
window.seek=function(t){{
 // camera path
 let cp,ct;
 if(t<12){{const k=io(t,0,12),a=lerp(-.45,.3,k);cp=[Math.sin(a)*lerp(36,34,k),lerp(3,7,k),Math.cos(a)*lerp(36,34,k)+2];ct=[0,lerp(3,5,k),0]}}
 else if(t<21.5){{const k=io(t,12,21.5),a=lerp(.3,1.5,k);cp=[Math.sin(a)*lerp(38,46,k),lerp(8,26,k),Math.cos(a)*lerp(38,46,k)];ct=[0,lerp(5,4,k),lerp(0,-1,k)]}}
 else {{const k=io(t,21.5,27),a=lerp(1.5,1.8,k);cp=[Math.sin(a)*lerp(40,44,k),lerp(24,30,k),Math.cos(a)*lerp(40,44,k)];ct=[0,5,-1]}}
 cam.position.set(...cp);cam.lookAt(...ct);
 // hero bars
 bars.forEach((B,i)=>{{const up=io(t,3+i*2,4.4+i*2),down=io(t,12+i*.25,13.6+i*.25);const h=Math.max(.001,B.h*up*(1-down));
  B.b.scale.y=h;B.b.position.y=h/2;B.c.position.y=h+.12;B.grp.visible=h>.01;
  const e=document.getElementById('l'+i);const a=io(t,3.3+i*2,3.9+i*2)*(1-io(t,4.8+i*2,5.2+i*2));e.style.opacity=a;e.style.transform=`translateY(${{(1-a)*30}}px) scale(${{.92+.08*a}})`;
  B.c.material=capMat; }});
 // fort rising wave
 for(let i=0;i<N;i++){{const p=pieces[i];const s=12.6+p.d*.16+(p.kind==='tower'?.4:0),k=io(t,s,s+1.3);const h=Math.max(.001,p.h*k);
  const vis=k>0.002?1:0.0001;dm.position.set(p.x,0,p.z);dm.scale.set(vis,h,vis);dm.updateMatrix();im.setMatrixAt(i,dm.matrix);
  dm.position.set(p.x,h+.09,p.z);dm.scale.set(vis,vis,vis);dm.updateMatrix();caps.setMatrixAt(i,dm.matrix)}}
 im.instanceMatrix.needsUpdate=true;caps.instanceMatrix.needsUpdate=true;
 const ak=io(t,15.5,17);arch.scale.setScalar(Math.max(.001,ak));
 const fk=io(t,17,18);pole.scale.set(1,Math.max(.001,fk),1);pole.position.y=11.5+1.6*fk;flag.visible=fk>.95;
 for(let j=0;j<fp.count;j++){{const x=fp0[j*3];fp.array[j*3+2]=Math.sin(x*3+t*6)*.12*(x+.9)}};fp.needsUpdate=true;
 // dust & stars
 dust.material.opacity=.85*io(t,13,16);const da=dg.attributes.position;for(let j=0;j<da.count;j++){{da.array[j*3+1]=(dp0[j*3+1]+t*.6*(.5+dd[j]))%22}};da.needsUpdate=true;
 stars.material.opacity=.9*io(t,0,3);glow.intensity=15+70*io(t,13,19)+6*Math.sin(t*3);
 // overlays
 const o=(id,a)=>document.getElementById(id).style.opacity=a;
 o('t1',io(t,.6,1.6)*(1-io(t,2.8,3.4)));o('t2',io(t,14.6,15.6)*(1-io(t,20.6,21.4)));
 o('end',io(t,22.4,23.6));document.getElementById('end').style.transform=`translateY(${{(1-io(t,22.4,23.8))*40}}px)`;
 o('logo',(1-io(t,21.5,22.4)));o('fade',Math.max(1-io(t,0,1.2),.84*io(t,21.8,23)));
 comp.render();
}};
window.seek(0);
</script></body></html>'''
open("/home/claude/w1/r02.html", "w").write(html)
cues = [(0, boom() * .7), (0.3, shimmer(3)), (2.4, riser(1.0))]
for i in range(4): cues += [(3 + i * 2, whoosh(.6, 200, 2500)), (3.9 + i * 2, chime([523, 659, 784, 1046][i]))]
cues += [(11.2, riser(1.6)), (12.6, boom()), (12.8, shimmer(5)), (15.5, chime(1318)), (17, chime(1568) * .7), (21.4, riser(1.2)), (22.5, boom() * .8), (22.6, chime(784)), (22.7, shimmer(3.5))]
mix(cues, DUR, "/home/claude/w1/r02.wav", padchord=(110, 164.8, 220, 277.2), padvol=.045)
print(DUR)
