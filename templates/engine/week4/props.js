// Week-4 realistic prop library (three.js). All textures drawn on canvas; no external images.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { canvasTex, rr, T } from './lib.js';
export { THREE, RoundedBoxGeometry };

export async function fonts() {
  for (const f of ['900 100px Cairo', '800 100px Cairo', '700 100px Cairo', '600 100px Cairo', '900 100px Mont', '800 100px Mont', '700 100px Mont'])
    await document.fonts.load(f);
}
let SEED = 7; export const R = () => (SEED = (SEED * 16807) % 2147483647) / 2147483647;

export function stage(W, H, o = {}) {
  const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  ren.setSize(W, H); ren.setPixelRatio(1); ren.outputColorSpace = THREE.SRGBColorSpace;
  ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = o.exposure ?? 1.05;
  ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.insertBefore(ren.domElement, document.body.firstChild);
  const sc = new THREE.Scene(); const bg = o.bg ?? 0x1a120c;
  sc.background = new THREE.Color(bg); sc.fog = new THREE.Fog(bg, o.fogNear ?? 1.6, o.fogFar ?? 3.4);
  const pm = new THREE.PMREMGenerator(ren); sc.environment = pm.fromScene(new RoomEnvironment(), .04).texture; sc.environmentIntensity = o.env ?? .55;
  const cam = new THREE.PerspectiveCamera(o.fov ?? 36, W / H, .01, 30);
  const key = new THREE.DirectionalLight(o.keyColor ?? 0xffd9a8, o.key ?? 3.2); key.position.set(...(o.keyPos ?? [-1.2, 1.8, .6])); key.castShadow = true;
  key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -1, right: 1, top: 1, bottom: -1, near: .1, far: 6 }); key.shadow.radius = 6; key.shadow.bias = -.0004;
  sc.add(key); sc.add(new THREE.HemisphereLight(0xbfd6ff, 0x3a2416, o.hemi ?? .55));
  const lamp = new THREE.PointLight(o.lampColor ?? 0xffb066, o.lamp ?? 1.2, 2.5, 2); lamp.position.set(.8, .6, -.5); sc.add(lamp);
  const comp = new EffectComposer(ren); comp.setSize(W, H); comp.addPass(new RenderPass(sc, cam));
  const bokeh = new BokehPass(sc, cam, { focus: .5, aperture: o.aperture ?? .006, maxblur: o.maxblur ?? .006 }); comp.addPass(bokeh); comp.addPass(new OutputPass());
  return { ren, sc, cam, comp, bokeh, key, lamp };
}
export function aim(st, pos, tgt, fov) {
  st.cam.position.set(...pos); if (fov) st.cam.fov = fov; st.cam.updateProjectionMatrix(); st.cam.lookAt(...tgt);
  st.bokeh.uniforms.focus.value = st.cam.position.distanceTo(new THREE.Vector3(...tgt));
}

// ---------- surfaces ----------
export function woodTex(tone = 0) {
  const pal = [['#4a2c18', '#5b3620', '#43271a'], ['#6b4a2e', '#7a5634', '#5e3f25'], ['#2e1d14', '#3a2619', '#2a1a12']][tone];
  const t = canvasTex(THREE, 2048, 2048, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, w, 0); g.addColorStop(0, pal[0]); g.addColorStop(.5, pal[1]); g.addColorStop(1, pal[2]); x.fillStyle = g; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) { const y0 = R() * h, a = .04 + R() * .08; x.strokeStyle = R() < .5 ? `rgba(30,15,6,${a})` : `rgba(150,100,60,${a * .7})`; x.lineWidth = 1 + R() * 3; x.beginPath();
      for (let X = 0; X <= w; X += 32) x.lineTo(X, y0 + Math.sin(X / 260 + i) * 10 + Math.sin(X / 70 + i * 2) * 3); x.stroke(); }
    for (let i = 0; i < 6; i++) { const cx = R() * w, cy = R() * h; for (let r = 4; r < 70; r += 6) { x.strokeStyle = 'rgba(25,12,5,.08)'; x.beginPath(); x.ellipse(cx, cy, r * 2.6, r, 0, 0, 7); x.stroke(); } }
  }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1.5, 1.5); return t;
}
export function marbleTex() {
  const t = canvasTex(THREE, 2048, 2048, (x, w, h) => {
    x.fillStyle = '#eceae6'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 70; i++) { x.strokeStyle = `rgba(${120 + R() * 40},${120 + R() * 40},${130 + R() * 40},${.05 + R() * .15})`; x.lineWidth = .5 + R() * 3; x.beginPath();
      let X = R() * w, Y = R() * h; x.moveTo(X, Y); for (let k = 0; k < 40; k++) { X += (R() - .3) * 90; Y += (R() - .5) * 60; x.lineTo(X, Y); } x.stroke(); }
  }); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
export function desk(sc, tex, size = 5, rough = .42) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshStandardMaterial({ map: tex, roughness: rough }));
  m.rotation.x = -Math.PI / 2; m.receiveShadow = true; sc.add(m); return m;
}

// ---------- paper / documents ----------
export function paper(tex, w = .21, h = .297, color = 0xf4f2ec) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, .0008, h), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: tex, roughness: .85 } : { color, roughness: .9 })));
  m.castShadow = true; m.receiveShadow = true; return m;
}
export function docTex(draw, w = 1024, h = 1448, bg = '#fbfaf6') {
  return canvasTex(THREE, w, h, (x, W, H) => { x.fillStyle = bg; x.fillRect(0, 0, W, H); draw(x, W, H); });
}
// generic invoice texture
export function invoiceTex(no, amount, opts = {}) {
  return docTex((x, w, h) => {
    x.fillStyle = opts.head ?? '#0a2350'; x.fillRect(0, 0, w, 150);
    T(x, opts.title ?? 'فاتورة', w - 70, 100, '800 64px Cairo', '#fff');
    x.font = '700 40px Mont'; x.fillStyle = '#cfe0f7'; x.textAlign = 'left'; x.direction = 'ltr'; x.fillText('No. ' + no, 70, 95);
    T(x, opts.date ?? 'التاريخ: 2025/10/14', w - 70, 240, '600 38px Cairo', '#5a6f8c');
    for (let i = 0; i < 6; i++) { x.fillStyle = i % 2 ? '#f1f4f9' : '#fff'; x.fillRect(60, 300 + i * 90, w - 120, 90); x.fillStyle = '#c9d3e2'; x.fillRect(260, 330 + i * 90, w - 420, 16); x.fillRect(80, 330 + i * 90, 120, 16); }
    x.fillStyle = '#0a2350'; x.fillRect(60, 880, w - 120, 4);
    T(x, 'الإجمالي', w - 80, 970, '800 52px Cairo', '#0a2350');
    x.font = '900 64px Mont'; x.fillStyle = '#0a2350'; x.textAlign = 'left'; x.direction = 'ltr'; x.fillText(amount, 80, 975);
    if (opts.stamp) { x.save(); x.translate(w * .5, 1180); x.rotate(-.2); x.strokeStyle = opts.stampColor ?? 'rgba(190,30,40,.85)'; x.lineWidth = 10; rr(x, -300, -80, 600, 160, 24); x.stroke();
      x.fillStyle = opts.stampColor ?? 'rgba(190,30,40,.85)'; x.font = '900 72px Cairo'; x.textAlign = 'center'; x.direction = 'rtl'; x.fillText(opts.stamp, 0, 26); x.restore(); }
    for (let i = 0; i < 500; i++) { x.fillStyle = `rgba(120,100,70,${R() * .05})`; x.fillRect(R() * w, R() * h, 3 + R() * 30, 2 + R() * 10); }
  });
}
export function stampTex(top, mid, bot, color = 'rgba(176,32,40,.92)') {
  return canvasTex(THREE, 512, 512, (x) => {
    x.clearRect(0, 0, 512, 512); x.translate(256, 256); x.rotate(-.18);
    x.strokeStyle = color; x.lineWidth = 16; x.beginPath(); x.arc(0, 0, 220, 0, 7); x.stroke(); x.lineWidth = 6; x.beginPath(); x.arc(0, 0, 186, 0, 7); x.stroke();
    x.fillStyle = color; x.textAlign = 'center'; x.direction = 'rtl'; x.font = '900 80px Cairo'; x.fillText(mid, 0, 10);
    x.font = '800 34px Cairo'; x.fillText(top, 0, -110); x.font = '800 40px Cairo'; x.fillText(bot, 0, 110);
    x.globalCompositeOperation = 'destination-out';
    for (let i = 0; i < 2600; i++) { x.fillStyle = `rgba(0,0,0,${R() * .6})`; x.fillRect(R() * 512 - 256, R() * 512 - 256, 2 + R() * 4, 2 + R() * 4); }
  });
}
export function decal(tex, size) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.rotation.x = -Math.PI / 2; return m;
}

// ---------- objects ----------
export function stamp() {
  const g = new THREE.Group();
  const b = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .018, 48), new THREE.MeshStandardMaterial({ color: 0x0a2350, metalness: .3, roughness: .35 })); b.position.y = .009; b.castShadow = true; g.add(b);
  const n = new THREE.Mesh(new THREE.CylinderGeometry(.012, .018, .05, 24), new THREE.MeshStandardMaterial({ color: 0xc8901f, metalness: .9, roughness: .25 })); n.position.y = .043; n.castShadow = true; g.add(n);
  const k = new THREE.Mesh(new THREE.SphereGeometry(.026, 32, 24), new THREE.MeshStandardMaterial({ color: 0x6b3f22, roughness: .35 })); k.position.y = .085; k.scale.y = .85; k.castShadow = true; g.add(k);
  return g;
}
export function phone(tex, emissive = .85) {
  const g = new THREE.Group();
  const b = new THREE.Mesh(new RoundedBoxGeometry(.075, .008, .158, 4, .009), new THREE.MeshStandardMaterial({ color: 0x15161a, metalness: .8, roughness: .25 })); b.position.y = .004; b.castShadow = true; g.add(b);
  const s = new THREE.Mesh(new THREE.PlaneGeometry(.069, .148), new THREE.MeshStandardMaterial({ map: tex, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: emissive, roughness: .15, metalness: .1 }));
  s.rotation.x = -Math.PI / 2; s.position.y = .0083; g.add(s); g.screen = s; return g;
}
export function screenTex(draw, w = 600, h = 1250) {
  return canvasTex(THREE, w, h, (x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a2350'); g.addColorStop(1, '#123f86'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    T(x, '9:41', 60, 56, '700 30px Mont', '#fff', 'left'); draw(x, W, H); });
}
export function calculator(display) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(.09, .012, .14, 4, .006), new THREE.MeshStandardMaterial({ color: 0x23262d, roughness: .45, metalness: .2 })); body.position.y = .006; body.castShadow = true; body.receiveShadow = true; g.add(body);
  const dt = canvasTex(THREE, 512, 160, (x, w, h) => { x.fillStyle = '#b9c7a8'; x.fillRect(0, 0, w, h); x.fillStyle = 'rgba(0,0,0,.06)'; x.fillRect(0, 0, w, 14);
    x.font = '700 104px Mont'; x.fillStyle = '#1d2418'; x.textAlign = 'right'; x.direction = 'ltr'; x.fillText(display, w - 26, 124); });
  const d = new THREE.Mesh(new THREE.PlaneGeometry(.074, .023), new THREE.MeshStandardMaterial({ map: dt, roughness: .3 })); d.rotation.x = -Math.PI / 2; d.position.set(0, .0122, -.045); g.add(d);
  const km = [new THREE.MeshStandardMaterial({ color: 0x3a3f49, roughness: .5 }), new THREE.MeshStandardMaterial({ color: 0xd9822b, roughness: .5 }), new THREE.MeshStandardMaterial({ color: 0xe8e8e8, roughness: .5 })];
  for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) { const k = new THREE.Mesh(new RoundedBoxGeometry(.016, .005, .013, 2, .002), km[c == 3 ? 1 : r == 0 ? 2 : 0]); k.position.set(-.03 + c * .02, .0135, -.012 + r * .018); k.castShadow = true; g.add(k); }
  return g;
}
export function coffeeSet() {
  const g = new THREE.Group();
  const prof = []; for (let i = 0; i <= 12; i++) { const k = i / 12; prof.push(new THREE.Vector2(.016 + .016 * Math.pow(k, .7), k * .042)); }
  const cup = new THREE.Mesh(new THREE.LatheGeometry(prof, 48), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .12, clearcoat: 1, side: THREE.DoubleSide })); cup.castShadow = true; g.add(cup);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(.032, .0012, 8, 48), new THREE.MeshStandardMaterial({ color: 0xd4a23a, metalness: 1, roughness: .2 })); rim.rotation.x = Math.PI / 2; rim.position.y = .042; g.add(rim);
  const cof = new THREE.Mesh(new THREE.CircleGeometry(.029, 40), new THREE.MeshStandardMaterial({ color: 0x8a6a2a, roughness: .2 })); cof.rotation.x = -Math.PI / 2; cof.position.y = .034; g.add(cof);
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(.075, .065, .008, 48), new THREE.MeshPhysicalMaterial({ color: 0xfafafa, roughness: .15, clearcoat: 1 })); plate.position.set(.1, .004, .06); plate.castShadow = true; plate.receiveShadow = true; g.add(plate);
  const dm = new THREE.MeshPhysicalMaterial({ color: 0x4a1d0c, roughness: .3, clearcoat: .8 });
  [[.09, .05], [.12, .07], [.1, .085], [.075, .075]].forEach(([a, b], i) => { const d = new THREE.Mesh(new THREE.SphereGeometry(.011, 24, 16), dm); d.scale.set(1, .8, 1.9); d.position.set(a, .016, b); d.rotation.y = i * .9; d.castShadow = true; g.add(d); });
  return g;
}
export function pen(color = 0x0a2350) {
  const p = new THREE.Mesh(new THREE.CylinderGeometry(.005, .005, .14, 24), new THREE.MeshStandardMaterial({ color, metalness: .6, roughness: .3 })); p.rotation.z = Math.PI / 2; p.castShadow = true;
  const tip = new THREE.Mesh(new THREE.CylinderGeometry(.0052, .0052, .03, 24), new THREE.MeshStandardMaterial({ color: 0xc8901f, metalness: 1, roughness: .2 })); tip.position.y = .07; p.add(tip);
  const g = new THREE.Group(); p.position.y = .005; g.add(p); return g;
}
export function folder(color, label, w = .23, h = .31, n = 3) {
  const g = new THREE.Group();
  const lt = canvasTex(THREE, 512, 700, (x, W, H) => { x.fillStyle = color; x.fillRect(0, 0, W, H); x.fillStyle = 'rgba(255,255,255,.9)'; rr(x, 60, 80, W - 120, 150, 16); x.fill();
    let fs = 54; x.font = `800 ${fs}px Cairo`; while (x.measureText(label).width > W - 170 && fs > 24) { fs -= 2; x.font = `800 ${fs}px Cairo`; } T(x, label, W - 90, 155 + fs * .45, `800 ${fs}px Cairo`, '#0a2350'); x.fillStyle = 'rgba(0,0,0,.08)'; for (let i = 0; i < 200; i++) x.fillRect(R() * W, R() * H, 2, 2); });
  for (let i = 0; i < n; i++) { const p = new THREE.Mesh(new THREE.BoxGeometry(w - .01, .0008, h - .01), new THREE.MeshStandardMaterial({ color: 0xf3f0e8, roughness: .9 })); p.position.set((R() - .5) * .01, .002 + i * .0012, (R() - .5) * .01); p.castShadow = true; g.add(p); }
  const cv = new THREE.Mesh(new THREE.BoxGeometry(w, .0015, h), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: lt, roughness: .7 } : { color, roughness: .7 })));
  cv.position.y = .002 + n * .0012 + .001; cv.castShadow = true; cv.receiveShadow = true; g.add(cv); return g;
}
export function coin(r = .013) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, .0022, 40), new THREE.MeshStandardMaterial({ color: 0xf0c868, metalness: 1, roughness: .2 })); m.castShadow = true; return m;
}
export function goldBar() {
  const s = new THREE.Shape(); s.moveTo(-.04, -.018); s.lineTo(.04, -.018); s.lineTo(.034, .018); s.lineTo(-.034, .018); s.closePath();
  const geo = new THREE.ExtrudeGeometry(s, { depth: .02, bevelEnabled: true, bevelSize: .002, bevelThickness: .002, bevelSegments: 3 }); geo.center();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0xf0c25a, metalness: 1, roughness: .18 })); m.rotation.x = -Math.PI / 2; m.castShadow = true;
  const g = new THREE.Group(); m.position.y = .011; m.rotation.z = 0; g.add(m);
  // engraving
  const et = canvasTex(THREE, 512, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(120,80,10,.55)'; x.font = '800 70px Mont'; x.textAlign = 'center'; x.fillText('999.9', w / 2, 110); x.font = '700 48px Mont'; x.fillText('FINE GOLD', w / 2, 190); });
  const e = new THREE.Mesh(new THREE.PlaneGeometry(.058, .029), new THREE.MeshBasicMaterial({ map: et, transparent: true, depthWrite: false })); e.rotation.x = -Math.PI / 2; e.position.y = .0225; g.add(e);
  return g;
}
export function bankCard(text = 'NIMR BANK') {
  const t = canvasTex(THREE, 856, 540, (x, w, h) => { const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#0d2c63'); g.addColorStop(1, '#1677d6'); x.fillStyle = g; rr(x, 0, 0, w, h, 40); x.fill();
    x.fillStyle = '#e3c06a'; rr(x, 80, 180, 120, 92, 14); x.fill(); x.font = '600 52px Mont'; x.fillStyle = 'rgba(255,255,255,.9)'; x.fillText('••••  ••••  ••••  2026', 80, 380); x.font = '800 40px Mont'; x.fillText(text, 80, 110); });
  const m = new THREE.Mesh(new RoundedBoxGeometry(.0856, .0012, .054, 2, .0005), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: t, roughness: .3, metalness: .2 } : { color: 0x0d2c63 })));
  m.position.y = .0006; m.castShadow = true; const g = new THREE.Group(); g.add(m); return g;
}
export function keyWithTag(label) {
  const g = new THREE.Group(); const brass = new THREE.MeshStandardMaterial({ color: 0xc9a14a, metalness: 1, roughness: .3 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(.012, .0022, 12, 32), brass); ring.rotation.x = Math.PI / 2; ring.position.set(0, .003, 0); g.add(ring);
  const shaft = new THREE.Mesh(new THREE.BoxGeometry(.05, .003, .007), brass); shaft.position.set(.036, .003, 0); shaft.castShadow = true; g.add(shaft);
  for (let i = 0; i < 3; i++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.005, .003, .006), brass); b.position.set(.045 + i * .008, .003, .006); g.add(b); }
  const tt = canvasTex(THREE, 400, 220, (x, w, h) => { x.fillStyle = '#f5ecd6'; rr(x, 0, 0, w, h, 30); x.fill(); T(x, label, w - 30, 140, '800 62px Cairo', '#0a2350'); });
  const tag = new THREE.Mesh(new THREE.BoxGeometry(.06, .001, .033), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: tt, roughness: .8 } : { color: 0xf5ecd6 })));
  tag.position.set(-.045, .001, .012); tag.rotation.y = .3; tag.castShadow = true; g.add(tag);
  return g;
}
// Omani silver tray with engraved eight-point-star pattern (bump + roughness from canvas)
export function silverTray(r = .2) {
  const pat = canvasTex(THREE, 1024, 1024, (x, w, h) => {
    x.fillStyle = '#8a8a8a'; x.fillRect(0, 0, w, h); x.translate(w / 2, h / 2);
    x.strokeStyle = '#ffffff'; x.lineWidth = 6;
    for (let ring = 0; ring < 4; ring++) { x.beginPath(); x.arc(0, 0, 120 + ring * 110, 0, 7); x.stroke(); }
    const star = (cx, cy, s) => { for (let k = 0; k < 2; k++) { x.save(); x.translate(cx, cy); x.rotate(k * Math.PI / 4); x.strokeRect(-s, -s, 2 * s, 2 * s); x.restore(); } };
    star(0, 0, 70); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; star(Math.cos(a) * 175, Math.sin(a) * 175, 32); }
    for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; star(Math.cos(a) * 395, Math.sin(a) * 395, 26); x.beginPath(); x.arc(Math.cos(a + .2) * 290, Math.sin(a + .2) * 290, 12, 0, 7); x.stroke(); }
    for (let i = 0; i < 48; i++) { const a = i * Math.PI / 24; x.beginPath(); x.moveTo(Math.cos(a) * 450, Math.sin(a) * 450); x.lineTo(Math.cos(a) * 490, Math.sin(a) * 490); x.stroke(); }
  });
  pat.colorSpace = THREE.NoColorSpace;
  const mat = new THREE.MeshStandardMaterial({ color: 0xd9dade, metalness: 1, roughness: .22, bumpMap: pat, bumpScale: 1.2, roughnessMap: pat });
  const prof = [new THREE.Vector2(0, 0), new THREE.Vector2(r * .92, 0), new THREE.Vector2(r * .97, .006), new THREE.Vector2(r, .014), new THREE.Vector2(r * .985, .016), new THREE.Vector2(r * .95, .008), new THREE.Vector2(0, .008)];
  const rim = new THREE.Mesh(new THREE.LatheGeometry(prof, 96), new THREE.MeshStandardMaterial({ color: 0xd9dade, metalness: 1, roughness: .2 })); rim.castShadow = true; rim.receiveShadow = true;
  const top = new THREE.Mesh(new THREE.CircleGeometry(r * .93, 96), mat); top.rotation.x = -Math.PI / 2; top.position.y = .0081; top.receiveShadow = true;
  const g = new THREE.Group(); g.add(rim, top); return g;
}
// Omani mandoos: wooden chest with brass studs and plates; returns {g, lid}
export function mandoos(w = .34, d = .22, h = .17) {
  const wt = woodTex(2); wt.repeat.set(.5, .5);
  const wm = new THREE.MeshStandardMaterial({ map: wt, color: 0x9a5a34, roughness: .45 });
  const brass = new THREE.MeshStandardMaterial({ color: 0xd2a64a, metalness: 1, roughness: .28 });
  const g = new THREE.Group();
  const th = .012; const box = new THREE.Group(); g.add(box);
  const part = (W, H, D, x, y, z) => { const m = new THREE.Mesh(new THREE.BoxGeometry(W, H, D), wm); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; box.add(m); };
  part(w, th, d, 0, th / 2, 0); part(w, h, th, 0, h / 2, d / 2 - th / 2); part(w, h, th, 0, h / 2, -d / 2 + th / 2); part(th, h, d, w / 2 - th / 2, h / 2, 0); part(th, h, d, -w / 2 + th / 2, h / 2, 0);
  // brass bands + studs on the front
  const band = (y) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w + .002, .012, .002), brass); b.position.set(0, y, d / 2 + .001); box.add(b); };
  band(.03); band(h - .02);
  const sg = new THREE.SphereGeometry(.0035, 12, 8);
  for (let i = 0; i < 15; i++) for (const y of [.055, .09, .125]) { const s = new THREE.Mesh(sg, brass); s.position.set(-w / 2 + .03 + i * (w - .06) / 14, y, d / 2 + .001); box.add(s); }
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(.028, .028, .003, 8), brass); plate.rotation.x = Math.PI / 2; plate.rotation.y = Math.PI / 8; plate.position.set(0, h - .045, d / 2 + .002); box.add(plate);
  // feet
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const f = new THREE.Mesh(new THREE.CylinderGeometry(.012, .009, .02, 16), wm); f.position.set(sx * (w / 2 - .02), -.01, sz * (d / 2 - .02)); f.castShadow = true; box.add(f); }
  box.position.y = .02;
  // lid hinged at back
  const lid = new THREE.Group(); lid.position.set(0, h + .02, -d / 2); g.add(lid);
  const lt = new THREE.Mesh(new THREE.BoxGeometry(w + .008, .018, d + .008), wm); lt.position.set(0, .009, d / 2); lt.castShadow = lt.receiveShadow = true; lid.add(lt);
  for (let i = 0; i < 15; i++) { const s = new THREE.Mesh(sg, brass); s.position.set(-w / 2 + .03 + i * (w - .06) / 14, .019, d / 2 + .06); lid.add(s); }
  const lb = new THREE.Mesh(new THREE.BoxGeometry(w + .01, .006, .012), brass); lb.position.set(0, .009, d + .004); lid.add(lb);
  return { g, lid, inner: { w: w - 2 * th, d: d - 2 * th, h } };
}
