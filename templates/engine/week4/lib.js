// shared helpers for week-3 reels
export const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
export const eo = x => 1 - Math.pow(1 - x, 3);
export const back = x => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
export const io = (t, a, b, f = ease) => f(cl((t - a) / (b - a)));
export const lerp = (a, b, k) => a + (b - a) * k;
export const L3 = (a, b, k) => a.map((v, i) => lerp(v, b[i], k));
// smooth pseudo-random noise for handheld camera
export function hn(t, s) { return Math.sin(t * 1.3 + s) * .5 + Math.sin(t * 2.7 + s * 1.7) * .3 + Math.sin(t * 5.1 + s * 2.3) * .2; }
export function canvasTex(THREE, w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  const x = c.getContext('2d'); draw(x, w, h);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; return tx;
}
export function rr(x, X, Y, W, H, r) { x.beginPath(); x.moveTo(X + r, Y); x.arcTo(X + W, Y, X + W, Y + H, r); x.arcTo(X + W, Y + H, X, Y + H, r); x.arcTo(X, Y + H, X, Y, r); x.arcTo(X, Y, X + W, Y, r); x.closePath(); }
// Arabic-friendly text (rtl), returns nothing
export function T(x, s, X, Y, font, color, align = 'right') { x.font = font; x.fillStyle = color; x.textAlign = align; x.direction = 'rtl'; x.fillText(s, X, Y); }
// creator-style captions: words revealed one by one, current word highlighted
export function caption(el, words, t, t0, per, hold) {
  if (t < t0 || t > t0 + words.length * per + hold) { el.style.opacity = 0; return; }
  el.style.opacity = Math.min(1, (t - t0) / .15) * (1 - cl((t - (t0 + words.length * per + hold - .25)) / .25));
  const n = Math.floor((t - t0) / per);
  el.innerHTML = words.map((w, i) => i > n ? `<span style="opacity:0">${w}</span>` : `<span class="${i === n ? 'cur' : ''}">${w}</span>`).join(' ');
}
