"""What the scripts of this step share: a chain of walls (C) and seams (L) in turn, its waves, its hum and its pushes.

Units: an even cell has L = C = 1, so the voxel's own rate omega_0 = 1 and waves run up to 2. ln L = g + s, ln C = g - s: s is what the ohms are off by, g what the delay is off by.
Node j holds wall C[j] and voltage V[j]; seam L[j] lies between node j and node j + 1 and holds the current I[j].
"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
HBAR, CL, GN, ALPHA, ME = 1.054571817e-34, 299792458.0, 6.67430e-11, 7.2973525643e-3, 9.1093837139e-31
WIDE = 3.5e-29                                                                               # the branch's ceiling for a voxel's width, m
PLANCK = math.sqrt(HBAR * GN / CL ** 3); LBAR = HBAR / (ME * CL)


def save(name, d):
    def plain(x):
        if isinstance(x, dict): return {str(k): plain(v) for k, v in x.items()}
        if isinstance(x, (list, tuple, np.ndarray)): return [plain(v) for v in x]
        if isinstance(x, (np.floating, np.integer, np.bool_)): return x.item()
        if isinstance(x, complex): return [x.real, x.imag]
        return x
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name + ".json"), "w") as f: json.dump(plain(d), f, indent=1)
    print(json.dumps(plain(d), indent=1))


# ---- a chain between two even leads, solved exactly at one rate
def scatter(C, L, w, a=1., d=0.):
    """Voltages and currents for a wave a coming from the left and d from the right, and what goes out (b to the left, c to the right). Leads: L = C = 1."""
    n = len(C); k = 2 * math.asin(w / 2); h = np.exp(.5j * k); N = 2 * n
    A = np.zeros((3, N), complex); rhs = np.zeros(N, complex)                                   # banded: V0 I0 V1 I1 ...
    A[1, 0::2] = -1j * w * C; A[1, 1::2] = -1j * w * L; A[1, 0] += h; A[1, -1] += h
    A[0, 1:] = 1.; A[0, 2::2] = 1.                                                               # upper: V_j row has +I_j, I_j row has +V_{j+1}
    A[2, :-1] = -1.                                                                              # lower: I_j row has -V_j, V_j row has -I_{j-1}
    rhs[0] = 2 * a * math.cos(k / 2); rhs[-1] = -d * (1 + h * h)
    from scipy.linalg import solve_banded
    x = solve_banded((1, 1), A, rhs); V, I = x[0::2], x[1::2]
    return V, I, V[0] - a, (I[-1] + d * h) * h


def smatrix(C, L, w):
    _, _, b1, c1 = scatter(C, L, w, 1., 0.); _, _, b2, c2 = scatter(C, L, w, 0., 1.)
    return np.array([[b1, b2], [c1, c2]])


def flux(w):                                                                                  # power of a wave of voltage 1
    return .5 * math.cos(math.asin(w / 2))


# ---- closed rings: rates, hum and the hum's pushes
def table(lnC, lnL):
    """N x N table B with B[l, j] = D[l, j]/sqrt(L_l C_j); its singular values are the rates."""
    n = len(lnC); B = np.zeros((n, n)); j = np.arange(n); t = np.exp(-.5 * (lnL + lnC)); u = np.exp(-.5 * (lnL + np.roll(lnC, -1)))
    B[j, j] = t; B[j, (j + 1) % n] = -u
    return B


def rates(lnC, lnL):
    return np.linalg.svd(table(lnC, lnL), compute_uv=False)


def hum(lnC, lnL, pushes=False):
    """Zero-point energy, hbar omega_0, and its pushes on ln C and ln L (minus its slopes)."""
    B = table(lnC, lnL)
    if not pushes: return .5 * np.linalg.svd(B, compute_uv=False).sum()
    U, s, Vt = np.linalg.svd(B); W = (U @ Vt) * B
    return .5 * s.sum(), .25 * W.sum(0), .25 * W.sum(1)
