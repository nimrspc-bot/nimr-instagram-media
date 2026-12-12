"""Synthetic sound design only (no music/samples). mix(cues, dur, path, pad=...)"""
import numpy as np, wave
SR = 44100
def t_(d): return np.arange(int(d * SR)) / SR
def env(x, a=0.005, r=0.2):
    n = len(x); e = np.ones(n)
    na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    return x * e * np.exp(-np.arange(n) / SR / max(r, 1e-3))
def tone(f, d, r=0.3, harm=(1, .5, .25)):
    t = t_(d); return env(sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm)), r=r)
def tick(): return tone(1500, .08, .02, (1,)) * .5
def add(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n)
    for x in xs: o[:len(x)] += x
    return o
def chime(base=880): return add(tone(base, 1.6, .6), .7 * np.pad(tone(base * 1.5, 1.4, .5), (int(.08 * SR), 0))) * .35
def low(): return tone(180, .6, .25, (1, .3)) * .45
def whoosh(d=.7, lo=300, hi=3000):
    n = int(d * SR); x = np.random.randn(n)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < lo) | (fr > hi)] = 0
    y = np.fft.irfft(X, n); y /= np.abs(y).max() + 1e-9
    return y * np.sin(np.pi * np.linspace(0, 1, n)) ** 2 * .35
def boom(): t = t_(1.8); return np.sin(2 * np.pi * (55 + 30 * np.exp(-t * 6)) * t) * np.exp(-t * 2.2) * .8
def riser(d=2.0):
    t = t_(d); f = 200 + 1200 * (t / d) ** 2
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 1.5 * .18 + whoosh(d, 800, 6000) * (t / d) * .6
def shimmer(d=2.5):
    out = np.zeros(int(d * SR))
    for k in range(18):
        s = np.random.uniform(0, d - .6); f = np.random.choice([1318, 1568, 1760, 2093, 2349, 2637])
        a = tone(f, .6, .25, (1, .2)) * .08; i = int(s * SR); out[i:i + len(a)] += a[:len(out) - i]
    return out
def creak(d=.6):
    t = t_(d); f = 90 + 40 * np.sin(2 * np.pi * 3 * t)
    return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 2) * .05 + whoosh(d, 150, 900) * .5
def pad(d, chord=(220, 277.2, 329.6), vol=.05):
    t = t_(d); x = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * .2 * t)) for f in chord)
    x *= (0.6 + 0.4 * np.sin(2 * np.pi * t / 8)); fade = np.minimum(1, np.minimum(t / 1.5, (d - t) / 1.5))
    return x * fade * vol
def mix(cues, d, path, padchord=None, padvol=.05):
    out = np.zeros(int(d * SR) + SR)
    if padchord: p = pad(d, padchord, padvol); out[:len(p)] += p
    for s, x in cues:
        i = int(s * SR); out[i:i + len(x)] += x[:len(out) - i]
    out = out[:int(d * SR)]; out /= max(1, np.abs(out).max() / .9)
    st = (np.stack([out, out], 1) * 32767).astype(np.int16)
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
