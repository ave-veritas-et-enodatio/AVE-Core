"""Q2500, Q2501, Q2502 and Q2504. Light that is sent in: does least action lower what comes back?"""
from lr_lib import *


def through(C, L, w, Cr=1., Lr=1.):
    """Cells between an even line (left) and a line with Cr, Lr. Share sent back, share let through, and how well the rules of motion hold (first-order change of the action for random small changes of the wave)."""
    n = len(C); k = 2 * math.asin(w / 2); kr = 2 * math.asin(w * math.sqrt(Cr * Lr) / 2); Y = math.sqrt(Cr / Lr)
    V = np.zeros(n + 1, complex); I = np.zeros(n + 1, complex); V[n] = 1.                         # I[j] is the current that enters node j
    I[n] = Y * np.exp(.5j * kr) - 1j * w * Cr
    for j in range(n - 1, -1, -1):
        V[j] = V[j + 1] - 1j * w * L[j] * I[j + 1]; I[j] = I[j + 1] - 1j * w * C[j] * V[j]
    h = np.exp(.5j * k); a = (I[0] + V[0] * h) / (2 * math.cos(k / 2)); b = V[0] - a
    # action per cycle of the inner nodes for V -> V + dV, dV random on nodes 1 .. n-1
    rng = np.random.default_rng(5); d = np.zeros(n + 1, complex); d[1:n] = rng.normal(size=n - 1) + 1j * rng.normal(size=n - 1); p, q = V / (-1j * w), d / (-1j * w)
    curl = lambda x, y: np.vdot(np.diff(x), np.diff(y) / L)
    one = .5 * np.real(w * w * np.vdot(q[:n], C * p[:n]) - curl(q, p)); size = .5 * w * w * np.sum(C * abs(q[:n]) * abs(p[:n]))
    return abs(b / a) ** 2, Y * math.cos(kr / 2) / math.cos(k / 2) / abs(a) ** 2, abs(one) / size


def glass():
    w = .05; r, t, s = through(np.ones(60), np.ones(60), w, 2.25, 1.)
    m = 26; nc = math.sqrt(1.5); wc = 2 * math.sin(math.pi / (4 * m)) / nc
    rc, tc, sc = through(np.full(m, 1.5), np.ones(m), wc, 2.25, 1.)
    return {"air to glass (n = 1.5): share back, through, first-order change of the action over its size": [r, t, s], "with a quarter-wave coat of 26 cells": [rc, tc, sc], "the first again at the coat's rate": through(np.ones(m), np.ones(m), wc, 2.25, 1.)}


def pushes(w=.3, n=20, tries=50):
    rng = np.random.default_rng(11); worst = 0.; up = 0; more = 0; rows = []
    for _ in range(tries):
        z = rng.normal(size=n); A = .1; f = lambda x: (np.exp(-x * z), np.exp(x * z))
        C, L = f(A); V, I, b, c = scatter(C, L, w); u = .25 * C * abs(V) ** 2; m = .25 * L * abs(I) ** 2
        field = np.sum(z * (m - u)); h = 1e-3
        dS = (8 * (smatrix(*f(A + h), w) - smatrix(*f(A - h), w)) - (smatrix(*f(A + 2 * h), w) - smatrix(*f(A - 2 * h), w))) / (12 * h)
        S = smatrix(C, L, w); phase = flux(w) / w * np.real((S.conj().T @ dS * -1j)[0, 0]); back = 2 * np.real(np.conj(S[0, 0]) * dS[0, 0])
        worst = max(worst, abs(field - phase) / abs(field)); up += field > 0; more += back > 0; rows.append([field, back])
    r = np.array(rows)
    return {"largest difference between the push from the fields and from the outgoing phase, share": worst, "pieces in which light pushes the mismatch up, of %d" % tries: int(up), "pieces in which more mismatch means more back": int(more), "correlation of push and slope of the share sent back": np.corrcoef(r.T)[0, 1]}


def ripples(N=1200, m=20, s1=.01):
    k = 2 * math.pi * m / N; j = np.arange(N); w0 = 2 * math.sin(k / 2); out = {}; worst = 0.
    for x in (.5, 1, 1.5, 1.75, 2.25, 2.5, 3, 5):
        q = x * k; s_wall, s_seam = s1 * np.cos(q * j), s1 * np.cos(q * (j + .5)); v = np.sort(rates(-s_wall, s_seam))
        w = v[2 * m - 1:2 * m + 1].mean(); got = (w - w0) / w0; law = -.5 * (s1 ** 2 / 2) * x * x / (x * x - 4)
        out["q = %.2f k" % x] = [got, law, got / law]; worst = max(worst, abs(got / law - 1))
    return {"change of rate: found, law, ratio": out, "largest miss": worst}


def known_vacuum():
    K = 45 * ME ** 4 * CL ** 5 / (16 * ALPHA ** 2 * HBAR ** 3); w = 1e27 / CL                       # 1e23 W/cm2 = 1e27 W/m2
    return {"spring on the ohms from Euler and Heisenberg, J/m3": K, "one beam of 1e23 W/cm2, J/m3": w, "two such beams that meet: largest push, w_m - w_e = 2 w, over the spring": 2 * w / K}


if __name__ == "__main__":
    save("light", {"Q2500": glass(), "Q2501": pushes(), "Q2502": ripples(), "Q2504": known_vacuum()})
