import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { cl, ease, eo, back, io, lerp, L3, hn, canvasTex, rr, T, caption } from './lib.js';

const W = 1080, H = 1920, DUR = window.DUR;
await document.fonts.load('900 100px Cairo'); await document.fonts.load('800 100px Cairo'); await document.fonts.load('700 100px Cairo');
await document.fonts.load('900 100px Mont'); await document.fonts.load('700 100px Mont');

const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setSize(W, H); ren.setPixelRatio(1); ren.outputColorSpace = THREE.SRGBColorSpace;
ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = 1.05;
ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.insertBefore(ren.domElement, document.body.firstChild);
const sc = new THREE.Scene(); sc.background = new THREE.Color(0x1a120c); sc.fog = new THREE.Fog(0x1a120c, 1.6, 3.2);
const pm = new THREE.PMREMGenerator(ren); sc.environment = pm.fromScene(new RoomEnvironment(), .04).texture; sc.environmentIntensity = .55;
const cam = new THREE.PerspectiveCamera(38, W / H, .01, 20);

// lights: warm window key + cool fill
const key = new THREE.DirectionalLight(0xffd9a8, 3.2); key.position.set(-1.2, 1.8, .6); key.castShadow = true;
key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -1, right: 1, top: 1, bottom: -1, near: .1, far: 5 }); key.shadow.radius = 6; key.shadow.bias = -.0004;
sc.add(key); sc.add(new THREE.HemisphereLight(0xbfd6ff, 0x3a2416, .55));
const lamp = new THREE.PointLight(0xffb066, 1.2, 2.5, 2); lamp.position.set(.8, .6, -.5); sc.add(lamp);

// ---------- textures ----------
const wood = canvasTex(THREE, 2048, 2048, (x, w, h) => {
  const g = x.createLinearGradient(0, 0, w, 0); g.addColorStop(0, '#4a2c18'); g.addColorStop(.5, '#5b3620'); g.addColorStop(1, '#43271a'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 900; i++) { const y0 = R() * h, a = .04 + R() * .08; x.strokeStyle = R() < .5 ? `rgba(30,15,6,${a})` : `rgba(140,90,50,${a * .7})`; x.lineWidth = 1 + R() * 3; x.beginPath();
    for (let X = 0; X <= w; X += 32) x.lineTo(X, y0 + Math.sin(X / 260 + i) * 10 + Math.sin(X / 70 + i * 2) * 3); x.stroke(); }
  for (let i = 0; i < 6; i++) { const cx = R() * w, cy = R() * h; for (let r = 4; r < 70; r += 6) { x.strokeStyle = 'rgba(25,12,5,.08)'; x.beginPath(); x.ellipse(cx, cy, r * 2.6, r, 0, 0, 7); x.stroke(); } }
}); wood.wrapS = wood.wrapT = THREE.RepeatWrapping; wood.repeat.set(1.5, 1.5);

const calTex = canvasTex(THREE, 1024, 1152, (x, w, h) => {
  x.fillStyle = '#fbf8f2'; x.fillRect(0, 0, w, h);
  // Muttrah corniche at dusk (illustration)
  const ih = 600; const sky = x.createLinearGradient(0, 0, 0, ih); sky.addColorStop(0, '#24386b'); sky.addColorStop(.45, '#c8735a'); sky.addColorStop(.75, '#f2b36b'); sky.addColorStop(1, '#f7d49a'); x.fillStyle = sky; x.fillRect(0, 0, w, ih);
  const sg = x.createRadialGradient(760, 300, 10, 760, 300, 220); sg.addColorStop(0, 'rgba(255,236,190,1)'); sg.addColorStop(.25, 'rgba(255,210,140,.7)'); sg.addColorStop(1, 'rgba(255,190,120,0)'); x.fillStyle = sg; x.fillRect(0, 0, w, ih);
  const mount = (base, amp, col, seed) => { x.fillStyle = col; x.beginPath(); x.moveTo(0, ih); for (let X = 0; X <= w; X += 8) x.lineTo(X, base - Math.abs(Math.sin(X / 90 + seed)) * amp - Math.sin(X / 37 + seed * 3) * amp * .25); x.lineTo(w, ih); x.fill(); };
  mount(330, 90, '#8a5a48', 1); mount(380, 80, '#6e4636', 4);
  // fort on hill (left)
  x.fillStyle = '#5c3a2c'; x.beginPath(); x.moveTo(40, 430); x.quadraticCurveTo(170, 300, 320, 430); x.fill();
  x.fillStyle = '#e9d6b8'; x.fillRect(130, 300, 110, 70); x.fillRect(118, 280, 34, 90); x.fillRect(222, 284, 30, 86);
  for (let i = 0; i < 5; i++) x.fillRect(132 + i * 22, 292, 12, 10); x.fillStyle = '#7b5a40'; x.fillRect(178, 330, 14, 24);
  // buildings row
  let bx = 0; let s = 3; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  while (bx < w) { const bw = 60 + R() * 70, bh = 60 + R() * 70; x.fillStyle = R() < .7 ? '#f6efe3' : '#e8dcc8'; x.fillRect(bx, 470 - bh, bw - 4, bh + 20);
    x.fillStyle = 'rgba(40,80,140,.65)'; for (let j = 0; j < Math.floor(bw / 22); j++) { x.beginPath(); x.moveTo(bx + 8 + j * 20, 470 - bh + 34); x.lineTo(bx + 8 + j * 20, 470 - bh + 22); x.quadraticCurveTo(bx + 14 + j * 20, 470 - bh + 12, bx + 20 + j * 20, 470 - bh + 22); x.lineTo(bx + 20 + j * 20, 470 - bh + 34); x.fill(); }
    bx += bw; }
  // mosque dome + minaret
  x.fillStyle = '#f6efe3'; x.fillRect(560, 400, 140, 80); x.fillStyle = '#2aa79b'; x.beginPath(); x.arc(630, 400, 52, Math.PI, 0); x.fill();
  x.fillStyle = '#f6efe3'; x.fillRect(720, 300, 24, 180); x.fillStyle = '#2aa79b'; x.beginPath(); x.moveTo(716, 300); x.quadraticCurveTo(732, 250, 748, 300); x.fill();
  // corniche + lamps
  x.fillStyle = '#d9cbb4'; x.fillRect(0, 488, w, 18);
  for (let X = 30; X < w; X += 90) { x.fillStyle = '#2c2c34'; x.fillRect(X, 440, 4, 50); x.fillStyle = '#ffd27a'; x.shadowColor = '#ffd27a'; x.shadowBlur = 18; x.beginPath(); x.arc(X + 2, 440, 6, 0, 7); x.fill(); x.shadowBlur = 0; }
  // sea
  const sea = x.createLinearGradient(0, 506, 0, ih); sea.addColorStop(0, '#2f5f96'); sea.addColorStop(1, '#173663'); x.fillStyle = sea; x.fillRect(0, 506, w, ih - 506);
  x.strokeStyle = 'rgba(255,215,150,.35)'; x.lineWidth = 3; for (let i = 0; i < 18; i++) { const y = 520 + i * 5; x.beginPath(); x.moveTo(690 + Math.sin(i) * 20, y); x.lineTo(830 - Math.cos(i) * 25, y); x.stroke(); }
  // dhow
  x.fillStyle = '#6b3f22'; x.beginPath(); x.moveTo(240, 560); x.quadraticCurveTo(320, 590, 420, 556); x.lineTo(400, 572); x.quadraticCurveTo(320, 596, 252, 572); x.fill();
  x.fillStyle = '#f4ead7'; x.beginPath(); x.moveTo(330, 470); x.lineTo(392, 552); x.lineTo(300, 552); x.fill(); x.strokeStyle = '#4a2b17'; x.lineWidth = 4; x.beginPath(); x.moveTo(330, 470); x.lineTo(330, 560); x.stroke();
  // page
  x.fillStyle = '#0a2350'; x.fillRect(0, ih, w, 10);
  T(x, 'يناير', 940, ih + 120, '800 84px Cairo', '#0a2350');
  T(x, 'الجمعة', 940, ih + 210, '700 54px Cairo', '#5a6f8c');
  x.font = '900 360px Mont'; x.fillStyle = '#0a2350'; x.textAlign = 'center'; x.direction = 'ltr'; x.fillText('1', 300, ih + 400);
  x.font = '800 90px Mont'; x.fillStyle = '#c8901f'; x.textAlign = 'right'; x.fillText('2027', 940, ih + 340);
  T(x, 'كورنيش مطرح', 940, ih + 450, '700 40px Cairo', '#8a9bb3');
  // binder holes
  x.fillStyle = '#c9c4bb'; for (let i = 0; i < 9; i++) { x.beginPath(); x.arc(120 + i * 100, 18, 9, 0, 7); x.fill(); }
});

const paperTex = canvasTex(THREE, 1024, 1448, (x, w, h) => {
  x.fillStyle = '#fbfaf6'; x.fillRect(0, 0, w, h);
  T(x, 'ملخص قرار', w - 90, 150, '700 44px Cairo', '#5a6f8c');
  T(x, 'قرار جهاز الضرائب رقم', w - 90, 250, '800 62px Cairo', '#0a2350');
  x.font = '900 96px Mont'; x.fillStyle = '#0a2350'; x.textAlign = 'right'; x.direction = 'ltr'; x.fillText('180/2026', w - 90, 370);
  x.fillStyle = '#e3a72f'; x.fillRect(w - 380, 400, 290, 8);
  T(x, 'خصم المصروفات التي تتحملها المنشأة', w - 90, 500, '700 46px Cairo', '#1b2b45');
  T(x, 'تنفيذاً لقرارات جهات حكومية', w - 90, 566, '700 46px Cairo', '#1b2b45');
  const items = ['لازمة لمزاولة النشاط', 'يسمح رئيس الجهاز بخصمها', 'ليست نتيجة إخلال بأي التزام'];
  items.forEach((s, i) => { const y = 700 + i * 120; x.fillStyle = '#0a2350'; x.beginPath(); x.arc(w - 120, y - 16, 34, 0, 7); x.fill();
    x.font = '800 40px Mont'; x.fillStyle = '#fff'; x.textAlign = 'center'; x.direction = 'ltr'; x.fillText(String(i + 1), w - 120, y - 2); T(x, s, w - 180, y, '700 48px Cairo', '#1b2b45'); });
  x.fillStyle = 'rgba(255,214,80,.55)'; x.fillRect(110, 1050, w - 200, 76);
  T(x, 'يُعمل به من 1 يناير 2027', w - 110, 1105, '800 52px Cairo', '#0a2350');
  x.fillStyle = '#d8dee8'; for (let i = 0; i < 4; i++) x.fillRect(110 + (i % 2) * 120, 1200 + i * 40, w - 220 - (i % 2) * 120, 14);
});

const stampTex = canvasTex(THREE, 512, 512, (x, w, h) => {
  x.clearRect(0, 0, w, h); x.translate(256, 256); x.rotate(-.18);
  x.strokeStyle = 'rgba(176,32,40,.92)'; x.lineWidth = 16; x.beginPath(); x.arc(0, 0, 220, 0, 7); x.stroke(); x.lineWidth = 6; x.beginPath(); x.arc(0, 0, 186, 0, 7); x.stroke();
  x.fillStyle = 'rgba(176,32,40,.92)'; x.textAlign = 'center'; x.direction = 'rtl'; x.font = '900 86px Cairo'; x.fillText('ساري', 0, -6); x.font = '900 70px Mont'; x.direction = 'ltr'; x.fillText('2027', 0, 86);
  x.font = '800 34px Cairo'; x.direction = 'rtl'; x.fillText('نمر العالمية', 0, -120);
  // ink texture
  x.globalCompositeOperation = 'destination-out'; let s = 9; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 2600; i++) { x.fillStyle = `rgba(0,0,0,${R() * .6})`; x.fillRect(R() * 512 - 256, R() * 512 - 256, 2 + R() * 4, 2 + R() * 4); }
});

const phoneTex = canvasTex(THREE, 600, 1250, (x, w, h) => {
  const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#0a2350'); g.addColorStop(1, '#123f86'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  T(x, '9:41', 70, 60, '700 30px Mont', '#fff', 'left');
  T(x, 'الفاتورة الإلكترونية', w - 50, 150, '800 46px Cairo', '#fff');
  x.fillStyle = '#fff'; rr(x, 40, 200, w - 80, 520, 28); x.fill();
  T(x, 'فاتورة ضريبية', w - 80, 270, '800 36px Cairo', '#0a2350');
  x.fillStyle = '#e8eef7'; for (let i = 0; i < 4; i++) { x.fillRect(260, 310 + i * 52, w - 340, 20); }
  // QR-like code
  let s = 5; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 21; i++) for (let j = 0; j < 21; j++) if (R() < .5 || (i < 7 && j < 7) || (i < 7 && j > 13) || (i > 13 && j < 7)) { const fd = (i < 7 && j < 7) || (i < 7 && j > 13) || (i > 13 && j < 7); if (!fd || (i % 6 == 0 || j % 6 == 0 || (i > 1 && i < 5 && j > 1 && j < 5) || (i > 1 && i < 5 && j > 15 && j < 19) || (i > 15 && i < 19 && j > 1 && j < 5) || (j == 20 || i == 20 || j == 14 || i == 14))) { x.fillStyle = '#0a2350'; x.fillRect(70 + j * 8.5, 310 + i * 8.5, 8.5, 8.5); } }
  x.fillStyle = '#1f9d55'; rr(x, 70, 560, w - 140, 110, 22); x.fill(); T(x, '✓ صادرة عبر نظام معتمد', w - 100, 628, '800 34px Cairo', '#fff');
  T(x, 'مواعيد الإلزام', w - 50, 800, '800 38px Cairo', '#f6c453');
  [['1 أبريل 2027', 'التوريدات السنوية أكثر من 5 ملايين ر.ع.'], ['1 أكتوبر 2027', 'بقية المكلفين']].forEach(([d, s2], i) => {
    const y = 880 + i * 170; x.fillStyle = i ? '#7fb6ff' : '#f6c453'; x.beginPath(); x.arc(w - 70, y - 10, 14, 0, 7); x.fill();
    if (!i) { x.fillRect(w - 72, y + 4, 4, 160); }
    T(x, d, w - 110, y, '900 44px Cairo', '#fff'); T(x, s2, w - 110, y + 56, '600 28px Cairo', '#cfe0f7'); });
});

const bookTex = canvasTex(THREE, 768, 1084, (x, w, h) => {
  const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, '#0d2c63'); g.addColorStop(1, '#061733'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.strokeStyle = '#e3a72f'; x.lineWidth = 10; x.beginPath(); x.moveTo(170, 760); x.lineTo(170, 380); x.quadraticCurveTo(170, 200, 384, 150); x.quadraticCurveTo(598, 200, 598, 380); x.lineTo(598, 760); x.stroke();
  x.font = '900 150px Mont'; x.fillStyle = '#fff'; x.textAlign = 'center'; x.direction = 'ltr'; x.fillText('IFRS', 384, 440);
  x.font = '700 60px Mont'; x.fillStyle = '#cfe0f7'; x.fillText('for SMEs', 384, 520);
  x.font = '900 52px Cairo'; x.direction = 'rtl'; x.fillStyle = '#f6c453'; x.fillText('الإصدار الثالث', 384, 640);
  x.font = '700 38px Cairo'; x.fillStyle = '#fff'; x.fillText('للمنشآت الصغيرة والمتوسطة', 384, 900);
  x.font = '700 34px Cairo'; x.fillStyle = '#9fb6d6'; x.fillText('يُطبَّق من 1 يناير 2027', 384, 970);
});

// ---------- objects ----------
const desk = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshStandardMaterial({ map: wood, roughness: .42, metalness: 0 }));
desk.rotation.x = -Math.PI / 2; desk.receiveShadow = true; sc.add(desk);

// calendar (tent)
const cal = new THREE.Group(); sc.add(cal); cal.position.set(-.30, 0, -.30); cal.rotation.y = .32;
const calW = .26, calH = .29;
const calFront = new THREE.Mesh(new THREE.BoxGeometry(calW, calH, .004), [0, 0, 0, 0, 1, 0].map(i => i ? new THREE.MeshStandardMaterial({ map: calTex, roughness: .7 }) : new THREE.MeshStandardMaterial({ color: 0x2a2a2a, roughness: .6 })));
calFront.position.set(0, calH / 2 * Math.sin(1.2), .05); calFront.rotation.x = -(Math.PI / 2 - 1.2); calFront.castShadow = true; cal.add(calFront);
const calBack = new THREE.Mesh(new THREE.BoxGeometry(calW, calH, .004), new THREE.MeshStandardMaterial({ color: 0x1b1b1f, roughness: .6 }));
calBack.position.set(0, calH / 2 * Math.sin(1.2), -.05); calBack.rotation.x = (Math.PI / 2 - 1.2); calBack.castShadow = true; cal.add(calBack);
const ringM = new THREE.MeshStandardMaterial({ color: 0xc0c0c8, metalness: 1, roughness: .25 });
for (let i = 0; i < 7; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(.009, .0018, 8, 20), ringM); r.position.set(-.1 + i * .033, calH * Math.sin(1.2) + .002, 0); r.rotation.y = Math.PI / 2; cal.add(r); }

// decree paper
const paper = new THREE.Mesh(new THREE.BoxGeometry(.21, .0008, .297), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: paperTex, roughness: .85 } : { color: 0xf4f2ec, roughness: .9 })));
paper.castShadow = true; paper.receiveShadow = true; sc.add(paper);
const imprint = new THREE.Mesh(new THREE.PlaneGeometry(.095, .095), new THREE.MeshBasicMaterial({ map: stampTex, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
imprint.rotation.x = -Math.PI / 2; paper.add(imprint); imprint.position.set(-.05, .0006, .112);
// stamp
const stamp = new THREE.Group(); sc.add(stamp);
const sBase = new THREE.Mesh(new THREE.CylinderGeometry(.05, .05, .018, 48), new THREE.MeshStandardMaterial({ color: 0x0a2350, metalness: .3, roughness: .35 })); sBase.position.y = .009; sBase.castShadow = true; stamp.add(sBase);
const sNeck = new THREE.Mesh(new THREE.CylinderGeometry(.012, .018, .05, 24), new THREE.MeshStandardMaterial({ color: 0xc8901f, metalness: .9, roughness: .25 })); sNeck.position.y = .043; sNeck.castShadow = true; stamp.add(sNeck);
const sKnob = new THREE.Mesh(new THREE.SphereGeometry(.026, 32, 24), new THREE.MeshStandardMaterial({ color: 0x6b3f22, roughness: .35 })); sKnob.position.y = .085; sKnob.scale.y = .85; sKnob.castShadow = true; stamp.add(sKnob);

// phone
const phone = new THREE.Group(); sc.add(phone);
const pBody = new THREE.Mesh(new RoundedBoxGeometry(.075, .008, .158, 4, .009), new THREE.MeshStandardMaterial({ color: 0x15161a, metalness: .8, roughness: .25 })); pBody.position.y = .004; pBody.castShadow = true; phone.add(pBody);
const pScr = new THREE.Mesh(new THREE.PlaneGeometry(.069, .148), new THREE.MeshStandardMaterial({ map: phoneTex, emissive: 0xffffff, emissiveMap: phoneTex, emissiveIntensity: .85, roughness: .15, metalness: .1 }));
pScr.rotation.x = -Math.PI / 2; pScr.position.y = .0083; phone.add(pScr);

// book
const book = new THREE.Group(); sc.add(book);
const pagesM = new THREE.MeshStandardMaterial({ color: 0xf1ece0, roughness: .9 }), coverM = new THREE.MeshStandardMaterial({ map: bookTex, roughness: .5 }), navyM = new THREE.MeshStandardMaterial({ color: 0x0a2350, roughness: .5 });
const bBody = new THREE.Mesh(new THREE.BoxGeometry(.17, .026, .24), [pagesM, navyM, coverM, navyM, pagesM, pagesM]); bBody.position.y = .013; bBody.castShadow = true; bBody.receiveShadow = true; book.add(bBody);

// Omani coffee cup + dates on a saucer
const decor = new THREE.Group(); sc.add(decor); decor.position.set(.36, 0, -.30);
const prof = []; for (let i = 0; i <= 12; i++) { const k = i / 12; prof.push(new THREE.Vector2(.016 + .016 * Math.pow(k, .7), k * .042)); }
const cup = new THREE.Mesh(new THREE.LatheGeometry(prof, 48), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .12, clearcoat: 1, side: THREE.DoubleSide })); cup.castShadow = true; decor.add(cup);
const rim = new THREE.Mesh(new THREE.TorusGeometry(.032, .0012, 8, 48), new THREE.MeshStandardMaterial({ color: 0xd4a23a, metalness: 1, roughness: .2 })); rim.rotation.x = Math.PI / 2; rim.position.y = .042; decor.add(rim);
const coffee = new THREE.Mesh(new THREE.CircleGeometry(.029, 40), new THREE.MeshStandardMaterial({ color: 0x8a6a2a, roughness: .2 })); coffee.rotation.x = -Math.PI / 2; coffee.position.y = .034; decor.add(coffee);
const plate = new THREE.Mesh(new THREE.CylinderGeometry(.075, .065, .008, 48), new THREE.MeshPhysicalMaterial({ color: 0xfafafa, roughness: .15, clearcoat: 1 })); plate.position.set(.1, .004, .06); plate.castShadow = true; plate.receiveShadow = true; decor.add(plate);
const dateM = new THREE.MeshPhysicalMaterial({ color: 0x4a1d0c, roughness: .3, clearcoat: .8 });
[[.09, .05], [.12, .07], [.1, .085], [.075, .075]].forEach(([a, b], i) => { const d = new THREE.Mesh(new THREE.SphereGeometry(.011, 24, 16), dateM); d.scale.set(1, .8, 1.9); d.position.set(a, .016, b); d.rotation.y = i * .9; d.castShadow = true; decor.add(d); });
// pen
const pen = new THREE.Mesh(new THREE.CylinderGeometry(.005, .005, .14, 24), new THREE.MeshStandardMaterial({ color: 0x0a2350, metalness: .6, roughness: .3 })); pen.rotation.z = Math.PI / 2; pen.rotation.y = .5; pen.position.set(.2, .005, .2); pen.castShadow = true; sc.add(pen);
const penTip = new THREE.Mesh(new THREE.CylinderGeometry(.0052, .0052, .03, 24), new THREE.MeshStandardMaterial({ color: 0xc8901f, metalness: 1, roughness: .2 })); penTip.position.y = .07; pen.add(penTip);

// ---------- post ----------
const comp = new EffectComposer(ren); comp.setSize(W, H); comp.addPass(new RenderPass(sc, cam));
const bokeh = new BokehPass(sc, cam, { focus: .5, aperture: .006, maxblur: .006 }); comp.addPass(bokeh); comp.addPass(new OutputPass());

// camera shots: [time, pos, target, fov]
const P0 = [.05, 0, 0], PH = [.40, 0, .08], BK = [-.33, 0, .2];
const SH = [
  [0, [-.22, .34, .52], [-.30, .11, -.30], 36],
  [2.6, [-.27, .25, .22], [-.30, .12, -.30], 34],
  [4.2, [.07, .50, .34], [.05, 0, .0], 36],
  [9.2, [.03, .44, .30], [.05, 0, .02], 34],
  [10.2, [.42, .40, .32], [.40, 0, .07], 34],
  [14.4, [.40, .34, .27], [.40, 0, .07], 32],
  [15.4, [-.34, .46, .48], [-.33, 0, .18], 34],
  [19.0, [-.30, .40, .42], [-.33, 0, .18], 32],
  [20.2, [0, 1.25, .62], [0, 0, -.05], 38],
  [DUR, [0, 1.35, .66], [0, 0, -.05], 38],
];
function shot(t) {
  let i = 0; while (i < SH.length - 2 && t > SH[i + 1][0]) i++;
  const [ta, pa, ga, fa] = SH[i], [tb, pb, gb, fb] = SH[i + 1];
  // hold vs move: segments where positions are close are slow drifts, others are moves
  const k = ease(cl((t - ta) / (tb - ta)));
  return [L3(pa, pb, k), L3(ga, gb, k), lerp(fa, fb, k)];
}
const $ = id => document.getElementById(id);
const vtmp = new THREE.Vector3();
window.seek = function (t) {
  // object animation
  const pk = io(t, 3.6, 4.6, eo); paper.position.set(lerp(.9, P0[0], pk), .0004 + .0 * pk, lerp(.25, P0[2], pk)); paper.rotation.y = lerp(.9, -.08, pk);
  // stamp: hover 5.0 -> press 6.2 -> lift 6.6
  const sIn = io(t, 4.8, 5.8, eo), press = io(t, 5.9, 6.15, x => x * x), lift = io(t, 6.45, 7.4, eo);
  const sx = lerp(.55, P0[0] - .05, sIn), sz = lerp(-.2, P0[2] + .112, sIn);
  stamp.position.set(lerp(sx, .3, lift), lerp(.12, .0015, press) + lift * .14, lerp(sz, -.1, lift)); stamp.rotation.z = lerp(.4, 0, sIn) + lift * .3;
  stamp.visible = t > 4.7 && t < 7.6;
  imprint.material.opacity = t > 6.15 ? 1 : 0;
  const shake = t > 6.15 && t < 6.5 ? Math.sin((t - 6.15) * 90) * .004 * (1 - (t - 6.15) / .35) : 0;
  const phk = io(t, 9.6, 10.6, eo); phone.position.set(lerp(.95, PH[0], phk), 0, lerp(.45, PH[2], phk)); phone.rotation.y = lerp(-.7, .12, phk);
  pScr.material.emissiveIntensity = .2 + .7 * io(t, 10.4, 10.9);
  const bk = io(t, 15.0, 15.7, x => x * x); book.position.set(BK[0], lerp(.35, 0, bk), BK[2]); book.rotation.set(lerp(-.5, 0, bk), lerp(.9, .18, bk), lerp(.3, 0, bk));
  const bounce = t > 15.7 && t < 16.1 ? Math.sin((t - 15.7) * 26) * .006 * (1 - (t - 15.7) / .4) : 0; book.position.y += Math.abs(bounce);
  const bshake = t > 15.7 && t < 16.0 ? Math.sin((t - 15.7) * 80) * .003 * (1 - (t - 15.7) / .3) : 0;
  // camera
  const [p, g, f] = shot(t); const hh = .0025;
  cam.position.set(p[0] + hn(t, 1) * hh + shake + bshake, p[1] + hn(t, 2) * hh + shake * .5, p[2] + hn(t, 3) * hh);
  cam.fov = f; cam.updateProjectionMatrix(); cam.lookAt(g[0] + hn(t, 4) * hh * .5, g[1], g[2]);
  vtmp.set(...g); bokeh.uniforms.focus.value = cam.position.distanceTo(vtmp);
  bokeh.uniforms.maxblur.value = t > 20.2 ? .004 : .007;
  comp.render();
  // ---------- overlays ----------
  const o = (id, a, y = 0, s = 1) => { const e = $(id); e.style.opacity = a; e.style.transform = `translateY(${y}px) scale(${s})`; };
  // progress segments
  [[4.2, 9.6], [9.6, 15.0], [15.0, 20.2]].forEach(([a, b], i) => $('pg' + i).style.width = (cl((t - a) / (b - a)) * 100) + '%');
  o('top', io(t, .2, .6) * (1 - io(t, 20.0, 20.6)));
  const h1 = io(t, .25, .55, back) ; o('hook1', io(t, .2, .45) * (1 - io(t, 2.3, 2.6)), (1 - h1) * 60, .85 + .15 * h1);
  const h2 = io(t, 2.6, 2.85, back); o('hook2', io(t, 2.6, 2.75) * (1 - io(t, 3.9, 4.2)), 0, .7 + .3 * h2);
  [[4.6, 9.4], [10.4, 14.8], [15.8, 19.9]].forEach(([a, b], i) => { const k = io(t, a, a + .45, back); o('c' + (i + 1), io(t, a, a + .25) * (1 - io(t, b, b + .3)), (1 - k) * -50, .9 + .1 * k); });
  caption($('cap'), ['إذا', 'كنت', 'صاحب', 'منشأة..', 'هذا', 'الخبر', 'لك'], t, .4, .24, .3);
  if (t > 4.4 && t < 9.6) caption($('cap'), ['مصروف', 'دفعته', 'بقرار', 'حكومي؟', 'قد', 'يُخصم', 'من', 'ضريبتك..', 'بـ', '3', 'شروط'], t, 5.0, .28, 1.3);
  if (t > 10.2 && t < 15.0) caption($('cap'), ['الفاتورة', 'الورقية', 'تقترب', 'من', 'نهايتها'], t, 11.0, .3, 2.0);
  if (t > 15.6 && t < 20.2) caption($('cap'), ['معيار', 'جديد..', 'وقوائمك', 'المالية', 'قد', 'تتغير', 'معه'], t, 16.3, .28, 1.4);
  const ck = io(t, 20.4, 21.0, back); o('cta', io(t, 20.3, 20.7), (1 - ck) * 80, .92 + .08 * ck);
  $('dim').style.opacity = .78 * io(t, 20.0, 20.8);
  o('pill', io(t, 21.3, 21.6), 0, .8 + .2 * io(t, 21.3, 21.7, back) + .03 * Math.sin(t * 8) * io(t, 21.8, 22.2));
  $('grain').style.backgroundPosition = `${(t * 997) % 300}px ${(t * 613) % 300}px`;
  $('fade').style.opacity = Math.max(1 - io(t, 0, .35), io(t, DUR - .3, DUR));
};
window.ready = () => true;
window.seek(0);
