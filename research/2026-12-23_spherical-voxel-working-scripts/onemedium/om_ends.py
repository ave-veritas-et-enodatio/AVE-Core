"""The medium of line ends on the four-port net: the four lowest ways an end can stand, for both charges, eight states to a place of a cubic grain.
Lengths in grain steps inside the code and in voxel radii in every output. Levels in v/R, with v = D/3 the top speed along a flat wall.
H = A tz - M tz rz + D c tx rx + (D/3) sin(k_i) tx rz s_i, A = M + K + (2/3)(L + 2W) sum(1 - cos k_i), c = sum(cos k_i)/3; K differs between voxel and gap.
Usage: om_ends.py plain | weight <R> | list <R> <weight> | dials <R> | equal <R>. Each writes <arguments>.json here."""
import json, math, os, sys, time
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu, eigsh, LinearOperator

HERE = os.path.dirname(os.path.abspath(__file__))
P = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def three(a, b, c): return np.kron(np.kron(P[a], P[b]), P[c])                                  # charge, way to lie to the flow, spin
TZ, HOLD, PAIR, RUN = three(3, 0, 0), three(3, 3, 0), three(1, 1, 0), [three(1, 3, i) for i in (1, 2, 3)]
USUAL = {"M": 6., "D": 3., "LW": 3., "low": -.5, "high": .5}                                   # LW = L + 2 W; low and high: the cost of an end in voxels and in gaps


def cost(e, M, D):
    """K, the cost without pair-making, for a lightest end at rest that costs e."""
    return math.sqrt((M + e) ** 2 - D ** 2) - M


class Ends:
    def __init__(self, R, stretch=0., **change):
        """stretch: the steps along the first axis are weaker by that share."""
        m = self.m = 2 * R; self.R = float(R); self.s = {**USUAL, **change}; self.pull = (1 - stretch, 1., 1.)
        i, j, l = np.meshgrid(np.arange(2 * m), np.arange(m), np.arange(m), indexing="ij"); self.n = np.c_[i.ravel(), j.ravel(), l.ravel()]; self.N = len(self.n)
        self.step = [sp.csr_matrix((np.ones(self.N), (np.arange(self.N), self.index(self.n + e))), (self.N, self.N)) for e in np.eye(3, dtype=int)]
        x = self.n * math.pi / m; c, s = np.cos(x), np.sin(x); self.F = c.prod(1) - s.prod(1)
        g = np.stack([-s[:, a] * c[:, (a + 1) % 3] * c[:, (a + 2) % 3] - c[:, a] * s[:, (a + 1) % 3] * s[:, (a + 2) % 3] for a in range(3)], 1)
        self.slope = np.linalg.norm(g, axis=1) * math.pi / m

    def index(self, n):
        """The place of a grain point inside the repeat (m,m,0), (m,0,m), (0,m,m)."""
        m, i, j, l = self.m, n[:, 0].copy(), n[:, 1].copy(), n[:, 2].copy()
        q = l // m; l -= q * m; j -= q * m; q = j // m; j -= q * m; i -= q * m
        return ((i % (2 * m)) * m + j) * m + l

    def side(self, c): return np.clip((self.F - c) / np.maximum(self.slope, 1e-9) * 2, -1, 1)   # +1 in voxels, -1 in gaps, evenly over one grain
    def share(self, c): return float((1 + self.side(c).mean()) / 2)

    def at_share(self, want):
        lo, hi = -.9, .9
        for _ in range(60):
            c = (lo + hi) / 2; lo, hi = (c, hi) if self.share(c) > want else (lo, c)
        return c

    def parts(self, f):
        s = self.s; Kv, Kg = cost(s["low"], s["M"], s["D"]) if "Kv" not in s else s["Kv"], cost(s["high"], s["M"], s["D"]) if "Kg" not in s else s["Kg"]
        K = Kg + (Kv - Kg) * (1 + f) / 2; b = 2 / 3 * s["LW"]; one = sp.diags(np.ones(self.N))
        rest = sp.kron(sp.diags(s["M"] + K + b * sum(self.pull)), TZ) - sp.kron(one, s["M"] * HOLD)
        go = [p * (-b / 2 * TZ + s["D"] / 6 * PAIR + s["D"] / 6j * RUN[i]) for i, p in enumerate(self.pull)]            # the part that goes with one step forward
        return rest.tocsc(), [sp.kron(t, h).tocsc() for t, h in zip(self.step, go)]

    def half(self, f):
        """H turned so that the matrix it changes sign with, ty, is (1, -1). Then H = [[0, B], [B+, 0]] and the levels are plus and minus the singular values of B."""
        rest, go = self.parts(f); i4, i4n = np.arange(4), np.arange(4)
        L, Rr = np.kron(LEFT, np.eye(4)), np.kron(RIGHT, np.eye(4))
        a, b = sp.kron(sp.identity(self.N), L, format="csc"), sp.kron(sp.identity(self.N), Rr, format="csc")
        return (a @ rest @ b).tocsc(), [(a @ g @ b).tocsc() for g in go], [(a @ g.conj().T.tocsc() @ b).tocsc() for g in go]

    def turn(self):
        """Turned inside out about the neck between two voxels, with the sign of the way to lie to the flow."""
        t = self.index(-self.m // 2 - self.n); assert np.array_equal(self.F[t].round(12), self.F.round(12))
        return sp.kron(sp.csr_matrix((np.ones(self.N), (np.arange(self.N), t)), (self.N, self.N)), np.kron(P[3], P[0]), format="csc")


LEFT, RIGHT = np.array([[1, -1j]]) / math.sqrt(2), np.array([[1], [-1j]]) / math.sqrt(2)          # <ty = +1| and |ty = -1>


class Worked:
    """One medium with its boundary: the four levels nearest nought, and what a pull or a magnet does to them."""

    def __init__(self, s, f, want=6):
        self.s, self.R = s, s.R; rest, fwd, back = s.half(f); self.B = (rest + sum(fwd) + sum(back)).tocsc(); n = self.n = self.B.shape[0]
        order = np.argsort(s.n @ np.array([1., 0, 0]) * 0 + cut(s), kind="stable"); self.p = (order[:, None] * 4 + np.arange(4)).ravel(); self.q = np.argsort(self.p)
        self.lu = splu(self.B[self.p][:, self.p].tocsc(), permc_spec="NATURAL", diag_pivot_thresh=.001, options=dict(SymmetricMode=True))
        T = s.turn(); K = (T @ self.B).tocsr(); assert abs(K - K.conj().T).max() < 1e-10                    # the signed levels: K is its own mirror
        r = np.random.default_rng(1); v0 = r.normal(size=n) + 1j * r.normal(size=n)
        e, u = eigsh(LinearOperator((n, n), matvec=lambda v: self.solve(T.T @ v), dtype=complex), want, which="LM", v0=v0, ncv=30, tol=1e-12); e = 1 / e; o = np.argsort(abs(e)); self.e, self.u = e[o], u[:, o]
        assert abs(K @ self.u - self.u * self.e).max() < 1e-8; self.K, self.T, self.fwd, self.back = K, T, fwd, back

    def solve(self, v): return self.lu.solve(np.asarray(v, complex)[self.p])[self.q]
    def solve_back(self, v): return self.lu.solve(np.asarray(v, complex)[self.p], "H")[self.q]

    def electron(self):
        """Weight with its sign, the next level, inertia times top speed squared over weight, and g. Sums over every level of the medium: those far away by a series."""
        w = self.e[:2].mean(); E = abs(w); sg = np.sign(w); y = np.linalg.qr(self.u[:, :2])[0]; x = sg * (self.T @ y); n = self.n   # B y = w T y
        up, dn = np.vstack([x, y]) / math.sqrt(2), np.vstack([x, -y]) / math.sqrt(2); low = np.hstack([up, dn]); Z = [None] * 3; V2 = [None] * 3
        def H(v): return np.vstack([self.B @ v[n:], self.B.conj().T @ v[:n]])
        def inv(v): return np.vstack([np.column_stack([self.solve_back(c) for c in v[n:].T]), np.column_stack([self.solve(c) for c in v[:n].T])])
        assert abs(H(low) - low * np.array([E, E, -E, -E])).max() < 1e-7
        def vel(i, v, order=1):
            a, b = self.fwd[i], self.back[i]; m = (1j * (a - b) if order == 1 else -(a + b)).tocsr(); return np.vstack([m @ v[n:], m.conj().T @ v[:n]])
        out = lambda v: v - low @ (low.conj().T @ v)
        W = [vel(i, up) for i in range(3)]; far = []
        for i in range(3):
            t = out(W[i]); x_ = 0; part = -inv(t)
            for _ in range(60):
                part = out(part); x_ = x_ + part; part = E * inv(part)
                if np.abs(part).max() < 1e-13: break
            far.append(x_)                                                                         # (E - H)^-1 on all levels but the four
        near = [dn.conj().T @ w_ for w_ in W]
        S = lambda i, j: near[i].conj().T @ near[j] / (2 * E) + W[i].conj().T @ far[j]
        inertia = [np.linalg.eigvalsh((up.conj().T @ vel(i, up, 2)) + S(i, i) + S(i, i).conj().T).tolist() for i in range(3)]
        mom = [np.linalg.eigvalsh(-1j * (S(i, j) - S(j, i))).tolist() for i, j in ((1, 2), (2, 0), (0, 1))]
        c = [float(np.sqrt(np.trace(a.conj().T @ a).real / 2)) for a in near]
        push = np.mean(inertia); g = 2 * np.mean([(m[1] - m[0]) / 2 for m in mom]) / push
        return {"weight": float(w * self.R), "the two agree to": float(abs(self.e[0] - self.e[1]) * self.R), "next": float(abs(self.e[2]) * self.R), "speed between the four": c, "one over inertia": inertia, "moments": mom, "g": float(g), "inertia x speed^2 / weight": float(np.mean(np.square(c)) / push / E)}


def cut(s):
    """An order of the places that keeps the elimination small: cut the block in two again and again, the cut last."""
    pos = s.n; rank = np.zeros(len(pos))
    where = {tuple(p): i for i, p in enumerate(pos)}; nb = np.stack([s.index(pos + d) for e in np.eye(3, dtype=int) for d in (e, -e)], 1); out = []
    def go(ids):
        if len(ids) <= 8: out.extend(ids); return
        # breadth-first layers from a far place; cut at the middle layer
        inside = set(ids)
        def layers(a):
            lay, seen = [[a]], {a}
            while True:
                nxt = []
                for i in lay[-1]:
                    for j in nb[i]:
                        if j in inside and j not in seen: seen.add(j); nxt.append(j)
                if not nxt: return lay, seen
                lay.append(nxt)
        lay, seen = layers(ids[0]); lay, seen = layers(lay[-1][0])
        if len(seen) < len(ids): go(list(seen)); go([i for i in ids if i not in seen]); return
        if len(lay) < 3: out.extend(ids); return
        cs = np.cumsum([len(q) for q in lay]); best = min(range(1, len(lay) - 1), key=lambda t: len(lay[t]) * 4 + abs(cs[t] - len(ids) / 2))
        a = [i for q in lay[:best] for i in q]; b = [i for q in lay[best + 1:] for i in q]; go(a); go(b); out.extend(lay[best])
    go(list(range(len(pos)))); rank[out] = np.arange(len(out)); return rank
