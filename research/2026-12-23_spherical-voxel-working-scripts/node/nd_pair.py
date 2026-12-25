"""Added after: two nodes on one voxel, one for each hand of a place, as an exact pair of pointers. Second way for the upper end of the stretch.

The recipe takes the other node of the same voxel as one more neighbor in the mean. But the step from hand to hand inside a voxel is the strongest of all,
and two pointers that follow each other are not a crowd. Here the pair turns as two pointers of n numbers with one tie x between them,
  K/2 (L1^2 + L2^2) - x n1.n2 / chi,   chi = 2 / (n first) the answer of one pointer to a pull,
and the rest of the pull, from other voxels, is taken in the mean as before. x is the on-voxel share of the pull by the mean square of the steps.
In step where (rest of the pull) x (answer of the pair over that of one) = 1. Writes out/pair.json."""
import json, os, sys

import numpy as np
from numpy.polynomial import legendre
from scipy.optimize import brentq
from scipy.special import eval_gegenbauer, roots_gegenbauer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
from nd_behind import KW, held                               # noqa: E402
from oh_load import endless, parts                           # noqa: E402


def answer(x, n, L=24, M=18):
    """How much more a pointer answers a pull if it is one of a pair, by the pair's lowest state psi(u), u = n1.n2, and its first order c(u) (n1 + n2)."""
    K, tie = 2 / (n - 1), x * n / 2                          # in units of the pointer's first turn
    u, w = roots_gegenbauer(80, (n - 2) / 2)
    w = w / w.sum()
    P = np.array([eval_gegenbauer(l, (n - 2) / 2, u) for l in range(L)])
    P /= np.sqrt(P ** 2 @ w)[:, None]
    e, U = np.linalg.eigh(np.diag([K * l * (l + n - 2) for l in range(L)]) - tie * (P * u * w) @ P.T)
    B = np.array([legendre.legval(u, np.eye(M)[j]) for j in range(M)])
    D = np.array([legendre.legval(u, legendre.legder(np.eye(M)[j])) if j else 0 * u for j in range(M)])
    turn = 2 * ((D * 2 * (1 - u * u) * (1 + u) * w) @ D.T + (B * (1 - u * u) * w) @ D.T + (D * (1 - u * u) * w) @ B.T + (n - 1) * (B * w) @ B.T)
    A = K / 2 * turn - 2 * (B * (tie * u + e[0]) * (1 + u) * w) @ B.T
    b = 2 * (B * (1 + u) * w) @ (U[:, 0] @ P)
    return float(b @ np.linalg.solve(A, b)) / 2


if __name__ == "__main__":
    out = {"pair's answer over one pointer's, ten numbers": {str(x): answer(x, 10) for x in (0., .1, .5, 1., 2., 5., 20.)}}
    # a weak tie adds itself, a rigid pair has twice the inertia and twice the pull: four times the answer
    assert abs(answer(0., 10) - 1) < 1e-9 and abs(answer(1e-3, 10) - 1.001) < 2e-6 and 3.7 < answer(300., 10, 60, 40) < 4
    N, T = 8, parts(8, gap=False, **KW)
    x = np.array([[1, 1], [1, -1]]) / 2 ** .5
    both = np.concatenate([np.kron(np.eye(2), np.kron(x[:, s:s + 1], np.eye(2))) for s in (0, 1)], axis=1)
    k = {"middle": (both, endless(2 * np.pi * (np.arange(12) + .5) / 12, **KW)[0].mean(0)), "whole": (held(N, T, "whole last depth"), T[0]), "two": (held(N, T, "last two depths"), T[0])}
    for name, (P, T0) in k.items():
        S = abs(P.conj().T @ T0 @ P) ** 2
        own = float(S[:4, 4:8].sum() / 4)                    # from one hand to the other of the same place, inside the voxel
        full = json.load(open(os.path.join(HERE, "out", {"middle": "step_middle_6", "whole": "step_inner_whole_8_10", "two": "step_inner_two_8_6"}[name] + ".json")))
        share = own / full.get("mean square", full.get("mean square of the direct steps"))
        E = {n: brentq(lambda E: (1 - share) * E * answer(share * E, n) - 1, .5, 3) for n in (10, 6)}
        out[name] = {"on-voxel share of the pull": share, "upper end times": E[10] ** -.5, "the same for six numbers": E[6] ** -.5}
        for what in ("one family", "three families", "k = 4, six numbers"):
            f = full[what]["full"]
            out[name][what] = {"start": f["start"], "end": f["end"] * E[6 if "six" in what else 10] ** -.5, "nominal stretch": f["nominal stretch"] * E[6 if "six" in what else 10] ** -.5}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "out", "pair.json"), "w"), indent=1)
