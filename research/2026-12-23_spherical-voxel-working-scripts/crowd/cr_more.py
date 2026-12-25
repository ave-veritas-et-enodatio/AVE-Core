"""Added after the fixed lines: which kind of state lies between the two changes when a contact has two lanes. Usage: cr_more.py <lanes>
Turns the ring of four grains by a quarter and reads off by what factor the state of least energy changes, and how much of it is made of ends. Writes kinds_<lanes>.json."""
import json, os, sys
import numpy as np
from cr_work import Block, U0, J0, run_block


def quarter(B):
    """The quarter turn: grain i to grain i+1 with a turning on the spot, found as the one that leaves every single-end move as it was."""
    H = B.one(.37); four = lambda i, j: H[4 * i:4 * i + 4, 4 * j:4 * j + 4]; I = np.eye(4); rows = []
    for i, j in ((0, 0), (0, 1), (1, 2), (2, 3), (3, 0)): a, b = four(i, j), four((i + 1) % 4, (j + 1) % 4); rows.append(np.kron(I, a.T) - np.kron(b, I))      # r a = b r
    u, s, v = np.linalg.svd(np.vstack(rows)); assert s[-1] < 1e-10; print("turnings that fit", int((s < 1e-10).sum())); r = v[-1].conj().reshape(4, 4); return r / abs(np.linalg.det(r)) ** .25


def turned(B, r, v):
    assert abs(r - np.diag(np.diag(r))).max() < 1e-9; ph = np.diag(r); v = v.reshape(B.dim, -1); o = np.zeros_like(v); w = v.shape[1]; bits = (B.st[:, None] >> np.arange(16)) & 1; q3 = bits[:, 12:].sum(1) - 2; new = np.zeros(B.dim, int); fac = np.ones(B.dim, complex)
    for p in range(16): new |= bits[:, p] << ((p + 4) % 16); fac *= np.where(bits[:, p], ph[p % 4], 1)
    fac = fac * (-1.) ** (bits[:, 12:].sum(1) * bits[:, :12].sum(1)); at = np.searchsorted(B.st, new)
    for q in range(-2, 3):
        s = np.where(q3 == q)[0]; a, b = max(0, q), w + min(0, q); o[at[s], a - q:b - q] += fac[s, None] * v[s, a:b]                   # contact 3 now holds what contact 2 held
    return o.ravel()


if __name__ == "__main__":
    lanes = int(sys.argv[1]); B = Block(lanes / 2, U0, J0); r = quarter(B); g = np.random.default_rng(2); x = g.normal(size=(B.size, 2)) @ [1, 1j]; x /= np.linalg.norm(x); y = g.normal(size=(B.size, 2)) @ [1, 1j]
    H = B.act(-2.); x *= np.tile(abs(B.m) < 5, B.dim); print("leaves the energy as it was to", abs(np.vdot(y, turned(B, r, H @ x)) - np.vdot(y, H @ turned(B, r, x))) / abs(np.vdot(y, H @ x))); out = []
    for K in [float(a) for a in sys.argv[2:]]:
        e, u = B.least(K, None, 3); row = {"K": K, "three lowest": e.tolist(), "factor under a quarter turn, in quarters": []}
        for n in range(3): z = np.vdot(u[:, n], turned(B, r, u[:, n])); row["factor under a quarter turn, in quarters"].append([abs(z), float(np.angle(z) / (np.pi / 2))])
        v = u[:, 0].reshape(B.dim, -1); row["grown on the voxels' side, of 8"] = float(np.vdot(v, B.cost @ v).real); row["jitter"] = float(np.sqrt((abs(v) ** 2 * B.n[3] ** 2).sum())); out.append(row); print(row, flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"kinds_{lanes}.json"), "w"), indent=1)
