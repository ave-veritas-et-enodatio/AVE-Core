"""A thin shell of dust that falls in (Q1780 second half, Q1784 to Q1788), in units m = GM/c^2 = 1.

Nothing is stepped in time. For each radius R of the shell the now is laid through it, and far time is a sum along that now.

By letters (*added after the lines were fixed*, found while writing this): the formula of the test note is
    C = R * P,   P = m0 g v  the shell's inward momentum as the voxels inside have it   (g = 1/sqrt(1-v^2), m0 its rest mass)
which is the sliding law read off at the shell. With M = 1 that gives closed forms:
    C^2 = (1 - m0^2) R^2 + m0^2 R + m0^4/4,      W at the skin = 1 - 1/R - m0^2/(2 R^2).
Usage: python hd_shell.py   (about ten seconds)
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from hd_common import FOLD, FULL, SPACING, SUNS, c, length, math, save

CH = 27 / 16                                                          # the full strength squared
QUAD = dict(epsabs=1e-11, epsrel=1e-11, limit=400)


def kap(r):
    return r * r + r + 0.75                                           # r^4 - 2 r^3 + 27/16 = (r - 3/2)^2 (r^2 + r + 3/4)


def star_r(r):
    return r + 2 * math.log(r / 2 - 1)


def way_out(R, C, d, inward=False):
    """Far time read along the now from the shell at R outward, less the light-ray time at the shell.
    d = C^2 - 27/16, given by itself so that nothing cancels. inward: the now first runs down to its narrowest place."""
    f = lambda r, S: r**4 / (S * (S + C))
    r1 = max(3.0, R + 1)
    a = math.sqrt(abs(d) / 4.5)
    total = 0.0
    if d > 0:                                                         # no narrowest place: r = 3/2 + a sinh y
        def g(y):
            x = a * math.sinh(y)
            r = 1.5 + x
            return f(r, math.sqrt(kap(r) * x * x + d)) * a * math.cosh(y)
        lo, hi = math.asinh((R - 1.5) / a), math.asinh((r1 - 1.5) / a)
        cuts = np.linspace(lo, hi, 9)
        total += sum(quad(g, p, q, **QUAD)[0] for p, q in zip(cuts[:-1], cuts[1:]))
    else:
        low = math.sqrt(-d / 4.5)                                     # narrowest place, 3/2 + low
        for _ in range(60):
            low = math.sqrt(-d / kap(1.5 + low))

        def step(y):
            """r, S and dr/dy over S for r = 3/2 + low cosh y, without a difference of like numbers.
            S^2 = kap(3/2+x) x^2 - kap(3/2+low) low^2 = (x - low) B, x - low = 2 low sinh^2(y/2)."""
            x = low * math.cosh(y)
            B = (x + low) * kap(1.5 + x) + low * low * (x + low + 4)
            return 1.5 + x, math.sqrt(2 * low * B) * math.sinh(y / 2), math.sqrt(2 * low / B) * math.cosh(y / 2)

        def out_(y):
            r, S, w = step(y)
            return r**4 / (S + C) * w

        def in_(y):
            r, S, w = step(y)
            return r**4 / (C - S) * w
        hi = math.acosh((r1 - 1.5) / low)
        here = math.acosh(max((R - 1.5) / low, 1.0))
        if inward:
            cuts = np.linspace(0, here, 9)
            total += sum(quad(in_, p, q, **QUAD)[0] for p, q in zip(cuts[:-1], cuts[1:]))
            here = 0.0
        cuts = np.linspace(here, hi, 9)
        total += sum(quad(out_, p, q, **QUAD)[0] for p, q in zip(cuts[:-1], cuts[1:]))

    def far(z):                                                       # r = r1/z; with the light-ray time taken off -C/((1 - 2/r) W) is left
        r = r1 / z
        x = r - 1.5
        return -C / (1 - 2 / r) / (math.sqrt(kap(r) * x * x + d) / (r * r)) / r1
    total += quad(far, 1e-12, 1, **QUAD)[0]
    return total - star_r(r1)


class Shell:
    """m0: rest mass over M. From rest at R0: m0 = R0 (1 - sqrt(1 - 2/R0)); from rest far away: 1; coming in with speed v: 1/g."""

    def __init__(self, name, m0, R0=math.inf):
        self.name, self.m0, self.e, self.R0 = name, m0, 1 / m0, R0

    def q(self, R):                                                   # inward speed by its own clock
        return math.sqrt(max(self.e**2 - 1 + 1 / R + self.m0**2 / (4 * R * R), 0))

    def C(self, R):
        return self.m0 * R * self.q(R)

    def d(self, R):
        return (1 - self.m0**2) * R * R + self.m0**2 * R + self.m0**4 / 4 - CH

    def W(self, R):
        return 1 - 1 / R - self.m0**2 / (2 * R * R)

    def v(self, R):
        return self.q(R) / (self.e + self.m0 / (2 * R))

    def stop(self):
        """Where the strength is the full one: the skin comes to a stand there."""
        a, b, k = 1 - self.m0**2, self.m0**2, self.m0**4 / 4 - CH
        if abs(a) < 1e-14:
            return -k / b
        disc = math.sqrt(b * b - 4 * a * k)
        roots = [(-b + disc) / (2 * a), (-b - disc) / (2 * a)]
        return max(x for x in roots if 0 < x < min(self.R0, 2.0001))

    def ray(self, R, R1=2.0):
        """Light-ray time of the skin, from R1 to R."""
        g = lambda x: 1 / (self.q(x) * (self.e - self.m0 / (2 * x) + self.q(x)))
        return quad(g, R, R1, **QUAD)[0]

    def T(self, R, d=None):
        d = self.d(R) if d is None else d
        C = math.sqrt(CH + d)
        return self.ray(R) + way_out(R, C, d, inward=(self.W(R) < 0))

    def J(self, R):
        """int dr/(r^2 W^3) from the skin outward, where the now has no narrowest place on the way."""
        C2 = self.C(R) ** 2
        g = lambda z: (1 / R) / (1 - 2 * z / R + C2 * (z / R) ** 4) ** 1.5
        return quad(g, 0, 1, points=[min(R / 1.5, 0.999)], **QUAD)[0]

    def pace(self, R):
        """N at the skin and everywhere inside, from the change of the strength."""
        C1 = ((1 - self.m0**2) * R + self.m0**2 / 2) / self.C(R)      # dC/dR
        W = self.W(R)
        return W / (1 + W * self.v(R) * C1 * self.J(R))


def from_rest(R0):
    return Shell("from rest at %g m" % R0, R0 * (1 - math.sqrt(1 - 2 / R0)), R0)


SHELLS = [from_rest(2.5), from_rest(3), from_rest(5), from_rest(10), from_rest(100), Shell("from rest far away", 1.0),
          Shell("coming in with 0.99 c", math.sqrt(1 - 0.99**2))]


def late(sh, d):
    """R at which C^2 - 27/16 = d, near the place where the skin stops."""
    Rc = sh.stop()
    slope = 2 * (1 - sh.m0**2) * Rc + sh.m0**2
    curv = 1 - sh.m0**2
    x = d / slope
    for _ in range(50):
        x = (d - curv * x * x) / slope
    return Rc + x


def room(R, r, d):
    """Room between the skin at R and the sphere r along one now, over 4 pi."""
    g = lambda x: x**4 / math.sqrt(kap(x) * (x - 1.5) ** 2 + d)
    cuts = [R] + [p for p in (1.5 - 1e-2, 1.5 - 1e-4, 1.5, 1.5 + 1e-4, 1.5 + 1e-2) if R < p < r] + [r]
    return sum(quad(g, p, q, epsabs=1e-11, epsrel=1e-11, limit=300)[0] for p, q in zip(cuts[:-1], cuts[1:]))


def where(sh, r0, R, d):
    """Where the voxel is that stood at r0 until the skin passed it: the room between the skin and it stays what it was."""
    if r0 <= R:
        return r0
    need = (r0**3 - R**3) / 3
    return brentq(lambda r: room(R, r, d) - need, R + 1e-13, r0 + 0.5, xtol=1e-12)


def end(sh, r0):
    """Where that voxel comes to a stand, less 3/2: the same with the full strength, where the room next to 3/2 has no end."""
    Rc = sh.stop()
    s = -1 if Rc < 1.5 else 1
    need = (r0**3 - Rc**3) / 3
    g = lambda y: (1.5 + s * math.exp(y)) ** 4 / math.sqrt(kap(1.5 + s * math.exp(y)))
    top = math.log(abs(Rc - 1.5))
    y = brentq(lambda y: quad(g, y, top, epsabs=1e-12, epsrel=1e-12, limit=400)[0] - need, -400, top - 1e-12)
    return s * math.exp(y)


def main():
    out = {}
    # ------------------------------------------------ 1. a shell that shrinks slowly, far out
    rows = []
    for R in (100, 1000, 1e5):
        for v in (1e-2, 1e-4, 0.0):
            g = 1 / math.sqrt(1 - v * v)
            # M = 1 = m0 g - m0^2/(2R)
            m0 = R * (g - math.sqrt(g * g - 2 / R)) if R < 1e9 else 1 / g
            C = m0 * R * g * v
            rows.append([R, v, C, C / (R * v) if v else 0.0])
    worst = max(abs(r[3] - 1) for r in rows if r[1])
    print("a shell that shrinks slowly: C over R v is 1 to %.2f per cent for R from 100 on and v up to 0.01; at v = 0 C = %g" % (100 * worst, rows[2][2]))
    out["slow"] = dict(rows=rows, worst=worst)

    # ------------------------------------------------ 2. from rest far away
    s = Shell("from rest far away", 1.0)
    print("from rest far away: strength %.4f at the edge; skin stops at %.6f = 23/16" % (s.C(2.0), s.stop()))
    T2 = s.T(2.0)
    R1 = brentq(lambda R: s.C(R) / FULL - 1.01, s.stop() + 1e-6, 2.0)
    print("  within 1 per cent of the full strength %.3f m/c after the skin has passed the edge, at R = %.4f" % (s.T(R1) - T2, R1))
    out["far"] = dict(edge=s.C(2.0), stop=s.stop(), one_percent=s.T(R1) - T2, R_one_percent=R1)
    curve = []
    for R in list(np.geomspace(60, 2.0, 60)) + list(np.linspace(1.99, 1.4475, 60)):
        curve.append([R, s.T(R) - T2, s.C(R), s.pace(R)])
    for k in np.linspace(math.log10(s.d(1.4475)), -9, 40):
        R = late(s, 10**k)
        curve.append([R, s.T(R, 10**k) - T2, math.sqrt(CH + 10**k), s.pace(R) if 10**k > 3e-7 else None])
    out["far"]["curve"] = curve
    for R in (10, 4, 3, 2, 1.7, 1.5, 1.45):
        print("  R %6.2f  T %9.3f  C %.5f  pace inside %.5f" % (R, s.T(R) - T2, s.C(R), s.pace(R)))
    # second way for the pace: how fast the skin moves in far time
    chk = []
    for R in (6.0, 3.0, 2.0, 1.6, 1.46):
        h = 1e-4 * (R - s.stop())
        dT = (s.T(R - h) - s.T(R + h)) / (2 * h)
        chk.append([R, s.pace(R), 1 / (s.v(R) * dT)])
    print("  pace, two ways:", "  ".join("%.7f %.7f" % (a, b) for _, a, b in chk))
    out["far"]["pace two ways"] = chk

    # ------------------------------------------------ 3. whatever falls
    fam = []
    for sh in SHELLS:
        T2 = sh.T(2.0) if sh.R0 > 2 else None
        sign = -1 if sh.C(sh.stop() + 1e-3) < FULL else 1
        # the strength 40 m/c after the skin has passed the edge
        hit = brentq(lambda k: sh.T(late(sh, sign * 10**k), sign * 10**k) - T2 - 40, -13.5, -2)
        dC = sign * 10**hit / (2 * FULL)
        ks = np.linspace(-6, -11, 11)
        T = np.array([sh.T(late(sh, sign * 10**k), sign * 10**k) for k in ks])
        foldC = -1 / np.polyfit(T, ks * math.log(10), 1)[0]
        Rs = np.array([late(sh, sign * 10**k) - sh.stop() for k in ks])
        N = -np.gradient(Rs, T) / sh.v(sh.stop())
        foldN = -1 / np.polyfit(T[1:-1], np.log(N[1:-1]), 1)[0]
        fam.append(dict(name=sh.name, m0=sh.m0, edge=sh.C(2.0), stop=sh.stop(), W_stop=sh.W(sh.stop()), at40=dC / FULL, foldC=foldC, foldN=foldN, most=max(sh.C(R) for R in np.linspace(sh.stop(), 2.0, 200))))
        w = fam[-1]
        print("%-24s strength at the edge %.4f; 40 m/c later off the full one by %+.1e of it; skin stops at %.4f m; folds: strength %.4f, pace %.4f; %s"
              % (w["name"], w["edge"], w["at40"], w["stop"], w["foldC"], w["foldN"], "from above" if sign > 0 else "from below"))
    print("  fold by the formula 3 sqrt6/4 = %.4f; for ten suns %.1f microseconds" % (FOLD, FOLD * length(10) / c * 1e6))
    print("  the skin can stop between %.4f (light-fast) and %.4f (let go just outside the edge)" % (Shell("", 1e-9).stop(), Shell("", 2.0, 2.0001).stop()))
    out["family"] = fam

    # ------------------------------------------------ 4. a second shell on a hole that drains fully
    second = []
    for M1, name in ((1 / 1.1, "a tenth more"), (0.5, "as much again")):
        dM = 1 - M1
        C1 = FULL * M1**2
        m0 = dM                                                       # from rest far away: (M - M1)/m0 = 1

        def at(R):
            E1, E2 = 1 + m0 / (2 * R), 1 - m0 / (2 * R)
            f1 = 1 - 2 * M1 / R
            q = math.sqrt(E1 * E1 - f1)
            c1 = C1 / R**2
            W1 = math.sqrt(f1 + c1 * c1)
            p = (q * q - c1 * c1) / (q * W1 + E1 * c1)                # g v against the voxels
            g = math.sqrt(1 + p * p)
            return dict(C=C1 + R * m0 * p, W=g * E2 - p * q, q=q, E2=E2, p=p)
        Rs = brentq(lambda R: at(R)["C"] - FULL, 1.5 * M1 + 1e-9, 1.9)
        ray = lambda R: quad(lambda x: 1 / (at(x)["q"] * (at(x)["E2"] + at(x)["q"])), R, 2.0, **QUAD)[0]
        far_T = lambda R: ray(R) + way_out(R, at(R)["C"], at(R)["C"] ** 2 - CH, inward=at(R)["W"] < 0)
        T2 = far_T(2.0)
        sg = 1 if at(Rs + 1e-4)["C"] > FULL else -1
        tail = []
        for x in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
            R = Rs + x * (2 - Rs)
            tail.append([R, far_T(R) - T2, at(R)["C"]])
        fold = (tail[-1][1] - tail[-3][1]) / math.log((tail[-3][2] - FULL) / (tail[-1][2] - FULL))
        second.append(dict(name=name, M1=M1, before=C1, edge=at(2.0)["C"], after=FULL, ratio=FULL / C1, stop=Rs, tail=tail, fold=fold))
        print("a second shell with %s of the first mass: strength %.4f m^2 before (in the new m), %.4f as it passes the new edge, then %s to %.4f: %.4f times; its skin stops at %.4f; fold %.4f"
              % (name, C1, at(2.0)["C"], "down" if sg > 0 else "up", tail[-1][2], tail[-1][2] / C1, Rs, fold))
    out["second"] = second

    # ------------------------------------------------ 5. a voxel's own time from the edge to the end, and its last beat
    own = quad(lambda r: r * r / FULL, 1.5, 2)[0]
    last = {}
    for k, suns in SUNS.items():
        L = length(suns)
        # way along the voxel's line in the full drain: dr/dT = -W FULL/r^2, own time left (r^3 - 27/8)/(3 FULL)
        Wf = lambda x: x * math.sqrt(kap(1.5 + x)) / (1.5 + x) ** 2
        target = SPACING / L
        # T(x) = int_x^0.5 r^2 dx/(W FULL), in ln x
        T = lambda x: quad(lambda y: math.exp(y) * (1.5 + math.exp(y)) ** 2 / (Wf(math.exp(y)) * FULL), math.log(x), math.log(0.5), **QUAD)[0]
        t = T(target * FULL / 2.25)                                   # own time left is 2.25 x/FULL close to the end
        last[k] = dict(own_s=own * L / c, last_beat_s=t * L / c, folds=t / FOLD)
        print("%-20s a voxel's own clock from the edge to the end: %.4g s; under one beat left after %.4g s of ours" % (k, own * L / c, t * L / c))
    out["own"] = dict(own=own, rows=last)

    # ------------------------------------------------ 6. where the voxels right behind the skin end (*added after the lines were fixed*: the picture showed them)
    ends = {}
    for sh in SHELLS + [Shell("as fast as light", 1e-6)]:
        ends[sh.name] = [[r0, end(sh, r0)] for r0 in (2.0, 2.5, 3.0, 4.0, 5.0) if r0 < sh.R0]
        print("%-24s skin stops at %.4f; voxels that stood at %s end at 3/2 %s" % (sh.name, sh.stop(), ", ".join("%g" % r for r, _ in ends[sh.name]), ", ".join("%+.2g" % x for _, x in ends[sh.name])))
    # second way: follow the voxel along the nows to 60 m/c after the edge; and its own time from the edge on, the sum of r^2 dr/C
    s = Shell("from rest far away", 1.0)
    second_way = []
    for r0 in (2.0, 3.0, 4.0):
        ks = np.concatenate([np.linspace(math.log10(s.d(r0)), 0, 60)[:-1], np.linspace(0, -14, 400)])
        path = [(where(s, r0, late(s, 10**k), 10**k), math.sqrt(CH + 10**k)) for k in ks]
        t = sum((a[0] ** 3 - b[0] ** 3) / 3 / ((a[1] + b[1]) / 2) for a, b in zip(path[:-1], path[1:]) if a[0] <= 2.0 + 1e-9)
        cross = next((a for a, b in zip(path[:-1], path[1:]) if a[0] > 2.0 >= b[0]), None)
        if cross:                                                     # the step that straddles the edge
            b = path[path.index(cross) + 1]
            t += (8 - b[0] ** 3) / 3 / ((cross[1] + b[1]) / 2)
        second_way.append([r0, path[-1][0] - 1.5, end(s, r0), t])
        print("  from far away, a voxel that stood at %g: followed to %+.4g of 3/2, by the end formula %+.4g; its own clock from the edge on runs %.3f m/c" % (r0, path[-1][0] - 1.5, end(s, r0), t))
    out["ends"] = dict(rows=ends, second=second_way)
    save("shell.json", out)


if __name__ == "__main__":
    main()
