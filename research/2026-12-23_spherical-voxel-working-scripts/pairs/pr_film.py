"""Making a pair on the four-port film: the electron's wave and light's own pattern from fm_tests.py, second order in the lights, against the textbook.
Lengths inside are the formula's own units; every output is in voxel radii and surface speed. Light's speed is set to 2/3 of the surface speed at long waves.
Usage: pr_film.py rest|line|charge|lone|lift <share inside> <grid> [more]
       pr_film.py chance <share inside> <grid> <rest energies each, as seen where the pair's motions cancel> <geometry> [directions by slope, by turn]
Geometries: head_100, head_110, head_111, uneven_100 (energies two to one), side_100 (at a right angle)."""
import warnings; warnings.filterwarnings("ignore")
import sys, os, json, math, itertools, numpy as np, scipy.linalg as la
from scipy.sparse.linalg import splu
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "film"))
from fm_tests import Film, currents, cut, head, SG
C = 2 / 3; I2, I4 = np.eye(2), np.eye(4); TX = np.array([[0, 1], [1, 0.]]); TZ = np.diag([1., -1.]); AL = [np.kron(TX, x) for x in SG]; BE = np.kron(TZ, I2)
AXES = {"100": (1, 0, 0), "110": (1, 1, 0), "111": (1, 1, 1)}
unit = lambda d: np.array(d, float) / np.linalg.norm(d)
def frame(d): t = np.cross(d, [0, 0, 1.] if abs(d[2]) < .9 else [1., 0, 0]); t /= np.linalg.norm(t); return t, np.cross(d, t)
class Board:
    """The film with light on it."""
    def __init__(b, share, n, want=16, near=27):
        b.s = Film("four", float(share), n); b.n, b.want, b.near = n, want, near; b.R = b.s.R; f = b.s.f; b.pred = math.sqrt(1.5 * b.s.V / b.s.area / b.R); b.m = float(la.svdvals(b.states(np.zeros(3))[0])[-2:].mean()); b.unit = b.still(); b.keep = {}
    def states(b, k):
        """Waves with wave number k: the rate between outward and inward ones, and both sets as spins at the points."""
        e, U, g, W, M = b.s.waves(np.asarray(k, float), b.want + 8); c = min(cut(e, b.want), cut(g, b.want)); return M[:c, :c], U[:, :, :c], W[:, :, :c]
    def own(b, k):
        """Rates (up from the least) and waves: those above the middle, then their partners below it."""
        k = np.asarray(k, float); key = tuple(np.round(k, 9))
        if key not in b.keep:
            if len(b.keep) > 40: b.keep.clear()
            M, U, W = b.states(k); a, r, h = la.svd(M); o = np.argsort(r); r = r[o]; u, w = U @ h.conj().T[:, o], W @ a[:, o]; b.keep[key] = (r, (u + w) / math.sqrt(2), (u - w) / math.sqrt(2))
        return b.keep[key]
    def rate(b, k): return float(b.own(k)[0][:2].mean())
    def join(b, kf, Pf, ki, Pi, a):
        """Light's part between two sets of waves: the spin along the outward direction crossed with light's pattern, over the surface."""
        f = b.s.f; sh = b.s.S @ b.s.A; pf, pi = np.exp(-1j * sh @ kf), np.exp(1j * sh @ ki); V = np.einsum("ti,iab->tab", np.cross(f.nt, a), SG) * f.A[:, None, None] / 3; out = 0
        for c in range(3): out = out + np.einsum("taf,tag->fg", (Pf[f.T[:, c]].conj() * pf[:, c][:, None, None]), np.einsum("tab,tbg->tag", V, Pi[f.T[:, c]] * pi[:, c][:, None, None]), optimize=True)
        return out
    def push(b, k, d):
        """An even push along d on the surface with its piling-up part taken away."""
        f = b.s.f; k = np.asarray(k, float); xc = f.X.mean(1); t = np.exp(1j * xc @ k)[:, None] * (d - f.nt * (f.nt @ d)[:, None]); ph = np.exp(1j * (b.s.S @ b.s.A) @ k); r = np.zeros(len(b.s.x), complex)
        for c in range(3): np.add.at(r, f.T[:, c], ph[:, c].conj() * np.einsum("ti,ti,t->t", f.g[c], t, f.A))
        phi = splu(b.s.flat(k)).solve(r)
        for c in range(3): t = t - f.g[c] * (ph[:, c] * phi[f.T[:, c]])[:, None]
        return t
    def still(b):
        """What a slowly varying field of one unit stores on the sheet, averaged over three directions of the field: this is the static field's own measure, and it sets the charge."""
        return float(np.mean([np.einsum("ti,ti,t->", (t := b.push(1e-4 * np.roll(e, 1), e)).conj(), t, b.s.f.A).real for e in np.eye(3)]))
    def coulomb(b, kr=.05):
        """The same measure from the far field of a charge spread evenly, along three directions."""
        f = b.s.f; out = []
        for d in AXES.values(): k = kr / b.R * unit(d); r = np.exp(1j * b.s.x @ k); out.append(float(b.s.area ** 2 / ((r.conj() * f.mass * splu(b.s.flat(k)).solve(f.mass * r)).sum().real * k @ k)))
        return out
    def lamp(b, q, nr=14):
        """Light's two lowest waves: rates with the long-wave speed set to 2/3, and the patterns on the surface that carry one unit of field by the static measure, turned so that their mean fields lie along the two directions of frame()."""
        s = b.s; q = np.asarray(q, float); J, xc = currents(s, q, b.near); nb = J.shape[2]; g = np.array(list(itertools.product(range(-nr, nr + 1), repeat=3))) @ s.B + q; l = np.linalg.norm(g, axis=1); rim = nr * 2 * math.pi / np.linalg.norm(s.A, axis=1).max(); part = []; E = 0; prev = 0; JJ = J.reshape(len(xc), -1)
        for cap in (rim / 2, rim):
            Q = g[(l < cap) & (l >= prev)]
            for z in np.array_split(Q, max(1, len(Q) // 400)): h = ((np.exp(-1j * z @ xc.T) * s.f.A) @ JJ).reshape(len(z) * 3, nb) / np.repeat(np.linalg.norm(z, axis=1), 3)[:, None]; E = E + h.conj().T @ h / s.V
            prev = cap; part.append(E.copy())
        e, v = la.eigh(2 * part[1] - part[0]); w = 1 / np.sqrt(e[::-1][:2]) / math.sqrt(b.R) / b.pred * C; P = np.array([np.einsum("tib,b->ti", J, v[:, -1 - i]) for i in (0, 1)]) * math.sqrt(b.unit)
        mean = np.einsum("t,pti,t->pi", np.exp(-1j * xc @ q), P, s.f.A) @ np.array(frame(unit(q))).T; x, _, y = la.svd(mean); return w, np.einsum("ap,pti->ati", (x @ y).conj().T, P)
def second(b, ki, kf, q1, w1, A1, q2, w2, A2, Ei):
    """Second order in the two lights: from the two filled waves at ki to the two empty ones at kf, for every pair of patterns."""
    f = b.own(kf)[1][:, :, :2]; i = b.own(ki)[2][:, :, :2]; T = np.zeros((len(A1), len(A2), 2, 2), complex)
    for qa, wa, Aa, Ab, sw in ((q1, w1, A1, A2, 0), (q2, w2, A2, A1, 1)):
        k = ki + qa; r, up, dn = b.own(k); X = np.concatenate([up, dn], 2); G = 1 / (Ei + wa - np.r_[r, -r]); L = [b.join(k, X, ki, i, a) for a in Aa]; H = [b.join(kf, f, k, X, a) for a in Ab]
        for x in range(len(Aa)):
            for y in range(len(Ab)): T[(x, y) if not sw else (y, x)] += (H[y] * G) @ L[x]
    return T
def dirac(m, ki, kf, q1, w1, q2, w2, E1, E2):
    """The same by the textbook's four-part wave, in the same units."""
    H = lambda k: C * sum(k[j] * AL[j] for j in range(3)) + m * BE; V = lambda e: C * sum(e[j] * AL[j] for j in range(3)); ei, vi = la.eigh(H(ki)); ef, vf = la.eigh(H(kf)); i, f = vi[:, :2], vf[:, 2:]; T = np.zeros((len(E1), len(E2), 2, 2), complex)
    for x, e1 in enumerate(E1):
        for y, e2 in enumerate(E2): T[x, y] = f.conj().T @ (V(e2) @ la.solve((ei[0] + w1) * I4 - H(ki + q1), V(e1) @ i) + V(e1) @ la.solve((ei[0] + w2) * I4 - H(ki + q2), V(e2) @ i))
    return T
def meet(m, x, geometry):
    """Two lights (wave numbers, by the textbook) that bring x rest energies each as seen where the pair's motions cancel, and the axis for the directions of the pair."""
    kind, ax = geometry.split("_"); d = unit(AXES[ax]); q = x * m / C
    if kind == "head": return q * d, -q * d, d
    if kind == "uneven": return math.sqrt(2) * q * d, -q / math.sqrt(2) * d, d
    t, _ = frame(d); u = unit(t + d); v = unit(t - d); q = q * math.sqrt(2); return q * u, q * v, unit(u + v)
def nodes(axis, nc, nf, turn=0.):
    """Directions over half a sphere round an axis with their weights; the other half is the same with electron and positron traded."""
    c, w = np.polynomial.legendre.leggauss(nc); c, w = (c + 1) / 2, w / 2; t, s = frame(axis); return [(z * axis + math.sqrt(1 - z * z) * (math.cos(f) * t + math.sin(f) * s), a / nf) for z, a in zip(c, w) for f in 2 * math.pi * (np.arange(nf) + .5) / nf + turn]
def out(E, K, F, u, r0):
    """How far from the middle K/2 the electron's wave number lies along u, and how fast the pair's rate rises there (from three points)."""
    g = lambda r: E(K / 2 + r * u) + (E(K / 2 - r * u) if K @ K > 0 else E(-r * u)) - F; a, b = r0, r0 * 1.02; ga, gb = g(a), g(b); c = b - gb * (b - a) / (gb - ga)
    if abs(c - r0) < 2e-4 * r0: c = r0 * .99
    for _ in range(3):
        gc = g(c); s = (gc - gb) / (c - b) + (gc - ga) / (c - a) - (gb - ga) / (b - a); step = gc / s
        if abs(step) < 1e-5 * r0: break
        c = c - step
    return c, s
def textbook(m, F, K, q1, q2, w1, w2, u):
    E = lambda k: math.sqrt(m * m + C * C * k @ k); a = C * C * (u @ K) ** 2 / F ** 2; r = math.sqrt((F * F / 4 - m * m - C * C * K @ K / 4) / C ** 2 / (1 - a)); s = C * C * ((K / 2 + r * u) @ u / E(K / 2 + r * u) - (K / 2 - r * u) @ u / E(K / 2 - r * u)); T = dirac(m, r * u - K / 2, K / 2 + r * u, q1, w1, q2, w2, frame(unit(q1)), frame(unit(q2))); return r, r * r / abs(s), (abs(T) ** 2).sum((2, 3))
def breit_wheeler(x):
    """The textbook's chance in units of the classical radius squared, x rest energies each, head on."""
    v = math.sqrt(1 - 1 / x ** 2); return math.pi / 2 * (1 - v * v) * ((3 - v ** 4) * math.log((1 + v) / (1 - v)) - 2 * v * (2 - v * v))
def chance(share, n, x, geometry="head_100", nc=2, nf=4, want=16):
    """The chance of a pair on the film over the textbook's, by polarizations, from the same rates of the two lights."""
    b = Board(share, n, want); m = b.m; q1, q2, axis = meet(m, x, geometry); (wa, A1), (wb, A2) = b.lamp(q1), b.lamp(q2); w1, w2 = wa.mean(), wb.mean(); F, K = w1 + w2, q1 + q2; Q1, Q2 = w1 / C * unit(q1), w2 / C * unit(q2); KD = Q1 + Q2; film = np.zeros((2, 2)); book = np.zeros((2, 2)); rows = []
    for u, w in nodes(axis, nc, nf):
        rD, dD, sD = textbook(m, F, KD, Q1, Q2, w1, w2, u); r, s = out(b.rate, K, F, u, rD); ki, kf = r * u - K / 2, K / 2 + r * u; T = (abs(second(b, ki, kf, q1, w1, A1, q2, w2, A2, -b.rate(ki))) ** 2).sum((2, 3)); film += w * T * r * r / abs(s); book += w * sD * dD; rows.append([float((u @ axis)), float(T.sum() / sD.sum()), float(r * r / abs(s) / dD)])
    flux = 1 - unit(q1) @ unit(q2); absolute = (2 * math.pi / (C * flux)) * (16 * math.pi ** 2 * C ** 2 / (4 * w1 * w2)) * book.sum() / 4 * 4 * math.pi / (2 * math.pi) ** 3 / (C / m) ** 2; S = F * F - C * C * KD @ KD
    return dict(head(b.s, "four", n), rest=m * b.R, **{"rest energies each": x, "geometry": geometry, "light's rates over the long-wave law": [(wa / (C * np.linalg.norm(q1))).tolist(), (wb / (C * np.linalg.norm(q2))).tolist()], "x seen": math.sqrt(S) / 2 / m, "film over textbook": float(film.sum() / book.sum()), "same over crossed, film": float(np.trace(film) / (film.sum() - np.trace(film))), "same over crossed, textbook": float(np.trace(book) / (book.sum() - np.trace(book))), "textbook by this script, in classical radii squared": float(absolute), "textbook's formula": breit_wheeler(math.sqrt(S) / 2 / m), "by direction (cosine, push, room)": rows, "waves": want})
def rest(share, n):
    b = Board(share, n); r, up, dn = b.own(np.zeros(3)); f = b.s.f; ar = math.sqrt(f.mass.sum()); even = np.repeat(I2[None], f.n, 0) / ar; turned = np.einsum("ti,iab->tab", f.D, SG) / ar; part = lambda P, c: (abs(np.einsum("tab,taw,t->bw", c.conj(), P[:, :, :2], f.mass)) ** 2).sum(0).tolist(); return dict(head(b.s, "four", n), rest=b.m * b.R, rates=(r[:4] * b.R).tolist(), **{"just above, share with one spin everywhere": part(up, even), "just above, share turned": part(up, turned), "just below, share turned": part(dn, turned), "just below, share with one spin everywhere": part(dn, even)})
def line(share, n):
    b = Board(share, n); return dict(head(b.s, "four", n), rest=b.m * b.R, rows=[[a, x, float(b.rate(math.sqrt(x * x - 1) * b.m / C * unit(d)) / b.m / x)] for a, d in AXES.items() for x in (1.1, 1.5, 2., 2.5, 3.)])
def charge(share, n):
    """One charge or two: the store of an even field, which sets how hard light pushes, against the store seen in the far field of a charge, which sets the pull. Both over the sheet's area."""
    b = Board(share, n); return dict(head(b.s, "four", n), **{"even field's store": b.unit / b.s.area, "far field's store, three directions": [x / b.s.area for x in b.coulomb()]})
def lone(share, n, near=27):
    """How far each wave falls behind its long-wave speed: rate over 2/3 of the wave number."""
    b = Board(share, n, near=near); return dict(head(b.s, "four", n), rest=b.m * b.R, rows=[[a, kr, float(b.rate(kr / b.R * unit(d)) * b.R / (C * kr)), *(b.lamp(kr / b.R * unit(d))[0] * b.R / (C * kr)).tolist()] for a, d in AXES.items() for kr in (.1, .2, .3, .4, .5, .6)])
def lift(share, n, want=16):
    """Two equal crossed lights head on at the rest rate: how far they move the pair's line, and how strongly they tie its two levels, per square of their strength and in rest rates."""
    b = Board(share, n, want); m = b.m; res = []
    for a in AXES.values():
        d = unit(a); q = m / C * d; (w1, A1), (w2, A2) = b.lamp(q), b.lamp(-q); w = float(np.r_[w1, w2].mean()); up, dn = b.own(np.zeros(3))[1][:, :, :2], b.own(np.zeros(3))[2][:, :, :2]; g = (m / C / 2) ** 2; shift = []
        for P, E in ((up, m), (dn, -m)):
            tot = 0
            for q_, A in ((q, A1[0]), (-q, A2[1])):
                for k, a_, w_ in ((q_, A, w), (-q_, A.conj(), -w)): r, u_, v_ = b.own(k); X = np.concatenate([u_, v_], 2); L = b.join(k, X, np.zeros(3), P, a_); tot = tot + (L.conj().T * (1 / (E + w_ - np.r_[r, -r]))) @ L
            shift.append(np.trace(tot).real / 2 * g)
        T = second(b, np.zeros(3), np.zeros(3), q, w, A1[:1], -q, w, A2[1:], -m)[0, 0]; res.append([float((shift[0] - shift[1]) / m), *(la.svdvals(T) * g / m * 4).tolist(), float(shift[0] / m), float(shift[1] / m)])
    return dict(head(b.s, "four", n), rest=m * b.R, **{"by axis: line moved over a squared; tie over a quarter of a squared, twice; upper; lower": res})
if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[(float(x) if "." in x else int(x)) if x.lstrip("-")[0].isdigit() else x for x in a[1:]]); json.dump(r, open("film_" + "_".join(a) + ".json", "w"), indent=1); print("_".join(a), json.dumps({k: v for k, v in r.items() if k not in ("net", "points", "bend", "whole bend over 2 pi", "last step of the search", "area over space, times radius")}))
