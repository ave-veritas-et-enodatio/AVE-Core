"""Added after the fixed lines (section 9HD): why one link moves just one electron. A straight tube with one whole fluxoid h/e is one lane for each hand, and each hand
can run in it one way only. Levels of the net of ln_trade.py in a tube that runs along z, against the wave number along it. Writes out/lane.json.  Run as: python3 ln_lane.py"""
import json, os, sys
import numpy as np
import scipy.linalg as la
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import ln_trade as tr
S = tr.S


def tube(N, width, fluxoids=1):
    """Phases on the contacts of a flat N x N block with that many fluxoids through it, gathered in a round tube of the given width (0: spread evenly)."""
    even = 2 * np.pi * fluxoids / N**2
    x, y = np.meshgrid(np.arange(N), np.arange(N), indexing='ij')
    Ax, Ay = np.zeros((N, N)), even * x.astype(float)
    Ax[N - 1] = -even * N * y[N - 1]
    if width:
        r2 = (x - (N - 1) / 2)**2 + (y - (N - 1) / 2)**2
        B = np.exp(-r2 / (2 * width**2))
        B = B / B.sum() * 2 * np.pi * fluxoids - even
        q = 2 - 2 * np.cos(2 * np.pi * np.arange(N) / N)
        q = q[:, None] + q[None, :]
        q[0, 0] = 1
        c = -np.fft.ifft2(np.fft.fft2(B) / q).real             # (difference forward) of (difference back) of c = B
        Ax -= c - np.roll(c, 1, 1)
        Ay += c - np.roll(c, 1, 0)
    F = Ax + np.roll(Ay, -1, 0) - np.roll(Ax, -1, 1) - Ay
    return Ax, Ay, (F + np.pi) % (2 * np.pi) - np.pi


def levels(N, Ax, Ay, k, m=1.):
    M = N * N
    idx = np.arange(M).reshape(N, N)
    X = np.zeros((2 * M, 2 * M), complex)
    one = np.eye(2)
    for i in range(M):
        X[2 * i:2 * i + 2, 2 * i:2 * i + 2] = (3 - np.cos(k) - m) * one + 1j * np.sin(k) * S[2]
    for j, A in ((0, Ax), (1, Ay)):
        a, b, U = idx.ravel(), np.roll(idx, -1, j).ravel(), np.exp(1j * A).ravel()
        for s in range(2):
            for t in range(2):
                X[2 * a + s, 2 * b + t] += (S[j][s, t] / 2 - one[s, t] / 2) * U
                X[2 * b + s, 2 * a + t] += (-S[j][s, t] / 2 - one[s, t] / 2) * U.conj()
    u = tr.unit(X)
    I = np.eye(2 * M)
    K = 1j * la.solve(I - u, I + u)
    c = np.sort(-la.eigvalsh((K + K.conj().T) / 2))
    return np.sort(2 * c / np.sqrt(1 + c * c))


if __name__ == '__main__':
    N, out = 12, {}
    ks = np.linspace(-.6, .6, 25)
    for name, width, n in (('tube', 1.5, 1), ('even', 0, 1), ('two', 1.5, 2), ('none', 0, 0)):
        Ax, Ay, F = tube(N, width, n)
        assert abs(F.sum() - 2 * np.pi * n) < 1e-9
        E = np.array([levels(N, Ax, Ay, k + 1e-6) for k in ks])
        i, j = (int(np.argmin(abs(ks - x))) for x in (-.1, .1))   # lanes: levels that go through the middle at wave number nought
        at = lambda e: np.sort(e[abs(e) < .15])
        lanes = dict(forward=int((at(E[j]) > 0).sum()), backward=int((at(E[j]) < 0).sum()))
        assert (at(E[i]) > 0).sum() == lanes['backward'] and (at(E[i]) < 0).sum() == lanes['forward']
        steep = [float(x / ks[q]) for q in range(len(ks)) if .04 < abs(ks[q]) < .15 for x in at(E[q])]
        out[name] = dict(fluxoids=n, most_in_a_ring=float(abs(F).max() / (2 * np.pi)), k=ks.tolist(), right=[sorted(e, key=abs)[:6] for e in E.tolist()], right_handed_lanes=lanes, speed=[min(steep), max(steep)],
                         next_wave_at=float(min(np.sort(abs(e))[max(n, 0)] for e in E)) if n else 0.)
        print(name, 'most in a ring', round(out[name]['most_in_a_ring'], 3), 'right-handed lanes', lanes, 'speed', [round(x, 3) for x in out[name]['speed']], 'next wave at', round(out[name]['next_wave_at'], 3))
    json.dump(out, open(os.path.join(HERE, 'out', 'lane.json'), 'w'), indent=0)
