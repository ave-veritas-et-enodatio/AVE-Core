"""Who pays for a line's end, what the electron's own steady field does with the filled sea counted, and one rail loaded alone. Arithmetic, a sum over waves in the plain medium, and roots. Usage: su_field.py. Writes field.json here."""
import json, math, os, itertools
import numpy as np
from scipy.optimize import minimize
from scipy.special import ive
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__))
AL, LAM, SPACING = 1 / 137.035999, 3.8615927e-13, 5e-28                                          # -, m, m
P = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def three(a, b, c): return np.kron(np.kron(P[a], P[b]), P[c])
TZ, HOLD, PAIR, RUN = three(3, 0, 0), three(3, 3, 0), three(1, 1, 0), [three(1, 3, i) for i in (1, 2, 3)]
M, D, LW = 6., 3., 3.; TOP = .7345                                                               # the electron's top speed on the net over v = D/3
out = {}
# who pays
G = quad(lambda t: ive(0, 2 * t) ** 3, 0, np.inf, limit=400)[0]; field = 2 * math.pi * AL * TOP * G; T, phi = 6., math.pi / 4; gain = M + math.sqrt(2) * T * (2 + math.cos(phi)) + 2 * LW
K = [math.sqrt((M + e) ** 2 - D ** 2) - M for e in (-.5, .5)]; stand = [k + gain for k in K]


def least():
    """The least standing cost over D for any T, turning S in (0, 1) and L + 2 W, with an end at rest the first wave without weight."""
    def E(m, p, b):                                                                               # D = 1; m = M, p = angle of the flow's turning, b = L + 2 W
        return math.sqrt(m * m - 1) + m * (2 + math.cos(p)) / math.sin(p) + 2 * b                 # K0 + M + sqrt2 T (2 + cos p) + 2 b, sqrt2 T = M / sin p, K0 = sqrt(M^2 - D^2) - M
    def ok(m, p, b):
        k = [(math.sqrt(m * m - (1 - 2 * n / 3) ** 2) - m - 4 / 3 * n * b) for n in range(4)]; return min(k[0] - x for x in k[1:])
    best = (1e9,)
    for m in np.r_[1 + np.logspace(-6, 0, 400)]:
        b = max((math.sqrt(m * m - (1 - 2 * n / 3) ** 2) - math.sqrt(m * m - 1)) / (4 / 3 * n) for n in (1, 2, 3)); b = max(b, 0.)
        for p in np.linspace(.3, math.pi / 2, 200):
            assert ok(m, p, b + 1e-9) > -1e-9; best = min(best, (E(m, p, b), m, p, b))
    return best


lo = least(); out["who pays"] = {"grain's number": G, "field, in v over a grain": field, "standing cost in voxels and gaps": stand, "field over the lower of them": field / min(stand), "least standing cost, over D": lo[0], "at M/D, angle, (L+2W)/D": lo[1:], "field over the least": field / (3 * lo[0])}


def exchange(n):
    """To first order: what the exchange with the filled levels adds to the cost of the lightest end, plain medium, at the cost where that end weighs nought."""
    k = (np.arange(n) + .5) * 2 * math.pi / n - math.pi; kx, ky, kz = [x.ravel() for x in np.meshgrid(k, k, k, indexing="ij")]; Kc = math.sqrt(M * M - D * D) - M
    A = M + Kc + 2 / 3 * LW * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz)); c = (np.cos(kx) + np.cos(ky) + np.cos(kz)) / 3
    H = A[:, None, None] * TZ - M * HOLD + D * c[:, None, None] * PAIR + sum(np.sin(q)[:, None, None] * R * D / 3 for q, R in zip((kx, ky, kz), RUN))
    e, u = np.linalg.eigh(H); sgn = (u * np.sign(e)[:, None, :]) @ u.conj().transpose(0, 2, 1); V = 4 * math.pi * AL * TOP / (2 * (3 - np.cos(kx) - np.cos(ky) - np.cos(kz)))
    S = .5 * np.einsum("a,aij->ij", V, sgn) / n ** 3; H0 = (M + Kc) * TZ - M * HOLD + D * PAIR; e0, u0 = np.linalg.eigh(H0); z = u0[:, abs(e0) < 1e-9]; assert z.shape[1] == 4
    a, b = z.conj().T @ S @ z, z.conj().T @ TZ @ z; return float(np.sort(abs(np.linalg.eigvalsh(a)))[-1]), float(np.linalg.eigvalsh(a)[-1] / np.linalg.eigvalsh(b)[-1]), Kc


ex = {n: exchange(n) for n in (16, 24, 32)}; out["exchange, cost of the lightest end in v over a grain, by the size of the list of waves"] = {n: v[0] for n, v in ex.items()}
n_ = np.array(list(ex)); y = np.array([ex[n][0] for n in ex]); fit = np.polyfit(1. / n_ ** 2, y, 1); shift, dK = float(fit[1]), ex[32][1]; out["exchange, long list"] = shift; out["the same as a change of K"] = dK
json.dump(out, open(os.path.join(HERE, "field.json"), "w"), indent=1); print(json.dumps(out, indent=1))
