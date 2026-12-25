"""Added after the fixed lines. What could be the wall? One flat face, waves that do not run along it.
The full wave with its opposite charge beside it (eight parts): run (t_z a_x k), bias (t_z b), and a coat of pairs that joins a wave to
its opposite charge, plain (t_x) or wound (t_x times the hand g5, which goes with the bias instead of against it).
Rates in units of the bias on the free side, lengths in own lengths there."""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh

from sh_lib import save

SX, SY, SZ, ONE = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1.0 + 0j, -1]), np.eye(2)
kron3 = lambda a, b, c: np.kron(a, np.kron(b, c))
RUN = kron3(SZ, SX, SX)              # opposite charge, two halves, spin
BIAS = kron3(SZ, SZ, ONE)
PLAIN = kron3(SX, ONE, ONE)
WOUND = kron3(SX, SX, ONE)           # goes with the bias (commutes), against the motion


def lowest(wall, strength, thick, h=0.05, free=12.0, many=8):
    """A wall between two free sides. Returns the lowest rates; a little stiffness for short waves keeps false ones away."""
    x = np.arange(-(free + thick / 2), free + thick / 2, h)
    n = len(x)
    inside = np.abs(x) < thick / 2
    D = sp.diags([np.ones(n - 1), -np.ones(n - 1)], [1, -1]) * (-1j / (2 * h))
    L = sp.diags([2 * np.ones(n), -np.ones(n - 1), -np.ones(n - 1)], [0, 1, -1]) / (2 * h)
    bias, coat = np.where(inside, 0.0, 1.0), np.where(inside, strength, 0.0)
    if wall == "bias":
        H = sp.kron(D, RUN) + sp.kron(sp.diags(bias - coat) + L, BIAS)
    else:
        H = sp.kron(D, RUN) + sp.kron(sp.diags(bias) + L, BIAS) + sp.kron(sp.diags(coat), PLAIN if wall == "plain" else WOUND)
    e = eigsh(H.tocsc(), k=many, sigma=1e-3, which="LM", return_eigenvectors=False)
    return np.sort(np.abs(e))


free = {name: [[t, lowest(name, 2.0, t).round(5).tolist()] for t in (1.0, 2.0, 4.0)] for name in ("bias", "plain", "wound")}
goes = lambda a: "with the bias" if np.allclose(a @ BIAS, BIAS @ a) else "against the bias"
save("walls", {"twice as strong as the free side's bias: thickness, lowest eight rates": free, "plain coat goes": goes(PLAIN), "wound coat goes": goes(WOUND),
               "both go against the motion": [bool(np.allclose(m @ RUN, -RUN @ m)) for m in (PLAIN, WOUND)]})
