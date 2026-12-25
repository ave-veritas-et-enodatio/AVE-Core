"""Q1669: what the neighbors' preference has to win, for a faint swing, by the second-order formula and not by diagonalizing: any wall width, any cut-off.
A swing M_q turns a filled wave k - q/2 into an empty one k + q/2: energy -|M_q|^2 P(q), P(q) = int d3k/(2 pi)^3 (1 + n.n')/(|k| + |k'|), |k| < cut.
At equal mean square only P(0) - P(q) counts, (q^2/8 pi^2)(ln(cut/q) + const) for a high cut-off."""
import os, re, sys, time
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(here, '..', 'loop'), os.path.join(here, '..', 'sponge')]
from walls import Sponge                                                      # noqa: E402
F = {n: (float(a), -float(c)) for n, a, c in re.findall(r'sponge (\w+): area of unlike walls ([\d.]+) s\^2.*?energy goes as (-[\d.]+) x\^2', open(f'{here}/../loop/out/area.txt').read(), re.S)}

# P(0) - P(q) in units of cut^2, as a function of q / cut
xk, wk = np.polynomial.legendre.leggauss(400); xc, wc = np.polynomial.legendre.leggauss(200); xc = (xc + 1) / 2; wc = wc / 2
def drop(t):
    k = (xk + 1) / 2; w = wk / 2
    if t < 1: k = np.r_[k * t, t + (1 - t) * k]; w = np.r_[w * t, w * (1 - t)]
    K = k[:, None]; a = np.sqrt(np.maximum(K**2 + t*t/4 - K*t*xc, 1e-30)); b = np.sqrt(K**2 + t*t/4 + K*t*xc); nn = (K**2 - t*t/4) / (a * b)
    return 1 / (4 * np.pi**2) - 2 * (w[:, None] * wc * K**2 / (4 * np.pi**2) * (1 + nn) / (a + b)).sum()
T = np.r_[0, np.geomspace(1e-3, 60, 260)]; Y = np.array([0.] + [drop(t) for t in T[1:]])
print(f"check: (P(0) - P(q)) 8 pi^2 / q^2 grows by {(Y[1]/T[1]**2 - np.interp(.01, T, Y)/1e-4)*8*np.pi**2/np.log(10):.3f} for each unit of ln(cut/q) (by hand 1)")

N = {'K1': 61, 'D': 61, 'K2': 61, 'G': 61}
for name in ('K1', 'K2', 'D', 'G'):
    a, c = F[name]
    for w in (.05, .1, .2, .4, .8):
        S = Sponge(name, N[name]); S.w = w; n = S.N; fr = np.fft.fftfreq(n, 1/n); G = np.stack(np.meshgrid(fr, fr, fr, indexing='ij'), -1) @ (2*np.pi*np.linalg.inv(S.A).T); q = np.sqrt((G**2).sum(-1))
        s0 = S.sign(); ms = (s0**2).mean(); out = []
        x1 = .06; sp, sm = [S.sign(z) for z in (x1, -x1)]; sp, sm = [v / np.sqrt((v**2).mean()) * np.sqrt(ms) for v in (sp, sm)]; x = (sp.mean() - sm.mean()) / 2
        D0, D1, D2 = [np.abs(np.fft.fftn(v) / v.size)**2 for v in (s0, sp, sm)]
        for cut in (15, 25, 60, 200):
            e = lambda W: (W * np.interp(q / cut, T, Y) * cut**2).sum() * S.room
            loss = e(D0) - (e(D1) + e(D2)) / 2; out.append(f"cut {cut}: {loss/x**2:.2f} x^2, need {loss/x**2/a/c:.2f}, one sign lies {e(D0):.2f} lower")
        print(f"order {name}, wall {w:.2f} s (steps of {S.h:.3f}), one depth: " + "; ".join(out), flush=True)
