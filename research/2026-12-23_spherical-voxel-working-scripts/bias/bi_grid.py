"""Q1109 to Q1111. Linked or locked.

Q1109. A closed block of eight voxels of the four-port net: every voxel of one kind touches all four of the other kind, 16 contacts. On each voxel sits a whole count n that costs (U/2) n^2, and on each contact one count can hop with strength J:  H = (U/2) sum n^2 - J sum cos(phi_i - phi_j).
The lowest state does not change when like voxels change places, so it is worked with 4 + 4 alike voxels: how many of them hold which count. Exact up to `top` counts more or less on a voxel. One voxel by itself then has no phases, only odds p(n), and its uncertainty is -sum p log2 p.
Q1110. If every voxel had a state of its own: each wave that rests on a free shift obeys  rate <= <[P,[H,P]]>/(2 <P P>)  for its push P. In a product state <P P> does not depend on the wave number.
Q1111. One voxel in the average field of its neighbors, to the fourth order: level^2 = 6 x (how far above the edge) / (self-push x d^2)."""
from bi_lib import *
from itertools import combinations_with_replacement
import scipy.sparse as ss
from scipy.sparse.linalg import eigsh
import st_voxel as sv


class Block:
    def __init__(self, top, each=4):
        self.each, self.top = each, top; lev = list(range(-top, top + 1)); st = list(combinations_with_replacement(range(len(lev)), each)); where = {s: i for i, s in enumerate(st)}
        self.occ = np.array([[s.count(l) for l in range(len(lev))] for s in st]); self.lev = np.array(lev); self.q = self.occ @ self.lev; self.own = .5 * self.occ @ self.lev ** 2
        r, c, v = [], [], []
        for i, s in enumerate(st):
            for l in range(len(lev) - 1):
                if self.occ[i, l]:                                                                # one voxel goes from count l to l+1
                    t = list(s); t.remove(l); t.append(l + 1); r.append(where[tuple(sorted(t))]); c.append(i); v.append(math.sqrt(self.occ[i, l] * (self.occ[i, l + 1] + 1)))
        self.up = ss.csr_matrix((v, (r, c)), shape=(len(st),) * 2)

    def lowest(self, J, total):
        n = len(self.q); Q = (self.q[:, None] + self.q[None, :]).ravel(); keep = np.flatnonzero(Q == total)
        if not hasattr(self, "hop"): self.hop, self.diag = {}, (self.own[:, None] + self.own[None, :]).ravel()
        if total not in self.hop:
            K = ss.kron(self.up, self.up.T, format="csr"); K = K + K.T; self.hop[total] = K[keep][:, keep]
        if J:
            w, v = eigsh(ss.diags(self.diag[keep]) - J / 2 * self.hop[total], k=1, which="SA", tol=1e-13); v = v[:, 0]
        else:                                                                                     # nothing hops: every state stands by itself, the lowest is read off
            w = [self.diag[keep].min()]; v = (self.diag[keep] == w[0]).astype(float); v /= math.sqrt(v.sum())
        x = np.zeros(n * n); x[keep] = v; x = x.reshape(n, n)
        p = ((x ** 2).sum(1) @ self.occ + (x ** 2).sum(0) @ self.occ) / 2 / self.each
        return float(w[0]), p


def bits(p): p = p[p > 1e-300]; return abs(float((p * np.log2(p)).sum()))


def by_brute_force(J, top=1, total=0):
    """Check on all states of eight voxels, no use made of their likeness."""
    m = 2 * top + 1; codes = np.arange(m ** 8); n = np.stack([codes // m ** i % m for i in range(8)], 1) - top; keep = np.flatnonzero(n.sum(1) == total); n = n[keep]; back = -np.ones(m ** 8, int); back[keep] = np.arange(len(keep)); H = ss.diags(.5 * (n ** 2).sum(1).astype(float)).tocsr()
    for i in range(4):
        for j in range(4, 8):
            ok = np.flatnonzero((n[:, i] < top) & (n[:, j] > -top)); to = back[keep[ok] + m ** i - m ** j]; T = ss.csr_matrix((np.ones(len(ok)), (to, ok)), shape=(len(keep),) * 2); H = H - J / 2 * (T + T.T)
    w, v = eigsh(H, k=1, which="SA", tol=1e-13); p = np.array([(v[:, 0] ** 2)[n[:, 0] == c].sum() for c in range(-top, top + 1)])
    return float(w[0]), p


def edge_by_averages(ports): return 1 / (2 * ports)                                               # one voxel's answer to a push h cos(phi) is 2h/U


if __name__ == "__main__":
    out = {}; B, B4 = Block(5), Block(4); edge = edge_by_averages(4); out["edge by averages, J/U, for 4, 6, 3 ports"] = [edge_by_averages(z) for z in (4, 6, 3)]
    rows = {}
    for f in (.02, .05, .1, .2, .35, .5, .7, 1., 1.4, 2., 3., 4., 6., 8., 12., 16.):
        J = f * edge; e0, p = B.lowest(J, 0); e1, _ = B.lowest(J, 1)
        rows["%g" % f] = {"uncertainty of one voxel, bits": bits(p), "odds of a count other than nought": float(1 - p[B.top]), "cost of one more count, U": e1 - e0, "spread of the count": float(p @ B.lev ** 2)}
    out["block of eight, by J over the edge by averages"] = rows
    e4, p4 = B4.lowest(8 * edge, 0); out["check: up to 4 in place of 5 counts at 8 times the edge, bits"] = [bits(p4), rows["8"]["uncertainty of one voxel, bits"]]
    B1 = Block(1); a, b = B1.lowest(.5 * edge, 0), by_brute_force(.5 * edge); out["check: all 1,107 states one by one, up to 1 count, energy and bits"] = [[a[0], bits(a[1])], [b[0], bits(b[1])]]
    out["no hop at all, bits"] = bits(B.lowest(0., 0)[1])
    # half the edge by hand: each contact lets a pair go with amplitude J/(2U) each way
    x = .5 * edge / 2; out["at half the edge, to the second order, by hand: odds and bits"] = [8 * x * x, bits(np.array([1 - 8 * x * x, 4 * x * x, 4 * x * x]))]

    # Q1110
    sizes = {**SPACINGS, "Planck length": 1.616255e-35}; lam = 1.
    mean_square = {net: float(plain(net, 24).mean()) for net in ROOM}; out["mean square rate of plain waves, (c/a)^2"] = mean_square
    out["bound for voxels with a state of their own: rate over c k at one metre"] = {w: 1 / math.sqrt(6) * 2 * math.pi * d / lam for w, d in sizes.items()}
    k = 2 * math.pi / 24; X = plain("six ports", 24); out["check on the joint state, six ports, longest wave of 24: rate, and bound from the joint state's own noise"] = [2 * math.sin(k / 2), (2 * math.sin(k / 2)) ** 2 / (2 * (2 * math.sin(k / 2)) / 2)]

    # Q1111
    turn4, turn2 = ([0, 3, 8], [.5, .5]), None
    chi, u, time = sv.answer(*turn4); push4 = sv.push(chi, u, time)
    # a turn in a plane: levels n^2/2 in U, cos joins neighbors with 1/2 each way; energy -h^2/U + (7/4) h^4/U^3
    chi2, u2, time2 = 2., 7 / 4, 2 * 2 * .25 / .5 ** 3; push2 = sv.push(chi2, u2, time2)
    n = np.arange(-8, 9); C = (np.eye(17, k=1) + np.eye(17, k=-1)) / 2; low = lambda h: np.linalg.eigvalsh(np.diag(n ** 2 / 2.) - h * C)[0]; hs = np.array([.01, .02, .03]); fit = np.linalg.solve(np.stack([hs ** 2, hs ** 4, hs ** 6], 1), np.array([low(h) for h in hs])); out["check, a turn in a plane: -1 and 7/4"] = [float(fit[0]), float(fit[1])]
    def order(z, delta):                                                                             # solve the average itself: order against distance from the edge
        J = edge_by_averages(z) * (1 + delta); s = .5
        for _ in range(200000):
            w, U = np.linalg.eigh(np.diag(n ** 2 / 2.) - z * J * s * C); t = float(U[:, 0] @ C @ U[:, 0])
            if abs(t - s) < 1e-13: break
            s = t
        return s * s / delta
    out["check: order squared over distance from the edge, 8/7 close to it"] = order(4, 1e-3)
    out["self-push at the edge: a turn in a plane, in four directions"] = [push2, push4]
    out["how close to the edge for 246.2 GeV, by averages"] = {w: {"a turn in four directions": push4 * (V * d / HC) ** 2 / 6, "a turn in a plane": push2 * (V * d / HC) ** 2 / 6, "from the ripple's weight, for any stuff": (MH * d / HC) ** 2 / 12} for w, d in sizes.items()}
    out["reach of the weak push, m, and of light at the least (rest weight under 1e-18 eV)"] = [HC / MW, 1.973269804e-7 / 1e-18]
    save("grid", out)
