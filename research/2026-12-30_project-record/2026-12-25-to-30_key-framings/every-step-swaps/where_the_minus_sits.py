"""Kelvin's foam, the net whose every step swaps a line's two wires. Separate code, builds on every_step_swaps.py.
A. Where can the extra minus sit? Same spectrum or not, for: a minus on the swaps of minus ends; a minus on the pairs that wire 2 makes;
   a quarter turn that both ends take alike; a plain minus on every swap (both ends); a phase that goes with the charge (as flux does).
B. What does the result ask of a cut on its way? Its two places on the way in the same wire as its ends, or in the other one."""
import itertools, numpy as np
import every_step_swaps as e
from scipy.optimize import minimize, minimize_scalar
n = 24
def parts(way, swap_plus=1., swap_minus=1., cut2=1.):
    """H(k) = sum over ways d of exp(-i k d) H_d, at price nought. way: 0 = the cut's places on the way keep the wire, 1 = they are in the other wire."""
    out = {}
    def add(d, r, c, v): out.setdefault(tuple(d), np.zeros((96, 96), complex))[r, c] += v
    O = (0., 0., 0.)
    for s in (0, 1):
        q = 1 - s
        for st in [(i, j, v) for i, j, v in e.walls] + [(i, j, O) for i, j in e.seams]:
            f, to, d = st; a = -e.ph(e.LEAN[q][to], e.LEAN[s][f])
            pp, mm = (swap_plus, swap_minus) if s == 0 else (np.conj(swap_plus), np.conj(swap_minus))
            add(d, q * n + to, s * n + f, a * pp); add(d, (2 + q) * n + to, (2 + s) * n + f, -np.conj(a * mm))
        for h, b, g, a, v in e.cuts:
            w = (s + way) % 2; la, lh, lg, lb = e.LEAN[s][a], e.LEAN[s][h], e.LEAN[w][g], e.LEAN[w][b]
            og, ob = np.array([-lg[1].conj(), lg[0].conj()]), np.array([-lb[1].conj(), lb[0].conj()])
            amp = (e.ph(la, lb) * e.ph(lb, og) * e.ph(lh, lg) - e.ph(la, lg) * e.ph(lg, ob) * e.ph(lh, lb)) / 2 * (cut2 if s else 1.)
            add(v, s * n + a, (2 + s) * n + h, amp); add(-np.array(v), (2 + s) * n + h, s * n + a, np.conj(amp))
    return np.array([list(k) for k in out]), np.array(list(out.values()))
D = np.r_[np.ones(48), -np.ones(48)]
at = lambda P, k, p=0.: np.tensordot(np.exp(-1j * P[0] @ k), P[1], 1) + p * np.diag(D)
if __name__ == "__main__":
    k = np.array([.31, -.17, .23])
    base = {}
    for way in (0, 1):
        ref = parts(way, 1, -1)
        assert abs(at(ref, k) - at(ref, k).conj().T).max() < 1e-12
        sp = lambda P: np.concatenate([np.linalg.eigvalsh(at(P, q, p)) for q in (0 * k, k) for p in (1.2, 1.914)])
        S, S0 = sp(ref), sp(parts(way, 1, 1))
        print(f"on the way in the {'other' if way else 'same'} wire. Farthest any level lies from the net with a minus on the swaps of minus ends / from the net without any minus:")
        for word, P in (("a minus on the pairs that wire 2 makes", parts(way, 1, 1, -1)), ("a quarter turn that both ends take alike", parts(way, 1j, 1j)),
                        ("a plain minus on every swap, both ends", parts(way, -1, -1)), ("a phase that goes with the charge, a quarter turn", parts(way, 1j, -1j)),
                        ("a phase that goes with the charge, 0.3", parts(way, np.exp(.3j), np.exp(-.3j)))):
            print(f"   {word}: {abs(sp(P) - S).max():.1e} / {abs(sp(P) - S0).max():.1e}")
    M = e.mirror(); rng = np.random.default_rng(5)
    B = 2 * np.pi / 4 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float); back = np.array(list(itertools.product(range(-2, 3), repeat=3))) @ B
    for way in (0, 1):
        for extra in (1, -1):
            P = parts(way, 1, extra); H0 = at(P, 0 * k)
            lev = lambda p: np.linalg.eigvalsh(H0 + p * np.diag(D))[48]
            grid = np.arange(0, 12.001, .01); w = np.array([lev(p) for p in grid])
            print(f"cut on its way in the {'other' if way else 'same'} wire, {'an extra minus' if extra < 0 else 'no extra minus'}: weight at price 12 {w[-1]:.2f}")
            for i in [i for i in range(1, len(grid) - 1) if w[i] < min(w[i - 1], w[i + 1]) and w[i] < .6]:
                r = minimize_scalar(lev, bounds=(grid[i - 1], grid[i + 1]), method="bounded", options={"xatol": 1e-11}); p = r.x
                ev = np.linalg.eigvalsh(H0 + p * np.diag(D)); alike = int((abs(abs(ev) - r.fun) < 1e-6).sum())
                e2, v2 = np.linalg.eigh(H0 + (p + .05) * np.diag(D)); up, lo = [np.nonzero(abs(e2 - e2[m]) < 1e-6)[0] for m in (48, 47)]
                su, sl = [np.linalg.eigvals(v2[:, c].conj().T @ M @ v2[:, c]).real for c in (up, lo)]; pr = np.outer(su, sl).ravel()
                text = f"   price {p:.3f}: {r.fun:.4f} steps, {alike} levels, pairs odd {int((pr < -.99).sum())} even {int((pr > .99).sum())}"
                if r.fun < 1e-6:
                    sp = []
                    for u in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [.3, .5, -.8]):
                        u = np.array(u) / np.linalg.norm(u); ee = np.linalg.eigvalsh(at(P, 1e-3 * u, p)); sp += list(np.sort(ee[ee > 0])[:alike // 2] / 1e-3)
                    low = lambda q: abs(np.linalg.eigvalsh(at(P, q, p))).min()
                    ks = [q for q in rng.uniform(size=(1500, 3)) @ B if np.linalg.norm(q - back, axis=1).min() > .35]
                    best = sorted(ks, key=low)[:8]; ends = [minimize(low, q, method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9, "maxiter": 250}) for q in best]
                    far = [x.fun for x in ends if np.linalg.norm(x.x - back, axis=1).min() > .3]
                    text += f"; speeds {min(sp):.4f} to {max(sp):.4f}; least other wave {min(far) if far else float('nan'):.4f}"
                print(text)
