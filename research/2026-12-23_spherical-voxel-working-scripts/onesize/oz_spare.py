"""Rules that spare the short waves as well (added after). A rule fitted to long waves alone may stir up the short ones, and those are what light's own drag on a
voxel is made of. For one voxel: the S that makes  inertia lent by light + price x what is taken off the slowing at an inertia of 0.9  least, always with even
fields exactly even. A price of nought asks for the lightest voxel, a high one for the best long waves.
Worked by conjugate gradients, since both parts are cheap to apply: what is taken off needs S only on the long waves, the inertia needs CX^T S B on all short ones.

oz_spare.py kind voxels first count voxels_each reach price,price,...     writes out/spare_<kind>_<voxels>_<first>_<reach>.json"""
import json
import os
import sys
import time
from multiprocessing import Pool

import oz_lib as oz                                                                                           # first: it holds numpy to one core each
import numpy as np
from oz_drag import still


class Voxel:
    def __init__(self, net, i, reach, longs, quiet, at=0.9):
        self.net, self.i = net, i
        self.q, self.S0, _ = net.rule(i)
        e, f, Z = self.q["e"], self.q["f"], self.q["Z"]
        self.e, self.f = e, f
        self.Z = Z * 1.0 if reach == 1 else np.ones_like(Z, float)
        self.F, self.A = net.F[f], net.Avec[e]
        ne, nf = self.Z.shape
        M = np.zeros((3 * (ne + nf),) * 2)
        ee = np.einsum("ef,fi,fj->eij", self.Z, self.F, self.F)
        ff = np.einsum("ef,ei,ej->fij", self.Z, self.A, self.A)
        for m in range(ne):
            M[3 * m:3 * m + 3, 3 * m:3 * m + 3] = ee[m]
        for m in range(nf):
            j = 3 * (ne + m)
            M[j:j + 3, j:j + 3] = ff[m]
        X = np.einsum("ef,fi,ej->eifj", self.Z, self.F, self.A).reshape(3 * ne, 3 * nf)
        M[:3 * ne, 3 * ne:], M[3 * ne:, :3 * ne] = X, X.T
        w, v = np.linalg.eigh(M)
        on = w > 1e-10 * w[-1]
        self.back = (v[:, on] / w[on]) @ v[:, on].T
        # long waves
        rate, u2 = oz.sway(at)
        self.long = []
        for k, (w, X, R) in longs:
            B, CX = R @ X, net.S0[:, None] * X
            pe, pf = np.exp(-1j * (self.q["mid"] @ k)), np.exp(1j * (self.q["ctr"] @ k))
            m = np.arange(len(w)) > 1
            wn = w[m]
            c = u2 * rate / (rate + wn) / ((k @ k) ** 2 * 2 * 2 * len(longs))
            for o in (0, 1):
                self.long.append(dict(b=B[f, o] * pf, x=CX[e, o].conj() * pe, CX=(pe.conj()[:, None] * CX[e][:, m]), B=(pf[:, None] * B[f][:, m]), wn=wn, w0=w[o],
                                      K=(B[:, o].conj() * net.dK[:, i].T) @ B[:, m], C=(X[:, o].conj() * net.dC[:, i].T) @ X[:, m], rK=np.sqrt(c) / wn, rC=np.sqrt(c) * w[o]))
        # all waves without a twist
        w, X, R = quiet
        self.w, self.root = w, np.sqrt(np.outer(w, w))
        self.den = 0.5 * (w[:, None] + w[None, :]) ** -1.5
        B = R @ X
        self.L0, self.B0 = (net.S0[:, None] * X)[e], B[f]
        self.C0 = [(X.T * net.dC[:, i, d]) @ X for d in range(3)]
        self.K0 = [(B.T * net.dK[:, i, d]) @ B for d in range(3)]

    def even(self, S):
        """S without what would move even fields"""
        a = np.concatenate([(S @ self.F).ravel(), (S.T @ self.A).ravel()])
        lam = self.back @ a
        ne = len(self.e)
        l, m = lam[:3 * ne].reshape(-1, 3), lam[3 * ne:].reshape(-1, 3)
        return S - self.Z * (l @ self.F.T + self.A @ m.T)

    def misses(self, S, d=None):
        """what is left over, on long waves and on all short ones; with d the part that S does not make is added"""
        out = []
        for g in self.long:
            s1, h0 = (S @ g["b"]).conj(), g["x"] @ S
            p, h = s1 @ g["CX"], h0 @ g["B"]
            K, C = p * g["wn"] ** 2 + g["w0"] ** 2 * h, p + h
            if d is not None:
                K, C = K + g["K"][d], C + g["C"][d]
            out.append((K * g["rK"], C * g["rC"]))
        Y = self.L0.T @ (S @ self.B0)
        C, K = Y + Y.T, self.w[:, None] ** 2 * Y + Y.T * self.w[None, :] ** 2
        if d is not None:
            C, K = C + self.C0[d], K + self.K0[d]
        return out, (self.root * C + K / self.root) * self.den

    def turned_back(self, out, V):
        """the other way: misses -> S"""
        G = np.zeros_like(self.Z)
        for g, (K, C) in zip(self.long, out):
            K, C = K * g["rK"], C * g["rC"]
            a, b = (K * g["wn"] ** 2 + C), (g["w0"] ** 2 * K + C)
            G += np.real(np.outer(g["CX"].conj() @ a, g["b"])) + np.real(np.outer(g["x"].conj(), g["B"].conj() @ b))
        V = V * self.den
        a, b = V * self.root, V / self.root
        return G, self.L0 @ (a + a.T + self.w[:, None] ** 2 * (b + b.T)) @ self.B0.T

    def best(self, price, steps=250):
        """for each direction: S, what it takes at 0.9 and the inertia lent"""
        S, takes, lent = np.zeros(self.Z.shape + (3,)), 0.0, []
        for d in range(3):
            s = self.S0[:, :, d].copy()
            grad = lambda s, d=None: (lambda o, V: (lambda a, b: self.even(self.Z * (price * a + b)))(*self.turned_back(o, V)))(*self.misses(s, d))
            r = -grad(s, d)
            p, rr = r.copy(), (r * r).sum()
            r0 = rr
            for _ in range(steps):
                Ap = grad(p)
                a = rr / (p * Ap).sum()
                s += a * p
                r -= a * Ap
                new = (r * r).sum()
                if new < 1e-10 * r0:
                    break
                p, rr = r + new / rr * p, new
            S[:, :, d] = s
            out, V = self.misses(s, d)
            takes += sum((np.abs(K) ** 2).sum() + (np.abs(C) ** 2).sum() for K, C in out)
            lent.append(float((V ** 2).sum()))
        return S, takes, lent


def one(job):
    kind, n, seed, many, reach, prices = job
    x, side = oz.foams(kind, n, 1, seed)[0]
    net = oz.Net(x, side)
    rng = np.random.default_rng(1000 + seed)
    longs = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(rng, 9)]
    others = [(0.1 * d, net.light_waves(0.1 * d)) for d in oz.ways(np.random.default_rng(9000 + seed), 3)]
    rest = float(np.mean([(1 - W[0][:2] / 0.1) / 0.01 for _, W in longs]))
    quiet, rows = still(net), []
    for i in ([0] if kind == "kelvin" else rng.permutation(n)[:many]):
        v = Voxel(net, i, reach, longs, quiet)
        for price in prices:
            S, takes, lent = v.best(price)
            m = 1 / np.mean(1 / np.array(lent))
            rows.append(dict(price=price, takes=n * takes, inertia=lent, takes_elsewhere=n * oz.takes(net, i, v.q, S, others, 0.9),
                             takes_at={str(M): n * oz.takes(net, i, v.q, S, others, M) for M in (3.0, 6.0, 12.0)}, takes_at_own=n * oz.takes(net, i, v.q, S, others, m), own=float(m)))
    return dict(seed=seed, rest=rest, rows=rows)


if __name__ == "__main__":
    kind, n, first, count, many, reach = sys.argv[1], *map(int, sys.argv[2:7])
    prices = [float(p) for p in sys.argv[7].split(",")]
    t0 = time.time()
    with Pool(4) as pool:
        got = pool.map(one, [(kind, n, s, many, reach, prices) for s in range(first, first + count)], chunksize=1)
    json.dump(got, open(os.path.join(oz.OUT, f"spare_{kind}_{n}_{first}_{reach}.json"), "w"), indent=1)
    rest = np.mean([g["rest"] for g in got])
    print(f"{kind}, {count} foams of {n}, {many} voxels each, reach {reach}: slowing at rest {rest:.4f}; {time.time() - t0:.0f} s")
    for p in prices:
        r = [r for g in got for r in g["rows"] if r["price"] == p]
        m = lambda f: np.mean([f(q) for q in r])
        own = 1 / np.mean([1 / q["own"] for q in r])
        print(f"  price {p:8.3g}: takes {m(lambda q: q['takes']):.4f} at 0.9 ({m(lambda q: q['takes_elsewhere']):.4f} on other directions), {m(lambda q: q['takes_at']['3.0']):.4f} at 3; "
              f"light lends {own:.2f} by the mean of the inverse (middle {np.median([q['own'] for q in r]):.2f}), and with that inertia it takes {m(lambda q: q['takes_at_own']):.4f}")
