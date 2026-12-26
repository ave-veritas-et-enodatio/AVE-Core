"""Added after an independent check of 26 December (its points G1 and N5).
(a) How many free numbers a long wave of gravity has if places are mere names, and moments only for all places at once: one now for all voxels, as in section 9WE.
(b) The shares of section 6 for waves ten and a hundred times slower than the fixed line used.
(c) Its point G5: waves of places on 8 neighbors with springs along the wires, which nl_early.py leaves out."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.environ.get('NETLIST', os.path.dirname(os.path.abspath(__file__))))
from nl_gravity import S, key, pairs, U, cx

def demands(common_now):
    rows = []
    for m in range(4):                                        # a change of names along m; index 0 is time
        for rs in range(10):
            B = np.zeros((20, 550))
            for n in range(4):
                for s, (a, b) in enumerate(S): B[cx[tuple(sorted((a, b, n)))], U(key(m, n), rs, s)] += 1
            rows.append(B if m or not common_now else B[[cx[(0, 0, 0)]]])     # moments shifted for all places at once: only waves without a slope in space
    return np.vstack(rows)

def basis():
    """each of the 550 numbers as a full table K[m n r s a b]"""
    T = np.zeros((550,) + (4,)*6)
    for i, (u, v) in enumerate(pairs):
        for s, (a, b) in enumerate(S):
            for x, y in {(u, v), (v, u)}:
                for m, n in set(itertools.permutations(S[x])):
                    for r, t in set(itertools.permutations(S[y])):
                        for c, d in set(itertools.permutations((a, b))): T[10*i+s][m, n, r, t, c, d] = 1 if a == b else .5
    return T

def turned(T, R):
    for ax in range(1, 7): T = np.moveaxis(np.tensordot(T, R, axes=(ax, 1)), -1, ax)
    out = np.zeros((550, 550))
    for i, (u, v) in enumerate(pairs):
        for s, (a, b) in enumerate(S): out[10*i+s] = T[(slice(None),) + S[u] + S[v] + (a, b)]*(1 if a == b else 2)
    return out

def left(A):
    s = np.linalg.svd(A, compute_uv=False); return A.shape[1] - int((s > 1e-9*s[0]).sum())

if __name__ == '__main__':
    T = basis(); emb = lambda r: np.block([[np.eye(1), np.zeros((1, 3))], [np.zeros((3, 1)), r]]); rng = np.random.default_rng(3); flip = np.diag([-1., 1, 1, 1])
    Rz, Rx = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]); rnd = [np.linalg.qr(rng.normal(size=(3, 3)))[0] for _ in range(2)]; mir = np.diag([-1., 1, 1])
    kinds = {'no likeness of directions': [], 'x, y, z as on a cube': [emb(Rz), emb(Rx), emb(mir), flip], 'x, y, z round': [emb(q) for q in rnd] + [emb(mir), flip]}
    print("free numbers of a long wave of gravity, by what is a mere name")
    for nm, now in (('places and moments, place by place', False), ('places; moments only for all places at once', True)):
        D = demands(now); print(f"   {nm}: " + ", ".join(f"{k} {left(np.vstack([D] + [turned(T, R) - np.eye(550) for R in g]))}" for k, g in kinds.items()))
    from nl_reflect import build, foam, slow
    print("light on the first foam, the rest straight back with chance phases: share of the lines' speed, by hand 0.5")
    W, room = foam(24, .8, np.random.default_rng(41))
    for seed in (1, 2, 3):
        rng = np.random.default_rng(seed); Sm, n, d, fit = build(W, 'light', 'phase', rng); ev = np.sort(np.abs(np.angle(np.linalg.eigvals(Sm)))); far = []
        for kk in (1e-4, 1e-5, 1e-6):
            g = []
            for q in range(4):
                u = np.random.default_rng(100+q).normal(size=3); u /= np.linalg.norm(u); w = slow(Sm, n, d, kk*u)(.565*kk, 8, 5); w = w[np.argsort(np.abs(w - .5*kk))][:2]; g += [x.real/kk for x in w]
            far.append(np.abs(np.array(g) - .5).max()*2)
        print(f"   draw {seed}: slowest wave that does not stand still turns by {ev[6]:.1e} a pass; off by {far[0]:.1e}, {far[1]:.1e}, {far[2]:.1e} of the share at k = 1e-4, 1e-5, 1e-6")
    from nl_early import answers, eight, full
    r = []
    for k in np.random.default_rng(7).uniform(.2, 3, (60, 3)): C, step = answers(eight, True, k); r.append(np.abs(C[1:, 1:, 1:]).max()/np.abs(C[0, 1:, 1:]).max())
    print(f"8 neighbors, springs along the wires: what a shift of a place still shows one beat later or more, over what it shows at once: {max(r):.0e}. No wire ties places from beat to beat, so there is no such wave to fail the mirror test")
