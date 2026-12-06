import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { cl, ease, eo, back, io, lerp, L3, hn, caption } from './lib.js';

const W = 1080, H = 1920, DUR = window.DUR;
await document.fonts.load('900 100px Cairo'); await document.fonts.load('800 100px Cairo'); await document.fonts.load('900 100px Mont');
const ren = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
ren.setSize(W, H); ren.setPixelRatio(1); ren.outputColorSpace = THREE.SRGBColorSpace;
ren.toneMapping = THREE.ACESFilmicToneMapping; ren.toneMappingExposure = .95;
ren.shadowMap.enabled = true; ren.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.insertBefore(ren.domElement, document.body.firstChild);
const sc = new THREE.Scene();
const HAZE = new THREE.Color(0xe7b98a); sc.fog = new THREE.FogExp2(HAZE, .0017);
const cam = new THREE.PerspectiveCamera(50, W / H, .5, 3000);
const SUN = new THREE.Vector3(-.55, .16, -1).normalize();

// ---- noise ----
const perm = new Uint8Array(512); { let s = 11; const p = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { s = (s * 16807) % 2147483647; const j = s % (i + 1); [p[i], p[j]] = [p[j], p[i]]; } for (let i = 0; i < 512; i++) perm[i] = p[i & 255]; }
const fade = t => t * t * t * (t * (t * 6 - 15) + 10);
const grad = (h, x, y) => ((h & 1) ? -x : x) + ((h & 2) ? -y : y) * ((h & 4) ? .5 : 1);
function noise(x, y) { const X = Math.floor(x) & 255, Y = Math.floor(y) & 255; x -= Math.floor(x); y -= Math.floor(y); const u = fade(x), v = fade(y);
  const a = perm[X] + Y, b = perm[X + 1] + Y; return lerp(lerp(grad(perm[a], x, y), grad(perm[b], x - 1, y), u), lerp(grad(perm[a + 1], x, y - 1), grad(perm[b + 1], x - 1, y - 1), u), v); }
function ridged(x, y) { let s = 0, a = 1, f = 1, w = 1; for (let i = 0; i < 7; i++) { let n = 1 - Math.abs(noise(x * f, y * f)); n *= n; n *= w; w = cl(n * 1.6); s += n * a; a *= .5; f *= 2.03; } return s; }
function fbm(x, y) { let s = 0, a = .5, f = 1; for (let i = 0; i < 5; i++) { s += noise(x * f, y * f) * a; a *= .5; f *= 2.1; } return s; }
const SIZE = 1400, SEG = 420;
function height(x, z) {
  const r = ridged(x * .0042 + 3.1, z * .0042 + 7.7), m = fbm(x * .0016, z * .0016);
  let h = r * 78 + m * 40 - 10;
  // valley (wadi) along z near x = 18*sin(z/160)
  const vx = 22 * Math.sin(z / 170), d = Math.abs(x - vx);
  const valley = cl((d - 26) / 120); h = lerp(4 + fbm(x * .02, z * .02) * 3, h, valley * valley * (3 - 2 * valley));
  return h;
}
// ---- terrain ----
const geo = new THREE.PlaneGeometry(SIZE, SIZE, SEG, SEG); geo.rotateX(-Math.PI / 2);
const pos = geo.attributes.position, cols = []; const c = new THREE.Color();
for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), z = pos.getZ(i) - 450; pos.setY(i, height(x, z)); pos.setZ(i, z); }
geo.computeVertexNormals(); const nrm = geo.attributes.normal;
const rockA = new THREE.Color(0x7c5a46), rockB = new THREE.Color(0x5b4033), rockC = new THREE.Color(0x9b7457), sand = new THREE.Color(0xc9a47a), green = new THREE.Color(0x5e6b3a);
for (let i = 0; i < pos.count; i++) { const y = pos.getY(i), ny = nrm.getY(i), x = pos.getX(i), z = pos.getZ(i);
  const n = fbm(x * .03, z * .03) * .5 + .5; c.copy(rockA).lerp(rockB, cl((1 - ny) * 2.2)).lerp(rockC, cl(n * .9 - .2));
  if (y < 9) c.lerp(sand, cl((9 - y) / 5) * cl(ny * 1.4 - .3));
  if (y < 6 && fbm(x * .08, z * .08) > .22) c.lerp(green, .55); // date palms / acacia patches in wadi
  c.multiplyScalar(.9 + fbm(x * .2, z * .2) * .25); cols.push(c.r, c.g, c.b); }
geo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3));
const terr = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .96, metalness: 0 })); terr.receiveShadow = true; terr.castShadow = true; sc.add(terr);
// sky dome
const sky = new THREE.Mesh(new THREE.SphereGeometry(2500, 48, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
  uniforms: { sun: { value: SUN } },
  vertexShader: 'varying vec3 vd; void main(){ vd = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform vec3 sun; varying vec3 vd;
  void main(){ float e = clamp(vd.y,0.,1.); vec3 top=vec3(.10,.20,.42), mid=vec3(.55,.52,.62), hor=vec3(1.,.70,.45);
   vec3 col = mix(hor, mid, smoothstep(.0,.18,e)); col = mix(col, top, smoothstep(.15,.6,e));
   float s = max(dot(vd, sun),0.); col += vec3(1.,.62,.3)*pow(s,8.)*.55 + vec3(1.,.85,.6)*pow(s,200.)*3.5 + vec3(1.,.9,.7)*smoothstep(.9995,.9998,s)*6.;
   if(vd.y<0.) col = vec3(.91,.72,.54);
   gl_FragColor = vec4(col,1.); }` }));
sc.add(sky);
// lights
const sun = new THREE.DirectionalLight(0xffc07a, 5.0); sun.position.copy(SUN).multiplyScalar(600); sun.target.position.set(0, 0, -250); sc.add(sun.target);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); Object.assign(sun.shadow.camera, { left: -420, right: 420, top: 420, bottom: -420, near: 10, far: 1600 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .6; sc.add(sun);
sc.add(new THREE.HemisphereLight(0x9ab6e6, 0x6a4a35, .8));

// ---- growth pillars in the wadi ----
const PZ = -330, vxAt = z => 22 * Math.sin(z / 170);
const pillars = [];
const goldM = new THREE.MeshStandardMaterial({ color: 0xf2c25a, metalness: .85, roughness: .22, emissive: 0xe3a72f, emissiveIntensity: .55 });
const blueM = new THREE.MeshStandardMaterial({ color: 0x8fb6ea, metalness: .7, roughness: .28, emissive: 0x2a5fae, emissiveIntensity: .35 });
[[-15, 18.835, blueM], [15, 19.543, goldM]].forEach(([dx, v, m], i) => {
  const g = new THREE.Group(); const x = vxAt(PZ) + dx; g.position.set(x, height(x, PZ) - 1, PZ);
  const hgt = v * 2.4; const b = new THREE.Mesh(new THREE.BoxGeometry(14, 1, 14), m); b.castShadow = true; g.add(b);
  const cap = new THREE.Mesh(new THREE.BoxGeometry(15, 1.2, 15), new THREE.MeshStandardMaterial({ color: 0xfff1c9, emissive: 0xffd27a, emissiveIntensity: 2.2 })); g.add(cap);
  const edges = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(14, 1, 14)), new THREE.LineBasicMaterial({ color: 0xfff0c0 })); b.add(edges);
  // stone plinth
  const pl = new THREE.Mesh(new THREE.CylinderGeometry(13, 15, 3, 8), new THREE.MeshStandardMaterial({ color: 0xb89470, roughness: .9 })); pl.position.y = 1.5; pl.castShadow = true; pl.receiveShadow = true; g.add(pl);
  sc.add(g); pillars.push({ g, b, cap, hgt, v });
});
const beam = new THREE.PointLight(0xffc870, 0, 260, 1.4); beam.position.set(vxAt(PZ), 30, PZ + 10); sc.add(beam);
// dust motes in the low sun
const dg = new THREE.BufferGeometry(), dp = []; { let s = 5; const R = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 1400; i++) dp.push((R() - .5) * 160, R() * 70, -R() * 420); }
dg.setAttribute('position', new THREE.Float32BufferAttribute(dp, 3));
const dust = new THREE.Points(dg, new THREE.PointsMaterial({ color: 0xffd9a0, size: .5, transparent: true, opacity: .55, blending: THREE.AdditiveBlending, depthWrite: false })); sc.add(dust);

const comp = new EffectComposer(ren); comp.setSize(W, H); comp.addPass(new RenderPass(sc, cam));
const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .55, .7, .82); comp.addPass(bloom); comp.addPass(new OutputPass());

// camera: drone flight along the wadi
function flight(t) {
  const z = lerp(120, -150, io(t, 0, 10.5, x => x)); const k = io(t, 10.5, 15.5);
  const zz = lerp(z, -175, k);
  const x = vxAt(zz) + 6 * Math.sin(t * .4);
  const ground = height(x, zz);
  const y = Math.max(ground, 6) + lerp(22, 46, k) + 4 * Math.sin(t * .6);
  const tz = lerp(zz - 120, PZ, k), tx = vxAt(tz), ty = lerp(18, 30, k);
  const fin = io(t, 15.5, DUR); // slow rise for CTA
  return [[x, y + fin * 40, zz + fin * 20], [tx, ty + fin * 20, tz]];
}
const $ = id => document.getElementById(id); const v3 = new THREE.Vector3();
function label(id, obj, y, a, dx = 0) { const e = $(id); v3.set(obj.position.x, obj.position.y + y, obj.position.z).project(cam);
  e.style.left = ((v3.x + 1) / 2 * W + dx) + 'px'; e.style.top = ((1 - v3.y) / 2 * H) + 'px'; e.style.opacity = a; e.style.transform = `translate(-50%,-110%) scale(${.85 + .15 * a})`; }
window.seek = function (t) {
  const [p, g] = flight(t); const hh = .35;
  cam.position.set(p[0] + hn(t, 1) * hh, p[1] + hn(t, 2) * hh, p[2]); cam.lookAt(g[0], g[1], g[2]);
  cam.rotation.z += Math.sin(t * .4) * .03; cam.fov = 52 - 6 * io(t, 10, 15); cam.updateProjectionMatrix();
  pillars.forEach((P, i) => { const k = io(t, 5.2 + i * .9, 7.4 + i * .9, eo); const h = Math.max(.01, P.hgt * k);
    P.b.scale.y = h; P.b.position.y = 3 + h / 2; P.cap.position.y = 3 + h + .6; P.g.visible = t > 5; });
  beam.intensity = 260 * io(t, 6, 9);
  const da = dg.attributes.position; for (let j = 0; j < da.count; j++) da.array[j * 3 + 1] = (dp[j * 3 + 1] + t * 1.5 * ((j % 7) / 7 + .3)) % 70; da.needsUpdate = true;
  dust.position.set(p[0], 0, p[2]);
  comp.render();
  // overlays
  const o = (id, a, y = 0, s = 1) => { const e = $(id); e.style.opacity = a; e.style.transform = `translateY(${y}px) scale(${s})`; };
  o('logo', io(t, .2, .7) * (1 - io(t, 15.2, 15.8)));
  const hk = io(t, .15, .5, back); o('hook', io(t, .1, .35) * (1 - io(t, 4.4, 4.9)), (1 - hk) * 50, .9 + .1 * hk);
  const cnt = io(t, .5, 2.4, eo); $('pct').textContent = (3.8 * cnt).toFixed(1) + '%';
  o('pct', io(t, .4, .7), 0, 1 + .08 * Math.max(0, 1 - Math.abs(t - 2.5) * 4));
  label('lb0', pillars[0].g, 3 + pillars[0].hgt * io(t, 5.2, 7.4, eo) + 2, io(t, 7.0, 7.5) * (1 - io(t, 12.6, 13.0)), -95 * (1 - io(t, 9, 11)));
  label('lb1', pillars[1].g, 3 + pillars[1].hgt * io(t, 6.1, 8.3, eo) + 2, io(t, 7.9, 8.4) * (1 - io(t, 12.6, 13.0)), 95 * (1 - io(t, 9, 11)));
  const ck = io(t, 9.0, 9.5, back); o('split', io(t, 9.0, 9.3) * (1 - io(t, 12.6, 13.0)), (1 - ck) * -40, .92 + .08 * ck);
  const pv = io(t, 13.0, 13.35, back); o('pivot', io(t, 12.95, 13.2) * (1 - io(t, 15.3, 15.7)), 0, .7 + .3 * pv);
  $('dim').style.opacity = .35 * io(t, 12.8, 13.4) + .45 * io(t, 15.4, 16.2);
  caption($('cap'), ['النمو', 'فرصة..', 'لمن', 'يعرف', 'أرقامه', 'بدقة'], t, 3.0, .3, 1.6);
  if (t > 9 && t < 13) caption($('cap'), ['النفط', 'قاد', 'النمو..', 'وغير', 'النفطي', 'يتقدّم'], t, 9.6, .28, 1.4);
  if (t > 13 && t < 15.6) caption($('cap'), ['هل', 'تعرف', 'رقمها', 'الحقيقي؟'], t, 13.6, .3, .8);
  const ek = io(t, 15.8, 16.4, back); o('cta', io(t, 15.7, 16.1), (1 - ek) * 70, .92 + .08 * ek);
  o('pill', io(t, 17.0, 17.3), 0, .8 + .2 * io(t, 17.0, 17.4, back) + .03 * Math.sin(t * 8) * io(t, 17.5, 18));
  o('src', io(t, 3, 3.5) * (1 - io(t, 15.2, 15.6)));
  $('grain').style.backgroundPosition = `${(t * 997) % 300}px ${(t * 613) % 300}px`;
  $('fade').style.opacity = Math.max(1 - io(t, 0, .3), io(t, DUR - .3, DUR));
};
window.ready = () => true;
window.seek(0);
