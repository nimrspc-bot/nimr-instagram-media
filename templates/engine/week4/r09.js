// R09 – Nimr challenge: 5 items on an Omani engraved silver tray. 5% / zero-rated / exempt?
import * as P from './props.js';
import { cl, ease, eo, back, io, lerp, L3, hn, canvasTex, rr, T, caption } from './lib.js';
const { THREE } = P;
const W = 1080, H = 1920, DUR = window.DUR;
await P.fonts();
const st = P.stage(W, H, { bg: 0x120c08, fogNear: 1.2, fogFar: 2.6, aperture: .007, maxblur: .008, env: .5, key: 3.4, keyPos: [-.9, 1.9, .5], lamp: 1.6 });
const { sc, cam, comp, bokeh } = st;
// dark wood + red Omani textile runner under the tray
P.desk(sc, P.woodTex(2), 5, .5);
const clothTex = canvasTex(THREE, 1024, 1024, (x, w, h) => { x.fillStyle = '#7a1418'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 1024; i += 4) { x.fillStyle = `rgba(0,0,0,${(i / 4) % 2 ? .06 : 0})`; x.fillRect(0, i, w, 2); x.fillRect(i, 0, 2, h); }
  const band = (y, c) => { x.fillStyle = c; x.fillRect(0, y, w, 26); for (let X = 0; X < w; X += 40) { x.fillStyle = '#e3b04a'; x.beginPath(); x.moveTo(X, y + 13); x.lineTo(X + 10, y + 3); x.lineTo(X + 20, y + 13); x.lineTo(X + 10, y + 23); x.fill(); } };
  band(60, '#1d5a3a'); band(938, '#1d5a3a'); band(120, '#e8e0cc'); band(880, '#e8e0cc'); });
const cloth = new THREE.Mesh(new THREE.PlaneGeometry(.9, .6), new THREE.MeshStandardMaterial({ map: clothTex, roughness: .95 })); cloth.rotation.x = -Math.PI / 2; cloth.position.y = .0004; cloth.receiveShadow = true; sc.add(cloth);
const tray = P.silverTray(.2); sc.add(tray);
const cs = P.coffeeSet(); cs.position.set(.34, 0, -.26); sc.add(cs);

// items
const medTex = canvasTex(THREE, 512, 512, (x, w, h) => { x.fillStyle = '#ffffff'; x.fillRect(0, 0, w, h); x.fillStyle = '#1f9d55'; x.fillRect(0, 0, w, 120);
  x.fillStyle = '#fff'; x.fillRect(220, 30, 70, 60); x.fillRect(225, 25, 60, 70); x.fillStyle = '#1f9d55'; x.fillRect(245, 35, 20, 50); x.fillRect(230, 50, 50, 20);
  T(x, 'دواء', w - 40, 240, '900 96px Cairo', '#0a2350'); T(x, 'أقراص · 20 قرصاً', w - 40, 330, '700 44px Cairo', '#5a6f8c'); });
const med = new THREE.Group(); { const b = new THREE.Mesh(new THREE.BoxGeometry(.09, .03, .06), [0, 0, 1, 0, 0, 0].map(i => new THREE.MeshStandardMaterial(i ? { map: medTex, roughness: .6 } : { color: 0xf2f2f2, roughness: .6 }))); b.position.y = .015; b.castShadow = true; med.add(b); }
const deed = P.paper(P.docTex((x, w, h) => { x.strokeStyle = '#c8901f'; x.lineWidth = 14; x.strokeRect(40, 40, w - 80, h - 80);
  T(x, 'عقد بيع', w / 2 + 140, 240, '900 96px Cairo', '#0a2350'); T(x, 'أرض فضاء', w / 2 + 170, 400, '900 120px Cairo', '#8a5a2a'); T(x, '(غير مطوّرة)', w / 2 + 140, 500, '700 60px Cairo', '#5a6f8c');
  for (let i = 0; i < 8; i++) { x.fillStyle = '#d8dee8'; x.fillRect(120, 640 + i * 70, w - 240, 18); }
  x.strokeStyle = 'rgba(176,32,40,.8)'; x.lineWidth = 10; x.beginPath(); x.arc(260, 1200, 110, 0, 7); x.stroke(); }), .15, .21);
const items = [
  { o: P.phone(P.screenTex((x, w, h) => { T(x, 'هاتف جديد', w - 50, 200, '900 70px Cairo', '#fff'); x.fillStyle = '#f6c453'; rr(x, 50, 300, w - 100, 600, 40); x.fill(); T(x, 'جهاز ذكي', w - 100, 640, '900 80px Cairo', '#0a2350'); })), q: 'هاتف جديد من محل إلكترونيات', a: 0, say: 'النسبة الأساسية 5%', y: .009 },
  { o: P.goldBar(), q: 'سبيكة ذهب استثماري', a: 1, say: 'نسبة صفرية', y: .009 },
  { o: P.keyWithTag('إيجار سكني'), q: 'إيجار شقة سكنية', a: 2, say: 'معفى من الضريبة', y: .009 },
  { o: med, q: 'دواء معتمد', a: 1, say: 'نسبة صفرية (أدوية محددة)', y: .009 },
  { o: deed, q: 'بيع أرض فضاء غير مطوّرة', a: 2, say: 'معفى من الضريبة', y: .0095 },
];
items.forEach(it => { it.o.visible = false; sc.add(it.o); it.o.traverse(m => { if (m.isMesh) m.castShadow = true; }); });
items[0].o.scale.setScalar(1.5); items[1].o.scale.setScalar(1.7); items[2].o.scale.setScalar(1.8); items[3].o.scale.setScalar(1.6); items[4].o.scale.setScalar(1.3);

const $ = id => document.getElementById(id);
const T0 = 2.6, RD = 4.2; // rounds
window.seek = function (t) {
  // items
  items.forEach((it, i) => {
    const a = T0 + i * RD; const drop = io(t, a, a + .45, x => x * x); const out = io(t, a + RD - .35, a + RD, x => x * x);
    it.o.visible = t > a - .05 && t < a + RD;
    const bounce = t > a + .45 && t < a + .8 ? Math.abs(Math.sin((t - a - .45) * 18)) * .012 * (1 - (t - a - .45) / .35) : 0;
    it.o.position.set(lerp(i === 2 ? .04 : 0, .9, out), it.y + lerp(.5, 0, drop) + bounce, lerp(0, -.1, out));
    it.o.rotation.y = lerp(1.4, .25 - i * .1, eo(cl((t - a) / .6))) + (t - a) * .04;
  });
  // camera: slow orbit around tray + handheld + punch-in at reveals
  const orb = .35 + t * .025; let rad = lerp(.66, .55, io(t, 0, 2.6)); let hgt = lerp(.88, .68, io(t, 0, 2.6));
  for (let i = 0; i < 5; i++) { const r = T0 + i * RD + 3.0; const k = io(t, r, r + .25, eo) * (1 - io(t, r + .9, r + 1.2)); rad -= .05 * k; hgt -= .04 * k; }
  if (t > 23.6) { const k = io(t, 23.6, 25, ease); rad = lerp(rad, .95, k); hgt = lerp(hgt, 1.2, k); }
  const hh = .003;
  cam.position.set(Math.sin(orb) * rad + hn(t, 1) * hh, hgt + hn(t, 2) * hh, Math.cos(orb) * rad + hn(t, 3) * hh);
  cam.fov = 40; cam.updateProjectionMatrix(); cam.lookAt(0, .02, -.06);
  bokeh.uniforms.focus.value = cam.position.distanceTo(new THREE.Vector3(0, .02, 0));
  // light sweep across silver during hook
  st.key.position.set(-.9 + Math.sin(t * .4) * .4, 1.9, .5);
  comp.render();
  // ---------- overlays ----------
  const o = (id, a, y = 0, s = 1) => { const e = $(id); e.style.opacity = a; e.style.transform = `translateY(${y}px) scale(${s})`; };
  o('top', io(t, .2, .6) * (1 - io(t, 23.4, 23.9)));
  for (let i = 0; i < 5; i++) $('pg' + i).style.width = (cl((t - T0 - i * RD) / RD) * 100) + '%';
  const h1 = io(t, .2, .5, back); o('hook', io(t, .15, .4) * (1 - io(t, 2.3, 2.6)), (1 - h1) * 60, .85 + .15 * h1);
  let qi = -1; for (let i = 0; i < 5; i++) if (t >= T0 + i * RD && t < T0 + (i + 1) * RD) qi = i;
  if (qi >= 0) {
    const a = T0 + qi * RD, it = items[qi];
    $('qn').textContent = (qi + 1) + '/5'; $('qt').textContent = it.q;
    const qk = io(t, a + .1, a + .4, back); o('q', io(t, a + .05, a + .25) * (1 - io(t, a + RD - .3, a + RD - .05)), (1 - qk) * -40, .9 + .1 * qk);
    o('opts', io(t, a + .35, a + .6) * (1 - io(t, a + RD - .3, a + RD - .05)), (1 - io(t, a + .35, a + .7, back)) * 50);
    const rev = t > a + 3.0;
    for (let j = 0; j < 3; j++) { const e = $('o' + j); e.className = 'opt' + (rev ? (j === it.a ? ' ok' : ' no') : ''); }
    // countdown 3..1
    const cd = cl(a + 3.0 - t, 0, 2.4); $('cdn').textContent = rev ? '✓' : String(Math.ceil(cd / .8));
    $('ringp').style.strokeDashoffset = String(283 * (1 - cd / 2.4));
    o('cd', io(t, a + .5, a + .7) * (1 - io(t, a + 3.0, a + 3.2)), 0, 1 + .08 * Math.sin(t * 25) * (cd > 0 && cd < .8 ? 1 : 0));
    const sk = io(t, a + 3.0, a + 3.25, back); o('ans', io(t, a + 3.0, a + 3.15) * (1 - io(t, a + RD - .3, a + RD - .05)), 0, .6 + .4 * sk);
    $('ans').firstChild.textContent = it.say; $('ans').className = 'ans a' + it.a;
  } else { o('q', 0); o('opts', 0); o('cd', 0); o('ans', 0); }
  caption($('cap'), ['5', 'أشياء..', '3', 'ثوانٍ', 'لكل', 'سؤال'], t, .3, .3, .4);
  caption($('cap2'), ['خطأ', 'واحد', 'في', 'التصنيف', '=', 'فاتورة', 'خاطئة'], t, 23.7, .2, 1.0);
  $('dim').style.opacity = .8 * io(t, 23.5, 24.3);
  const ck = io(t, 25.0, 25.5, back); o('cta', io(t, 24.9, 25.3), (1 - ck) * 80, .92 + .08 * ck);
  o('pill', io(t, 25.7, 26), 0, .8 + .2 * io(t, 25.7, 26.1, back) + .03 * Math.sin(t * 8) * io(t, 26.2, 26.6));
  $('grain').style.backgroundPosition = `${(t * 997) % 300}px ${(t * 613) % 300}px`;
  $('fade').style.opacity = Math.max(1 - io(t, 0, .3), io(t, DUR - .3, DUR));
};
window.ready = () => true;
window.seek(0);
