"""Own check of the 19:13 result (section 9PH), separate code.
1. Kelvin's foam by hand: 24 places a voxel (a corner seen from the voxel's middle). If every step swaps the two wires of a line,
   what does an end weigh at rest, how many are alike, what mirror sign does a pair have, and is any other wave light?
2. The proof in small: two places, all states counted, a part that both wires share. Which tie between the wires is strongest?"""
import itertools, sys
import numpy as np
from scipy.optimize import minimize, minimize_scalar

# ---------------------------------------------------------------- 1. the net
P = np.array(sorted({tuple(q) for s in itertools.product((1, -1), repeat=2) for q in itertools.permutations((0, s[0], 2 * s[1]))}), float)   # corners of a voxel at the origin, cube side 4
assert len(P) == 24
VOX = np.array([v for v in itertools.product(range(-4, 5, 2), repeat=3) if v != (0, 0, 0) and (all(abs(x) == 2 for x in v) or sorted(map(abs, v)) == [0, 0, 4])], float)
assert len(VOX) == 14
name = {tuple(p): i for i, p in enumerate(P)}
lean1 = []                                                # spin state that points along the corner
for x in P / 5 ** .5:
    v = np.array([1 + x[2], x[0] + 1j * x[1]]) if x[2] > -1 + 1e-9 else np.array([0, 1 + 0j])
    lean1.append(v / np.linalg.norm(v))
lean1 = np.array(lean1)
lean2 = np.stack([-lean1[:, 1].conj(), lean1[:, 0].conj()], 1)    # and the opposite one, for wire 2
LEAN = [lean1, lean2]
ph = lambda a, b: (lambda c: c / abs(c))(np.vdot(a, b))
walls, seams, cuts = [], [], []
for i, c in enumerate(P):
    near = [v for v in VOX if abs(np.linalg.norm(c - v) - 5 ** .5) < 1e-9]
    assert len(near) == 3
    walls += [(i, name[tuple(c - v)], v) for v in near]           # the end goes from voxel 0 to voxel v, same corner
    edge = [j for j, e in enumerate(P) if abs(np.linalg.norm(c - e) - 2 ** .5) < 1e-9]
    assert len(edge) == 3
    seams += [(i, j) for j in edge]                               # the partner's end runs along a seam, same voxel
    for j in edge:                                                # a cut: minus end stays at (0,c), plus end comes at (v,c'), v shares the seam
        both = [v for v in near if tuple(P[j] - v) in name]
        assert len(both) == 2
        cuts += [(i, j, name[tuple(c - v)], name[tuple(P[j] - v)], v) for v in both]     # h, b, g, a


def table(k, price, trade, extra):
    """Plus ends in wire 1 and 2, then holes of minus ends in wire 1 and 2. trade: (walls, seams) swap the wires or not."""
    n = 24
    H = np.zeros((96, 96), complex)
    for s in (0, 1):
        H[s * n:(s + 1) * n, s * n:(s + 1) * n] += price * np.eye(n)
        H[(2 + s) * n:(3 + s) * n, (2 + s) * n:(3 + s) * n] -= price * np.eye(n)
        for steps, t in ((walls, trade[0]), (seams, trade[1])):
            q = 1 - s if t else s
            for st in steps:
                f, to = st[0], st[1]
                wave = np.exp(-1j * k @ st[2]) if len(st) == 3 else 1.
                a = -ph(LEAN[q][to], LEAN[s][f])
                H[q * n + to, s * n + f] += a * wave
                H[(2 + q) * n + to, (2 + s) * n + f] += -(extra if t else 1) * np.conj(a) * wave
        q = (s + trade[0] + trade[1]) % 2
        for h, b, g, a, v in cuts:
            la, lh = LEAN[q][a], LEAN[s][h]
            lg, lb = LEAN[(s + trade[0]) % 2][g], LEAN[(s + trade[1]) % 2][b]
            og, ob = np.array([-lg[1].conj(), lg[0].conj()]), np.array([-lb[1].conj(), lb[0].conj()])
            amp = (ph(la, lb) * ph(lb, og) * ph(lh, lg) - ph(la, lg) * ph(lg, ob) * ph(lh, lb)) / 2
            H[q * n + a, (2 + s) * n + h] += amp * np.exp(-1j * k @ v)
            H[(2 + s) * n + h, q * n + a] += np.conj(amp * np.exp(-1j * k @ v))
    return H


def mirror():
    """Through the voxel's middle: a corner goes to the far one, the wire to the other wire, the lean stays."""
    M = np.zeros((96, 96), complex)
    far = [name[tuple(-c)] for c in P]
    for s in (0, 1):
        for i, j in enumerate(far):
            u = np.vdot(LEAN[1 - s][j], LEAN[s][i])
            M[(1 - s) * 24 + j, s * 24 + i] = u
            M[(3 - s) * 24 + j, (2 + s) * 24 + i] = np.conj(u)
    return M / np.sqrt((M @ M)[0, 0] + 0j)


def main():
    nought = np.zeros(3)
    M = mirror()
    rng = np.random.default_rng(7)
    B = 2 * np.pi / 4 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)
    back = np.array(list(itertools.product(range(-2, 3), repeat=3))) @ B
    for trade, word in (((1, 0), "only walls swap"), ((0, 1), "only seams swap"), ((1, 1), "every step swaps")):
        for extra in (1, -1):
            H0 = table(nought, 0., trade, extra)
            assert abs(H0 - H0.conj().T).max() < 1e-12
            D = np.r_[np.ones(48), -np.ones(48)]
            lev = lambda p: np.linalg.eigvalsh(H0 + p * np.diag(D))[48]
            grid = np.arange(0, 10.001, .02); w = np.array([lev(p) for p in grid])
            i = int(np.argmin(w)); r = minimize_scalar(lev, bounds=(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]), method="bounded", options={"xatol": 1e-10})
            p = r.x; e, v = np.linalg.eigh(H0 + p * np.diag(D)); alike = int((abs(abs(e) - r.fun) < 1e-6).sum())
            miss = abs(M @ table(-np.array([.2, .1, -.3]), p, trade, extra) @ M.conj().T - table(np.array([.2, .1, -.3]), p, trade, extra)).max()
            q = 6.5 if trade != (1, 1) else p + .3
            e2, v2 = np.linalg.eigh(H0 + q * np.diag(D)); up, low = [np.nonzero(abs(e2 - e2[m]) < 1e-6)[0] for m in (48, 47)]
            su, sl = [np.linalg.eigvals(v2[:, c].conj().T @ M @ v2[:, c]).real for c in (up, low)]
            pr = np.outer(su, sl).ravel()
            line = f"{word}, minus ends {'as plus ends' if extra == 1 else 'with an extra minus'}: lightest {r.fun:.4f} steps at a price of {p:.3f}, {alike} levels there; pairs at rest at {q:.2f}: odd {int((pr < -.99).sum())}, even {int((pr > .99).sum())}; mirror misses by {miss:.0e}"
            print(line)
            if trade == (1, 1) and extra == -1:
                sp = []
                for u in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [.3, .5, -.8]):
                    u = np.array(u) / np.linalg.norm(u); ee = np.linalg.eigvalsh(table(1e-3 * u, p, trade, extra)); sp += list(np.sort(ee[ee > 0])[:2] / 1e-3)
                d = 12 ** .5 * 1.0; mean = (8 * 12 ** .5 + 6 * 4) / 14
                print(f"   its speed in four directions: {min(sp):.4f} to {max(sp):.4f} (cube side 4), so {min(sp)/mean:.4f} to {max(sp)/mean:.4f} mean distances for each step")
                low = lambda k: abs(np.linalg.eigvalsh(table(k, p, trade, extra))).min()
                ks = rng.uniform(size=(600, 3)) @ B; ks = [k for k in ks if np.linalg.norm(k - back, axis=1).min() > .35]
                best = sorted(ks, key=low)[:8]
                ends = [minimize(low, k, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-8, "maxiter": 200}) for k in best]
                ends = [x for x in ends if np.linalg.norm(x.x - back, axis=1).min() > .35]
                x = min(ends, key=lambda x: x.fun)
                print(f"   any other wave: least level {x.fun:.4f} steps, at {np.round(x.x/(2*np.pi/4),3)} of 2 pi over the cube side")
    # price in joules at the widest voxel, with 5.1 hops a step
    hop = 1.054571817e-34 * 299792458 / (2 * 3.5e-29); step = 5.1 * hop
    print(f"one hop {hop:.0f} J, a step for light's speed {step:.0f} J; prices 1.91 and 6.5 steps: {1.91*step:.0f} and {6.5*step:.0f} J; one part in {1.91*step/8.187e-14:.1e} and {6.5*step/8.187e-14:.1e}")
    print(f"pull: 8.2 to 9.7 steps {8.2*hop:.0f} to {9.7*hop:.0f} J, ordered foam at light's speed {8.8*step:.0f} to {9.7*step:.0f} J, without order {8.2*8*hop:.0f} to {8.8*9*hop:.0f} J; light and color 0.1 to 0.2 hop: {.1*hop:.0f} to {.2*hop:.0f} J")
    small()


def small():
    """Two places, wire 1 has four states to fill (plus ends, holes of minus ends), so 16 fillings, and the image of wire 2 as many."""
    n = 4
    dim = 2 ** n
    c = []
    for i in range(n):
        m = np.array([[1.]])
        for j in range(n):
            m = np.kron(m, np.array([[0, 1], [0, 0]]) if j == i else np.diag([1, -1]) if j < i else np.eye(2))
        c.append(m)
    num = [x.T @ x for x in c]
    rng = np.random.default_rng(3)
    worst, seen, gap = 0, 0, []
    for trial in range(400):
        h = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); h = (h + h.conj().T) / 2
        K = sum(h[i, j] * c[i].T @ c[j] for i in range(n) for j in range(n)).astype(complex)
        push = rng.normal(size=(n, n)); K += sum(push[i, j] * num[i] @ num[j] for i in range(n) for j in range(i))
        parts = [sum(l * x for l, x in zip(rng.normal(size=n), num)) - rng.normal() * np.eye(dim) for _ in range(rng.integers(1, 4))]
        g = 10 ** rng.uniform(-2, 2, size=len(parts))
        # wire 2 is the image of wire 1: its states are written so that its table is the turned-round one. The part both share gives g (A1 - A2)^2.
        A = sum(np.kron(K, np.eye(dim)) * 0 for _ in (0,)) + np.kron(K, np.eye(dim)) + np.kron(np.eye(dim), K.conj())
        for gg, a in zip(g, parts):
            d = np.kron(a, np.eye(dim)) - np.kron(np.eye(dim), a)
            A = A + gg * d @ d
        e, v = np.linalg.eigh(A)
        W = v[:, 0].reshape(dim, dim)
        if e[1] - e[0] < 1e-9:
            continue
        # what a tie between state x of wire 1 and the image of state y would feel: T_xy = <c_x+ (wire 1) c_y+ (image)>
        T = np.array([[np.vdot(W, c[x].T @ W @ c[y]) for y in range(n)] for x in range(n)])
        s = np.linalg.svd(T, compute_uv=False).sum()              # the strongest tie of one strength for each place
        worst = max(worst, (s - abs(np.trace(T))) / s if s > 1e-12 else 0); seen += 1
        # a rival that does not ask for the sign: room for one only (a push without a sign), same wires
        R = np.kron(K, np.eye(dim)) + np.kron(np.eye(dim), K.conj()) + 30 * sum(np.kron(num[i], np.eye(dim)) @ np.kron(np.eye(dim), num[(i + 2) % n]) for i in range(n))
        er, vr = np.linalg.eigh(R); Wr = vr[:, 0].reshape(dim, dim)
        Tr = np.array([[np.vdot(Wr, c[x].T @ Wr @ c[y]) for y in range(n)] for x in range(n)]); sr = np.linalg.svd(Tr, compute_uv=False).sum()
        gap.append((sr - abs(np.trace(Tr))) / sr if sr > 1e-12 else 0)
    print(f"small vacua: {seen} worked, the tie of each place with its own image is the strongest in all, worst miss {worst:.1e}")
    print(f"with a push that does not ask for the sign: another tie is stronger by more than 1 in 1000 in {int((np.array(gap) > 1e-3).sum())} of {len(gap)}")


if __name__ == "__main__":
    main()
