"""Q1144 to Q1146. The four-port net with the electron's hop of section 9KA, and a partner that hops by the rule. All waves of the whole net.

The electron's matrix H(k) (8 parts to a cell: two voxels, at each a part alike at all ports and one that carries the port's direction, each with two spin parts) turns its sign under one fixed matrix.
So it is made of one block E(k), 4 by 4: the electron hops by E and its reverse, the partner is a plain charged wave with two numbers on each voxel and the springs |E phi|^2. The beats of both are the stretches s(k) of E.
Lengths in contact lengths, beats in units in which the electron's top speed is 1. `cross` is the ratio of the net's two hops.
Modes: bias (Q1144), coil (Q1145), capacitor (Q1146), coil_in (added after). Without a word: all. Writes out/net_<mode>.json"""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "stuff"), os.path.join(HERE, "..", "bias")]
import st_pairs as sp
from bi_lib import HC, V

S, E2, PORTS, PRIM, ROOM = sp.S, np.eye(2), sp.PORTS, sp.PRIM, sp.ROOM["four-port"]
NS = np.einsum("ja,abc->jbc", PORTS, S); C = np.kron(E2, np.kron(S[1], E2)); w, U = np.linalg.eigh(C); LO, HI = U[:, w < 0], U[:, w > 0]
put = lambda n, o: (json.dump(o, open(os.path.join(HERE, "out", "net_" + n + ".json"), "w"), indent=1), print(json.dumps(o, indent=1)))
SPEED = lambda cross: 4 / 3 * cross


def joint(cross):
    T = np.zeros((4, 4, 4), complex); T[:, :2, :2] = E2; T[:, 2:, 2:] = -E2; T[:, :2, 2:] = T[:, 2:, :2] = -1j * cross * NS; return T


def full(k, cross=1., x=0.):
    B = np.einsum("kj,jab->kab", np.exp(1j * k @ PORTS.T), joint(cross)); H = np.zeros((len(k), 8, 8), complex); H[:, :4, 4:] = B; H[:, 4:, :4] = np.conj(np.swapaxes(B, 1, 2))
    return (H + (4 + x) * np.kron(E2, np.kron(S[2], E2))) / SPEED(cross)


def block(k, cross=1., x=0.):
    H = full(k, cross, x); assert np.abs(LO.conj().T @ H @ LO).max() < 1e-12 and np.abs(HI.conj().T @ H @ HI).max() < 1e-12
    return HI.conj().T @ H @ LO


def noise(cross, h, n=20, hop=1., grip=1.):
    """Noise per voxel of one electron-like wave and of its partner at the bias h (in beats). The bias joins two such waves so that every beat becomes sqrt(s^2 + h^2): [[E, -h], [h, E^+]]; what is returned is half of the two."""
    E = block(sp.grid(n, "four-port"), cross); I = np.broadcast_to(np.eye(4), E.shape)
    def big(a, y): return np.block([[a, -y * h * I], [y * h * I, np.conj(np.swapaxes(a, 1, 2))]])
    A = big(E, 1.); F = np.block([[np.zeros_like(A), np.conj(np.swapaxes(A, 1, 2))], [A, np.zeros_like(A)]]); G = big(E * hop, grip)
    return -.5 * np.abs(np.linalg.eigvalsh(F)).sum(1).mean() / 4, np.sqrt(np.clip(np.linalg.eigvalsh(np.conj(np.swapaxes(G, 1, 2)) @ G), 0, None)).sum(1).mean() / 4      # two voxels to a cell, two waves


def bias(ns=(20, 28)):
    """The noise against the bias, for the electron-like wave, for the partner, for both; what comes back if hop or grip of the partner is off by a share d; two grids."""
    out = {}
    for cross in (1., 2.):
        hs = [0., .1, .2, .4, .8, 1.6]; rows = [noise(cross, h, ns[0]) for h in hs]; one = [r[0] - rows[0][0] for r in rows]; two = [r[1] - rows[0][1] for r in rows]; d, h, back = 1e-4, .1, {}
        for n in ns:
            z, u = noise(cross, 0., n), noise(cross, h, n); alone = u[0] - z[0]; back[n] = {k: (alone + noise(cross, h, n, **{k: 1 + d})[1] - noise(cross, 0., n, **{k: 1 + d})[1]) / abs(alone) / d for k in ("hop", "grip")}; back[n]["push"] = -alone / h ** 2
        # simplest look-alike: a plain wave with springs on the contacts only, two numbers a voxel, the same speed for long waves
        k = sp.grid(48, "four-port"); g = np.abs(np.exp(1j * k @ PORTS.T).sum(1)); sq = np.stack([4 - g, 4 + g], 1) * 1.5; s = np.linalg.svd(block(k, cross), compute_uv=False); up = lambda q, h: np.sqrt(q + h * h).sum(1).mean()
        # section 9KA's own grip, a shift of the level that parts the two kinds of place on a voxel
        lev = {}
        for x in (-.3, .3): E0, E = block(sp.grid(ns[0], "four-port"), cross), block(sp.grid(ns[0], "four-port"), cross, x); f = [-.5 * np.abs(np.linalg.eigvalsh(np.block([[0 * M, np.conj(np.swapaxes(M, 1, 2))], [M, 0 * M]]))).sum(1).mean() / 2 for M in (E0, E)]; b = [np.sqrt(np.clip(np.linalg.eigvalsh(np.conj(np.swapaxes(M, 1, 2)) @ M), 0, None)).sum(1).mean() / 2 for M in (E0, E)]; lev[str(x)] = {"one wave": f[1] - f[0], "both over the one": abs(f[1] - f[0] + b[1] - b[0]) / abs(f[1] - f[0])}
        out[f"ratio of hops {cross:g}"] = {"bias": hs, "noise of the electron-like wave, per voxel": one, "noise of the partner": two, "both": [a + b for a, b in zip(one, two)], "both over the one, largest": max(abs(a + b) / abs(a) for a, b in zip(one[1:], two[1:])),
            "push of one electron-like wave on the bias, per voxel, over h^2": back[ns[1]]["push"], "comes back per share d: hop off": back[ns[1]]["hop"], "grip off": back[ns[1]]["grip"], "the same on the first grid": back[ns[0]],
            "a plain wave with springs on the contacts only takes away this share of the push": float(2 * (up(sq, .05) - up(sq, 0.)) / (up(s * s, .05) - up(s * s, 0.))), "with section 9KA's grip": lev}
    put("bias", out)


def piece(n, A, cross):
    """The electron's block on a closed piece of n^3 cells with the light field A[cell, port] on its contacts (a turn of the phase on each hop)."""
    N = n ** 3; cells = np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3); inv = np.linalg.inv(PRIM); T = joint(cross) / SPEED(cross); H = np.zeros((8 * N, 8 * N), complex)
    step = np.rint((PORTS - PORTS[0]) @ inv).astype(int)                                          # cell of the voxel at the far end of port j
    num = lambda c: (c % n) @ np.array([n * n, n, 1])
    for j in range(4):
        to = num(cells + step[j])
        for c in range(N):
            a, b = 8 * c, 8 * to[c] + 4; H[a:a + 4, b:b + 4] += T[j] * np.exp(1j * A[c, j])
    H += H.conj().T; H += np.kron(np.eye(N), np.kron(E2, np.kron(S[2], E2))) * 4 / SPEED(cross)
    lo, hi = np.kron(np.eye(N), LO), np.kron(np.eye(N), HI); return H, hi.conj().T @ H @ lo


def coil():
    """What a steady light field costs: random patterns of every strength on a closed piece, on top of an even one (so that no wave has a beat of nought): the electron-like wave, the partner, both. Nothing is assumed on the pattern.
    The electron-like wave's beats from its own matrix, the partner's from its springs. Also a partner whose hop is off by a share d."""
    rng = np.random.default_rng(1145); out = {}; n, d = 4, 1e-3; even = np.array([0., .3, .5, .8]); half = lambda D: np.sqrt(np.linalg.eigvalsh(D)).sum() / (2 * n ** 3)
    for cross in (1., 2.):
        zero = None; rows = []
        for amp in (0., .1, .5, 3.):
            H, E = piece(n, even + amp * rng.normal(size=(n ** 3, 4)), cross); f = -.5 * np.abs(np.linalg.eigvalsh(H)).sum() / (2 * n ** 3); b = half(E.conj().T @ E)
            if zero is None: zero = (f, b)
            else: p, q = f - zero[0], b - zero[1]; rows.append({"mean turn of a hop, radians": amp, "electron-like wave": p, "partner": q, "both": p + q, "both over the one": abs((p + q) / p), "left over per share d if the partner's hop is off by d": abs(p + (1 + d) * q) / abs(p) / d})
        out[f"ratio of hops {cross:g}"] = rows
    put("coil", out)


def cube(scale, ns, na):
    """The whole zone cut in six pyramids with their tips at k = 0, crowded there by a sinh of the given scale. Weights add up to 1."""
    x, wx = np.polynomial.legendre.leggauss(ns); y, wy = np.polynomial.legendre.leggauss(na); T = np.arcsinh(np.pi / scale); t = (x + 1) / 2 * T; s = scale * np.sinh(t); ws = wx / 2 * T * scale * np.cosh(t) * s ** 2
    Sx, U_, W_ = np.meshgrid(s, y, y, indexing="ij"); W = np.einsum("i,j,k->ijk", ws, wy, wy); ks, w = [], []
    for ax in range(3):
        for sg in (1, -1):
            k = np.empty(Sx.shape + (3,)); k[..., ax] = sg * Sx; k[..., (ax + 1) % 3] = Sx * U_; k[..., (ax + 2) % 3] = Sx * W_; ks.append(k.reshape(-1, 3)); w.append(W.ravel())
    return np.concatenate(ks) @ np.linalg.inv(PRIM).T, np.concatenate(w) / (2 * np.pi) ** 3


def loads(q, cross, ns=36, na=12, chunk=4000):
    """(capacitor - 1)/e^2 for a field pattern of wave vector q: the electron-like wave and the partner. Charges sit on the voxels; the answer of the filled net to a steady voltage pattern, over q^2."""
    k, w = cube(np.linalg.norm(q) * .5, ns, na); f = b = 0.
    for i in range(0, len(k), chunk):
        a, c, ww = k[i:i + chunk] - q / 2, k[i:i + chunk] + q / 2, w[i:i + chunk]
        ea, ua = np.linalg.eigh(full(a, cross)); ec, uc = np.linalg.eigh(full(c, cross)); O = np.abs(np.einsum("kia,kib->kab", uc.conj(), ua)) ** 2
        f += float((ww * ((O[:, 4:, :4] / (ec[:, 4:, None] - ea[:, None, :4])).sum((1, 2)) + (O[:, :4, 4:] / (ea[:, None, 4:] - ec[:, :4, None])).sum((1, 2)))).sum())
        Da, Dc = (np.conj(np.swapaxes(B, 1, 2)) @ B for B in (block(a, cross), block(c, cross))); la, va = np.linalg.eigh(Da); lc, vc = np.linalg.eigh(Dc); la, lc = np.sqrt(np.clip(la, 1e-30, None)), np.sqrt(np.clip(lc, 1e-30, None))
        P = np.abs(np.einsum("kia,kib->kab", vc.conj(), va)) ** 2; m, n = lc[:, :, None], la[:, None, :]; b += float((ww * (2 * P * (m - n) ** 2 / (4 * m * n * (m + n))).sum((1, 2))).sum())
    q2 = float(q @ q); return f / ROOM / q2, b / ROOM / q2


def capacitor():
    out = {}; way = {"along a cube's edge": np.array([1., 0, 0]), "along a port": np.array([1., 1, 1]) / 3 ** .5}; smooth = {"electron-like wave": 1 / (6 * np.pi ** 2), "partner": 2 / (24 * np.pi ** 2)}
    for cross in (1., 2.):
        o = {}
        for name, e in way.items():
            qs = [.4, .2, .1, .05, .025, .0125]; r = np.array([loads(x * e, cross) for x in qs]); t = np.log(1 / np.array(qs)); sl = [(r[-1, i] - r[-3, i]) / (t[-1] - t[-3]) for i in (0, 1)]
            o[name] = {"q": qs, "electron-like wave": r[:, 0].tolist(), "partner": r[:, 1].tolist(), "for each neper": {"electron-like wave": sl[0], "partner": sl[1], "both": sum(sl)}, "rest at q = 1 per contact length, both": float(r[-1].sum() - sum(smooth.values()) * t[-1])}
        out[f"ratio of hops {cross:g}"] = o
    out["smooth vacuum, for each neper"] = {**smooth, "both": sum(smooth.values())}; e2 = 4 * np.pi / 137.035999
    for d, w in ((3.5e-29, "3.5e-29 m"), (1.616255e-35, "Planck length")):
        n = math.log(HC / d / 1e3); rest = [v["rest at q = 1 per contact length, both"] for c in (1., 2.) for v in out[f"ratio of hops {c:g}"].values()]
        out["light's top speed falls by, per cent, from the voxel's level to 1 TeV, " + w] = {"nepers": n, "by the net": [50 * e2 * (sum(smooth.values()) * n + x) for x in (min(rest), max(rest))]}
    put("capacitor", out)


def coil_in():
    """Added after the lines were fixed. A second make of the rule: its number W holds light's own coil besides the charged hop, W = phi^+ H(A) phi - r/2 A.curl A (r = light's speed over the electron's). Then the springs of the partners get a cross term,
    H^2 - r B.(slope of H in k), and a field B costs, in second order, 1/2 B^2 times r^2 L, with L = -1/2 mean over waves of |B.slope|^2/(w w' (w + w')). The term in the first power of r is nought, because one fixed matrix turns H round and leaves |H|.
    In a smooth vacuum an electron can stand alone, right-wound: then the first power stays and the load is (2r - r^2)/(4 pi^2)."""
    out = {}; e, b = np.array([1., 0, 0]), np.array([0., 1., 0])
    def L(q, cross, ns=36, na=12, chunk=4000):
        k, w = cube(q * .5, ns, na); v = 0.; T = joint(cross) / SPEED(cross)
        for i in range(0, len(k), chunk):
            kk, ww = k[i:i + chunk], w[i:i + chunk]; ea, ua = np.linalg.eigh(full(kk - q * e / 2, cross)); ec, uc = np.linalg.eigh(full(kk + q * e / 2, cross)); B = np.einsum("kj,j,jab->kab", 1j * np.exp(1j * kk @ PORTS.T), PORTS @ b, T); Y = np.zeros((len(kk), 8, 8), complex); Y[:, :4, 4:] = B; Y[:, 4:, :4] = np.conj(np.swapaxes(B, 1, 2))
            M = np.abs(np.einsum("kia,kij,kjb->kab", uc.conj(), Y, ua)) ** 2; x, y = np.abs(ec)[:, :, None], np.abs(ea)[:, None, :]; v -= .5 * float((ww * (M / (x * y * (x + y))).sum((1, 2))).sum())
        return v / ROOM / 2                                                                 # two electrons here, one right-wound and one left-wound; for each of them
    for cross in (1., 2.):
        qs = [.05, .0125]; r = [L(q, cross) for q in qs]; out[f"ratio of hops {cross:g}"] = {"q": qs, "load on the coil over r^2, for each electron": r, "for each neper": (r[1] - r[0]) / math.log(4)}
        k = np.random.default_rng(3).uniform(-3, 3, (2000, 3)); H = full(k, cross); C_ = np.broadcast_to(C, H.shape); out[f"ratio of hops {cross:g}"]["the fixed matrix turns H round: largest miss"] = float(np.abs(C_ @ H @ C_ + H).max())
    c = 1 / (4 * np.pi ** 2); out["by the long waves alone, for each neper"] = -c; out["smooth vacuum, one electron alone, over the capacitor's load, by r"] = {str(r): 2 * r - r * r for r in (0., .5, 1., 1.5)}
    e2 = 4 * np.pi / 137.035999
    for d, w in ((3.5e-29, "3.5e-29 m"), (1.616255e-35, "Planck length")): out["light's top speed falls by, per cent, near equal speeds, for each electron, " + w] = 100 * e2 * c * math.log(HC / d / 1e3)
    put("coil_in", out)


if __name__ == "__main__":
    for f in (sys.argv[1:] or ["bias", "coil", "capacitor", "coil_in"]): globals()[f]()
