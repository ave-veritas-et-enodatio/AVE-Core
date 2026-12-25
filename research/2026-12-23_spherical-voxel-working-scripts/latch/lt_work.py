"""The electron's latch. Usage: lt_work.py block <share of all moves> | block | plain | rest | pull <points> <offset 0 or 1>
block: Q277 (one file for each share, then together); plain: Q278; rest: Q279; pull: Q280. Media of the folder single/ (sg_ends.py) and, for the block, onemedium/ (om_ends.py).
Energies in hbar v/a, lengths in grains. Writes <arguments>.json here."""
import glob, itertools, json, math, os, sys, time
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE] + [os.path.join(HERE, "..", f) for f in ("onemedium", "single")]
M, D, LW, C0 = 6., 3., 3., .733; U0, J0 = 4 * math.pi * C0 / 137.036, C0 * 137.036 / 4 / math.pi


class Block:
    """One ring of four grains; share: what is left of every move; ends: how many of the 16 places are filled (8: the empty medium); fixed: grain that holds a fixed opposite charge."""
    def __init__(self, share, ends, fixed=None, reach=8):
        from om_ends import TZ, HOLD, PAIR, RUN, cost
        X = np.kron(np.kron(np.diag([1, -1]), np.diag([1, -1])), np.diag([1, -1])); keep = np.where(np.diag(X) > 0)[0]; h = lambda A: A[np.ix_(keep, keep)]; b = 2 / 3 * LW; self.bare = M + 3 * b + cost(.5, M, D)
        on = h(self.bare * TZ + share * (-b * TZ - M * HOLD + D / 3 * PAIR)); go = [share * h(-b / 2 * TZ + D / 6 * PAIR + D / 6j * RUN[i]) for i in range(2)]
        ring = [(0, 1, go[0]), (1, 2, go[1]), (2, 3, go[0].conj().T), (3, 0, go[1].conj().T)]; st = np.array([s for s in range(1 << 16) if bin(s).count("1") == ends]); where = np.full(1 << 16, -1); where[st] = np.arange(len(st)); bits = (st[:, None] >> np.arange(16)) & 1
        def lift(A, pi, pj):
            r, c, v = [], [], []
            for x, y in zip(*np.nonzero(abs(A) > 1e-14)):
                p, q = 4 * pi + x, 4 * pj + y; ok = (bits[:, q] == 1) & ((bits[:, p] == 0) | (p == q)); s = st[ok]; t = (s & ~(1 << q)) | (1 << p); lo, hi = min(p, q), max(p, q); sign = 1 - 2 * (bits[ok][:, lo + 1:hi].sum(1) % 2) if hi > lo else 1
                r.append(where[t]); c.append(np.where(ok)[0]); v.append(A[x, y] * sign * np.ones(len(t)))
            return sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (len(st), len(st))) if r else sp.csr_matrix((len(st),) * 2)
        self.on = sum(lift(on, i, i) for i in range(4)).tocsr(); self.fw = [lift(g.conj().T, y, x) for x, y, g in ring]; self.bw = [lift(g, x, y) for x, y, g in ring]; self.Q = np.stack([bits[:, 4 * i:4 * i + 4].sum(1) - 2 for i in range(4)], 1); q = self.Q.copy()
        if fixed is not None: q[:, fixed] -= 1
        assert (q.sum(1) == 0).all(); m = self.m = np.arange(-reach, reach + 1); s = q.cumsum(1); self.n = np.stack([m[None] + s[:, :1], m + s[:, 1:2], m + s[:, 2:3], m + 0 * s[:, :1]], 0); self.store = U0 / 2 * (self.n ** 2).sum(0); self.J = share * J0; self.dim = len(st)

    def least(self, k=1, seed=1):
        d, w = self.dim, len(self.m)
        def f(v):
            v = v.reshape(d, w); o = self.on @ v + self.store * v
            for c in range(4):
                a, b = self.fw[c] @ v, self.bw[c] @ v
                if c == 3: a, b = np.pad(a[:, 1:], ((0, 0), (0, 1))), np.pad(b[:, :-1], ((0, 0), (1, 0)))
                o += a + b
            o[:, 1:] -= self.J / 2 * v[:, :-1]; o[:, :-1] -= self.J / 2 * v[:, 1:]; return o.ravel()
        r = np.random.default_rng(seed); e, u = eigsh(LinearOperator((d * w, d * w), matvec=f, dtype=complex), k, which="SA", v0=r.normal(size=(d * w, 2)) @ [1, 1j], tol=1e-8, ncv=30); o = np.argsort(e); return e[o], u[:, o]


def run_block(share):
    a = Block(share, 8).least()[0][0]; B = Block(share, 9, 2); e, u = B.least(); p = abs(u[:, 0].reshape(B.dim, -1)) ** 2
    return {"share": share, "empty medium": float(a), "with one end": float(e[0]), "one end adds": float(e[0] - a), "bare cost": B.bare, "count": float(p.sum(1) @ B.Q.sum(1)), "where the end's charge sits": (p.sum(1) @ B.Q).tolist(), "lines on the contacts, root mean square": [math.sqrt(float((p * n ** 2).sum())) for n in B.n]}


def run_plain():
    import sg_ends as sg
    keep = sg.look; sg.look = lambda g: (keep(g)[0], 1)
    try: B = sg.pieces(sg.PLAIN, "full")
    finally: sg.look = keep
    flip = np.kron(np.diag([1, -1]), np.eye(24)); full = np.kron(np.diag([1, 1]), np.eye(24)); out = {}
    def need(k):
        H = sg.at(B, k); H = np.block([[H[:24, :24], H[:24, 24:]], [H[24:, :24], -H[24:, 24:]]]); return -np.linalg.eigvalsh(H)[0]                     # ends that do not exclude each other: this matrix plus the cost has to stay above nought
    g = np.arange(8) * math.pi / 4; v = {p: need(np.array(p)) for p in itertools.product(g, repeat=3)}; best = max(v, key=v.get); even = sg.cost_for(sg.PLAIN, 0.); out = {"first comes for nothing at a cost of": v[best], "at the wave": best, "without strips made and taken back": -float(np.linalg.eigvalsh(sg.at(B, np.zeros(3))[:24, :24])[0]), "the electron's end at the balance": even}
    out["dearer by"] = v[best] - even; out["dearer by, share"] = v[best] / even - 1; return out


def run_rest():
    import sg_ends as sg
    out = {}
    def medium(**k): return dict(sg.PLAIN, **k)
    cost = sg.cost_for(sg.PLAIN, .5); B = sg.pieces(sg.PLAIN, "full"); H = sg.at(B, np.zeros(3), cost); e, u = np.linalg.eigh(H); two = [i for i in range(48) if abs(e[i] - .5) < 1e-9]; assert len(two) == 2; P = u[:, two]
    flow = [sum(-1j * d[i] * m for d, m in B.items()) for i in range(3)]; out["net flow through the contacts, largest"] = float(max(abs(P.conj().T @ f @ P).max() for f in flow)); out["the same operator, largest it could be"] = float(max(np.linalg.eigvalsh(f)[-1] for f in flow))
    W = np.zeros((3, 48, 48), complex)                                                      # rate of turning about each axis of space, in quarter turns
    for sign, off in ((1, 0), (-1, 24)):
        for b, h, t in sg.moves_of(sg.PLAIN, sign):
            if b != (0, 0, 0): continue
            axis, way = next((a, w) for a in (1, 2, 3) for w in (1, -1) if abs(h - sg.turn(a, 90 * w)).max() < 1e-9)
            for i, R in enumerate(sg.TURNS):
                j, s = sg.look(sg.FRAMES[i] @ h); x = way * R[:, axis - 1]
                for c in range(3):
                    if off == 0: W[c, j, i] += 1j * t * s * x[c]
                    else: W[c, 24 + i, 24 + j] += 1j * t * s * x[c]                             # a plus end that turns, read as the place it left
    assert max(abs(w - w.conj().T).max() for w in W) < 1e-9; s, v = np.linalg.eigh(P.conj().T @ W[2] @ P); out["circulation about one axis, the two spins"] = s.tolist(); out["largest it could be"] = float(np.linalg.eigvalsh(W[2])[-1]); out["the same about the other axes, for the first spin"] = [float((v[:, 0].conj() @ P.conj().T @ w @ P @ v[:, 0]).real) for w in W[:2]]
    level = lambda m: P[:, 0].conj() @ m @ P[:, 0]; parts = {"cost": float(level(cost * np.kron(np.diag([1, -1]), np.eye(24))).real)}
    zero = dict(turn=(0., 0., 0.), slide=0., step=(0., 0.), pair=0.)
    for name, k in (("turning", {"turn": sg.PLAIN["turn"]}), ("sliding", {"slide": 1.}), ("stepping", {"step": (1., 1.)}), ("strips made and taken back", {"pair": 3.})): parts[name] = float(level(sg.at(sg.pieces(medium(**dict(zero, **k)), "full"), np.zeros(3))).real)
    out["how the level comes about"] = parts; assert abs(sum(parts.values()) - .5) < 1e-9
    e = np.linalg.eigvalsh(sg.at(sg.pieces(medium(turn=(0., 0., 0.)), "full"), np.zeros(3), cost)); up = e[e > 0]; out["turning stopped: lowest level, states in it"] = [float(up[0]), int((abs(up - up[0]) < 1e-6).sum())]
    e = np.linalg.eigvalsh(sg.at(sg.pieces(medium(**zero), "full"), np.zeros(3), cost)); up = e[e > 0]; out["no moves at all: lowest level, states in it"] = [float(up[0]), int((abs(up - up[0]) < 1e-6).sum())]; return out


def run_pull(points, offset):
    import sg_ends as sg
    B = sg.pieces(sg.PLAIN, "full"); cost = sg.cost_for(sg.PLAIN, .5); g = (np.arange(points) + offset / 2) * 2 * math.pi / points; ks = [k for k in itertools.product(g, repeat=3)]; H = np.array([sg.at(B, np.array(k), cost) for k in ks]); E, u = np.linalg.eigh(H); out = {}
    for x in (.45, .25, 0., -.25, -.45, -.499):
        G = np.einsum("kin,kn,kjn->ij", u, 1 / (x - E), u.conj(), optimize=True) / len(ks); w = np.linalg.eigvalsh((G + G.conj().T) / 2); out["%g" % x] = [float(-1 / w[0]), int((abs(w - w[0]) < 1e-6).sum())]
    return {"level, and how deep the pull has to be, and how many levels come at once": out}


if __name__ == "__main__":
    t0 = time.time(); what, arg = sys.argv[1], [float(x) for x in sys.argv[2:]]
    if what == "block" and not arg: r = {"shares": sorted((json.load(open(f)) for f in glob.glob(os.path.join(HERE, "block_*.json"))), key=lambda x: -x["share"])}
    else: r = run_block(*arg) if what == "block" else run_plain() if what == "plain" else run_rest() if what == "rest" else run_pull(int(arg[0]), int(arg[1]))
    r["seconds"] = round(time.time() - t0, 1); json.dump(r, open(os.path.join(HERE, "_".join(sys.argv[1:]) + ".json"), "w"), indent=1); print(json.dumps(r))
