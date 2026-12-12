// R10 – Common mistake: uncollectable invoices kept in the books (Omani mandoos chest)
import * as P from './props.js';
import { cl, ease, eo, back, io, lerp, L3, hn, canvasTex, rr, T, caption } from './lib.js';
const { THREE } = P;
const W = 1080, H = 1920, DUR = window.DUR;
await P.fonts();
const st = P.stage(W, H, { bg: 0x0d0906, fogNear: 1.4, fogFar: 3.2, aperture: .006, maxblur: .008, env: .35, key: 2.6, keyPos: [-1.0, 1.6, .9], lamp: 2.2, fov: 40 });
const { sc, cam, comp, bokeh, lamp } = st; lamp.position.set(.5, .55, .4);
P.desk(sc, P.woodTex(2), 6, .55);
// palm-frond mat (khous weave) under the chest
const matTex = canvasTex(THREE, 1024, 1024, (x, w, h) => { x.fillStyle = '#c9a15e'; x.fillRect(0, 0, w, h); x.translate(w / 2, h / 2);
  for (let r = 10; r < 500; r += 9) { const c = (Math.floor(r / 9) % 7 === 0) ? '#8b2a1e' : (Math.floor(r / 9) % 7 === 3 ? '#2d5a3a' : (r % 2 ? '#d8b574' : '#b88d4a'));
    x.strokeStyle = c; x.lineWidth = 7; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke();
    for (let a = 0; a < 6.28; a += 12 / r) { x.strokeStyle = 'rgba(80,50,20,.25)'; x.lineWidth = 1.5; x.beginPath(); x.arc(0, 0, r, a, a + 4 / r); x.stroke(); } } });
const mat = new THREE.Mesh(new THREE.CircleGeometry(.42, 96), new THREE.MeshStandardMaterial({ map: matTex, roughness: .95 })); mat.rotation.x = -Math.PI / 2; mat.position.y = .0006; mat.receiveShadow = true; sc.add(mat);
const M = P.mandoos(.36, .23, .17); sc.add(M.g); M.g.rotation.y = 0;
// lamp glow plane (warm bounce)
// invoices
const ages = [['0187', '1,450.000', 'متأخرة 420 يوماً'], ['0203', '960.000', 'متأخرة 380 يوماً'], ['0119', '2,200.000', 'متأخرة 510 أيام'], ['0241', '730.500', 'متأخرة 400 يومٍ'], ['0098', '1,120.000', 'متأخرة 610 أيام'], ['0156', '880.000', 'متأخرة 450 يوماً']];
const inv = ages.map(([n, a, s], i) => { const p = P.paper(P.invoiceTex(n, a, { title: 'فاتورة عميل', date: 'التاريخ: 2025/0' + (i + 1) + '/1' + i, stamp: s }), .14, .198); sc.add(p); return p; });
const fly = [[-.2, .42, .08], [.2, .46, .05], [-.06, .58, -.02], [.1, .34, .16], [-.16, .3, .2], [.06, .5, .12]];
const $ = id => document.getElementById(id);
const tmpQ = new THREE.Quaternion(), tmpE = new THREE.Euler(), tmpM = new THREE.Matrix4();
window.seek = function (t) {
  const open = io(t, 2.2, 3.4, eo) * (1 - io(t, 17.6, 18.3, x => x * x));
  M.lid.rotation.x = -open * 1.95;
  inv.forEach((p, i) => {
    const up = io(t, 2.8 + i * .22, 4.4 + i * .22, eo) * (1 - io(t, 16.2 + i * .15, 17.4 + i * .15, ease));
    const base = [(i % 3 - 1) * .06, .05 + i * .004, (i % 2 - .5) * .05];
    const tgt = fly[i];
    const fl = Math.sin(t * 2.2 + i) * .012 * up;
    p.position.set(lerp(base[0], tgt[0], up) + fl, lerp(base[1], tgt[1], up) + Math.sin(t * 1.7 + i * 2) * .01 * up, lerp(base[2], tgt[2], up));
    // face camera while floating
    tmpM.lookAt(cam.position, p.position, new THREE.Vector3(0, 1, 0)); tmpQ.setFromRotationMatrix(tmpM);
    const flat = new THREE.Quaternion().setFromEuler(tmpE.set(0, i * .7, 0));
    const face = tmpQ.clone().multiply(new THREE.Quaternion().setFromEuler(tmpE.set(Math.PI / 2, 0, (i % 2 - .5) * .3 + Math.sin(t + i) * .08)));
    p.quaternion.copy(flat).slerp(face, up);
    p.visible = up > 0.001 || open > .3;
    // gray-out during "mistake" section
    const g = io(t, 7.2, 8, ease) * (1 - io(t, 11.6, 12.2));
    p.material.forEach(m => m.color && m.color.setScalar(1 - .35 * g));
  });
  // camera
  const K = [[0, [0, .2, .55], [0, .12, .1], 38], [2.2, [0, .42, .95], [0, .16, 0], 40], [5.0, [-.15, .5, 1.15], [0, .34, .04], 40], [11.8, [.18, .48, 1.15], [0, .32, .04], 40], [16.0, [0, .5, 1.0], [0, .18, 0], 40], [19.5, [0, .7, 1.3], [0, .14, 0], 40], [DUR, [0, .75, 1.36], [0, .14, 0], 40]];
  let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const k = ease(cl((t - K[i][0]) / (K[i + 1][0] - K[i][0]))); const p = L3(K[i][1], K[i + 1][1], k), g = L3(K[i][2], K[i + 1][2], k);
  const hh = .003; cam.position.set(p[0] + hn(t, 1) * hh, p[1] + hn(t, 2) * hh, p[2] + hn(t, 3) * hh); cam.fov = 40; cam.updateProjectionMatrix(); cam.lookAt(g[0], g[1], g[2]);
  bokeh.uniforms.focus.value = cam.position.distanceTo(new THREE.Vector3(...g));
  lamp.intensity = 2.2 + Math.sin(t * 9) * .08 + Math.sin(t * 23) * .05; // flicker
  comp.render();
  // ---------- overlays ----------
  const o = (id, a, y = 0, s = 1) => { const e = $(id); e.style.opacity = a; e.style.transform = `translateY(${y}px) scale(${s})`; };
  o('top', io(t, .2, .6) * (1 - io(t, 19.2, 19.7)));
  [[2.2, 7], [7, 12], [12, 19.4]].forEach(([a, b], j) => $('pg' + j).style.width = (cl((t - a) / (b - a)) * 100) + '%');
  const h1 = io(t, .2, .5, back); o('hook', io(t, .15, .4) * (1 - io(t, 2.4, 2.7)), (1 - h1) * 60, .85 + .15 * h1);
  caption($('cap'), ['فواتير', 'لم', 'تُحصَّل', 'منذ', 'أكثر', 'من', 'سنة..'], t, 2.8, .26, 1.6);
  if (t > 4.5 && t < 7.1) caption($('cap'), ['وما', 'زالت', 'في', 'دفاترك', 'أرباحاً'], t, 4.9, .26, .8);
  const mk = io(t, 7.2, 7.6, back); o('mis', io(t, 7.1, 7.4) * (1 - io(t, 11.7, 12.0)), (1 - mk) * -50, .9 + .1 * mk);
  if (t > 8 && t < 12) caption($('cap'), ['أرباح', 'على', 'الورق..', 'ونقد', 'لن', 'يأتي'], t, 8.6, .3, 1.2);
  const fk = io(t, 12.1, 12.5, back); o('fix', io(t, 12.0, 12.3) * (1 - io(t, 19.1, 19.4)), (1 - fk) * -50, .9 + .1 * fk);
  [12.6, 14.4, 16.2].forEach((a, j) => { const e = $('s' + j); const kk = io(t, a, a + .35, back); e.style.opacity = io(t, a, a + .2); e.style.transform = `translateX(${(1 - kk) * -60}px)`; });
  $('dim').style.opacity = .82 * io(t, 19.3, 20.1);
  const ck = io(t, 20.1, 20.6, back); o('cta', io(t, 20.0, 20.4), (1 - ck) * 80, .92 + .08 * ck);
  o('pill', io(t, 21.0, 21.3), 0, .8 + .2 * io(t, 21.0, 21.4, back) + .03 * Math.sin(t * 8) * io(t, 21.5, 21.9));
  $('grain').style.backgroundPosition = `${(t * 997) % 300}px ${(t * 613) % 300}px`;
  $('fade').style.opacity = Math.max(1 - io(t, 0, .3), io(t, DUR - .3, DUR));
};
window.ready = () => true;
window.seek(0);
