#!/usr/bin/env python3
"""Sound design déterministe pour le spot Cleavr 8 M€ (48 kHz stéréo 16 bits).

Carte d'événements (absolue, timeline) :
  0.25s riser discret + micro-ticks pendant le compteur
  1.20s sub-bass impact sec (verrouillage du 8 M€)
  2.35s whoosh filtré court vers l'UI
  3.36s / 4.11s / 4.81s chimes cristallins (encaissements)
  5.68s micro-impact x3 (cartes métriques, stagger 0.12s)
  6.80s whoosh doux + nappe grave ultra-discrète jusqu'à 8.0s
Pic normalisé à -1.5 dBFS. Zéro saturation, fade propre sur les 200 dernières ms.
"""
import math, random, struct, wave

SR = 48000
DUR = 8.0
N = int(SR * DUR)
L = [0.0] * N
R = [0.0] * N
random.seed(20261006)

def add(i, l, r):
    if 0 <= i < N:
        L[i] += l
        R[i] += r

def env_exp(t, tau):
    return math.exp(-t / tau)

def stereo(p, spread):
    """splay a mono sample left/right with equal-power pan spread [-1..1]."""
    return p * math.cos((p if 0 else 0) or 0), p * 1

# ---------- 0.25s -> 1.2s : riser discret ----------
t0 = int(0.25 * SR)
t1 = int(1.20 * SR)
sub = 0.0
for i in range(t0, t1):
    t = (i - t0) / SR
    k = t / (t1 - t0) * SR  # 0..1 progress
    prog = t / ((t1 - t0) / SR)
    amp = 0.11 * prog * prog
    noise = (random.random() * 2 - 1) * amp
    # swept sines : colonne de bas->haut
    f = 170 + 700 * prog * prog
    tone = amp * 0.55 * math.sin(2 * math.pi * f * t)
    add(i, noise + tone, noise * 0.8 + tone)

# ticks discrets pendant la montée du compteur
for k in range(10):
    i = int((0.30 + 0.093 * k) * SR)
    for j in range(int(0.012 * SR)):
        tt = j / SR
        s = math.sin(2 * math.pi * 1500 * tt) * env_exp(tt, 0.004) * 0.22 * (0.5 + 0.5 * k / 10)
        add(i + j, s, s)

# ---------- 1.20s : sub-bass impact sec ----------
i0 = int(1.20 * SR)
for j in range(int(1.5 * SR)):
    t = j / SR
    s = 0.95 * math.sin(2 * math.pi * 52 * t) * env_exp(t, 0.16)
    s += 0.34 * math.sin(2 * math.pi * 104 * t) * env_exp(t, 0.11)
    s += 0.09 * (random.random() * 2 - 1) * env_exp(t, 0.006)  # click
    add(i0 + j, s, s * 0.92)

# ---------- 2.35s : whoosh filtré court ----------
i0 = int(2.35 * SR)
n = int(0.34 * SR)
yL = yR = 0.0
for j in range(n):
    x = random.random() * 2 - 1
    fc = 3200 - 2600 * (j / n)          # 3200 -> 600 Hz
    aL = 1 - math.exp(-2 * math.pi * fc / SR)
    yL += aL * (x - yL)
    yR += aL * (x - yR)
    env = math.sin(math.pi * j / n) ** 1.6
    add(i0 + j, yL * env * 0.9, yR * env * 0.75)

# ---------- 3.36 / 4.11 / 4.81 : chimes cristallins ----------
def chime(at, base, amp, cut):
    partials = [(1.0, 1.0), (2.76, 0.38), (5.40, 0.13)]
    i0 = int(at * SR)
    for j in range(int((cut if 0 else 1.15) * SR)):
        t = j / SR
        s = 0.0
        for mult, pa in partials:
            s += pa * math.sin(2 * math.pi * base * mult * t) * env_exp(t, 0.42)
        s *= amp
        det = 1.0016  # léger écho stéréo
        sR = 0.0
        for mult, pa in partials:
            sR += pa * math.sin(2 * math.pi * base * mult * det * t) * env_exp(t, 0.42)
        add(i0 + j, s, sR * amp / amp if s else 0)

for at, pitch in [(3.36, 1175.0), (4.11, 1318.5), (4.81, 1568.0)]:
    i0 = int(at * SR)
    i1 = min(N, i0 + int(1.15 * SR))
    for j in range(i1 - i0):
        t = j / SR
        dl = sum(pa * math.sin(2 * math.pi * pitch * m * t) for m, pa in [(1.0, 1.0), (2.76, 0.38), (5.40, 0.13)]) * env_exp(t, 0.42) * 0.42
        dr = sum(pa * math.sin(2 * math.pi * pitch * m * 1.0016 * t) for m, pa in [(1.0, 1.0), (2.76, 0.38), (5.40, 0.13)]) * env_exp(t, 0.42) * 0.42
        add(i0 + j, dl, dr)

# ---------- 5.68s : micro-impacts x3 (stagger 0.12s) ----------
for k in range(3):
    i0 = int((5.68 + 0.12 * k) * SR)
    for j in range(int(0.11 * SR)):
        t = j / SR
        s = 0.42 * math.sin(2 * math.pi * 68 * t) * env_exp(t, 0.030)
        s += 0.20 * (random.random() * 2 - 1) * env_exp(t, 0.0035)
        add(i0 + j, s, s)

# ---------- 6.80s : whoosh doux + nappe grave, fade out 200ms ----------
i0 = int(6.80 * SR)
n = min(N - i0, int(1.2 * SR))
yL = yR = 0.0
for j in range(n):
    x = random.random() * 2 - 1
    fc = 900 - 520 * j / n
    aL = 1 - math.exp(-2 * math.pi * fc / SR)
    yL += aL * (x - yL); yR += aL * (x - yR)
    env = math.sin(math.pi * min(1.0, j / n)) ** 1.4
    add(i0 + j, yL * env * 0.34, yR * env * 0.3)
for j in range(n):
    t = j / SR
    fade = 1.0
    if j > n - int(0.2 * SR):
        fade = (n - j) / (0.2 * SR)
    drone = 0.085 * math.sin(2 * math.pi * 110 * t) + 0.05 * math.sin(2 * math.pi * 165 * t) + 0.028 * math.sin(2 * math.pi * 220 * t)
    add(i0 + j, drone * fade, drone * fade * 0.96)

# ---------- normalisation -1.5 dBFS ----------
peak = max(max(abs(x) for x in L), max(abs(x) for x in R), 1e-9)
gain = (10 ** (-1.5 / 20)) / peak
out = wave.open('/tmp/cleavr-8m.wav', 'wb')
out.setnchannels(2)
out.setsampwidth(2)
out.setframerate(SR)
frames = b''.join(struct.pack('<hh', int(max(-1.0, min(1.0, L[i] * gain)) * 32767),
                              int(max(-1.0, min(1.0, R[i] * gain)) * 32767)) for i in range(N))
out.writeframesraw(frames)
out.close()
print('peak avant norm %.3f -> gain %.3f' % (peak, gain))
