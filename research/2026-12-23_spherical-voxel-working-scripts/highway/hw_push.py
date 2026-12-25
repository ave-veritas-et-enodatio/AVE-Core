"""Q1203 and Q1204: what light's push does, in first order of e^2 = 4 pi / 137, to the wave that lives on voxels, contacts, windows and gaps of the six-port net.

Units: spacing, hbar and light's speed 1. The eight parts of a cell are the sets S of the ways x, y, z: {} voxel, {x} contact, {x,y} window, {x,y,z} gap. D_i adds the way i with the sign of the border.
Three rules for how the wave takes up light:
  corner : every part of a cell counts its charge at one and the same corner (voxel) of the cell
  shared : a contact counts half its charge at each of its two voxels, a window a quarter at each of its four, a gap an eighth at each of its eight
  fine   : light, too, has a line on every step of the net of half the spacing, so voxel, contact, window and gap are all equal places. This is the net of section 9HG with the halves kept apart,
           for which that section found 0.94 per cent; it is the check of this routine. Spacing there is the step of the finer net.
The state of the vacuum is the filled one of the whole net (no voxel has a state of its own). Light's field is split in two ways: Coulomb (a charge's own field at once, light sideways) and
Feynman (all four parts of the field run at light's speed). On a wave's own beat both have to give the same.
Nothing is stepped in time. Run: hw_push.py corner | fine | shared
"""
import json, os, sys
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
E2 = 4 * np.pi / 137.035999


# ---------- the eight parts ----------
SETS = [(), (0,), (1,), (2,), (0, 1), (1, 2), (0, 2), (0, 1, 2)]
IDX = {s: i for i, s in enumerate(SETS)}
D = np.zeros((3, 8, 8))
for s in SETS:
    for i in range(3):
        if i not in s:
            t = tuple(sorted(s + (i,))); D[i, IDX[t], IDX[s]] = (-1) ** sum(j < i for j in s)      # sign: number of ways of S that stand before i
DT = np.swapaxes(D, 1, 2)
BETA8 = np.diag([(-1.) ** len(s) for s in SETS])
A8 = 1j * (D - DT)
for i in range(3):
    for j in range(3):
        assert np.allclose(A8[i] @ A8[j] + A8[j] @ A8[i], 2 * np.eye(8) * (i == j))
    assert np.allclose(A8[i] @ BETA8 + BETA8 @ A8[i], 0)
INS = np.array([[j in s for j in range(3)] for s in SETS])                                         # (8,3)

sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1]).astype(complex); one = np.eye(2)
A4 = np.array([np.kron(sx, s) for s in (sx, sy, sz)]); BETA4 = np.kron(sz, one)


class Shared:
    n, alpha, beta = 8, A8, BETA8
    hop = staticmethod(lambda p: 2 * np.sin(p / 2))
    @staticmethod
    def form(k):                                                                                  # share of a part's charge that a wave k sees
        c = np.cos(k / 2)[:, None, :]; return np.where(INS[None], c, 1.).prod(-1)
    @classmethod
    def H0(cls, p, m):
        return np.einsum("ni,iab->nab", cls.hop(p), cls.alpha) + m * cls.beta
    @classmethod
    def rho_dag(cls, u, p, q, k):                                                                 # charge vertex, turned round, on the state u: (n, parts)
        return cls.form(k) * u[None]
    @classmethod
    def V_dag(cls, u, p, q, k):
        """V_i = i [cos(q_i/2) D_i F - cos(p_i/2) F D_i^T]; returns V_i^+ u, shape (n, 3, parts)"""
        F = cls.form(k); cq, cp = np.cos(q / 2), np.cos(p / 2)
        a = -1j * cq[:, :, None] * F[:, None, :] * np.einsum("iab,b->ia", DT, u)[None]             # (i cos D F)^+ u = -i cos F D^T u
        b = 1j * cp[:, :, None] * np.einsum("iab,nb->nia", D, F * u[None])                         # (-i cos F D^T)^+ u = +i cos D F u
        return a + b
    @classmethod
    def tadpole(cls, p, AA, k, w):
        """-(e^2/8) <A_i^2> with the averaging over the parallel contacts, on the hop 2 sin(p_i/2) of part S to S+i. AA(n,3) = <A_i^2> per k, w weights. Returns the matrix."""
        F2 = cls.form(k) ** 2; M = np.zeros((8, 8), complex)
        for i in range(3):
            c = -(1 / 8) * (w * AA[:, i]) @ F2                                                    # one number for each part S (without i)
            M += 1j * 2 * np.sin(p[i] / 2) * (D[i] @ np.diag(c) - np.diag(c) @ DT[i])
        return M


class Corner:
    n, alpha, beta = 8, A8, BETA8
    @classmethod
    def H0(cls, p, m):
        e = np.exp(1j * p) - 1; return np.einsum("ni,iab->nab", e, D) + np.einsum("ni,iab->nab", np.conj(e), DT) + m * cls.beta
    @staticmethod
    def rho_dag(u, p, q, k):
        return np.broadcast_to(u, (len(k), 8))
    @staticmethod
    def V_dag(u, p, q, k):
        e = np.exp(0.5j * (p + q)); return -1j * np.conj(e)[:, :, None] * np.einsum("iab,b->ia", DT, u)[None] + 1j * e[:, :, None] * np.einsum("iab,b->ia", D, u)[None]
    @staticmethod
    def tadpole(p, AA, k, w):
        c = -(1 / 2) * (w @ AA); e = np.exp(1j * p); return sum(c[i] * (e[i] * D[i] + np.conj(e[i]) * DT[i]) for i in range(3)).astype(complex)


class Fine:
    n, alpha, beta = 4, A4, BETA4
    hop = staticmethod(np.sin)
    @classmethod
    def H0(cls, p, m):
        return np.einsum("ni,iab->nab", np.sin(p), cls.alpha) + m * cls.beta
    @staticmethod
    def rho_dag(u, p, q, k):
        return np.broadcast_to(u, (len(k), 4))
    @classmethod
    def V_dag(cls, u, p, q, k):
        return np.cos((p + q) / 2)[:, :, None] * np.einsum("iab,b->ia", cls.alpha, u)[None]
    @classmethod
    def tadpole(cls, p, AA, k, w):
        c = -(1 / 2) * (w @ AA); return sum(c[i] * np.sin(p[i]) * cls.alpha[i] for i in range(3))


# ---------- the sum over light's waves ----------
def grid(scale, ns=40, na=16):
    """the cube of wave numbers cut in six pyramids with their tips at 0: k = s (1, u, v) and its turns. The weight s^2 takes away every sharp point at k = 0. s is spread by a sinh of the given scale"""
    x, wx = np.polynomial.legendre.leggauss(ns); y, wy = np.polynomial.legendre.leggauss(na)
    T = np.arcsinh(np.pi / scale); t = (x + 1) / 2 * T; s = scale * np.sinh(t); ws = wx / 2 * T * scale * np.cosh(t) * s ** 2
    S, U, V = np.meshgrid(s, y, y, indexing="ij"); W = np.einsum("i,j,k->ijk", ws, wy, wy)
    ks, w = [], []
    for ax in range(3):
        for sg in (1, -1):
            k = np.empty(S.shape + (3,)); k[..., ax] = sg * S; k[..., (ax + 1) % 3] = S * U; k[..., (ax + 2) % 3] = S * V
            ks.append(k.reshape(-1, 3)); w.append(W.ravel())
    return np.concatenate(ks), np.concatenate(w) / (2 * np.pi) ** 3


def shift(net, p, u, E, m, G, gauge="Coulomb"):
    """first-order shift of the level E of the state u at wave vector p, over e^2, split into its parts"""
    k, w = G; p = np.asarray(p, float); q = p[None] - k; kh = 2 * np.sin(k / 2); om = np.sqrt((kh ** 2).sum(1))
    h = net.H0(q, m); Eq = np.sqrt(np.real(np.einsum("nab,nba->n", h, h)) / net.n)
    a, b = 1 / (E - Eq - om), 1 / (E + Eq + om)
    def X(v):                                                                                     # <v| P+/(E - Eq - om) + P-/(E + Eq + om) |v>
        return (a + b) / 2 * (np.abs(v) ** 2).sum(-1) + (a - b) / 2 / Eq * np.real(np.einsum("na,nab,nb->n", np.conj(v), h, v))
    pb = np.broadcast_to(p, k.shape); V = net.V_dag(u, pb, q, k); r = net.rho_dag(u, pb, q, k)
    out = {}
    if gauge == "Coulomb":
        VL = np.einsum("ni,nia->na", kh / om[:, None], V)
        out["at once"] = float((w / om ** 2 * np.real(np.einsum("na,nab,nb->n", np.conj(r), h, r)) / Eq).sum() / 2)
        out["sideways"] = float((w / (2 * om) * (sum(X(V[:, i]) for i in range(3)) - X(VL))).sum())
        AA = (1 - (kh / om[:, None]) ** 2) / (2 * om[:, None])
    else:
        out["at once"] = float(-(w / (2 * om) * X(r)).sum()); out["sideways"] = float((w / (2 * om) * sum(X(V[:, i]) for i in range(3))).sum())
        AA = np.ones((len(k), 3)) / (2 * om[:, None])
    out["both ends"] = float(np.real(np.conj(u) @ net.tadpole(p, AA, k, w) @ u))
    out["sum"] = sum(out.values()); return out


def state(net, p, m, seed, sign=1):
    """the wave of the free rule at p with positive (negative) beat that grows out of the part 'seed' at rest"""
    h = net.H0(np.asarray(p, float)[None], m)[0]; E = np.sqrt(np.real(np.trace(h @ h)) / net.n); v = (np.eye(net.n) + sign * h / E) @ seed
    return v / np.linalg.norm(v), sign * E


if __name__ == "__main__":
    what = sys.argv[1]; res = {}
    if what == "corner":                                                                          # Q1203
        k, w = grid(1., 40, 20); W = float((w / (2 * np.sqrt((4 * np.sin(k / 2) ** 2).sum(1)))).sum()); res["W"] = W
        M = sum(D[i] + DT[i] for i in range(3)); ev, U = np.linalg.eigh(M); u = U[:, -1].astype(complex); assert abs(ev[-1] - np.sqrt(3)) < 1e-12
        for g in ("Coulomb", "Feynman"):
            for G in ((k, w), grid(.3, 60, 28)):
                r = shift(Corner, [0, 0, 0], u, 0., 0., G, g); res.setdefault(g, []).append({**r, "weight": E2 * abs(r["sum"])})
        res["by head: (2/sqrt3) e^2 W"] = 2 / np.sqrt(3) * E2 * W
        for d in (3.5e-29, 5e-28):
            res["weight in electrons at %.1e m" % d] = res["Coulomb"][0]["weight"] * 3.8615926744e-13 / d
    else:
        net = {"shared": Shared, "fine": Fine}[what]
        kinds = {"voxel to contact": ((), (2,)), "window to gap": ((0, 1), (0, 1, 2)), "contact to window": ((0, 2), (0,))} if what == "shared" else {"all": (0, 2)}
        eye = np.eye(net.n, dtype=complex)
        for m in (.4, .2, .1, .05, .025):
            G = grid(m, 56, 16); row = {}
            for g in ("Coulomb", "Feynman") if m in (.2, .05) else ("Coulomb",):
                for name, (up, dn) in kinds.items():
                    a, b = (eye[IDX[up]], eye[IDX[dn]]) if what == "shared" else (eye[up], eye[dn])
                    Mu = shift(net, [0, 0, 0], a, m, m, G, g)["sum"]; Md = -shift(net, [0, 0, 0], b, -m, m, G, g)["sum"]      # weights of the two parts at rest, less m
                    d2 = []
                    for f in (.1, .2):
                        p = f * m; u, E = state(net, [0, 0, p], m, a); d2.append((shift(net, [0, 0, p], u, E, m, G, g)["sum"] - Mu) / p ** 2)
                    d2 = (4 * d2[0] - d2[1]) / 3
                    row[name + ", " + g] = {"weight of the upper part, of m": E2 * Mu / m, "weight of the lower part, of m": E2 * Md / m, "speed off light's": E2 * ((Mu + Md) / (2 * m) + 2 * m * d2) / 2}
            res["m = %g" % m] = row; print(m, {k: "%.5f %.5f %.6f" % tuple(v.values()) for k, v in row.items()}, flush=True)
    json.dump(res, open(os.path.join(OUT, "push_%s.json" % what), "w"), indent=1)
    if what == "corner":
        print(json.dumps(res, indent=1))
