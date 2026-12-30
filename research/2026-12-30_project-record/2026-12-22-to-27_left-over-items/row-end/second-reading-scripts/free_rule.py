"""Which rule for the signs would a small piece of foam pick? Firm contacts, units add up at crossings.

Every wall's move may carry any phase that reads the lines at the other ports of its two voxels (nothing else). The lowest level is brought down
from random starts by following its slope, and set beside the two clean rules (no exclusion; exclusion read from the lines).
Usage: free_rule.py <corner|even|swap|bubble> <price of an end> <price of a line times 3 prices> <starts> <seed> [no units]
"""
import itertools
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
from scipy.optimize import minimize
from firm import *


def bubble():
    """a small four-sided bubble where four voxels meet: one in the middle, four round it, all touching"""
    out = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    return np.r_[[[0, 0, 0]], out], list(itertools.combinations(range(5), 2))


ALL = {"corner": (corner(), K4), "even": (corner(False), K4), "swap": swap_piece(), "bubble": bubble()}


class Free:
    def __init__(self, P, E, m):
        self.P = P
        mv = P.moves()
        rows, cols, vals, which = [], [], [], []
        key = {}
        ex = {}
        for w, c, to, M in mv:
            i, j = P.walls[w]
            seen = (w, c & (P.mask[i] | P.mask[j]) & ~(1 << w))
            q = key.setdefault(seen, len(key))
            ex[q] = P.before(c, w)
            r, k = np.meshgrid(np.arange(M.shape[0]) + P.start[to], np.arange(M.shape[1]) + P.start[c], indexing="ij")
            rows.append(r.ravel()); cols.append(k.ravel()); vals.append(M.ravel()); which.append(np.full(M.size, q))
        self.r, self.c, self.v, self.q = map(np.concatenate, (rows, cols, vals, which))
        keep = np.abs(self.v) > 1e-13
        self.r, self.c, self.v, self.q = self.r[keep], self.c[keep], self.v[keep], self.q[keep]
        self.count = len(key)
        self.exclusion = np.array([np.pi * ex[q] for q in range(self.count)])
        self.d = np.repeat(E * P.ends + m * P.nlines, P.dim).astype(float)
        self.last = None

    def level(self, phi):
        n = self.P.total
        up = sp.csr_matrix((self.v * np.exp(1j * phi[self.q]), (self.r, self.c)), (n, n))
        H = sp.diags(self.d) - up - up.conj().T
        if n < 700:
            e, u = np.linalg.eigh(H.toarray())
            return e[0], u[:, 0], e[:4]
        v0 = self.last if self.last is not None else np.random.default_rng(1).normal(size=n) + 0j
        e, u = spl.eigsh(H.tocsr(), k=2, which="SA", v0=v0, tol=1e-9, ncv=30)
        o = np.argsort(e)
        self.last = u[:, o[0]] + 1e-3 * u[:, o[1]]
        return e[o[0]], u[:, o[0]], e[o]

    def f(self, phi):
        e, u, _ = self.level(phi)
        z = u[self.r].conj() * self.v * np.exp(1j * phi[self.q]) * u[self.c]
        g = np.bincount(self.q, weights=(2 * z.imag), minlength=self.count)       # d/dphi of -2 Re z
        return e, g


if __name__ == "__main__":
    name, E, m3, starts, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    units = len(sys.argv) < 7
    P = Firm(*ALL[name], rows=units)
    F = Free(P, E, m3 / (3 * E))
    plain, excl = F.level(np.zeros(F.count))[0], F.level(F.exclusion)[0]
    rng = np.random.default_rng(seed)
    got = []
    for s in range(starts):
        F.last = None
        r = minimize(F.f, rng.uniform(0, 2 * np.pi, F.count), jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-13, gtol=1e-8))
        got.append(r.fun)
    got = np.sort(got)
    # is exclusion a resting place, and does the slope lead away from it after a small push?
    F.last = None
    push_ = minimize(F.f, F.exclusion + rng.normal(scale=.3, size=F.count), jac=True, method="L-BFGS-B", options=dict(maxiter=600, ftol=1e-13, gtol=1e-8)).fun
    print("%-7s %s price %4.1f line %.2f/3E | phases %d states %d | no exclusion %.6f, exclusion %.6f | from random starts: lowest %.6f, hits within 1e-6 of it %d of %d, highest %.6f | from exclusion after a push %.6f" % (
        name, "units" if units else "no units", E, m3, F.count, P.total, plain, excl, got[0], (got < got[0] + 1e-6).sum(), starts, got[-1], push_), flush=True)
