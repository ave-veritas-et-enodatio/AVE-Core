"""A ball of dust that falls in (Q1785, Q1786, Q1788), units m = 1. One now at a time, laid from the middle outward.

Inside: a piece of a universe of dust, a(e)^2 (-de^2 + dx^2 + S(x)^2 dO^2) with S = sin x (let go from rest at R0) or S = x
(from rest far away). The rule on one now: p' = -2 (S'/S) p - 3 adot sqrt(1+p^2), e' = p/sqrt(1+p^2), where p is the speed of the
dust against the voxels times its factor g. Outside: round and empty, so strength C and far time follow from the skin.
Nothing is stepped in time: each now is a curve of its own, picked by the time e0 at which it passes the middle.

Usage: python hd_ball.py   (under a minute)
"""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

from hd_common import FOLD, FULL, math, save
from hd_shell import CH, QUAD, way_out


class Ball:
    def __init__(self, R0):
        self.R0 = R0
        if R0 < 1e8:
            self.xs = math.asin(math.sqrt(2 / R0))
            am = math.sqrt(R0**3 / 2)
            self.a = lambda e: am / 2 * (1 + math.cos(e))
            self.ad = lambda e: -math.tan(e / 2)
            self.S, self.S1 = math.sin, math.cos
            self.early, self.end = 1e-3, math.pi
            self.of_R = lambda R: math.acos(2 * R / R0 - 1)
        else:
            self.xs = 1.0                                             # R = a x_s = B e^2 with e < 0; (dR/dtau)^2 = 2/R fixes B = 1/2
            self.a = lambda e: e * e / 2
            self.ad = lambda e: 2 / e
            self.S, self.S1 = (lambda x: x), (lambda x: 1.0)
            self.early, self.end = -20.0, 0.0
            self.of_R = lambda R: -math.sqrt(2 * R)
        self.E = math.sqrt(1 - 2 / R0)
        # rest density times a^3: M = 1 in a ball of radius a S(x_s)
        self.rho3 = 3 / (4 * math.pi * self.S(self.xs) ** 3)

    def now(self, e0, dense=False):
        """The now through the middle at time e0. Also the sum of radius times inward momentum over the dust."""
        def f(x, y):
            e, p, m = y
            g = math.sqrt(1 + p * p)
            return [p / g, -2 * self.S1(x) / self.S(x) * p - 3 * self.ad(e) * g, 4 * math.pi * self.rho3 * self.a(e) * self.S(x) ** 3 * p]
        x0 = 1e-5
        s = solve_ivp(f, (x0, self.xs), [e0 - self.ad(e0) * x0**2 / 2, -self.ad(e0) * x0, 0], rtol=1e-13, atol=1e-15, method="DOP853", dense_output=dense)
        e, p, m = s.y[:, -1]
        g, S, S1, ad = math.sqrt(1 + p * p), self.S(self.xs), self.S1(self.xs), self.ad(e)
        R = self.a(e) * S
        return dict(e=e, p=p, g=g, R=R, C=-R * R * (g * ad * S + p * S1), W=g * S1 + p * ad * S, moment=m, sol=s.sol)

    def ray(self, R, R1=2.0):
        up = lambda x: math.sqrt(max(2 / x - (2 / self.R0 if self.R0 < 1e8 else 0), 0))
        return quad(lambda x: 1 / (up(x) * (self.E + up(x))), R, R1, **QUAD)[0]

    def T(self, w):
        return self.ray(w["R"]) + way_out(w["R"], w["C"], w["C"] ** 2 - CH, inward=w["W"] < 0)


def one(R0, name):
    b = Ball(R0)
    skin = lambda e0: b.now(e0)["R"]
    e2 = brentq(lambda e0: skin(e0) - 2, b.early if b.early > 0 else -6.0, (b.of_R(1.2)), xtol=1e-14)
    w2 = b.now(e2)
    T2 = b.T(w2)
    # the last now: the strength comes to the full one
    gap = lambda e0: b.now(e0)["C"] - FULL
    grid = np.linspace(e2, b.of_R(0.6), 60)
    vals = []
    for g in grid:
        w = b.now(g)
        vals.append(w["C"] - FULL)
        if len(vals) > 1 and vals[-2] * vals[-1] < 0:
            break
    es = brentq(gap, grid[len(vals) - 2], grid[len(vals) - 1], xtol=1e-15, rtol=1e-15)
    ws = b.now(es)
    span = es - e2
    rows = []
    for k in np.linspace(0, -9.5, 39):
        e0 = es - span * 10**k
        w = b.now(e0)
        rows.append([w["R"], b.T(w) - T2, w["C"], w["W"], w["moment"], e0])
    T, C = np.array([r[1] for r in rows]), np.array([r[2] for r in rows])
    use = slice(18, 34)
    foldC = -1 / np.polyfit(T[use], np.log(abs(C[use] - FULL)), 1)[0]
    # the pace in the middle, a(e0) de0/dT
    e = np.array([r[5] for r in rows])
    N = np.array([b.a(x) for x in e]) * np.gradient(e, T)
    foldN = -1 / np.polyfit(T[use], np.log(N[use]), 1)[0]
    at40 = np.interp(40, T, C - FULL) if T[-1] > 40 else C[-1] - FULL
    t1 = None
    for i in range(1, len(T)):
        if abs(C[i] / FULL - 1) < 0.01 and abs(C[i - 1] / FULL - 1) >= 0.01:
            f = brentq(lambda k: abs(b.now(es - span * 10**k)["C"] / FULL - 1) - 0.01, *sorted((math.log10((es - e[i]) / span), math.log10((es - e[i - 1]) / span))))
            t1 = b.T(b.now(es - span * 10**f)) - T2
    mom = max(abs(r[4] / r[2] - 1) for r in rows)
    print("%-22s strength %.4f as its skin passes the edge, then %s to %.6f; within 1 per cent after %s m/c; skin stops at %.4f m; folds: strength %.4f, pace %.4f (formula %.4f); last now worked %.1f m/c after the edge, off by %+.1e; radius times momentum gives the strength to %.0e"
          % (name, w2["C"], "from below" if C[20] < FULL else "from above", C[-1], "%.2f" % t1 if t1 is not None else "0 (never farther off)", ws["R"], foldC, foldN, FOLD, T[-1], C[-1] / FULL - 1, mom))

    # ------------------------------------------- the pace a second way: the pace law on one now alone
    chk = []
    for k in (-0.5, -1.5, -3):
        e0 = es - span * 10**k
        w = b.now(e0, True)

        def f(x, y):
            N_, q = y                                                # q = r^2 dN/dl
            ee, p, m = w["sol"](x)
            g = math.sqrt(1 + p * p)
            r, dl = b.a(ee) * b.S(x), b.a(ee) / g
            nr = g * b.ad(ee) * b.S(x) + p * b.S1(x)
            rho = b.rho3 / b.a(ee) ** 3
            return [q / r**2 * dl, r * r * N_ * (6 * (nr / r) ** 2 + 4 * math.pi * rho * (1 + 2 * p * p)) * dl]
        s = solve_ivp(f, (2e-5, b.xs), [1, 0], rtol=1e-11, atol=1e-14, method="DOP853")
        Ns, qs = s.y[:, -1]
        # outside N = A W (1 + s J): match pace and its slope at the skin (W dN/dr = dN/dl)
        R, C_, W = w["R"], w["C"], w["W"]
        W1 = (1 / R**2 - 2 * C_**2 / R**5) / W
        if W > 0:
            J = quad(lambda z: (1 / R) / (1 - 2 * z / R + C_**2 * (z / R) ** 4) ** 1.5, 0, 1, points=[min(R / 1.5, 0.999)], **QUAD)[0]
            # N/W = A(1 + s J), (N/W)' = -A s/(r^2 W^3)
            y0, y1 = Ns / W, (qs / R**2 / W - Ns * W1 / W) / W
            As = -y1 * R**2 * W**3
            A = y0 - As * J
            h = 1e-4 * abs(es - e0)
            up, dn = b.now(e0 + h), b.now(e0 - h)
            dT = b.T(up) - b.T(dn)
            chk.append([b.T(w) - T2, 1 / A, b.a(e0) * 2 * h / dT, As / A, (up["C"] - dn["C"]) / dT])
    for q in chk:
        print("    T %6.2f: pace in the middle %.7f by the pace law, %.7f from two nows; rate of the strength %.6e and %.6e" % tuple(q))
    return dict(name=name, edge=w2["C"], one_percent=t1, stop=ws["R"], foldC=foldC, foldN=foldN, last=[T[-1], C[-1] / FULL - 1], at40=at40 / FULL, moment=mom, curve=[r[:5] for r in rows], checks=chk)


if __name__ == "__main__":
    out = [one(5.0, "let go at 5 m"), one(10.0, "let go at 10 m"), one(1e9, "from rest far away")]
    save("ball.json", out)
