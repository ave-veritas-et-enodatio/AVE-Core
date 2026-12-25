"""Lines Q838 and Q839 (section 9HD): two closed flux tubes of one whole fluxoid h/e each on a cubic net, wide at first and drawn together to lines through single rings.
The net: X = i sigma.s + sum_j (1 - c_j) - m, u = X (X^+ X)^(-1/2). Each eigenvalue e^(i t) of u is one right-handed wave at 2 cos(t/2) and one left-handed at -2 cos(t/2);
the hand of the filled sea is -sum sign(cos(t/2)) sin(t/2). Light's phases sit on the contacts; the waves close with a minus round the block.
Tubes: whole slips w on two flat squares bounded by the two lines, smoothed as heat spreads: A = 2 pi exp(tau Laplacian) w. Only levels are taken; nothing is stepped in time.
Run as: python3 ln_trade.py N side kind [m]   (kind: linked, beside, clear, apart, mirror, even)   Writes out/trade_N_side_kind.json"""
import json, os, sys, time
import numpy as np
import scipy.linalg as la
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
TAUS = [6., 4., 3., 2.5, 2., 1.6, 1.3, 1., .8, .65, .5, .42, .36, .31, .27, .24, .21, .19, .17, .15, .13, .11, .09, .07, .05, .03, .015, 0.]
FEW = [3., 2., 1.3, .8, .5, .44, .36, .31, .27, .24, .21, .19, .17, .15, .11, .05, 0.]             # for the larger blocks


def slips(N, side, kind):
    """Whole slips w[j, x, y, z]: a square of z-contacts and a square of x-contacts, each bounded by one closed line."""
    w = np.zeros((3, N, N, N))
    o = 1
    X, Y, Z = (np.arange(o, o + side) for _ in range(3))
    z0, x0 = o + side // 2, o + side // 2 - 1 + side % 2
    w[2][np.ix_(X, Y, [z0])] = 1
    if kind == 'beside':                                       # the second square is pushed along x until it is clear of the first
        x0 = o + side + (1 if N > 2 * side else 0)
    if kind == 'clear':                                        # added after the first runs: three voxels clear of each other, so that wide tubes hardly run into each other; placed by its helicity alone
        x0 = o + side + 3
    if kind == 'apart':                                        # added after the first runs: not moved along y. The pair is then its own mirror image, so neither hand can win and this run tests nothing
        x0, Y = o + side + 2, Y - side // 2
    w[0][np.ix_([x0], (Y + side // 2) % N, Z)] = -1 if kind == 'mirror' else 1
    return w


def curl(A):
    F = np.zeros_like(A)
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):          # F[k] = flux through the ring in the plane i, j
        F[k] = A[i] + np.roll(A[j], -1, i) - np.roll(A[i], -1, j) - A[j]
    return F


def helicity(A, B=None):
    F = curl(A if B is None else B)
    return sum(float((A[k] * np.roll(F[k], -1, k)).sum()) for k in range(3))


def smooth(w, tau):
    N = w.shape[1]
    q = 2 - 2 * np.cos(2 * np.pi * np.arange(N) / N)
    f = np.exp(-tau * (q[:, None, None] + q[None, :, None] + q[None, None, :]))
    return np.stack([np.fft.ifftn(np.fft.fftn(a) * f).real for a in w])


def net(A, m=1.):
    N = A.shape[1]
    M = N**3
    idx = np.arange(M).reshape(N, N, N)
    X = np.zeros((2 * M, 2 * M), complex)
    d = np.arange(2 * M)
    X[d, d] = 3 - m
    for j in range(3):
        U = np.exp(1j * A[j])
        c = [slice(None)] * 3
        c[j] = N - 1
        U[tuple(c)] *= -1
        a, b, U = idx.ravel(), np.roll(idx, -1, j).ravel(), U.ravel()
        for s in range(2):
            for t in range(2):
                fwd = S[j][s, t] / 2 - (s == t) / 2            # hop: sigma_j (T - T^+)/2 - (T + T^+)/2
                back = -S[j][s, t] / 2 - (s == t) / 2
                X[2 * a + s, 2 * b + t] += fwd * U
                X[2 * b + s, 2 * a + t] += back * U.conj()
    return X


def unit(X):
    """The nearest unitary matrix, by Newton steps with scaling; also the smallest stretch of X on the way in."""
    Y = X.copy()
    for it in range(30):
        Z = la.inv(Y, check_finite=False)
        g = np.sqrt(la.norm(Z) / la.norm(Y)) if it < 6 else 1.
        W = (g * Y + Z.conj().T / g) / 2
        miss = la.norm(W - Y) / la.norm(W)
        Y = W
        if miss < 1e-7:                                        # the steps close in quadratically, so the last one is good to rounding
            break
    return Y


def levels(A, m=1.):
    """cot(t/2) for every eigenvalue e^(i t) of u, sorted."""
    u = unit(net(A, m))
    n = len(u)
    I = np.eye(n)
    K = 1j * la.solve(I - u, I + u, check_finite=False)
    assert abs(K - K.conj().T).max() < 1e-6 * max(1, abs(K).max())
    return np.sort(-la.eigvalsh((K + K.conj().T) / 2, check_finite=False)), float(abs(u.conj().T @ u - I).max())


def sea(k):
    return float(-(np.sign(k) / np.sqrt(1 + k * k)).sum())


def low(k, n=6):
    """The right-handed levels nearest the middle."""
    e = 2 * k / np.sqrt(1 + k * k)
    return sorted(e[np.argsort(abs(e))[:n]].tolist())


if __name__ == '__main__':
    N, side, kind = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    m = float(sys.argv[4]) if len(sys.argv) > 4 else 1.
    w = slips(N, side, 'linked' if kind == 'even' else kind)
    link2 = helicity(w)
    rows, t0 = [], time.time()
    taus = [3., 1.3, .5, .36, .27, .21, .17, .11, 0.] if kind in ('apart', 'clear') else FEW if N > 10 else TAUS
    if kind == 'even':
        way = [('even', x, 2 * np.pi * x * w) for x in np.linspace(0, 1, 21)]
    else:
        first = 2 * np.pi * smooth(w, taus[0])
        way = [('on', x, x * first) for x in (0., .5)] + [('tau', t, 2 * np.pi * smooth(w, t)) for t in taus]
    hand, last = 0., None
    for name, x, A in way:
        k, miss = levels(A, m)
        s = sea(k)
        if last is not None:                                   # a level that passes the middle makes the sea jump by two; the slow way has no jump
            hand += 2 * round((last - s) / 2)
        last = s
        F = curl(A)
        rows.append(dict(step=name, x=float(x), helicity=helicity(A) / (4 * np.pi**2), flux=float(abs(F).max() / (2 * np.pi)), sea=s, slow=s + hand, low=low(k), miss=miss))
        r = rows[-1]
        print(f"{name:4s} {x:6.3f} helicity {r['helicity']:+.4f} most flux in a ring {r['flux']:.3f} sea {s:+.4f} slow way {r['slow']:+.4f} | " + ' '.join(f'{e:+.4f}' for e in r['low']) + f" | {time.time() - t0:.0f} s", flush=True)
    tag = '' if m == 1 else f'_m{m:g}'
    json.dump(dict(N=N, side=side, kind=kind, m=m, link_twice=link2, rows=rows), open(os.path.join(HERE, 'out', f'trade_{N}_{side}_{kind}{tag}.json'), 'w'), indent=0)
