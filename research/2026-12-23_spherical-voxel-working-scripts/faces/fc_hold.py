"""Can the boundary's own thickness hold the net straight, in place of links? Line Q552.

The next order of stiffness is k2 / 2 times the square of K, the product of the two bends, summed over the boundary. If the stiffness kappa
sits half and half in two faces a distance d either side of the middle, k2 = 4 kappa d^2.

exact   the sum of K^2 over a voxel's boundary, on the films without bend that belong to a net stretched along a cube's edge or along a
        port, at the same volume, from the formula of Weierstrass. The outward directions of such a film cover the sphere twice, with
        branch points at the noughts of a polynomial p; the film's surface over a piece of the sphere goes as one over |K|, and
        |K| = 4 |p| / (1 + |z|^2)^4. The way between two branch points is half a step of the net.
gives   the film is free to give way. To the next order in k2 it moves by u = -(k2/kappa) L^-2 g, with g the push that K^2 puts on it and L
        as in fc_bend.py, and the energy falls by half of k2^2 / kappa times the sum of (L^-1 g)^2. Worked on coverings, for strains of
        nought and a few per cent.
thick   on the four-port film a search for the shape of least energy with both stiffnesses in place, as a check of "gives".
leans   what is left of an even bend when the thickness, or a wall stiff in its own plane, resists it.
together   puts both into the speed of the net's slowest long wave and finds the d that is needed.

A wave of the net drags along what moves outward: a third of the boundary's mass, 7.683 sigma R^2 / 3 for each voxel. Stretched by e along a line
at the same volume a cubic net stores 3/2 c e^2 for each piece of space, with c the stiffness against shear that goes with the line.

Usage: fc_hold.py exact | gives <grid> <edge or port> | thick <grid> <edge or port> <k2 in per cent of kappa R^2> ... | leans <grid> | together
Lengths in voxel radii, energies for each voxel in kappa. Each run writes <arguments>.json in the current folder."""
import copy, glob, json, math, os, sys

import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "still"), os.path.join(HERE, "..", "tremble")]
from st_strain import stretch                               # noqa: E402
from tm_shake import balanced_right                         # noqa: E402
from tm_film import Bent, Surface                           # noqa: E402

LINES = {"edge": (1, 0, 0), "port": (1, 1, 1)}
STRAINS = (0, 1, -1, 2, -2)


class Family:
    """Films without bend with branch points at the noughts of p(z) = z^8 + m z^4 + 1 (net stretched along a cube's edge) or
    z (z^6 + m z^3 - 1) (stretched along a port); "part" is 1 for the real part of the integral and 1j for the imaginary one."""

    def __init__(self, kind, fine=600):
        self.kind = kind
        t, self.w = np.polynomial.chebyshev.chebgauss(6000); self.t = t
        c, wc = np.polynomial.legendre.leggauss(fine); turn = np.exp(1j * (np.arange(2 * fine) + .5) * math.pi / fine)
        r = np.sqrt((1 + c) / (1 - c))[:, None]; self.z = r * turn; self.over = (1 + r ** 2) ** 4; self.area = wc[:, None] * math.pi / fine

    def p(self, z, m):
        return z ** 8 + m * z ** 4 + 1 if self.kind == "edge" else z * (z ** 6 + m * z ** 3 - 1)

    def way(self, path, slope, m):
        """The integral of (1 - z^2, i (1 + z^2), 2 z) / root of p along a path between two branch points, path(-1) and path(1)."""
        z, d = path(self.t), slope(self.t); v = np.sqrt(self.p(z, m) / (1 - self.t ** 2) + 0j); order = np.argsort(self.t); flip = np.ones(len(z))
        for a, b in zip(order[:-1], order[1:]):                              # keep the root on one sheet
            flip[b] = flip[a] if (v[b] * np.conj(v[a])).real > 0 else -flip[a]
        return np.array([(self.w * g(z) * d / (v * flip)).sum() for g in (lambda z: 1 - z * z, lambda z: 1j * (1 + z * z), lambda z: 2 * z)])

    def steps(self, m):
        """Half steps of the net: how far they reach along the line of the stretch and across it."""
        if self.kind == "edge":
            r = ((m - math.sqrt(m * m - 4)) / 2) ** .25; q = 1j * math.pi / 4
            x = self.way(lambda t: r * np.exp(q * t), lambda t: r * np.exp(q * t) * q, m).imag
            return abs(x[2]), abs(x[0])
        r = ((m + math.sqrt(m * m + 4)) / 2) ** (-1 / 3)                      # the nought next to z = 0, on the real line
        x = self.way(lambda t: r * (1 + t) / 2, lambda t: r / 2 + 0 * t, m)
        x = x.real if abs(x.real).sum() > abs(x.imag).sum() else x.imag
        return abs(x[2]), math.hypot(x[0], x[1])

    def points(self, m):
        """The branch points, each with the size of p's slope there."""
        if self.kind == "edge":
            return [(q, abs(8 * q ** 7 + 4 * m * q ** 3)) for q in np.roots([1, 0, 0, 0, m, 0, 0, 0, 1])]
        return [(q, abs(7 * q ** 6 + 4 * m * q ** 3 - 1)) for q in np.roots([1, 0, 0, m, 0, 0, -1, 0])] + [(None, 1.)]

    def sums(self, m):
        """Surface and sum of K^2 for each voxel, both sheets, two voxels to a repeat, and R."""
        P = abs(self.p(self.z, m)); up, across = self.steps(m)
        cell = 16 * across ** 2 * up if self.kind == "edge" else 8 * abs(np.linalg.det([[across * math.cos(a), across * math.sin(a), up] for a in (0, 2 * math.pi / 3, 4 * math.pi / 3)]))
        R = (cell / 16) ** (1 / 3)
        rest, whole = self.over / 4 / P, 0.                                 # next to a branch point the surface goes as one over the distance
        for q, steep in self.points(m):                                     # q is the point, steep the slope of p there; None is z without end
            far = 2 / np.sqrt(1 + abs(self.z) ** 2) if q is None else 2 * abs(self.z - q) / np.sqrt((1 + abs(self.z) ** 2) * (1 + abs(q) ** 2))
            much = 1 / 2 / steep if q is None else (1 + abs(q) ** 2) ** 3 / 2 / steep
            rest = rest - much / far; whole += 4 * math.pi * much
        surface = (rest * self.area).sum() + whole; square = (4 * P / self.over * self.area).sum()
        return {"up over across": up / across, "surface": surface / R ** 2, "sum of K^2": square * R ** 2}


def exact():
    out = {}
    for kind, level, start in (("edge", 14., (10.5, 18.)), ("port", -7 * math.sqrt(2) / 4, (-6., -1.))):
        f = Family(kind); base = f.sums(level); row = {"level": base, "strains": {}}
        for e in (.01, -.01, .02, -.02, .04, -.04):
            m = brentq(lambda m: (lambda s: s[0] / s[1])(f.steps(m)) / base["up over across"] - (1 + e) / (1 - e / 2), *start, xtol=1e-13)
            row["strains"][str(e)] = dict(f.sums(m), m=m)
        second = lambda key, e: (row["strains"][str(e)][key] + row["strains"][str(-e)][key] - 2 * base[key]) / e ** 2 / base[key]
        for key in ("sum of K^2", "surface"):
            a, b = second(key, .01), second(key, .02)
            row["second change of the %s, over itself" % key] = [a, b, second(key, .04), (4 * a - b) / 3]
        out[kind] = row
    return out


def pushes(s):
    """The film s without bend: the sum of K^2, the push g that K^2 puts on it, summed over each point's surface, and what it takes to
    work with L there."""
    f = s.f; b = Bent(s, np.zeros(f.n)); K = b.K
    slope = np.einsum("ta,ati->ti", K[f.T], f.g); turned = np.einsum("tij,tj->ti", b.h, slope)
    g = np.zeros(f.n)
    for a in range(3):
        np.add.at(g, f.T[:, a], -f.A * np.einsum("ti,ti->t", f.g[a], turned))
    slide = sp.csc_matrix(f.D * f.mass[:, None]); own = s.flat(np.zeros(3)).real + sp.diags(2 * f.bend)
    held = splu(sp.bmat([[own, slide], [slide.T, None]], format="csc"))
    return K, g, lambda q: held.solve(np.r_[q, np.zeros(3)])[:f.n]


def gives(grid, line):
    s = balanced_right(grid); s.newton(True); s.f = Surface(s.normals(), s.T, s.X(), None, None); out = {"grid": grid, "line": line, "points": int(s.f.n), "rows": {}}
    for e in STRAINS:
        t = stretch(s, LINES[line], e / 100)[0] if e else s
        K, g, solve = pushes(t); w = solve(g); u = solve(w * t.f.mass); m = t.f.mass
        out["rows"][str(e)] = {"sum of K^2": float(K ** 2 @ m) / 2 * s.R ** 2, "sum of (g over L)^2": float(w ** 2 @ m) / 2 * s.R ** 4,
                               "largest move for k2 of one": float(abs(u).max() * s.R), "root mean square": float(np.sqrt(u ** 2 @ m / m.sum()) * s.R)}
    return out


def search(s, k2, rounds=80, kept=8, lean=0.):
    """The film of least energy with both stiffnesses, kappa = 1, starting from the film s without bend. Each round moves the film by
    L^-2 of what still pushes, which would be right with kappa alone; the last few rounds together tell how far to go (Anderson's way of
    speeding up such a search). A lean pushes evenly for a bend of M = lean / R, as the trembling does."""
    t = copy.copy(s); f = t.f; want = k2 * s.R ** 2; flat = lambda t: t.flat(np.zeros(3)).real
    slide = sp.csc_matrix(f.D * f.mass[:, None])
    held = splu(sp.bmat([[flat(t) + sp.diags(2 * f.bend), slide], [slide.T, None]], format="csc")); solve = lambda q: held.solve(np.r_[q, np.zeros(3)])[:len(q)]
    skew = 2 * f.H / f.mass                                                    # a covering's own small bend, taken out throughout
    way, start, height, energies, past = f.D.copy(), t.x.copy(), np.zeros(f.n), [], []
    for n in range(rounds):
        t.x = start + height[:, None] * way; t.f = f = Surface(t.normals(), t.T, t.X(), None, None)
        M = 2 * f.H / f.mass - skew; b = Bent(t, M); K = b.K
        slope = np.einsum("ta,ati->ti", K[f.T], f.g); level = np.eye(3) - f.nt[:, :, None] * f.nt[:, None, :]
        turned = np.einsum("tij,tj->ti", M[f.T].mean(1)[:, None, None] * level - b.h, slope); q = np.zeros(f.n)
        for a in range(3):
            np.add.at(q, f.T[:, a], f.A * np.einsum("ti,ti->t", f.g[a], turned))
        push = flat(t) @ M - ((M * M - 2 * K) * M - M ** 3 / 2) * f.mass + want * (q - K ** 2 * M / 2 * f.mass) - lean / s.R * 2 * f.bend
        step = -solve(solve(push) * f.mass); energies.append(float((M ** 2 @ f.mass + want * K ** 2 @ f.mass) / 4))
        past = (past + [(height.copy(), step)])[-kept:]
        if abs(step).max() < 1e-8 * s.R:
            break
        height = height + step / (1 + 5 * k2)
        if len(past) > 1:
            dx, ds = (np.array([past[i + 1][z] - past[i][z] for i in range(len(past) - 1)]).T for z in (0, 1))
            height = past[-1][0] + step - (dx + ds) @ np.linalg.lstsq(ds, step, rcond=1e-10)[0]
    return {"energy": energies[-1], "energy if the film stays": energies[0], "rounds": n + 1, "last step": float(abs(step).max() / s.R), "largest move": float(abs(height).max() / s.R),
            "largest M": float(abs(M).max() * s.R), "average M": float(M @ f.mass / f.mass.sum() * s.R)}


def leans(grid):
    """What is left of the average bend when the trembling pushes evenly for it: with the faces' thickness in place, and in a wall that is
    stiff in its own plane as well (shear stiffness kappa / R^2, sideways moves not allowed, which overstates the loss)."""
    s = balanced_right(grid); s.newton(True); s.f = f = Surface(s.normals(), s.T, s.X(), None, None); out = {"grid": grid, "points": int(f.n), "thickness": {}, "stiff in its plane": {}}
    size = .001
    for k2 in (0, 5, 10, 15, 20):
        a, b = (search(s, k2 / 100, lean=z * size)["average M"] for z in (1, -1)); out["thickness"][str(k2 / 100)] = (a - b) / 2 / size
    L = s.flat(np.zeros(3)).real + sp.diags(2 * f.bend); slide = sp.csc_matrix(f.D * f.mass[:, None])
    for mu in (0., .25, .5, 1., 2.):
        Q = L @ sp.diags(1 / f.mass) @ L + sp.diags(-4 * mu / s.R ** 2 * f.bend); Q = sp.csc_matrix(Q)
        u = splu(sp.bmat([[Q, slide], [slide.T, None]], format="csc")).solve(np.r_[2 * f.bend, np.zeros(3)])[:f.n]
        out["stiff in its plane"][str(mu)] = float((L @ u).sum() / f.mass.sum())
    return out


def thick(grid, line, *k2s):
    """The film of least energy on the net stretched along a line, for several k2 (in per cent of kappa R^2)."""
    s = balanced_right(grid); s.newton(True); s.f = Surface(s.normals(), s.T, s.X(), None, None); out = {"grid": grid, "line": line, "points": int(s.f.n), "rows": {}}
    for e in STRAINS:
        t = stretch(s, LINES[line], e / 100)[0] if e else s
        for k2 in k2s:
            out["rows"].setdefault(str(k2), {})[str(e)] = search(t, k2 / 100)
    return out


def together():
    x = json.load(open("exact.json")); out = {}
    dragged = x["edge"]["level"]["surface"] / 3
    for line in LINES:
        own = x[line]["level"]["sum of K^2"] * x[line]["second change of the sum of K^2, over itself"][-1]
        for name in sorted(glob.glob("gives_*_%s.json" % line)):
            r = json.load(open(name))["rows"]; q = lambda key, e: (r[str(e)][key] + r[str(-e)][key] - 2 * r["0"][key]) / (e / 100) ** 2
            soft = [q("sum of (g over L)^2", e) for e in (1, 2)]; soft = (4 * soft[0] - soft[1]) / 3
            hold = lambda k2: (k2 * own - k2 ** 2 * soft) / 2 / 3                                # c for each voxel, over kappa
            plain = dragged * 6 / own
            top = own / 2 / soft if soft > 0 else 1.
            out[name[6:-5]] = {"second change of the sum of K^2, exact and on the covering": [own, (4 * q("sum of K^2", 1) - q("sum of K^2", 2)) / 3], "second change of the sum of (g over L)^2": soft,
                               "k2 needed, film kept, over kappa R^2": plain, "faces off the middle by": math.sqrt(plain / 4)}
            if hold(top) < dragged:
                out[name[6:-5]]["film free to give way"] = "never holds to this order; see the search (thick)"; continue
            k2 = brentq(lambda k: hold(k) - dragged, 0, top)
            out[name[6:-5]].update({"k2 needed, film free to give way": k2, "faces then off by": math.sqrt(k2 / 4), "share taken off the hold there": 1 - hold(k2) / (k2 * own / 6),
                                    "move of the film there, largest and root mean square": [k2 * r["0"][z] for z in ("largest move for k2 of one", "root mean square")]})
    return out


if __name__ == "__main__":
    a = [x if x.isalpha() else int(x) for x in sys.argv[1:]]
    result = {"exact": exact, "gives": gives, "thick": thick, "leans": leans, "together": together}[a[0]](*a[1:])
    json.dump(result, open("_".join(sys.argv[1:]).replace("together", "hold_together") + ".json", "w"), indent=1)
    print(json.dumps(result, indent=1))
