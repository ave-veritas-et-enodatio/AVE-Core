"""The strand of sections 9DI and 9DJ without a hand put in, on the net with three ports. Lines Q594 and Q595, and what was only to be reported.

A strand is a stack of sheets. Each voxel has on each sheet a store M and hops of size one through its ports, -(TZ - i TX s.e) for a port along e.
From sheet to sheet the wave makes c times the same hops and a step w TZ TX, the strand's hand. TZ and TX act on two inside states, s is the spin.

stack    Q594: an endless stack of like sheets on three ports, without the hand, and without it but with the spin turned at each contact.
paper    Q595, and how much slower the wave has to go across the layer than along the net.
forms    added after, a look ahead on FOUR ports: voxel and gap as the left-wound and the right-wound form of one stuff.
Writes <task>.json into out/."""
import itertools, json, math, os, sys, time

import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "layer"), os.path.join(HERE, "..", "coat"), os.path.join(HERE, "..", "partner")]
from coat_tests import E4, SG                                # noqa: E402
from la_three import Three                                   # noqa: E402

I2, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)
TURN = math.degrees(math.acos(1 / 3))                        # from one three-port voxel to the next
SHARE = 5.1099895e-4 / 174.1


def hop(e, turn=0.):
    """One hop through a port along e; `turn` is the angle in degrees by which the spin turns about e on the way."""
    a = math.radians(turn) / 2
    se = np.tensordot(e, SG, 1)
    return -(np.kron(Z, I2) - 1j * np.kron(X, se)) @ np.kron(I2, math.cos(a) * I2 + 1j * math.sin(a) * se)


class Stack:
    def __init__(self, turn=0.):
        self.net = Three(1)
        self.links = [(i, j, e, hop(e, turn)) for i, j, e in self.net.links]
        assert all(any(a == j and b == i and np.allclose(f, -e) and np.allclose(g, h.conj().T) for a, b, f, g in self.links) for i, j, e, h in self.links)

    def at(self, k, p, M, c=.1, w=0.):
        """All levels of the endless stack, for a wave number k along the net and p from sheet to sheet."""
        H = np.kron(np.eye(4), M * np.kron(Z, I2) - 2 * w * math.sin(p) * np.kron(Y, I2)).astype(complex)
        for i, j, e, h in self.links:
            H[4 * i:4 * i + 4, 4 * j:4 * j + 4] += np.exp(1j * k @ e) * (1 + 2 * c * math.cos(p)) * h
        return np.linalg.eigvalsh(H)

    def cut(self, k, M, n=12, c=.1, w=0.):
        """The smallest level of n sheets with open ends."""
        h = np.zeros((16, 16), complex)
        for i, j, e, g in self.links:
            h[4 * i:4 * i + 4, 4 * j:4 * j + 4] += np.exp(1j * np.asarray(k) @ e) * g
        up = np.eye(n, k=1)
        T = c * h + w * np.kron(np.eye(4), np.kron(Z @ X, I2))
        return float(abs(np.linalg.eigvalsh(np.kron(np.eye(n), M * np.kron(np.eye(4), np.kron(Z, I2)) + h) + np.kron(up, T) + np.kron(up.T, T.conj().T))).min())

    def least(self, M, c=.1, w=0., m=6, best=5):
        """The smallest distance of any level from the middle, over all wave numbers."""
        u = (np.arange(m) + .5) / m - .5
        f = lambda q: float(abs(self.at(q[:3] @ self.net.G, 2 * math.pi * q[3], M, c, w)).min())
        starts = [np.r_[v, x] for v in itertools.product(u, repeat=3) for x in (np.arange(8) + .5) / 16]
        starts = sorted(starts, key=f)[:best] + [np.r_[0, 0, 0, .25], np.r_[.01, .02, .03, .24]]
        rows = [minimize(f, s, method="Nelder-Mead", options=dict(maxiter=900, xatol=1e-9, fatol=1e-12, initial_simplex=s + np.r_[np.zeros((1, 4)), .06 * np.eye(4)])) for s in starts]
        r = min(rows, key=lambda r: r.fun)
        return float(r.fun), (r.x % 1).round(4).tolist()


def stack():
    out = {"turn from voxel to voxel, degrees": TURN}
    P = np.linspace(0, math.pi, 2001)
    rest = lambda s, M, w: float(min(abs(s.at(np.zeros(3), p, M, .1, w)).min() for p in P[::1 if w == 0 else 20]))
    plain, turned = Stack(), Stack(TURN)
    out["hand put in: at rest, smallest level at a store of 3"] = rest(plain, 3., .5)
    out["hand put in: anywhere"] = plain.least(3., w=.5)
    out["no hand: at rest"] = float(abs(plain.at(np.zeros(3), math.pi / 2, 3.)).min())
    even = 3 / math.cos(math.radians(TURN / 2))              # where the wave in step is in balance if the spin turns
    out["no hand, spin turned at each contact: store in balance"] = even
    out["the same, at rest"] = rest(turned, even, 0.)
    out["the same, anywhere, by store"] = {"%.3f" % M: turned.least(M) for M in (1.4, 2., 2.2, 2.4, 2.8, 3.2, even, 5., 8., 20.)}
    # added after: is there a light wave at a cut end of the turned stack? Twelve sheets at the store in balance, all over the zone
    u = np.arange(6) / 6 - .5
    out["the same, twelve sheets with open ends, smallest level anywhere"] = min(turned.cut(k @ turned.net.G, even) for k in itertools.product(u, repeat=3))
    out["hand put in: twelve sheets with open ends, smallest level at rest"] = plain.cut(np.zeros(3), 3., w=.5)
    return out


def paper():
    nepers = lambda w, z=4, c=.1: .5 * math.log((z * c + w) / abs(z * c - w))
    full, small = nepers(.5), nepers(.005)
    lost = math.log(1 / SHARE)
    out = {"nepers a sheet, full hand": full, "a hundredth of it": small, "times as thick": full / small, "electron's weight with a hundredth of the hand, GeV": 174.1 * math.exp(-lost * small / full)}
    # speeds: along the net a wave in step goes 4/3 of a hop and of the way d = 2 R, with 1 + 2c for the hops that also change sheet; across it goes 2 w sheets in the time of a hop
    along = 4 / 3 * 1.2 * 2
    for name, p, edge in (("layer of section 9DJ, edge R/20, 4 nepers an edge", 4., 1 / 20), ("the same with 3 nepers", 3., 1 / 20)):
        sheet = edge * full / p
        out[name] = {"sheet, in R": sheet, "along over across": along / (2 * .5 * sheet), "nepers in one R": p / edge}
    ripple = json.load(open(os.path.join(HERE, "..", "layer", "out", "ripple_G_3.0_0.0_40.json"))) if os.path.exists(os.path.join(HERE, "..", "layer", "out", "ripple_G_3.0_0.0_40.json")) else json.load(open(os.path.join(HERE, "..", "layer", "out", "ripple_G_3_0_40.json")))
    wide = 2 * ripple["faces off the middle, in radii"]
    out["published medium's layer on three ports"] = {"face to face, in R": wide, "nepers in one R": lost / wide}
    out["nepers in all"] = lost
    return out


def one_side(k, M, w, ports, hand, c=.1, tied=None):
    """A strand of sheets round one middle, from the middle outward, on the net with four ports. All 8 numbers a sheet. `tied`, one number a
    sheet, scales the part of a hop that ties the spin to the motion, -(TZ - i tied TX s.e). It is 1 unless said."""
    n = len(M)
    tied = np.ones(n) if tied is None else tied

    def net(x):
        A = sum(np.exp(1j * k @ e) * -(np.kron(Z, I2) - 1j * x * np.kron(X, np.tensordot(e, SG, 1))) for e in ports)
        h = np.zeros((8, 8), complex)
        h[:4, 4:], h[4:, :4] = A, A.conj().T
        return h
    H = np.zeros((8 * n, 8 * n), complex)
    tz, step = np.kron(I2, np.kron(Z, I2)), np.kron(I2, np.kron(Z @ X, I2))
    for l in range(n):
        H[8 * l:8 * l + 8, 8 * l:8 * l + 8] = M[l] * tz + net(tied[l])
    for l in range(n - 1):
        T = c * net((tied[l] + tied[l + 1]) / 2) + hand * (w[l] + w[l + 1]) / 2 * step
        H[8 * l:8 * l + 8, 8 * l + 8:8 * l + 16] = T
        H[8 * l + 8:8 * l + 16, 8 * l:8 * l + 8] = T.conj().T
    return H


def both(k, M, w, hand=-1, joint=1., tied=None):
    """Voxel's strand and gap's strand, joined at their outermost sheets by a plain step at each place of the boundary.

    The gaps' net is the image of the voxels' net about a point of the boundary. hand = -1: the gaps' stuff is wound the other way, so the whole
    is its own mirror image. hand = +1: the same stuff on both sides. A place on the boundary in the direction f from a voxel's middle lies in the
    direction -f from the gap's: a plain step reads TZ + i TY s.f between the two middles' waves. joint = None: the step across the boundary is
    like any other step from sheet to sheet, with the hand of the outermost sheet. Its direction is then the way from voxel to gap.

    Remark, 2026-12-25, 10:04Z: a slip. The plain step should read TZ + i TX s.f. With TY it is right at rest only; in motion it has a part with a
    direction of time. Left as it was run. The right one, and what it changes (next to nothing), is in ../wound/wo_strand.py, `fades`."""
    n = 8 * len(M)
    H = np.zeros((2 * n, 2 * n), complex)
    H[:n, :n], H[n:, n:] = one_side(k, M, w, E4, 1, tied=tied), one_side(k, M, w, -E4, hand, tied=tied)
    J = np.zeros((8, 8), complex)
    for i, s in ((0, -1), (1, 1)):
        if joint is None:                                    # written as the step from gap to voxel
            J[4 * i:4 * i + 4, 4 * i:4 * i + 4] = sum(np.exp(1j * s * k @ e) for e in E4) / 4 * (-.4 * np.kron(Z, I2) + w[-1] * np.kron(X @ Z, I2))
            continue
        J[4 * i:4 * i + 4, 4 * i:4 * i + 4] = joint / 4 * sum(np.exp(-1j * s * k @ e) * (np.kron(Z, I2) + 1j * np.kron(Y, np.tensordot(s * e, SG, 1))) for e in E4)
    H[2 * n - 8:, n - 8:n] = J
    H[n - 8:n, 2 * n - 8:] = J.conj().T
    return H


def pointing(k, M, w):
    """The other way to have two forms: every sheet points from voxel to gap, on both sides, and only the hand changes over. The store then goes
    from above balance to as far below, and the port steps are the voxels' own all through."""
    return one_side(k, np.r_[M, 8 - M[::-1]], np.r_[w, -w[::-1]], E4, 1)


def halves(M, w, hand, joint=1.):
    """The light waves of the joined strand at rest: levels, where they sit, their hand and their speed. `hand` may also be `pointing`."""
    n = len(M)
    both = (lambda k, M, w, *_: pointing(k, M, w)) if callable(hand) else globals()["both"]
    e, V = np.linalg.eigh(both(np.zeros(3), M, w, hand, joint))
    low = np.argsort(abs(e))[:12]
    level = np.sort(abs(e))[:12]
    count = int((level < .05).sum())
    P = V[:, low[:count]]
    far = np.repeat(np.arange(n, 0, -1), 8) - .5            # sheets away from the boundary, minus on the voxel's side
    side = np.r_[-far, far[::-1] if callable(hand) else far]
    where, R = np.linalg.eigh(P.conj().T @ (side[:, None] * P))
    P = P @ R
    q, rows = .01, []
    S = [np.kron(np.eye(4 * n * 2), s) for s in SG]
    for a in range(0, count, 2):
        Q = P[:, a:a + 2]
        sp = []
        for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3]):
            d = np.array(d) / np.linalg.norm(d)
            h = Q.conj().T @ both(q * d, M, w, hand, joint) @ Q
            v = np.linalg.eigvalsh(h)
            spin = Q.conj().T @ sum(x * s for x, s in zip(d, S)) @ Q
            sp.append([float((v[1] - v[0]) / 2 / q), int(np.sign(np.trace(h @ spin).real))])
        rows.append({"sheets from the boundary, minus in the voxel": float(where[a:a + 2].mean()), "speed and hand, four directions": sp})
    return {"levels nearest the middle": level.tolist(), "light waves": rows, "next level": float(level[count]) if count < 12 else None}


def forms():
    out = {}
    face = .8 / 1.4                                          # the medium's number where the store passes 4.8
    for name, n, hand, how in (("mirror forms, hand even, step across like any other", 16, -1, "across"), ("mirror forms, hand even", 16, -1, "even"), ("mirror forms, hand fading to nought at the boundary", 16, -1, "fading"), ("mirror forms, hand fading, 24 sheets", 24, -1, "fading"),
                               ("mirror forms, hand fading, store by the square", 16, -1, "square"), ("same stuff on both sides", 16, 1, "even"), ("hand fading and changing over, but all sheets point from voxel to gap", 16, pointing, "fading")):
        phi = (np.arange(n, 0, -1) - .5) / n                 # the medium's number, from a middle outward
        w = .5 * np.ones(n) if how in ("even", "across") else .5 * phi / face
        if how == "square":
            phi, w = phi ** 2, .5 * phi / face ** .5
        out[name] = {"sheets on each side": n, **halves(4 + 1.4 * phi, w, hand, None if how == "across" else 1.)}
    # how the leak follows the number of sheets, and the strength of the joint
    def leak(n, how, joint=1.):
        phi = (np.arange(n, 0, -1) - .5) / n
        e = np.sort(abs(np.linalg.eigvalsh(both(np.zeros(3), 4 + 1.4 * phi, .5 * np.ones(n) if how == "even" else .5 * phi / face, -1, joint))))
        return float(e[0]), float(e[4])
    out["leak and next level by sheets on each side, step across like any other"] = {str(n): leak(n, "even", None) for n in range(8, 41, 4)}
    out["leak and next level by sheets on each side, hand even"] = {str(n): leak(n, "even") for n in range(8, 41, 4)}
    out["the same, hand fading"] = {str(n): leak(n, "fading") for n in range(8, 41)}
    out["the same by the joint, 20 sheets, hand even"] = {str(j): leak(20, "even", j) for j in (.03, .1, .3, 1., 3.)}
    out["the same by the joint, 20 sheets, hand fading"] = {str(j): leak(20, "fading", j) for j in (.03, .1, .3, 1., 3.)}
    # what if not only the hand but everything that has a direction fades as well? The lowest waves at rest: level, speed, sheets off the boundary
    rows = {}
    for n in (12, 16, 20, 28, 40):
        phi = (np.arange(n, 0, -1) - .5) / n
        w = .5 * phi / face
        for name, tied in (("hand fades", np.ones(n)), ("hand and direction fade", np.minimum(phi / face, 1))):
            e, V = np.linalg.eigh(both(np.zeros(3), 4 + 1.4 * phi, w, -1, 1., tied))
            o = np.argsort(abs(e))[:16]
            far = np.tile(np.repeat(np.arange(n, 0, -1), 8) - .5, 2)
            d = .01 * np.array([1, 2, 3]) / 14 ** .5
            G = both(d, 4 + 1.4 * phi, w, -1, 1., tied)
            sets, a = [], 0
            while a < len(o) and len(sets) < 4:              # waves of one level, taken together
                b = a + 1
                while b < len(o) and abs(e[o[b]] - e[o[a]]) < 1e-9 + 1e-6 * abs(e[o[a]]):
                    b += 1
                P = V[:, o[a:b]]
                v = np.linalg.eigvalsh(P.conj().T @ G @ P) - e[o[a]]
                sets.append({"level": float(e[o[a]]), "waves": b - a, "speed": float(abs(v).max() / .01), "sheets off the boundary": float((abs(P) ** 2).sum(1) @ far / (b - a))})
                a = b
            rows["%s, %d sheets" % (name, n)] = sets
    out["what fades: lowest waves at rest"] = rows
    n = 20                                                   # the same in motion: the smallest level and the next one, by wave number
    phi = (np.arange(n, 0, -1) - .5) / n
    M, w = 4 + 1.4 * phi, .5 * phi / face
    for name, tied in (("hand fades", np.ones(n)), ("hand and direction fade", np.minimum(phi / face, 1))):
        for way in ((1, 0, 0), (1, 1, 1)):
            d = np.array(way) / np.linalg.norm(way)
            out["what fades: in motion, 20 sheets, %s, along %d%d%d" % (name, *way)] = [[k, *np.sort(abs(np.linalg.eigvalsh(both(k * d, M, w, -1, 1., tied))))[[0, 4]].tolist()] for k in (.05, .1, .2, .3, .4, .6, .8, 1., 1.2, 1.5, 2.)]
    # are there light waves anywhere else than at rest? 8 cubed wave numbers over the zone, the middle left out
    B = 2 * math.pi * np.linalg.inv(np.array([E4[0] - E4[i] for i in (1, 2, 3)])).T
    ks = [np.array(v) / 8 @ B for v in itertools.product(range(-4, 4), repeat=3) if any(v)]
    n = 10
    phi = (np.arange(n, 0, -1) - .5) / n
    for name, w, joint in (("hand even, step across like any other", .5 * np.ones(n), None), ("hand fading", .5 * phi / face, 1.)):
        low = min(((float(abs(np.linalg.eigvalsh(both(k, 4 + 1.4 * phi, w, -1, joint))).min()), k) for k in ks), key=lambda r: r[0])
        out["mirror forms, %s, 10 sheets: smallest level away from rest" % name] = {"level": low[0], "at a wave number of": float(np.linalg.norm(low[1])), "a light wave there would have": float(1.59 * np.linalg.norm(low[1]))}
    # the exact likeness: turned about a point of the boundary the whole goes over into itself
    k = np.array([.3, -.7, 1.1])
    M, w = 4 + 1.4 * phi, .5 * phi / face
    U = np.kron(np.array([[0, 1], [1, 0]]), np.kron(np.eye(2 * n), np.kron(Z, I2)))
    out["mirror forms: image of the whole against itself"] = max(float(abs(U @ both(k, M, w, -1, j) @ U.conj().T - both(-k, M, w, -1, j)).max()) for j in (1., None))
    out["same stuff: the same"] = float(abs(U @ both(k, M, w, 1) @ U.conj().T - both(-k, M, w, 1)).max())
    return out


if __name__ == "__main__":
    t = time.time()
    r = globals()[sys.argv[1]]()
    r["seconds"] = round(time.time() - t, 1)
    json.dump(r, open(os.path.join(HERE, "out", sys.argv[1] + ".json"), "w"), indent=1)
    print(json.dumps(r, indent=1))
