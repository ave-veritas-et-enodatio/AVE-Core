"""Another net: the cubic one with half a turn through every square, voxels and gaps by turns. Line Q564.

One state at each place, hops of size 1 with the signs that make half a turn through every square. The step by one place, with its signs,
leaves the hops as they are and turns the hands of the still waves against each other. Eight still waves on each strand: two left-handed
and two right-handed ones of two parts each. Strand A carries the label, strand B does not. The twins (right-handed on A, left-handed on B)
are taken out by hand: each is tied to a partner of its own by half a hop.

grips: on the spot, alike or with opposite signs on voxel and gap or unequal; along the links, alike; along the links with the strand's
own level difference in it (added after, to set beside the grip along with the motion on a film, where the bend is part of the motion).
Strengths are 0.05, 0.3 and 0.9 of a hop. At exactly 1 the grip along the links leaves half of all waves without a level.
Usage: ti_net.py <places a side, even>. Writes net_<places>.json in the current folder."""
import itertools, json, sys

import numpy as np
import scipy.linalg as la

L = int(sys.argv[1])
P = np.array(list(itertools.product(range(L), repeat=3)))
n = len(P)
at = lambda q: (q[:, 0] % L) * L * L + (q[:, 1] % L) * L + q[:, 2] % L
one = np.eye(3, dtype=int)
sign = [np.ones(n), (-1.) ** P[:, 0], (-1.) ** (P[:, 0] + P[:, 1])]
back = [(-1.) ** (P[:, 1] + P[:, 2]), (-1.) ** P[:, 2], np.ones(n)]


def move(i, s):
    """A step forward by one place along edge i, with the signs s."""
    M = np.zeros((n, n), complex)
    M[at(P + one[i]), np.arange(n)] = s
    return M


hop = [move(i, sign[i]) for i in range(3)]
D = sum(1j * (h.conj().T - h) for h in hop)                           # the sum of all hops, forward and back
step = [move(i, back[i]) for i in range(3)]
even = np.diag((-1.) ** P.sum(1)).astype(complex)                     # +1 on voxels, -1 on gaps
assert max(abs(D @ s - s @ D).max() for s in step) < 1e-12 and max(abs(even @ s + s @ even).max() for s in step) < 1e-12
e, u = la.eigh(D)
Z = u[:, abs(e) < 1e-9]
assert Z.shape[1] == 8
# how the still waves run: a phase k along edge i adds k_i times alpha_i; the hand is -i alpha_1 alpha_2 alpha_3
alpha = [Z.conj().T @ (h.conj().T + h) @ Z for h in hop]
hand = -1j * alpha[0] @ alpha[1] @ alpha[2] / 8
triple = Z.conj().T @ step[0] @ step[1] @ step[2] @ Z
x, v = la.eigh((hand + hand.conj().T) / 2)
left, right = Z @ v[:, x < 0], Z @ v[:, x > 0]
assert left.shape[1] == right.shape[1] == 4


def pair(level, grip, bend, hide=.5):
    """The whole of both strands with the twins' partners; the weight as in ti_lib.py, exactly."""
    H = np.zeros((2 * n + 8, 2 * n + 8), complex)
    H[:n, :n] = H[n:2 * n, n:2 * n] = D + bend * even
    H[:n, n:2 * n] = level * grip
    H[n:2 * n, :n] = level * grip.conj().T
    H[:n, 2 * n:2 * n + 4] = hide * right
    H[n:2 * n, 2 * n + 4:] = hide * left
    H[2 * n:, :2 * n] = H[:2 * n, 2 * n:].conj().T
    Q = np.zeros((2 * n + 8, 8), complex)
    Q[:n, :4], Q[n:2 * n, 4:] = left, right
    HQ = H @ Q
    HQQ = Q.conj().T @ HQ
    W = HQ - Q @ HQQ
    K = H - Q @ HQ.conj().T - HQ @ Q.conj().T + Q @ (HQQ + np.eye(8)) @ Q.conj().T
    S = la.solve(K, W, assume_a="her")
    r = la.inv(la.sqrtm(np.eye(8) + S.conj().T @ S))
    f = r @ (HQQ - W.conj().T @ S) @ r
    return {"weight": float(la.svdvals(f[:4, 4:]).max()), "least": float(la.svdvals(f[:4, 4:]).min()), "halves lifted by": float(max(abs(f[:4, :4]).max(), abs(f[4:, 4:]).max()))}


I = np.eye(n, dtype=complex)
both = np.hstack([left, right])
joins = lambda M: {"left with right": [float(x) for x in la.svdvals(left.conj().T @ M @ right)[[0, -1]]], "left with left, right with right": float(max(abs(left.conj().T @ M @ left).max(), abs(right.conj().T @ M @ right).max()))}
out = {"places a side": L, "still waves on a strand": 8, "a level difference between voxel and gap joins, on one strand": joins(even), "a level alike on both joins": joins(I), "the triple step against the hand": float(abs(abs(np.trace(triple @ hand)) / 8 - 1)),
       "rest rate from a level difference of 0.03, all waves in place": float(np.sort(abs(la.eigvalsh(D + .03 * even)))[0]),
       "added after: no coat, twins out, lowest level for level differences of 0.1, 0.5 and 2": [float(np.sort(abs(la.eigvalsh(np.block([[D + b * even, .5 * right], [.5 * right.conj().T, np.zeros((4, 4))]]))))[0]) for b in (.1, .5, 2.)], "rows": {}}
strange = {"voxel 1, gap 0.6": (I + .25 * even) * .8, "voxel 1, gap 0": (I + even) / 2}
for bend in (0., .03, .1):
    for level in (.05, .3, .9):
        for name, g in {"on the spot, alike": I, "along the links, alike": D, "along the links, level difference in it": D + bend * even, "opposite on voxel and gap": even, **strange}.items():
            r = pair(level, g, bend)
            out["rows"]["%s | level difference %g | coat %g" % (name, bend, level)] = {"weight over level": r["weight"] / level, "least over level": r["least"] / level, "halves lifted by": r["halves lifted by"]}
json.dump(out, open("net_%d.json" % L, "w"), indent=1)
for k, v in out.items():
    print(k, v if k != "rows" else "")
for k, v in out["rows"].items():
    print("  %-75s" % k, " ".join("%.4g" % x for x in v.values()))
