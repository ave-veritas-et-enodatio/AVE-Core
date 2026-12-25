"""How much does light's angle jitter through a ring of six voxels, if light's line is nothing but the waves that a port passes? Open lanes against a lane
for each depth. Line Q933.

The waves are those in the middle of an endless row, ../ohms/oh_load.py: a cell of two voxels, four contacts i, wave number k across the net and t from
depth to depth. A contact's angle A in the lane n is one that every wave picks up as it crosses there. A step that crosses and goes from n to n + 1 takes
half of its strength from either lane. The filled levels then answer to A with (per cell and depth, for waves of the field with wave number q and p)
  K0 = -C - sum over filled v and empty c of m* m / (E_c - E_v),     K2 = sum of m* m / (E_c - E_v)^3,
K0 for a steady angle and K2 for how fast it changes, squared; C is what the crossings gain at the contact and m = <c| J_i |v> with
  J_i = (1 + ports (cos t + cos(t + p))) (i T_i e^(ikR_i) - i T_i* e^(-i(k + q)R_i)).
Zero-point jitter of the angles: K2^(-1/2) (K2^(-1/2) K0 K2^(-1/2))^(-1/2) K2^(-1/2) / 2, for each wave of light by itself. Through a ring of six:
  open lanes            one angle for all depths, so p = 0 only and K times the number of depths that the net's 1/137 asks for
  a lane for each depth the mean over p, with K for one depth. Kirchhoff's law counts all lanes of a voxel together, so only p = 0 has light's free waves;
                        the others are held by the waves' steps from depth to depth.
All 24 kinds count with the square of their charges, 8 in all.

check             K0 on angles that are no field at all; light's speed for long waves against oh_load.py; a plain net against 10.72 over 137's place.
lanes S R TIED    the two jitters. MORE as in oh_load.py, wound unless given.   Writes out/lanes_<...>.json."""
import json, math, os, sys, time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import B, E4, VOLUME, endless, scaled           # noqa: E402

R = E4 - E4[0]                                               # from cell to cell
KINDS, MARK = 8, .495


def ring(q):
    """The three-contact ways round a ring of six, for wave numbers q: rows that add up the angles with their signs."""
    out = []
    for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
        a, b = np.exp(1j * q @ (R[i] - R[j])), np.exp(1j * q @ (R[k] - R[j]))
        c = np.zeros(q.shape[:-1] + (4,), complex)
        c[..., i], c[..., j], c[..., k] = 1 - b, b - a, a - 1
        out.append(c)
    return np.stack(out, -2)


def jitter(K0, K2, C):
    """Mean over the four rings of the square of the angle through a ring, for each wave number."""
    e, V = np.linalg.eigh(K2)
    h = (V / np.sqrt(e)[..., None, :]) @ V.conj().swapaxes(-1, -2)
    w, U = np.linalg.eigh(h @ K0 @ h)
    f = np.where(w > 1e-7 * w[..., -1:], 1 / np.sqrt(np.maximum(w, 1e-30)), 0.) / 2
    X = C @ h @ U
    return np.einsum("...ra,...a->...", abs(X) ** 2, f) / 4, w


class Row:
    """All levels of the endless row on a grid that a step q or p does not leave."""
    def __init__(self, M, P, kw):
        self.M, self.P, self.ports = M, P, kw["ports"]
        g = (np.arange(M) + .5) / M
        self.k = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1) @ B
        self.t = 2 * math.pi * (np.arange(P) + .5) / P
        T = endless(self.t, **kw)
        self.h = [T[1 + i][:, :4, 4:] / (1 + 2 * self.ports * np.cos(self.t))[:, None, None] for i in range(4)]
        self.h = np.array([x[0] for x in self.h])
        self.step = np.exp(1j * self.k @ R.T)                # M M M i
        H = np.zeros((M, M, M, P, 8, 8), complex) + T[0]
        across = np.einsum("xyzi,iab,t->xyztab", self.step, self.h, 1 + 2 * self.ports * np.cos(self.t))
        H[..., :4, 4:] += across
        H[..., 4:, :4] += across.conj().swapaxes(-1, -2)
        e, V = np.linalg.eigh(H)
        self.v, self.c, self.F, self.E = e[..., :4], e[..., 4:], V[..., :4], V[..., 4:]
        assert self.c.min() - self.v.max() > 0
        gain = np.einsum("xyztan,xyzi,iab,t,xyztbn->i", self.F[..., :4, :].conj(), self.step, self.h, 1 + 2 * self.ports * np.cos(self.t), self.F[..., 4:, :])
        self.C = 2 * gain.real / (M ** 3 * P)

    def K(self, q, p):
        """K0 and K2 for the field with wave number q (three whole numbers) and p (one), for one kind with the charge one."""
        roll = lambda a: np.roll(a, (-q[0], -q[1], -q[2], -p), (0, 1, 2, 3))
        a = 1 + self.ports * (np.cos(self.t) + np.cos(self.t + 2 * math.pi * p / self.P))
        one, two = np.einsum("xyzi,t->xyzti", self.step, a), np.einsum("xyzi,t->xyzti", np.roll(self.step, (-q[0], -q[1], -q[2]), (0, 1, 2)).conj(), a)
        K0, K2 = np.diag(-self.C).astype(complex), np.zeros((4, 4), complex)
        for here, there, low, high in ((self.F, roll(self.E), self.v, roll(self.c)), (self.E, roll(self.F), roll(self.v), self.c)):
            up = there[..., :4, :].conj().swapaxes(-1, -2)[..., None, :, :] @ self.h @ here[..., 4:, :][..., None, :, :]
            dn = there[..., 4:, :].conj().swapaxes(-1, -2)[..., None, :, :] @ self.h.conj().swapaxes(-1, -2) @ here[..., :4, :][..., None, :, :]
            m = 1j * (one[..., None, None] * up - two[..., None, None] * dn)                # x y z t i, there, here
            d = high[..., :, None] - low[..., None, :] if here is self.F else high[..., None, :] - low[..., :, None]
            m = np.moveaxis(m, -3, 0).reshape(4, -1)
            d = d.ravel()
            K0 -= (m.conj() / d) @ m.T / (self.M ** 3 * self.P)
            K2 += (m.conj() / d ** 3) @ m.T / (self.M ** 3 * self.P)
        return K0, K2

    def q(self, q):
        return np.array(q) / self.M @ B


def _start(*a):
    global ROW
    ROW = Row(*a)


def _one(job):
    q, p = job
    K0, K2 = ROW.K(q, p)
    x, w = jitter(KINDS * K0, KINDS * K2, ring(ROW.q(q)))
    return p, float(x), w.tolist()


def half(M):
    """One of each pair q, -q, with its share; q = 0 has no ring."""
    out = {}
    for q in np.ndindex(M, M, M):
        if any(q):
            o = tuple((-np.array(q)) % M)
            out[min(q, o)] = out.get(min(q, o), 0) + 1
    return out


def lanes(kw, M=6, P=6):
    qs = half(M)
    with Pool(4, _start, (M, P, kw)) as pool:
        r = pool.map(_one, [(q, p) for q in qs for p in range(P // 2 + 1)], chunksize=4)
    each = np.zeros(P // 2 + 1)
    for (q, n), i in zip(((q, n) for q, n in qs.items()), range(len(qs))):
        for p, x, w in r[i * (P // 2 + 1):(i + 1) * (P // 2 + 1)]:
            each[p] += n * x / M ** 3
    share = np.array([1 if p in (0, P / 2) else 2 for p in range(P // 2 + 1)]) / P
    return {"grid": [M, P], "through a ring, one depth's waves, by p": each.tolist(), "a lane for each depth": float(share @ each), "if nothing tied the lanes": float(each[0])}


def plain(M=8):
    """A net with one and the same store and stiffness everywhere, at one over its strength = 1."""
    g = np.stack(np.meshgrid(*[np.arange(M) / M] * 3, indexing="ij"), -1).reshape(-1, 3)[1:] @ B
    C = ring(g)
    w = np.linalg.svd(C, compute_uv=False)
    # per volume: store (4/3) / V on the electric side; stiffness from the rings for long waves, taken from the net itself
    q = np.array([[.02, 0, 0]])
    s = np.linalg.svd(ring(q), compute_uv=False)[0]
    # w^2 = stiffness s^2 / store; speed c = (stiffness / store)^(1/2) s / q.   1/alpha = 4 pi c times the electric store per volume
    unit = 4 * math.pi * (s[0] / .02) * (4 / 3) / VOLUME                                   # 1/alpha for store = stiffness = 1
    return float(np.sum(w) / M ** 3 / 4 / 2 * unit), [float(x / .02) for x in s]


def check():
    kw = {k: x for k, x in scaled(1.).items() if k != "j"}
    row, out = Row(6, 6, kw), {}
    worst = 0.
    for q in ((1, 0, 2), (3, 1, 0)):
        K0, K2 = row.K(q, 0)
        for g in (np.ones(4), np.exp(1j * R @ row.q(q))):
            worst = max(worst, np.max(abs(K0 @ g)) / np.max(abs(K0)))
    out["steady answer to angles that are no field, over the largest entry"] = float(worst)
    out["gain at each contact"] = row.C.tolist()
    big = Row(16, 8, kw)
    K0, K2 = big.K((1, 0, 0), 0)
    _, w = jitter(K0, K2, ring(big.q((1, 0, 0))))
    out["light's speed at the smallest q of a grid of 16"] = (np.sqrt(np.maximum(w, 0)) / np.linalg.norm(big.q((1, 0, 0)))).tolist()
    out["a plain net at strength one: square of the angle through a ring; its two speeds"] = plain()
    return out


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    if task == "check":
        out = check()
    else:
        s, r, x = map(float, sys.argv[2:5])
        kw = {k: y for k, y in scaled(s, r, sys.argv[5] if len(sys.argv) > 5 and not sys.argv[5].isdigit() else "wound", x).items() if k != "j"}
        out = lanes(kw, *(int(a) for a in sys.argv[5:] if a.isdigit()))
    out["seconds"] = round(time.time() - start, 1)
    print("_".join(sys.argv[1:]), json.dumps(out))
    json.dump(out, open(os.path.join(HERE, "out", ("lanes_" if task == "check" else "") + "_".join(sys.argv[1:]) + ".json"), "w"), indent=1)
