"""What it costs to move the voxels of a foam slowly, for the wh_ scripts. Every net here stands still; a slow motion enters by how the
lowest state of a still net changes when the net is changed a little.

A motion is given by one small change of the net per unit of a number g. Moving at the rate dg/dt costs (M/2)(dg/dt)^2, and M is
    M = 2 hbar^2 (sum over all higher states n of |<n| d/dg |lowest>|^2 / (E_n - E_0)),
the textbook formula for a slow change ("cranking"). Used on three kinds of waves:

Light      contacts store by area over gap, lines by length over area [A/g]; the lines through a contact and their partners are held
Plain      a plain (push-pull) wave: a voxel stores by its room, a contact pulls by area over gap [A/g]
Halves     a filled sea of electrons, two halves with the hop by a contact's area and the second tie of strength r

good_order(m)      the body-centered foam of 2 m^3 bubbles; moved(raw, d) the same net with every middle moved by d, neighbors kept
swept(raw, d)      the room that each wall sweeps, per unit of d, seen from the box and seen from the two bubbles' mean motion

Lengths are in the middles' mean spacing s = 1, levels in beats hbar c/s, times in s/c. An M per unit of way comes out in beats/c^2, an M per
unit of strain in hbar s/c."""
import itertools
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "moving"))
import mv_net as mv                                                                                           # noqa: E402
import cl_net as cl                                                                                           # noqa: E402
import fn_common as fn                                                                                        # noqa: E402
import numpy as np                                                                                            # noqa: E402
import scipy.linalg as sla                                                                                    # noqa: E402
import scipy.sparse as sp                                                                                     # noqa: E402

OUT = os.path.join(HERE, "out")
CUBE = 2 ** (1 / 3)                                                          # side of a body-centered cube with two bubbles of room 1
NEAR = CUBE * np.sqrt(3) / 2                                                 # the way to the nearest neighbor
STEP = 1e-5


def good_order(m):
    base = np.array(list(itertools.product(range(m), repeat=3))) * CUBE
    pts = np.vstack([base, base + CUBE / 2]) + 0.123
    pts = pts + 1e-9 * np.random.default_rng(0).standard_normal(pts.shape)   # so that rounding cuts all images alike
    return pts, m * CUBE, mv.settle(pts, m * CUBE)


def moved(raw, d):
    a, b = raw["e_ends"].T
    out = dict(raw)
    out["x"] = raw["x"] + d[raw["t"]]
    out["e_vec"] = raw["e_vec"] + d[b] - d[a]
    fn.sizes(out)
    return out


def bent(raw, G, h):
    """all middles, and the box with them, by the even motion x -> x + h G x (sizes only, so the box need not be a cube)"""
    F = np.eye(3) + h * G
    out = dict(raw)
    out["x"], out["e_vec"] = raw["x"] @ F.T, raw["e_vec"] @ F.T
    out["side"] = raw["side"] * abs(np.linalg.det(F)) ** (1 / 3)
    fn.sizes(out)
    return out


def rates(up, down, h=STEP):
    """how the sizes change per unit: logarithms of gap, of a contact's area, of a line's length, of its area; and of the rooms"""
    g = {k: (np.log(np.abs(up[k])) - np.log(np.abs(down[k]))) / (2 * h) for k in ("len", "dual_area", "dual_len", "area")}
    ru, rd = cl.make(up["n"], 0, "foam", net=up)["room"], cl.make(down["n"], 0, "foam", net=down)["room"]
    g["room"] = (np.log(ru) - np.log(rd)) / (2 * h)
    return g


def by_way(raw, d, h=STEP):
    return rates(moved(raw, h * d), moved(raw, -h * d), h)


def by_strain(raw, G, h=STEP):
    return rates(bent(raw, G, h), bent(raw, G, -h), h)


def table(Fs, w, v=None):
    """(1/4) sum F F/(w + w')^3 for a list of F"""
    den = (w[:, None] + w[None, :]) ** -1.5
    X = np.array([(F * den).ravel() for F in Fs])
    return 0.25 * X @ X.T


class Light:
    """H = (1/2) sum over contacts gap/area D^2 + (1/2) sum over lines length/area (ring of a)^2"""

    def __init__(self, raw):
        C, K, R = mv.light_parts(raw)
        R = R if R.shape[1] == len(C) else R.T
        X = (sp.diags(np.sqrt(K)) @ R @ sp.diags(1 / np.sqrt(C))).toarray()
        v, w, uh = sla.svd(X, full_matrices=False)
        on = w > 1e-7
        self.w, self.U, self.V = w[on], uh[on].T, v[:, on]

    def turn(self, g=None, G=None, K=None):
        """how the lowest state turns toward each pair of waves, for a change g of the sizes, or for given changes of ln(gap/area), ln(length/area)"""
        if g is not None:
            G, K = g["len"] - g["dual_area"], g["dual_len"] - g["area"]
        A = (self.U * G[:, None]).T @ self.U
        B = (self.V * K[:, None]).T @ self.V
        return np.sqrt(np.outer(self.w, self.w)) * (B - A)

    def cost(self, *gs):
        return table([self.turn(g) for g in gs], self.w)


class Plain:
    """H = (1/2) sum over voxels p^2/room + (1/2) sum over contacts area/gap (here less there)^2; the even wave of no rate left out.
    With `swept`, the wave's value at a voxel is handed on with the room that its walls sweep."""

    def __init__(self, raw):
        self.net = net = cl.make(raw["n"], 0, "foam", net=raw)
        K, R = net["area"] / net["gap"], raw["end"]
        X = (sp.diags(np.sqrt(K)) @ R @ sp.diags(1 / np.sqrt(net["room"]))).toarray()
        v, w, uh = sla.svd(X, full_matrices=False)
        on = w > 1e-7
        self.w, self.U, self.V = w[on], uh[on].T, v[:, on]

    def turn(self, g, T=None):
        """without T the wave's value at each voxel and its partner are held; with T they are handed on, on amplitudes times the root of the room"""
        w = self.w
        D = (self.U * g["room"][:, None]).T @ self.U
        B = (self.V * (g["dual_area"] - g["len"])[:, None]).T @ self.V
        root = np.sqrt(np.outer(w, w))
        if T is None:
            return root * (B + D)
        # H = (p.p + q.O.q)/2 on those amplitudes; the rule turns q and p alike by the antisymmetric T, which reaches a pair of waves m, n
        # by T_mn (w_m - w_n)/sqrt(w_m w_n)
        t = self.U.T @ T @ self.U
        return root * B + (-0.5 * (w[:, None] ** 2 + w[None, :] ** 2) * D + t * (w[:, None] ** 2 - w[None, :] ** 2)) / root

    def cost(self, *gs, T=None):
        return table([self.turn(g, None if T is None else t) for g, t in zip(gs, T or [None] * len(gs))], self.w)


class Halves:
    """a filled sea: the electron's two halves on the hop (half the area times the spin along the way) and the second tie"""

    def __init__(self, raw, r=1.0, tiny=1e-6):
        self.r, self.tiny = r, tiny                                          # a trace of weight parts the even waves, which nothing moves
        self.H = self.table(raw)
        self.e, self.v = sla.eigh(self.H)
        n = len(self.e) // 2
        self.lo, self.hi = self.v[:, :n], self.v[:, n:]
        self.de = self.e[n:][:, None] - self.e[:n][None, :]

    def table(self, raw):
        net = cl.make(raw["n"], 0, "foam", net=raw)
        P = cl.bare(net).toarray()
        W = np.kron(cl.tie(net, self.r).toarray() + self.tiny * np.eye(raw["n"]), np.eye(2))
        return np.block([[P, W], [W, -P]])

    def turn(self, dH, T=None):
        t = self.hi.conj().T @ dH @ self.lo / -self.de
        if T is not None:
            t = t - self.hi.conj().T @ np.kron(np.eye(2), np.kron(T, np.eye(2))) @ self.lo
        return t

    def cost(self, *ts):
        X = np.array([(t / np.sqrt(self.de)).ravel() for t in ts])
        return 2 * (X.conj() @ X.T).real


def swept(raw, d):
    """the room that passes from b to a at each contact when the middles move by d: as seen from the box, and as seen from the mean of the two"""
    A, c, _ = mv.walls(raw)
    a, b = raw["e_ends"].T
    g = raw["e_vec"]
    off = c - g / 2
    lean = ((d[a] - d[b]) * off).sum(1) / (g * g).sum(1) * (g * A).sum(1)
    return ((d[a] + d[b]) / 2 * A).sum(1) + lean, lean


def hand_on(raw, push):
    """the rule of section 9WB on amplitudes times the root of the room"""
    net = cl.make(raw["n"], 0, "foam", net=raw)
    a, b = raw["e_ends"].T
    T = np.zeros((raw["n"],) * 2)
    v = push / 2 / np.sqrt(net["room"][a] * net["room"][b])
    np.add.at(T, (a, b), v)
    np.add.at(T, (b, a), -v)
    return T
