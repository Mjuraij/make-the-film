# Synthesized upbeat score + voice-over + UI sound cues, all on the picture's clock.
import numpy as np, soundfile as sf
from timeline import TL, TOTAL, TRANS

SR = 48000; N = int((TOTAL + 0.5) * SR)
BPM = 112; BEAT = 60 / BPM; BAR = 4 * BEAT
rng = np.random.default_rng(3)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2)); vo = np.zeros(N)

def midi(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, start, sig, pan=0.0, g=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i: return
    sig = sig[: j - i] * g
    if buf.ndim == 1: buf[i:j] += sig; return
    buf[i:j, 0] += sig * np.sqrt(0.5 * (1 - pan)); buf[i:j, 1] += sig * np.sqrt(0.5 * (1 + pan))

def onepole(x, a):
    y = np.empty_like(x); acc = 0.0
    for k in range(len(x)): acc += a * (x[k] - acc); y[k] = acc
    return y

def saw(f, n, ph=0.0):
    t = np.arange(n) / SR; return 2 * ((f * t + ph) % 1) - 1

CHORDS = [[48, 52, 55, 59], [43, 50, 55, 59], [45, 52, 57, 60], [41, 48, 53, 57]]  # Cmaj7 G Am F
nbars = int(TOTAL / BAR) + 2
end_t = TL[-1]["end"]

# pad (block-wise lowpass via FFT smoothing for speed)
def lowpass_fft(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / np.sqrt(1 + (f / fc) ** 4); return np.fft.irfft(X, len(x))

for b in range(nbars):
    t0 = b * BAR
    if t0 > end_t - 0.5: break
    ch = CHORDS[b % 4]; n = int(BAR * SR * 1.15)
    for side, det in ((-0.7, -0.08), (0.7, 0.08)):
        sig = sum(saw(midi(m + 12) * (1 + det / 100), n, rng.random()) for m in ch) / len(ch)
        env = np.minimum(1, np.arange(n) / (0.25 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.3 * SR))
        add(mus, t0, lowpass_fft(sig, 1400) * env, side, 0.10)
    # bass: root on 8ths with pumping envelope
    root = ch[0] - 12
    for e in range(8):
        n2 = int(BEAT / 2 * SR); tt = np.arange(n2) / SR
        sig = np.sin(2 * np.pi * midi(root) * tt) + 0.25 * np.sin(4 * np.pi * midi(root) * tt)
        env = np.exp(-tt * 6) * np.minimum(1, tt / 0.005)
        if b >= 1: add(mus, t0 + e * BEAT / 2, sig * env, 0, 0.22)
    # pluck arpeggio, 8ths
    pat = [0, 2, 1, 3, 2, 1, 3, 2]
    for e in range(8):
        m = ch[pat[e]] + 24; n2 = int(0.4 * SR); tt = np.arange(n2) / SR
        f = midi(m); sig = (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * f * tt)) + 0.3 * np.sin(4 * np.pi * f * tt)
        sig *= np.exp(-tt * 9) * np.minimum(1, tt / 0.003)
        if b >= 2: add(mus, t0 + e * BEAT / 2, sig, -0.45 if e % 2 else 0.45, 0.075)
    # drums from bar 2
    if b >= 2:
        for q in range(4):
            tq = t0 + q * BEAT
            n2 = int(0.35 * SR); tt = np.arange(n2) / SR
            f = 45 + 110 * np.exp(-tt * 28); kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
            add(mus, tq, kick, 0, 0.42)
            if q in (1, 3):
                n3 = int(0.2 * SR); tt = np.arange(n3) / SR
                clap = lowpass_fft(rng.standard_normal(n3), 3500) * np.exp(-tt * 22)
                add(mus, tq, clap, 0.1, 0.16)
            n4 = int(0.06 * SR); tt = np.arange(n4) / SR
            hat = np.diff(rng.standard_normal(n4 + 1)) * np.exp(-tt * 70)
            add(mus, tq + BEAT / 2, hat, 0.3, 0.05)

# fade music out over the last seconds
fo = int((end_t - 2.5) * SR); g = np.ones(N); g[fo:] = np.clip(1 - (np.arange(N - fo)) / (2.5 * SR), 0, 1); mus *= g[:, None]
fi = int(1.0 * SR); mus[:fi] *= np.linspace(0, 1, fi)[:, None]

# voice-over
for s in TL:
    for i, (a, _) in enumerate(s["lines"]):
        x, sr = sf.read(f"build/vo/{s['scene']['id']}_{i}.wav")
        if x.ndim > 1: x = x.mean(1)
        x = np.interp(np.arange(int(len(x) * SR / sr)) / SR, np.arange(len(x)) / sr, x)
        add(vo, a, x)
vo *= 0.5 / np.max(np.abs(vo))

# duck music under the voice
env = np.abs(vo); win = int(0.05 * SR)
env = np.convolve(env, np.ones(win) / win, "same")
speaking = (env > 0.01).astype(float)
k = int(0.35 * SR); speaking = np.convolve(speaking, np.ones(k) / k, "same"); speaking = np.clip(speaking * 1.5, 0, 1)
mus *= (1 - 0.6 * speaking)[:, None]

# UI cues: whoosh at every transition, soft pop on each bullet
for s in TL[1:]:
    n = int(0.7 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
    sw = np.sin(np.pi * tt / 0.7) ** 2
    lo = lowpass_fft(x, 2500); add(sfx, s["start"] - TRANS / 2 - 0.05, (lo - lowpass_fft(x, 300)) * sw, 0, 0.13)
for s in TL:
    sc = s["scene"]
    for k_, (txt, li) in enumerate(sc.get("bullets", [])):
        t0 = s["lines"][li][0] + 0.1 + 0.35 * sum(1 for b in sc["bullets"][:k_] if b[1] == li)
        n = int(0.12 * SR); tt = np.arange(n) / SR
        f = 900 + 500 * np.exp(-tt * 40); pop = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 35)
        add(sfx, t0, pop, 0.2, 0.10)

mix = mus * 0.4 + sfx * 0.7 + vo[:, None] * 1.0
mix *= 0.89 / np.max(np.abs(mix))
sf.write("build/mix.wav", mix.astype(np.float32), SR, subtype="FLOAT")
print("mix", mix.shape[0] / SR, "s")
sp = speaking > 0.9
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
print("voice rms dB (speaking):", round(db(vo[sp]), 1), " music+sfx under voice:", round(db((mus * 0.4 + sfx * 0.7)[sp].mean(1)), 1),
      " music in gaps:", round(db((mus * 0.4 + sfx * 0.7)[~sp].mean(1)), 1))
