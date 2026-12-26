"""Q973: three phases on the 24 walls of a voxel, own last and next beat among them.  Uses alike/beats.py (section 9XG) for the tie, with this pattern put in place of its windows."""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'alike'))
import beats
om = np.exp(2j*np.pi/3)
Q = np.array([s*np.eye(4)[i] for i in (3, 0, 1, 2) for s in (1, -1)] + [np.array(s)/2 for s in itertools.product((1, -1), repeat=4)])   # x, y, z, beat; the first two are the own next and last beat
qm = lambda a, b: np.array([a[3]*b[0] + a[0]*b[3] + a[1]*b[2] - a[2]*b[1], a[3]*b[1] - a[0]*b[2] + a[1]*b[3] + a[2]*b[0], a[3]*b[2] + a[0]*b[1] - a[1]*b[0] + a[2]*b[3], a[3]*b[3] - a[0]*b[0] - a[1]*b[1] - a[2]*b[2]])
phase = np.array([0]*8 + [1 if np.prod(q) > 0 else 2 for q in Q[8:]])

def colorings(adj, n=3):
    """all ways to give each wall one of three phases so that walls that share a seam differ"""
    N = len(adj); c = [-1]*N; out = []; order = [0]
    while len(order) < N:   # next the wall with most neighbors already placed
        order.append(max((i for i in range(N) if i not in order), key=lambda i: adj[i][order].sum()))
    def go(j):
        if j == N: out.append(tuple(c)); return
        i = order[j]
        for v in range(n):
            if all(not adj[i][k] or c[k] != v for k in order[:j]): c[i] = v; go(j+1); c[i] = -1
    go(0); return out

if __name__ == '__main__':
    dot = Q @ Q.T; adj = np.isclose(dot, .5)
    tri = [(i, j, [m for m in range(24) if np.allclose(Q[j] - Q[i], Q[m])][0]) for i in range(24) for j in range(i+1, 24) if adj[i, j]]
    print(f"walls {len(Q)}, seams of one voxel {len(tri)}; each wall has {adj.sum(1).min()} to {adj.sum(1).max()} seams")
    print(f"walls of each phase: {[int((phase == p).sum()) for p in range(3)]}; own next and last beat have phase {phase[0]*120} and {phase[1]*120}, the six square walls {sorted({int(v)*120 for v in phase[2:8]})}")
    ok = sum(len({phase[i], phase[j], phase[m]}) == 3 for i, j, m in tri); print(f"seams whose three walls (to one neighbor, to the other, between the two) have three different phases: {ok} of {len(tri)}")
    # a phase as a sign of three of the group of units: phase(a b) = phase(a) + phase(b)
    idx = {tuple(np.round(2*q).astype(int)): i for i, q in enumerate(Q)}; print("it is the threefold sign of the group of the 24 units:", all((phase[idx[tuple(np.round(2*qm(a, c)).astype(int))]] - phase[i] - phase[j]) % 3 == 0 for i, a in enumerate(Q) for j, c in enumerate(Q)))
    # walls that differ at a seam, seen from this voxel: neighbors i, j that touch need phase i != phase j; and the third wall between them has the third phase
    C = colorings(adj); print(f"patterns in which walls that share a seam differ: {len(C)}, up to names of the phases {len({tuple(dict(zip(dict.fromkeys(c), range(3)))[v] for v in c) for c in C})}")
    w = om**phase; print(f"sum over all walls {abs(w.sum()):.1e}; without the two own beats {w[2:].sum().real/24:+.5f} of a voxel's walls (1/12 = {1/12:.5f})")
    print("sum of phase times (wall's direction)^2, largest entry:", f"{np.abs(np.einsum('i,ij,ik', w, Q, Q)).max():.1e}", "; so slow waves feel no direct tie down to the fourth power of k")
    # the pattern as waves: walls sit half way to the neighbor
    def comp(h, own=True): k = slice(0 if own else 2, None); return (w[k]*np.exp(-2j*np.pi*(Q[k]/2 @ h))).sum()/2      # each wall belongs to two voxels
    shells = {}
    for h in itertools.product(range(-4, 5), repeat=4):
        if sum(h) % 2 == 0 and 0 < sum(x*x for x in h) <= 12: shells.setdefault(sum(x*x for x in h), []).append(abs(comp(np.array(h))))
    print("waves in the pattern, by h^2: " + ", ".join(f"{s}: {sum(np.array(v) > 1e-9)} of {len(v)} (size {max(v):.2f})" for s, v in sorted(shells.items())))
    first = {h: comp(np.array(h)) for h in itertools.product(range(-2, 3), repeat=4) if sum(x*x for x in h) == 4 and abs(comp(np.array(h))) > 1e-9}; print(f"   the 24 shortest have the phases {[int(sum(np.isclose(v/8, om**p) for v in first.values()))for p in range(3)]}")
    # the tie through three crossings, smoothest pattern of this kind (its 24 shortest waves), four halves in a row as in section 9XG
    def mine(H, shape):
        H = np.asarray(H); s = (H**2).sum(-1); same = np.all((H % 2) == (H[..., :1] % 2), axis=-1); top = shape[1]
        f = (np.exp(-2j*np.pi*np.einsum('...i,qi->...q', H, Q/2)) @ w)/2 if H.ndim == 2 else np.stack([(np.exp(-2j*np.pi*(row @ (Q/2).T)) @ w)/2 for row in H]); return np.where(same & (s <= top) & (s > 0), f/8/np.sqrt(24), 0)
    r = np.arange(-4, 5); H = np.stack(np.meshgrid(r, r, r, r, indexing='ij'), -1).reshape(-1, 4); H = H[((H**2).sum(1) <= 20) & np.all(H % 2 == H[:, :1] % 2, axis=1)]; H = H[np.argsort((H**2).sum(1), kind='stable')]
    old = beats.tie; H0 = beats.waves(10); print(f"\ntie through three crossings, {len(H)} waves here against {len(H0)} in section 9XG")
    for x in (.05, .1, .4, 1., 1.6):
        beats.tie = old; E0, A0, B0 = beats.row(H0, ('smooth', 0.), 4, x/2**.5, 1.); c0 = beats.tie_between(E0, A0, 1, 4)*2**.5/x**3   # swing and rate are both counted per beat, and the finer beat is shorter by root 2
        beats.tie = mine; E, A, B = beats.row(H, ('walls', 4), 4, x, 1.); u = np.array([[beats.speed(A, B, j, d) for j in range(4)] for d in ((0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 2, 3))])
        print(f"   swing {x}: one crossing {max(beats.tie_between(E, A, 1, 2), beats.tie_between(E, A, 2, 3)):.0e}, two {beats.tie_between(E, A, 1, 3):.0e}, three / x^3 = {beats.tie_between(E, A, 1, 4)/x**3:.6f} (section 9XG's pattern made finer by root 2: {c0:.6f}; fixed beforehand, with one root of 2 forgotten: 0.00366); top speeds off by at most {np.abs(u-1).max():.0e}", flush=True)
    C3 = .010341/2; hbeat = 1.973269804e-7/3.5e-29/1e9
    print("\nswings the three weights ask for: " + ", ".join(f"{k} {(M/beats.v/C3)**(1/3):.4f} of a beat" for k, M in beats.m.items()))
    x = (beats.m['electron']/beats.v/C3)**(1/3); print(f"direct tie left without the own beats, at the electron's swing: {x/12:.5f} of a beat, {x/12*hbeat:.1e} GeV at 3.5e-29 m; the own beat has to match a wall to {beats.m['electron']/(x/12*hbeat):.0e} or better")
