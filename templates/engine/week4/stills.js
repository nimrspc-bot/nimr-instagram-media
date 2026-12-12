// Realistic still scenes for week-4 posts and stories. window.CFG = {scene, W, H}
import * as P from './props.js';
import { canvasTex, rr, T } from './lib.js';
const { THREE } = P;
const C = window.CFG; const W = C.W, H = C.H, portrait = H / W > 1.5;
await P.fonts();

function num(x, s, X, Y, font, color, align = 'right') { x.font = font; x.fillStyle = color; x.textAlign = align; x.direction = 'ltr'; x.fillText(s, X, Y); }

const S = {
  // P33: calculator showing 38,500 over a pile of sales invoices
  calc(st) {
    P.desk(st.sc, P.woodTex(0));
    const inv = [['0412', '2,450.000'], ['0413', '1,180.500'], ['0414', '3,920.000'], ['0415', '760.250']];
    inv.forEach(([n, a], i) => { const p = P.paper(P.invoiceTex(n, a, { title: 'فاتورة مبيعات' })); p.position.set(-.05 + i * .035, .0005 + i * .001, -.02 - i * .03); p.rotation.y = -.25 + i * .14; st.sc.add(p); });
    const c = P.calculator('38,500'); c.position.set(.08, .004, .07); c.rotation.y = -.18; st.sc.add(c);
    const pn = P.pen(); pn.position.set(.2, 0, .02); pn.rotation.y = 1.2; st.sc.add(pn);
    const cs = P.coffeeSet(); cs.position.set(-.3, 0, -.22); st.sc.add(cs);
    for (let i = 0; i < 6; i++) { const k = P.coin(); k.position.set(-.16 + (i % 3) * .004, .0011 + i * .0023, .14); st.sc.add(k); }
    return { pos: [.02, .55, .42], tgt: [.04, 0, .03], fov: 34, focus: [.08, 0, .07] };
  },
  // P34: auditor's five folders
  folders(st) {
    P.desk(st.sc, P.woodTex(1));
    const L = [['#1677d6', 'كشوف البنك'], ['#e3a72f', 'سجل الأصول'], ['#2f9e6e', 'أعمار الذمم'], ['#c2453d', 'محضر الجرد'], ['#0a2350', 'العقود والإقرارات']];
    L.forEach(([c, l], i) => { const f = P.folder(c, l); f.position.set(-.18 + i * .08, i * .006, -.1 + i * .05); f.rotation.y = .35 - i * .12; st.sc.add(f); });
    const sp = P.stamp(); sp.position.set(.3, 0, .18); st.sc.add(sp);
    const cs = P.coffeeSet(); cs.position.set(-.38, 0, .16); st.sc.add(cs);
    const pn = P.pen(0x222222); pn.position.set(.12, .035, .17); pn.rotation.y = .4; st.sc.add(pn);
    return { pos: [0, .7, .55], tgt: [0, 0, 0], fov: 38, focus: [0, .02, .02] };
  },
  // P35: overdue invoices stamped red + coins
  overdue(st) {
    P.desk(st.sc, P.woodTex(2), 5, .5);
    const d = [['0187', '1,450.000', 'متأخرة 420 يوماً'], ['0203', '960.000', 'متأخرة 310 أيام'], ['0241', '2,200.000', 'متأخرة 190 يوماً']];
    d.forEach(([n, a, s], i) => { const p = P.paper(P.invoiceTex(n, a, { title: 'فاتورة عميل', date: 'التاريخ: 2025/10/0' + (i + 3), stamp: s })); p.position.set(-.1 + i * .1, .0005 + i * .001, -.02 + i * .03); p.rotation.y = .3 - i * .25; st.sc.add(p); });
    const c = P.calculator('-1,900'); c.position.set(.27, .004, .2); c.rotation.y = -.5; st.sc.add(c);
    for (let i = 0; i < 9; i++) { const k = P.coin(); k.position.set(-.3 + (i % 4) * .03, .0011 + Math.floor(i / 4) * .0023, .2 + (i % 2) * .02); k.rotation.z = (i % 3) * .1; st.sc.add(k); }
    return { pos: [-.02, .56, .45], tgt: [.02, 0, .03], fov: 36, focus: [0, 0, 0] };
  },
  // P36: aging schedule document
  aging(st) {
    P.desk(st.sc, P.woodTex(0));
    const tex = P.docTex((x, w, h) => {
      T(x, 'جدول أعمار الذمم المدينة', w - 70, 120, '800 58px Cairo', '#0a2350'); T(x, 'كما في 31 ديسمبر · مثال توضيحي', w - 70, 190, '600 38px Cairo', '#5a6f8c');
      const rows = [['العمر', 'الرصيد', 'النسبة', 'المخصص'], ['حتى 90 يوماً', '10,000', '1%', '100'], ['91 إلى 180', '4,000', '10%', '400'], ['181 إلى 365', '2,000', '30%', '600'], ['أكثر من سنة', '1,000', '80%', '800']];
      const cx = [w - 70, 560, 360, 160];
      rows.forEach((r, i) => { const y = 320 + i * 130; if (!i) { x.fillStyle = '#0a2350'; x.fillRect(50, y - 80, w - 100, 115); } else if (i % 2) { x.fillStyle = '#eef3fa'; x.fillRect(50, y - 80, w - 100, 115); }
        r.forEach((s, j) => { const col = !i ? '#fff' : j == 3 ? '#b4232f' : '#1b2b45'; if (j == 0) T(x, s, cx[j], y, (i ? '700' : '800') + ' 44px Cairo', col); else if (!i) T(x, s, cx[j] + 70, y, '800 44px Cairo', col, 'center'); else num(x, s, cx[j] + 70, y, '800 48px Mont', col, 'center'); }); });
      x.fillStyle = '#0a2350'; x.fillRect(50, 950, w - 100, 6);
      T(x, 'إجمالي المخصص', w - 70, 1040, '800 50px Cairo', '#0a2350'); num(x, '1,900', 230, 1045, '900 64px Mont', '#b4232f', 'center');
      x.fillStyle = 'rgba(255,214,80,.5)'; x.fillRect(60, 1110, w - 120, 150);
      T(x, 'من ح/ مصروف خسائر ائتمانية  1,900', w - 90, 1170, '700 40px Cairo', '#0a2350'); T(x, 'إلى ح/ مخصص الخسائر الائتمانية  1,900', w - 90, 1235, '700 40px Cairo', '#0a2350');
    });
    const p = P.paper(tex); p.position.set(0, .0005, 0); p.rotation.y = -.06; st.sc.add(p);
    const pn = P.pen(); pn.position.set(.16, .001, .06); pn.rotation.y = -1.1; st.sc.add(pn);
    const c = P.calculator('1,900'); c.position.set(-.2, .004, .14); c.rotation.y = .4; st.sc.add(c);
    const cs = P.coffeeSet(); cs.position.set(.25, 0, -.22); st.sc.add(cs);
    return { pos: [0, .5, .2], tgt: [0, 0, .005], fov: 38, focus: [0, 0, 0] };
  },
  // P37: VAT return due - phone with return screen + quarter calendar paper
  vatreturn(st) {
    P.desk(st.sc, P.marbleTex(), 5, .25);
    const ph = P.phone(P.screenTex((x, w, h) => {
      T(x, 'الإقرار الضريبي', w - 50, 150, '800 50px Cairo', '#fff'); T(x, 'ضريبة القيمة المضافة', w - 50, 210, '600 34px Cairo', '#cfe0f7');
      x.fillStyle = '#fff'; rr(x, 40, 260, w - 80, 420, 28); x.fill();
      T(x, 'الفترة الضريبية', w - 80, 330, '700 34px Cairo', '#5a6f8c'); T(x, 'الربع الأخير', w - 80, 390, '800 44px Cairo', '#0a2350');
      T(x, 'المهلة', w - 80, 480, '700 34px Cairo', '#5a6f8c'); x.font = '900 120px Mont'; x.fillStyle = '#e3a72f'; x.textAlign = 'right'; x.direction = 'ltr'; x.fillText('30', w - 80, 620); T(x, 'يوماً', w - 260, 610, '800 48px Cairo', '#0a2350');
      x.fillStyle = '#e3a72f'; rr(x, 40, 740, w - 80, 120, 60); x.fill(); T(x, 'تقديم الإقرار', w / 2 + 110, 818, '800 46px Cairo', '#0a2350');
      x.fillStyle = 'rgba(255,255,255,.2)'; for (let i = 0; i < 3; i++) rr(x, 40, 920 + i * 90, w - 80, 66, 16), x.fill();
    })); ph.position.set(.04, 0, .02); ph.rotation.y = -.25; st.sc.add(ph);
    const inv = P.paper(P.invoiceTex('Q4', '12,640.000', { title: 'ملخص المبيعات' })); inv.position.set(-.16, .0004, -.04); inv.rotation.y = .35; st.sc.add(inv);
    const c = P.calculator('632.000'); c.position.set(.2, .004, -.07); c.rotation.y = .3; st.sc.add(c);
    const cs = P.coffeeSet(); cs.position.set(-.3, 0, .2); st.sc.add(cs);
    return { pos: [.02, .4, .27], tgt: [.03, 0, .01], fov: 34, focus: [.04, 0, .02], zoom: 1, exposure: .9 };
  },
  // P38: cash receipt (x) vs tax invoice (check)
  taxinv(st) {
    P.desk(st.sc, P.woodTex(1));
    const rc = P.docTex((x, w, h) => { T(x, 'إيصال استلام', w / 2 + 160, 140, '800 70px Cairo', '#333'); for (let i = 0; i < 12; i++) { x.fillStyle = '#ddd'; x.fillRect(60, 240 + i * 70, w - 120 - (i % 3) * 120, 18); }
      T(x, 'المبلغ: 525 ر.ع.', w - 70, 1150, '800 60px Cairo', '#333'); }, 600, 1400, '#f6f3ea');
    const r = P.paper(rc, .1, .23, 0xf6f3ea); r.position.set(-.12, .0005, 0); r.rotation.y = .12; st.sc.add(r);
    const ti = P.paper(P.invoiceTex('INV-2026-118', '525.000', { title: 'فاتورة ضريبية', date: 'الرقم الضريبي للمورد: OM11000XXXXX' })); ti.position.set(.1, .0005, 0); ti.rotation.y = -.08; st.sc.add(ti);
    const x1 = P.decal(canvasTex(THREE, 256, 256, (x) => { x.strokeStyle = 'rgba(200,30,40,.9)'; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(50, 50); x.lineTo(206, 206); x.moveTo(206, 50); x.lineTo(50, 206); x.stroke(); }), .08);
    x1.position.set(-.12, .0012, -.02); st.sc.add(x1);
    const ok = P.decal(canvasTex(THREE, 256, 256, (x) => { x.strokeStyle = 'rgba(31,157,85,.95)'; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(40, 140); x.lineTo(105, 205); x.lineTo(220, 60); x.stroke(); }), .08);
    ok.position.set(.13, .0012, .09); st.sc.add(ok);
    const pn = P.pen(); pn.position.set(.0, .001, .18); pn.rotation.y = .2; st.sc.add(pn);
    const cs = P.coffeeSet(); cs.position.set(.33, 0, -.2); st.sc.add(cs);
    return { pos: [0, .52, .38], tgt: [0, 0, .02], fov: 36, focus: [0, 0, 0] };
  },
  // P39: state budget - tablet with chart on marble + newspaper
  budget(st) {
    P.desk(st.sc, P.marbleTex(), 5, .25);
    const tabTex = canvasTex(THREE, 1200, 860, (x, w, h) => { x.fillStyle = '#f7f9fc'; x.fillRect(0, 0, w, h);
      T(x, 'المالية العامة · يناير–سبتمبر 2026', w - 50, 80, '800 44px Cairo', '#0a2350');
      const bars = [['الإيرادات', 9.828, '#1677d6'], ['الإنفاق', 9.738, '#9fb6d6']];
      bars.forEach(([l, v, c], i) => { const bh = v / 10.5 * 560; x.fillStyle = c; rr(x, 220 + i * 420, 760 - bh, 300, bh, 18); x.fill(); num(x, v.toFixed(3), 370 + i * 420, 740 - bh, '900 56px Mont', '#0a2350', 'center'); T(x, l, 370 + i * 420 + 70, 820, '800 40px Cairo', '#0a2350', 'center'); });
      });
    const tab = new THREE.Group(); const tb = new THREE.Mesh(new P.RoundedBoxGeometry(.25, .008, .18, 4, .01), new THREE.MeshStandardMaterial({ color: 0x1b1c20, metalness: .7, roughness: .3 })); tb.position.y = .004; tb.castShadow = true; tab.add(tb);
    const ts = new THREE.Mesh(new THREE.PlaneGeometry(.235, .168), new THREE.MeshStandardMaterial({ map: tabTex, emissive: 0xffffff, emissiveMap: tabTex, emissiveIntensity: .7, roughness: .12 })); ts.rotation.x = -Math.PI / 2; ts.position.y = .0083; tab.add(ts);
    tab.position.set(.03, 0, .03); tab.rotation.y = -.1; st.sc.add(tab);
    const np = P.paper(P.docTex((x, w, h) => { T(x, 'الاقتصاد', w - 60, 110, '900 90px Cairo', '#111'); x.fillStyle = '#111'; x.fillRect(50, 140, w - 100, 6);
      for (let c = 0; c < 3; c++) for (let i = 0; i < 30; i++) { x.fillStyle = '#b9b9b9'; x.fillRect(60 + c * 310, 200 + i * 40, 270 - (i % 5 == 4 ? 120 : 0), 14); } }, 1024, 1448, '#eeeae0'), .3, .42, 0xeeeae0);
    np.position.set(-.16, .0004, -.12); np.rotation.y = .4; st.sc.add(np);
    const cs = P.coffeeSet(); cs.position.set(.28, 0, -.2); st.sc.add(cs);
    for (let i = 0; i < 5; i++) { const k = P.coin(); k.position.set(-.25, .0011 + i * .0023, .2); st.sc.add(k); }
    return { pos: [.02, .5, .3], tgt: [.03, 0, .02], fov: 38, focus: [.03, 0, .03] };
  },
  // P40: messy year-end desk
  messy(st) {
    P.desk(st.sc, P.woodTex(0));
    for (let i = 0; i < 9; i++) { const p = P.paper(P.invoiceTex('0' + (300 + i * 7), (200 + i * 137.5).toFixed(3), { title: i % 3 ? 'فاتورة' : 'كشف بنك', head: i % 3 ? '#0a2350' : '#1677d6' })); p.position.set((R2() - .5) * .5, .0005 + i * .0012, (R2() - .5) * .35); p.rotation.y = (R2() - .5) * 1.6; st.sc.add(p); }
    const c = P.calculator('31.12'); c.position.set(.2, .02, .12); c.rotation.y = -.4; st.sc.add(c);
    const cs = P.coffeeSet(); cs.position.set(-.25, .012, .1); st.sc.add(cs);
    const f = P.folder('#e3a72f', 'إقفال 2026'); f.position.set(.05, .012, -.12); f.rotation.y = .2; st.sc.add(f);
    const pn = P.pen(); pn.position.set(-.05, .02, .2); pn.rotation.y = .7; st.sc.add(pn);
    return { pos: [0, .7, .5], tgt: [0, 0, 0], fov: 38, focus: [0, 0, .02] };
  },
  // P41: excise decision paper + stamp
  excise(st) {
    P.desk(st.sc, P.woodTex(2), 5, .5);
    const tex = P.docTex((x, w, h) => { T(x, 'ملخص قرار', w - 90, 150, '700 44px Cairo', '#5a6f8c'); T(x, 'قرار جهاز الضرائب رقم', w - 90, 250, '800 62px Cairo', '#0a2350');
      num(x, '206/2026', w - 90, 370, '900 96px Mont', '#0a2350'); x.fillStyle = '#e3a72f'; x.fillRect(w - 380, 400, 290, 8);
      T(x, 'السعر المعياري للتبغ ومنتجاته', w - 90, 500, '700 50px Cairo', '#1b2b45');
      [['علبة 20 سيجارة', '1.000 ر.ع.'], ['250 غراماً شيشة أو تبغ جاهز', '2.500 ر.ع.']].forEach(([a, b], i) => { const y = 650 + i * 170; x.fillStyle = '#eef3fa'; x.fillRect(80, y - 90, w - 160, 140);
        T(x, a, w - 110, y - 10, '700 44px Cairo', '#1b2b45'); T(x, 'حد أدنى: ' + b, w - 110, y + 40, '800 40px Cairo', '#b4232f'); });
      x.fillStyle = 'rgba(255,214,80,.55)'; x.fillRect(110, 1050, w - 200, 76); T(x, 'يُعمل به من 1 أكتوبر 2026', w - 110, 1105, '800 52px Cairo', '#0a2350'); });
    const p = P.paper(tex); p.rotation.y = -.1; st.sc.add(p);
    const im = P.decal(P.stampTex('جهاز الضرائب', 'انتقائية', '2026'), .085); im.position.set(-.055, .0012, .115); st.sc.add(im);
    const sp = P.stamp(); sp.position.set(.2, 0, .14); st.sc.add(sp);
    const c = P.calculator('100%'); c.position.set(-.24, .004, .08); c.rotation.y = .5; st.sc.add(c);
    const cs = P.coffeeSet(); cs.position.set(.28, 0, -.22); st.sc.add(cs);
    return { pos: [0, .5, .3], tgt: [0, 0, .01], fov: 38, focus: [0, 0, 0] };
  },
  // P42: tax services folder + returns
  service(st) {
    P.desk(st.sc, P.woodTex(1));
    const f = P.folder('#0a2350', 'الإقرارات الضريبية'); f.position.set(-.06, 0, -.02); f.rotation.y = .15; st.sc.add(f);
    const f2 = P.folder('#1677d6', 'ضريبة القيمة المضافة'); f2.position.set(.12, 0, -.12); f2.rotation.y = -.3; st.sc.add(f2);
    const sp = P.stamp(); sp.position.set(.2, 0, .15); st.sc.add(sp);
    const im = P.decal(P.stampTex('نمر العالمية', 'روجعت', '2026', 'rgba(22,103,196,.9)'), .08); im.position.set(-.1, .009, .07); st.sc.add(im);
    const pn = P.pen(); pn.position.set(.0, .01, .17); pn.rotation.y = .3; st.sc.add(pn);
    const cs = P.coffeeSet(); cs.position.set(-.33, 0, .14); st.sc.add(cs);
    return { pos: [0, .58, .42], tgt: [0, 0, .02], fov: 36, focus: [-.06, 0, .02] };
  },
  // P43: phone map pin Buraimi
  branch(st) {
    P.desk(st.sc, P.marbleTex(), 5, .25);
    const ph = P.phone(canvasTex(THREE, 600, 1250, (x, w, h) => {
      x.fillStyle = '#e8efe6'; x.fillRect(0, 0, w, h);
      x.strokeStyle = '#ffffff'; x.lineWidth = 22; for (let i = 0; i < 6; i++) { x.beginPath(); x.moveTo(-50, 200 + i * 210); x.lineTo(w + 50, 120 + i * 230); x.stroke(); }
      x.lineWidth = 34; x.strokeStyle = '#f6d47a'; x.beginPath(); x.moveTo(170, -20); x.lineTo(260, h + 20); x.stroke();
      x.fillStyle = '#cfe3c3'; x.fillRect(360, 300, 180, 160); x.fillRect(60, 780, 150, 200);
      x.fillStyle = '#d62b2b'; x.beginPath(); x.arc(w / 2, 560, 52, Math.PI, 0); x.lineTo(w / 2, 690); x.closePath(); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(w / 2, 560, 22, 0, 7); x.fill();
      x.fillStyle = '#fff'; rr(x, 40, 940, w - 80, 250, 30); x.fill(); T(x, 'نمر العالمية · البريمي', w - 80, 1020, '800 42px Cairo', '#0a2350'); T(x, 'مبنى مخبز الإقرام · قرب محطة شل', w - 80, 1080, '600 30px Cairo', '#5a6f8c');
      x.fillStyle = '#1677d6'; rr(x, 70, 1110, 220, 60, 30); x.fill(); T(x, 'الاتجاهات', 250, 1152, '800 30px Cairo', '#fff');
    }, 1)); ph.position.set(.03, 0, .02); ph.rotation.y = -.3; st.sc.add(ph);
    const kt = P.keyWithTag('فرع البريمي'); kt.position.set(-.13, 0, .1); kt.rotation.y = .6; st.sc.add(kt);
    const cs = P.coffeeSet(); cs.position.set(-.22, 0, -.18); st.sc.add(cs);
    const pn = P.pen(); pn.position.set(.18, 0, .12); pn.rotation.y = -.8; st.sc.add(pn);
    return { pos: [.02, .34, .24], tgt: [.02, 0, .03], fov: 34, focus: [.03, 0, .02], zoom: 1 };
  },
  // P44: rising coin stacks
  company(st) {
    P.desk(st.sc, P.woodTex(2), 5, .45);
    const hs = [6, 12, 19, 28]; hs.forEach((n, i) => { for (let k = 0; k < n; k++) { const c = P.coin(.024); c.position.set(-.11 + i * .075 + (R2() - .5) * .002, .0011 + k * .0023, (R2() - .5) * .002); st.sc.add(c); } });
    const cs = P.coffeeSet(); cs.position.set(-.33, 0, -.2); st.sc.add(cs);
    const f = P.folder('#0a2350', 'نمر العالمية'); f.position.set(.22, 0, .18); f.rotation.y = -.5; st.sc.add(f);
    return { pos: [-.08, .2, .62], tgt: [.015, .075, 0], fov: 30, focus: [0, .03, 0], zoom: 1 };
  },
};
let s2 = 3; function R2() { return (s2 = (s2 * 16807) % 2147483647) / 2147483647; }

const st = P.stage(W, H, { aperture: C.aperture ?? .008, maxblur: C.maxblur ?? .01, env: .4, key: 3.6, exposure: C.exposure ?? 1.05 });
const v = S[C.scene](st);
let pos = v.pos, fov = v.fov;
if (portrait) { const k = 1.18; pos = pos.map((p, i) => v.tgt[i] + (p - v.tgt[i]) * k); fov = fov * 1.15; }
const Z = C.zoom ?? v.zoom ?? (portrait ? 1 : 1.18); if (Z) pos = pos.map((p, i) => v.tgt[i] + (p - v.tgt[i]) * Z);
P.aim(st, pos, v.tgt, fov);
st.bokeh.uniforms.focus.value = st.cam.position.distanceTo(new THREE.Vector3(...(v.focus ?? v.tgt)));
st.comp.render();
window.ready = () => true; window.DONE = true;
