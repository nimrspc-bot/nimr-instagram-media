// R11 – WOW: hundreds of paper invoices swirl over the Sharqiyah (Wahiba) sand dunes and settle into a rising bar chart
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { cl, ease, eo, back, io, lerp, L3, hn, canvasTex, rr, T, caption } from './lib.js';
const W = 1080, H = 1920, DUR = window.DUR;
await document.fonts.load('900 100px Cairo'); await document.fonts.load('800 100px Cairo'); await document.fonts.load('900 100px Mont'); await document.fonts.load('700 100px Mont');
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setSize(W, H); ren.setPixelRatio(1); ren.outputColorSpace = THREE.SRGBColorSpace; ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = .95;
ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.insertBefore(ren.domElement, document.body.firstChild);
const sc = new THREE.Scene(); sc.fog = new THREE.FogExp2(new THREE.Color(0xf0b583), .0045);
const cam = new THREE.PerspectiveCamera(50, W / H, .2, 2000);
const SUN = new THREE.Vector3(.6, .12, -1).normalize();
let s0 = 11; const R = () => (s0 = (s0 * 16807) % 2147483647) / 2147483647;
// ---- dunes ----
const fade = t => t * t * t * (t * (t * 6 - 15) + 10);
const perm = new Uint8Array(512); { const p = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; } for (let i = 0; i < 512; i++) perm[i] = p[i & 255]; }
const grad = (h, x, y) => ((h & 1) ? -x : x) + ((h & 2) ? -y : y) * ((h & 4) ? .5 : 1);
function noise(x, y) { const X = Math.floor(x) & 255, Y = Math.floor(y) & 255; x -= Math.floor(x); y -= Math.floor(y); const u = fade(x), v = fade(y);
  const a = perm[X] + Y, b = perm[X + 1] + Y; return lerp(lerp(grad(perm[a], x, y), grad(perm[b], x - 1, y), u), lerp(grad(perm[a + 1], x, y - 1), grad(perm[b + 1], x - 1, y - 1), u), v); }
const BZ = -46; // chart location
function height(x, z) {
  // linear dunes running N-S (along z) with sharp crests (Wahiba style) + secondary ripples
  const w = x + noise(x * .02, z * .01) * 18;
  const ph = (w / 34) % 1; const p = ph < 0 ? ph + 1 : ph;
  const crest = p < .7 ? Math.pow(p / .7, 1.6) : Math.pow((1 - p) / .3, 1.1);
  let h = crest * (9 + noise(x * .01, z * .008) * 5) + noise(x * .05, z * .05) * 1.2 + noise(x * .3, z * .3) * .08;
  // flat interdune plain where the chart rises
  const d = Math.hypot(x / 1.4, z - BZ); const f = cl((d - 14) / 26); h = lerp(.3, h, f * f * (3 - 2 * f));
  return h;
}
const geo = new THREE.PlaneGeometry(700, 700, 360, 360); geo.rotateX(-Math.PI / 2);
const pos = geo.attributes.position; for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), z = pos.getZ(i) - 250; pos.setZ(i, z); pos.setY(i, height(x, z)); }
geo.computeVertexNormals();
const cols = []; const c = new THREE.Color(), sA = new THREE.Color(0xd9915a), sB = new THREE.Color(0xe8b27a), sC = new THREE.Color(0xb86a3c);
for (let i = 0; i < pos.count; i++) { const n = noise(pos.getX(i) * .04, pos.getZ(i) * .04) * .5 + .5; c.copy(sA).lerp(sB, n).lerp(sC, cl((1 - geo.attributes.normal.getY(i)) * 1.5)); cols.push(c.r, c.g, c.b); }
geo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
const rip = canvasTex(THREE, 512, 512, (x, w, h) => { x.fillStyle = '#808080'; x.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { x.strokeStyle = i % 2 ? '#9a9a9a' : '#666'; x.lineWidth = 3; x.beginPath(); for (let X = 0; X <= w; X += 8) x.lineTo(X, i * 5.7 + Math.sin(X / 40 + i) * 3); x.stroke(); } });
rip.colorSpace = THREE.NoColorSpace; rip.wrapS = rip.wrapT = THREE.RepeatWrapping; rip.repeat.set(90, 90);
const terr = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .92, bumpMap: rip, bumpScale: .6 })); terr.receiveShadow = true; terr.castShadow = true; sc.add(terr);
const sky = new THREE.Mesh(new THREE.SphereGeometry(1500, 48, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { sun: { value: SUN } },
  vertexShader: 'varying vec3 vd; void main(){ vd = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 sun; varying vec3 vd; void main(){ float e = clamp(vd.y,0.,1.); vec3 top=vec3(.12,.22,.45), mid=vec3(.62,.55,.62), hor=vec3(1.,.66,.40);
   vec3 col = mix(hor, mid, smoothstep(.0,.2,e)); col = mix(col, top, smoothstep(.15,.6,e)); float s = max(dot(vd, sun),0.);
   col += vec3(1.,.6,.3)*pow(s,8.)*.6 + vec3(1.,.85,.6)*pow(s,200.)*3.5 + vec3(1.,.9,.7)*smoothstep(.9995,.9998,s)*6.; if(vd.y<0.) col = vec3(.93,.68,.48); gl_FragColor = vec4(col,1.); }` }));
sc.add(sky);
const sun = new THREE.DirectionalLight(0xffbe78, 5.2); sun.position.copy(SUN).multiplyScalar(300); sun.target.position.set(0, 0, -40); sc.add(sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); Object.assign(sun.shadow.camera, { left: -120, right: 120, top: 120, bottom: -120, near: 10, far: 800 }); sun.shadow.bias = -.0005; sun.shadow.normalBias = .4; sc.add(sun);
sc.add(new THREE.HemisphereLight(0x9ab6e6, 0x8a5a35, .75));
// ---- papers ----
const N = 260;
const pTex = canvasTex(THREE, 256, 360, (x, w, h) => { x.fillStyle = '#fbfaf5'; x.fillRect(0, 0, w, h); x.fillStyle = '#0a2350'; x.fillRect(0, 0, w, 44);
  x.fillStyle = '#ffffff'; x.font = '800 26px Cairo'; x.textAlign = 'right'; x.direction = 'rtl'; x.fillText('فاتورة', w - 16, 31);
  for (let i = 0; i < 7; i++) { x.fillStyle = '#d3dbe8'; x.fillRect(20, 70 + i * 30, w - 40 - (i % 3) * 40, 9); } x.fillStyle = '#0a2350'; x.fillRect(20, 300, w - 40, 3); x.fillRect(20, 318, 90, 14); });
const pg = new THREE.PlaneGeometry(1.0, 1.4, 4, 4);
const pm = new THREE.MeshStandardMaterial({ map: pTex, side: THREE.DoubleSide, roughness: .8, emissive: 0xffffff, emissiveMap: pTex, emissiveIntensity: .22 });
const papers = new THREE.InstancedMesh(pg, pm, N); papers.castShadow = true; sc.add(papers);
// chart bars (5) on the plain
const BX = [-10, -5, 0, 5, 10], BH = [4, 6.5, 9, 12.5, 17];
const per = Math.floor(N / 5);
const P = []; for (let i = 0; i < N; i++) {
  const b = Math.min(4, Math.floor(i / per)), k = i % per;
  P.push({ s: [(R() - .5) * 90, 2 + R() * 18, 30 - R() * 50], ph: R() * 6.28, sp: .6 + R() * .8, r: 3 + R() * 7, yv: R(), b,
    end: [BX[b] + (R() - .5) * .25, .4 + (k / per) * BH[b], BZ + (R() - .5) * .25], er: (R() - .5) * .25, tilt: [R() * 6, R() * 6, R() * 6] });
}
const barM = new THREE.MeshPhysicalMaterial({ color: 0x1677d6, transparent: true, opacity: .0, roughness: .2, transmission: 0, emissive: 0x1677d6, emissiveIntensity: .25 });
const bars = BX.map((x, i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1, 2.4), barM.clone()); m.position.set(x, 0, BZ); sc.add(m);
  const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(2.4, 1, 2.4)), new THREE.LineBasicMaterial({ color: 0xffe2a0, transparent: true, opacity: 0 })); m.add(e); m.edge = e; return m; });
// gold trend line through bar tops
const pts = BX.map((x, i) => new THREE.Vector3(x, BH[i] + 1.4, BZ + 1.6));
const curve = new THREE.CatmullRomCurve3(pts);
const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 200, .22, 12, false), new THREE.MeshStandardMaterial({ color: 0xffd27a, emissive: 0xffb43a, emissiveIntensity: 2.2, metalness: .6, roughness: .3 }));
sc.add(tube); tube.geometry.setDrawRange(0, 0);
const head = new THREE.Mesh(new THREE.SphereGeometry(.55, 24, 16), new THREE.MeshStandardMaterial({ color: 0xfff2c8, emissive: 0xffd27a, emissiveIntensity: 3 })); sc.add(head);
// sand particles in wind
const dg = new THREE.BufferGeometry(), dp = []; for (let i = 0; i < 1600; i++) dp.push((R() - .5) * 120, R() * 14, 30 - R() * 110); dg.setAttribute('position', new THREE.Float32BufferAttribute(dp, 3));
const dust = new THREE.Points(dg, new THREE.PointsMaterial({ color: 0xffd9a8, size: .12, transparent: true, opacity: .6, depthWrite: false })); sc.add(dust);

const comp = new EffectComposer(ren); comp.setSize(W, H); comp.addPass(new RenderPass(sc, cam));
comp.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .5, .6, .85)); comp.addPass(new OutputPass());

const dummy = new THREE.Object3D(); const VX = 0, VZ = -18; // vortex centre
const $ = id => document.getElementById(id);
function camAt(t) {
  const K = [[0, [6, 4.2, 30], [0, 6, 0]], [3, [4, 7, 26], [0, 9, -12]], [8.5, [-10, 12, 22], [0, 10, -20]], [12.5, [-2, 13, 12], [0, 8, -42]], [16, [2, 12, 8], [0, 9.5, -45]], [DUR, [0, 17, 10], [0, 9, -46]]];
  let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const k = ease(cl((t - K[i][0]) / (K[i + 1][0] - K[i][0]))); return [L3(K[i][1], K[i + 1][1], k), L3(K[i][2], K[i + 1][2], k)];
}
window.seek = function (t) {
  const vort = io(t, 2.6, 6.5, ease), settle = io(t, 8.6, 12.4, ease);
  for (let i = 0; i < N; i++) { const p = P[i];
    // phase 1: drifting with wind across dunes
    const wx = p.s[0] + t * 9 * p.sp + Math.sin(t * 1.3 + p.ph) * 2, wy = p.s[1] + Math.sin(t * 1.7 + p.ph) * 1.5, wz = p.s[2] + Math.cos(t * .9 + p.ph) * 2;
    // phase 2: vortex column
    const a = p.ph + t * (1.4 + p.sp), rr = p.r * (1 - .4 * p.yv), vy = 1 + p.yv * 24 + Math.sin(t + p.ph) * .6;
    const vx = VX + Math.cos(a) * rr, vz = VZ + Math.sin(a) * rr;
    let x = lerp(((wx + 60) % 120) - 60, vx, vort), y = lerp(wy, vy, vort), z = lerp(wz, vz, vort);
    // phase 3: fly to bar stack (staggered)
    const st = io(t, 8.6 + p.b * .45 + (i % per) / per * .9, 10.6 + p.b * .45 + (i % per) / per * .9, ease);
    x = lerp(x, p.end[0], st); y = lerp(y, p.end[1], st) + Math.sin(st * Math.PI) * 4; z = lerp(z, p.end[2], st);
    dummy.position.set(x, y, z);
    const spin = (1 - st);
    dummy.rotation.set(lerp(-Math.PI / 2, p.tilt[0] + t * 2 * p.sp, spin), lerp(p.er, p.tilt[1] + t * 1.5, spin), lerp(0, p.tilt[2] + t, spin));
    const sc2 = lerp(1, 2.3, st); dummy.scale.set(sc2, sc2, 1);
    dummy.updateMatrix(); papers.setMatrixAt(i, dummy.matrix);
  }
  papers.instanceMatrix.needsUpdate = true;
  bars.forEach((m, i) => { const k = io(t, 10.0 + i * .45, 11.6 + i * .45, eo); const h = Math.max(.01, BH[i] * k); m.scale.y = h; m.position.y = h / 2 + .2; m.material.opacity = .35 * k; m.edge.material.opacity = .9 * k; });
  const lk = io(t, 12.2, 14.6, ease); const cnt = Math.floor(lk * 200) * 12 * 6; tube.geometry.setDrawRange(0, cnt); const hp = curve.getPoint(Math.max(.001, lk)); head.position.copy(hp); head.visible = lk > .01;
  const da = dg.attributes.position; for (let j = 0; j < da.count; j++) da.array[j * 3] = ((dp[j * 3] + t * 14 * ((j % 5) / 5 + .5) + 60) % 120) - 60; da.needsUpdate = true;
  const [cp, cg] = camAt(t); const hh = .18; cam.position.set(cp[0] + hn(t, 1) * hh, cp[1] + hn(t, 2) * hh, cp[2] + hn(t, 3) * hh); cam.lookAt(cg[0], cg[1], cg[2]); cam.rotation.z += Math.sin(t * .5) * .02;
  cam.fov = 50; cam.updateProjectionMatrix();
  comp.render();
  // overlays
  const o = (id, a, y = 0, s = 1) => { const e = $(id); e.style.opacity = a; e.style.transform = `translateY(${y}px) scale(${s})`; };
  o('top', io(t, .2, .6) * (1 - io(t, 16.3, 16.8)));
  const hk = io(t, .15, .45, back); o('hook', io(t, .1, .35) * (1 - io(t, 2.6, 2.9)), (1 - hk) * 50, .9 + .1 * hk);
  caption($('cap'), ['كل', 'فاتورة..', 'رقم'], t, 3.0, .35, 1.6);
  if (t > 5.5 && t < 8.6) caption($('cap'), ['والأرقام', 'المبعثرة..', 'لا', 'تصنع', 'قراراً'], t, 5.8, .3, 1.0);
  if (t > 8.6 && t < 12.2) caption($('cap'), ['رتّبها..', 'وسترى', 'الصورة', 'كاملة'], t, 9.2, .35, 1.4);
  const mk = io(t, 12.6, 13.0, back); o('mid', io(t, 12.5, 12.8) * (1 - io(t, 16.0, 16.4)), (1 - mk) * -40, .9 + .1 * mk);
  $('dim').style.opacity = .8 * io(t, 16.2, 17.0);
  const ek = io(t, 16.8, 17.3, back); o('cta', io(t, 16.7, 17.1), (1 - ek) * 70, .92 + .08 * ek);
  o('pill', io(t, 17.8, 18.1), 0, .8 + .2 * io(t, 17.8, 18.2, back) + .03 * Math.sin(t * 8) * io(t, 18.3, 18.8));
  $('grain').style.backgroundPosition = `${(t * 997) % 300}px ${(t * 613) % 300}px`;
  $('fade').style.opacity = Math.max(1 - io(t, 0, .3), io(t, DUR - .3, DUR));
};
window.ready = () => true;
window.seek(0);
