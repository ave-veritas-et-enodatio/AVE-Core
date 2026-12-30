"""Units that are grown together instead of rolling (contact L1.L2 without the half turn): what do the six orders at a seam leave?"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import re_both as R
EPS = R.EPS
def grown(n):
    return -np.einsum("ab,aik,bjl->ijkl", np.eye(3), EPS, EPS).reshape(9, 9)
orders = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (0, 2, 1), (1, 0, 2), (2, 1, 0)]
for label, table in (("rolling", R.rolling), ("grown together", grown)):
    keep, R.rolling = R.rolling, table
    big = dict(plain=0., port=0., each=0., gap=9.)
    least = 9.
    for number, n, angles in R.triangles(100, 90):
        net = R.Net(3, [(0, 1, n[0]), (1, 2, n[1]), (2, 0, n[2])])
        full = slice(net.start[7], net.start[7] + 27)
        e, v = np.linalg.eigh(net.contacts[full, full].toarray())
        share = []
        for order in orders:
            state, s = np.ones(1), 0
            for a in order:
                r, c, x = net.moves[a, s]
                t = s | 1 << a
                new = np.zeros(3 ** len(net.reached[t]))
                np.add.at(new, r - net.start[t], x * state[c - net.start[s]])
                state, s = new, t
            share.append(float(v[:, 0] @ state))
        share = np.array(share)
        big["each"] = max(big["each"], np.abs(share).max()); big["plain"] = max(big["plain"], abs(share.sum())); 
        port = abs(share[:3].sum() - share[3:].sum()); big["port"] = max(big["port"], port); least = min(least, port); big["gap"] = min(big["gap"], e[1] - e[0])
    print(label, "| largest single share %.2e, plain sum %.2e, with exclusion from %.3f to %.3f; ring's level apart from the next by %.2f J at least" % (big["each"], big["plain"], least, big["port"], big["gap"]))
    R.rolling = keep
