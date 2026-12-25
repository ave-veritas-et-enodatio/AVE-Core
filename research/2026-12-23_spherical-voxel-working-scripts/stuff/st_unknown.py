"""Added after the fixed lines. Pairs of unknown parts, with the known growth of the strengths counted in and the top quark in the same coat, at its known weight. Where does such a coat ring?

N strands of one unknown part pull on the coat without bound at the voxel's scale, and the coat's self-push is boundless there too; the ratio of the two starts at 1, as the plain sum over pairs has it. One step deep.
The unknown parts' own share in the growth of the light, weak and strong pushes is left out, and they feel the weak push only. Worked with small fixed steps, and again with a ready-made solver for three values of N."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import st_growth as g

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); F, V, LOW = g.F, g.V, 40.
STRANDS = np.array([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22, 27, 35, 50, 80.])


def slope(w, N):
    """w = the three pushes squared, x = 1/X with X the unknown parts' pull squared, r = self-push over X, q = the top quark's pull squared over X."""
    a, b, c, x, r, q = w; X = 1 / x; y, l = q * X, r * X
    dX = 2 * X * ((N + 1.5) * X + 3 * y - 9 / 4 * b) / F; dy = 2 * y * (4.5 * y + N * X - 8 * c - 9 / 4 * b - 17 / 20 * a) / F
    dl = 2 * (12 * l * l + l * (6 * y + 2 * N * X - 4.5 * b - .9 * a) - 3 * y * y - N * X * X + 9 / 16 * b * b + 27 / 400 * a * a + 9 / 40 * a * b) / F
    return [2 * 4.1 * a * a / F, -19 / 3 * b * b / F, -14 * c * c / F, -dX * x * x, dl * x - r * dX * x, dy * x - q * dX * x]


def by_hand(mu, N, q, n=6000):
    s0 = g.go(g.start(), g.MT, mu, 1); one = np.ones_like(q); z = np.array([s0[0] * one, s0[1] * one, s0[2] * one, 1e-3 * one, one, q]); f = lambda w: np.array(slope(w, N))
    t = -math.log(mu / LOW) * np.linspace(0, 1, n + 1) ** 2; out = [z]                   # finer steps at the start, where the pulls fall fast
    for h in np.diff(t):
        a = f(z); b = f(z + h / 2 * a); c = f(z + h / 2 * b); d = f(z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d); out.append(z)
    return mu * np.exp(t), np.array(out)


def meets(m, v):
    """The scale at which v goes through nought, coming down."""
    k = np.flatnonzero(np.sign(v[:-1]) * np.sign(v[1:]) < 0)
    if not len(k):
        return math.nan
    k = k[0]; return math.exp(math.log(m[k]) + v[k] / (v[k] - v[k + 1]) * (math.log(m[k + 1]) - math.log(m[k])))


weights = lambda m, x, r, q: [meets(m, V * V / 2 / x - m * m), meets(m, V * V / 2 * q / x - m * m), meets(m, 2 * r / x * V * V - m * m)]


def scan(mu):
    qs = np.geomspace(1e-3, 1e5, 65); A, B = np.meshgrid(STRANDS, qs, indexing="ij"); out = {}
    with np.errstate(all="ignore"):
        m, o = by_hand(mu, A, B)
        for i, N in enumerate(STRANDS):
            w = np.array([weights(m, *o[:, 3:, i, j].T) for j in range(len(qs))]).T; k = np.flatnonzero((w[1][:-1] - g.MT) * (w[1][1:] - g.MT) < 0)[0]
            part = (g.MT - w[1][k]) / (w[1][k + 1] - w[1][k]); at = w[:, k] + part * (w[:, k + 1] - w[:, k])
            out[int(N)] = {"parts, GeV": None if math.isnan(at[0]) else at[0], "ripple, GeV": at[2]}
    return out


def by_solver(mu, N):
    s0 = g.go(g.start(), g.MT, mu, 1)

    def values(q):
        s = solve_ivp(lambda t, w: slope(w, N), (math.log(mu), math.log(LOW)), list(s0[:3]) + [1e-3, 1., q], rtol=1e-10, atol=1e-13, dense_output=True, method="Radau")
        m = np.geomspace(mu, LOW, 40001); return weights(m, *s.sol(np.log(m))[3:])
    q = math.exp(brentq(lambda z: np.nan_to_num(values(math.exp(z))[1]) - g.MT, math.log(1e-3), math.log(10.), xtol=1e-8)); v = values(q)          # a top quark under 40 GeV counts as none
    return {"parts, GeV": v[0], "ripple, GeV": v[2]}


if __name__ == "__main__":
    out = {w: scan(mu) for w, mu in g.SPACINGS.items()}
    out["least ripple, GeV"] = {w: min(v["ripple, GeV"] for v in out[w].values()) for w in g.SPACINGS}
    out["least ripple with parts over 100.8 GeV"] = {w: min(v["ripple, GeV"] for v in out[w].values() if v["parts, GeV"] and v["parts, GeV"] > 100.8) for w in g.SPACINGS}
    out["again with a solver, 5e-28 m"] = {N: by_solver(g.SPACINGS["5e-28 m"], N) for N in (1, 5, 10)}
    json.dump(out, open(os.path.join(OUT, "unknown.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
