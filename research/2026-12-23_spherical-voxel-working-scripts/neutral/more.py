"""Second way for the third harmonic, a misfit of the phases, longer rows, direction, and the swings that electron, muon and tau would need."""
import numpy as np
from ties import pattern, waves, row, between, a, sig
kinds = ('smooth', 'inside voxels', 'windows .2 .2', 'windows .2 .1', 'windows .15 .05', 'windows .1 .1'); v = 174.1; m = dict(electron=.51099895e-3, muon=.1056583755, tau=1.77686)
print("1. third harmonic by a sum over the pattern: average of w A.A, A = sum of w_q q/q^2 exp(iq.r)"); Cs = {}
for kind in kinds:
    out = []
    for n in (32, 48, 64):
        W, _ = pattern(kind, n); f = np.fft.fftfreq(n, 1/n) * 2 * np.pi / a; q = np.stack(np.meshgrid(f, f, f, indexing='ij')); q2 = (q**2).sum(0); q2[0, 0, 0] = 1
        A = [np.fft.ifftn(W * qi / q2) * W.size for qi in q]; w = np.fft.ifftn(W) * W.size; out.append(abs((w * sum(Ai * Ai for Ai in A)).mean()))
    Cs[kind] = out[-1]; print(f"   {kind}: {out[0]:.5f}, {out[1]:.5f}, {out[2]:.5f} on 32, 48, 64 points a side")
print("\n2. swing in beats that the weights over 174 GeV ask for: tie x^3 (field times swing in the middle), and tie x^2 (field at full strength in the middle)")
for kind in kinds:
    C = Cs[kind]; print(f"   {kind}: " + "; ".join(f"{k} {(M/v/C)**(1/3):.3f} or {(M/v/C)**.5:.3f}" for k, M in m.items()))
print("   in dB under one beat, smooth: " + ", ".join(f"{k} {20*np.log10((M/v/Cs['smooth'])**(1/3)):.0f}" for k, M in m.items()) + f"; the electron's share itself {20*np.log10(m['electron']/v):.0f} dB")
print("\n3. phases off by an angle: tie between halves one step apart, over swing times angle")
H = waves(20)
for kind in ('windows .2 .1', 'windows .15 .05', 'inside voxels'):
    r = []
    for d in (.1, .01, .001):
        W, mean = pattern(kind, off=d); E, N, _ = row(W, H, 2, .067); r.append(between(E, N, 1, 2) / .067 / d)
    x = (m['electron']/v/Cs[kind])**(1/3); print(f"   {kind}: " + ", ".join(f"{q:.3f}" for q in r) + f"; to stay under the electron's weight (9.1e-17 of a beat) at a swing of {x:.3f}: misfit under {9.06e-17/x/r[-1]:.0e}")
print("\n4. longer rows: weights that are left at rest, over x^3")
H = waves(12); W, _ = pattern('smooth')
for halves in (4, 6, 8, 10):
    for x in (.2, .4):
        E, N, _ = row(W, H, halves, x); L = np.linalg.cholesky(np.linalg.inv(N)); w = np.sort(np.abs(np.linalg.eigvalsh(L.conj().T @ E @ L)))[::2]; w = [q / x**3 for q in w[::2]]
        print(f"   {halves//2} windings, x = {x}: " + ", ".join('0' if q < 1e-9 else f"{q:.5f}" for q in w) + (f"; halves six steps apart directly {between(E, N, 1, 7)/x**6:.1e} x^6" if halves > 6 else ''))
print("\n5. speed in three directions, x = 0.4")
for kind in ('smooth', 'windows .2 .1'):
    W, _ = pattern(kind); E, N, V = row(W, waves(20), 4, .4); r = []
    for n in ((0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 2, 3)):
        n = np.array(n) / np.linalg.norm(n); P = sum(c * Vi for c, Vi in zip(n, V)); r.append([np.linalg.norm(P[2*j:2*j+2, 2*j:2*j+2], 2) / N[2*j, 2*j].real for j in range(4)])
    r = np.array(r); print(f"   {kind}: halves 1 to 4 run at " + ", ".join(f"{q:.6f}" for q in r[0]) + f"; largest difference between directions {np.ptp(r, axis=0).max():.0e}")
s = .0111; x = [(M/v/Cs['smooth'])**(1/3) for M in m.values()]; lim = (1e-19, 1e-11, 1e-8)
print("   slower than light by (smooth): " + "; ".join(f"{k} {s*q*q:.1e} (allowed {l:.0e}, trim to 1 part in {s*q*q/l:.0e})" for k, q, l in zip(m, x, lim)))
