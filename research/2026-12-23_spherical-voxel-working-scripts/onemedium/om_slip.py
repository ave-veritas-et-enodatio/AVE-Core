"""The medium whose voxel and gap are alike, slipped by one step (section 9DD), on the four-port net: what a pull and a magnet do to its electron and twin.
The net itself is pa_net.py of the partner step. Lengths in voxel radii, levels in v/R.
Usage: om_slip.py list <A> <strength> <weight> | dials <A> <strength>. Each writes <arguments>.json here."""
import json, math, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu, eigsh, LinearOperator
for p in (os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "partner")): sys.path.append(p)
from pa_net import Slipped
HERE = os.path.dirname(os.path.abspath(__file__))


class Worked:
    def __init__(self, s, side, g=None, pull=(1, 1, 1), want=14):
        self.s, self.R = s, s.R; g = s.g if g is None else g; self.fwd = [p * h.astype(complex) / 2j for p, h in zip(pull, s.hop)]
        self.mass = sp.diags(s.black * side); H = self.H = (sum(self.fwd) + sum(self.fwd).conj().T + g * self.mass).tocsc()
        at = 1.234e-4; self.lu = splu(H - at * sp.identity(s.N, format="csc"), permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=.01, options=dict(SymmetricMode=True)); self.at = at
        r = np.random.default_rng(1); v0 = r.normal(size=s.N) + 1j * r.normal(size=s.N)
        e, u = eigsh(H, want, sigma=at, OPinv=LinearOperator(H.shape, matvec=self.lu.solve, dtype=complex), v0=v0, ncv=60, tol=1e-13)
        o = np.argsort(abs(e)); self.e, u = e[o], u[:, o]; self.u, _ = np.linalg.qr(u); assert abs(H @ u - u * self.e).max() < 1e-9

    def weight(self): a = self.e[:8] * self.R; return float(a.max() - a.min()) / 2

    def electron(self):
        """The four upper of the eight levels: inertia, magnet. Sums over every level, those far away by a series."""
        low = self.u[:, :8]; e8 = np.array([(low[:, i].conj() @ (self.H @ low[:, i])).real for i in range(8)]); o = np.argsort(e8); low, e8 = low[:, o], e8[o]; dn, up = low[:, :4], low[:, 4:]; E = e8[4:].mean()
        inv = lambda v: np.column_stack([self.lu.solve(c) for c in v.T]); out = lambda v: v - low @ (low.conj().T @ v)
        W = [(1j * (f - f.conj().T)) @ up for f in self.fwd]; far = []
        for w in W:
            x, part = 0, -inv(out(w))
            for _ in range(80):
                part = out(part); x = x + part; part = (E - self.at) * inv(part)
                if np.abs(part).max() < 1e-13: break
            far.append(x)
        near = [dn.conj().T @ w for w in W]; S = lambda i, j: near[i].conj().T @ near[j] / (E - e8[:4].mean()) + W[i].conj().T @ far[j]
        iner = [np.linalg.eigvalsh(up.conj().T @ (-(f + f.conj().T) @ up) + S(i, i) + S(i, i).conj().T).tolist() for i, f in enumerate(self.fwd)]
        mom = [np.linalg.eigvalsh(-1j * (S(i, j) - S(j, i))).tolist() for i, j in ((1, 2), (2, 0), (0, 1))]
        c2 = [float(np.trace(a.conj().T @ a).real / 4) for a in near]; push = [float(np.mean(q)) for q in iner]
        g = [[2 * m / push[0] for m in q] for q in mom]
        return {"weight": self.weight(), "levels": (self.e[:8] * self.R).tolist(), "next": float(abs(self.e[8]) * self.R), "speed between the eight": np.sqrt(c2).tolist(), "one over inertia x weight / speed^2": [[float(v * E / np.mean(c2)) for v in q] for q in iner], "g of the four, along each axis": g}
