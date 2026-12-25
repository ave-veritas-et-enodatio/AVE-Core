"""One light electron among several lines. Usage: cr_work.py lanes | weaker | endless <points> | block <lanes, 0 for plain contacts> [store] [stiffness] [how far above and below] [how many costs] | frozen <first draw> <draws>
lanes: Q268; block: Q266 and Q269; endless: Q267; weaker: Q270 (the medium of the folder single/, sg_ends.py); frozen: Q271 (the net of the folder onemedium/, om_ends.py).
Energies in hbar v/a, lengths in grains. Writes <arguments>.json here."""
import itertools, json, math, os, sys, time
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import LinearOperator, eigsh, splu
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE] + [os.path.join(HERE, "..", f) for f in ("onemedium", "single")]
M, D, LW, U0, J0, C0 = 6., 3., 3., 4 * math.pi * .733 / 137.036, .733 * 137.036 / 4 / math.pi, .733


def up(n, S):
    """Strength with which one more line goes on a contact that has n of them, with 2S lanes; S = 0: a plain contact."""
    return np.sqrt(np.clip((S - n) * (S + n + 1.), 0, None) / (S * (S + 1.))) if S else np.ones_like(n, float)


def run_lanes():
    S = 20; m = np.arange(-S, S + 1); a = up(m[:-1], S) ** 4; e, v = np.linalg.eigh(-.5 * (np.diag(a, 1) + np.diag(a, -1))); j = math.sqrt(float(v[:, 0] ** 2 @ m ** 2)); r = {"one ring, 40 lanes: jitter, and by the formula": [j, math.sqrt(S / 4)]}
    for name, z in (("cubic", 4), ("four-port", 6), ("three-port", 10)): r[name] = {"rings at a contact": z, "lanes": 2 * (137.036 - 8.9) * math.sqrt(z) / 4 / math.pi, "without the sea": 2 * 137.036 * math.sqrt(z) / 4 / math.pi}
    return r


def run_weaker():
    import sg_ends as sg
    out = []
    for f in (1., .9, .8, .7, .6, .5, .4, .3, .25, .2, .18, .16, .14, .12, .1, .08, .05):
        B = sg.pieces(dict(sg.PLAIN, slide=f, step=(f, f), pair=3. * f), "full"); came = sorted([(round(float(c), 9), name) for name, spot in sg.SPOTS.items() for c in sg.crossings(B, spot, 0.)], reverse=True)
        first = came[0]; same = sum(1 for c in came if abs(c[0] - first[0]) < 1e-6); rest = [c for c in came if abs(c[0] - first[0]) >= 1e-6]; out.append({"f": f, "first": first[1], "levels at once": same, "balance": first[0], "margin": first[0] - rest[0][0], "next": rest[0][1]}); print(out[-1], flush=True)
    return {"moves weaker by f": out}


# ---------------------------------------------------------------- the endless medium, second order in light

def run_endless(N):
    from om_ends import TZ, HOLD, PAIR, RUN, cost
    b = 2 / 3 * LW; G = [-b / 2 * TZ + D / 6 * PAIR + D / 6j * RUN[i] for i in range(3)]; g = (np.arange(N) + .5) * 2 * math.pi / N; q = np.array(list(itertools.product(g, repeat=3))); q = (q + math.pi) % (2 * math.pi) - math.pi
    s = 2 * np.sin(q / 2); s2 = (s ** 2).sum(1); w = C0 * np.sqrt(s2); amp = U0 / (2 * w); P = np.eye(3)[None] - s[:, :, None] * s[:, None, :] / s2[:, None, None]; out = {"mean square of light's angle on a contact": float((amp * P[:, 0, 0]).mean())}
    for side, e0 in (("voxels", -.5), ("gaps", .5)):
        K = cost(e0, M, D); ham = lambda k: ((M + K + 3 * b) * TZ - M * HOLD)[None] + sum(np.exp(1j * k[:, i])[:, None, None] * G[i] + np.exp(-1j * k[:, i])[:, None, None] * G[i].conj().T for i in range(3)); res = {}
        for name, spot in (("at rest", (0, 0, 0)), ("one half wave", (1, 0, 0)), ("two", (1, 1, 0)), ("shortest", (1, 1, 1))):
            k0 = np.pi * np.array(spot, float); e, u = np.linalg.eigh(ham(k0[None])[0]); E, Y = np.linalg.eigh(ham(k0 + q)); pc = np.where(E > 0, 1., -1.)
            pull = np.einsum("q,qai,qi,qbi->ab", U0 / (2 * s2) / N ** 3, Y, pc, Y.conj())                     # the charge's pull with the filled sea counted
            weak = sum(-.5 * out["mean square of light's angle on a contact"] * (np.exp(1j * k0[i]) * G[i] + np.exp(-1j * k0[i]) * G[i].conj().T) for i in range(3))
            V = np.stack([1j * (np.exp(1j * (k0[i] + q[:, i] / 2))[:, None, None] * G[i] - np.exp(-1j * (k0[i] + q[:, i] / 2))[:, None, None] * G[i].conj().T) for i in range(3)], 1)   # one quantum of light on contact i
            lev = []
            for n in (range(8)):
                x = u[:, n]; en = e[n]; a = np.einsum("qia,qab,b->qia", np.zeros((1, 3, 8)), np.zeros((1, 8, 8)), x) if False else np.einsum("qiab,b->qia", V, x); c = np.einsum("qja,qia->qji", Y.conj().transpose(0, 2, 1), a)      # <level j at k+q| V_i |x>
                t = np.einsum("qji,qil,qjl->qj", c.conj(), P.astype(complex), c).real; den = np.where(E > 0, en - E - w[:, None], en - E + w[:, None]); lev.append([float(en), float((x.conj() @ pull @ x).real), float((x.conj() @ weak @ x).real), float((amp[:, None] * t / den).sum() / N ** 3)])
            lev = np.array(lev); res[name] = {"levels": lev[:, 0].tolist(), "pull, weaker moves, give and take": lev[:, 1:].tolist(), "nearest to nought after": float(min(abs(lev.sum(1)))), "nearest before": float(min(abs(lev[:, 0])))}
        L = res["at rest"]; i = [n for n in range(8) if abs(L["levels"][n] - e0) < 1e-9]; assert len(i) == 2; out[side] = {"an end at rest, before": e0, "shift: pull, weaker moves, give and take": np.mean([L["pull, weaker moves, give and take"][n] for n in i], 0).tolist(), "shift": float(np.mean([sum(L["pull, weaker moves, give and take"][n]) for n in i])), "places": res}
    return out


# ---------------------------------------------------------------- one ring of four grains, worked exactly

class Block:
    def __init__(self, S, U, J, reach=8):
        from om_ends import TZ, HOLD, PAIR, RUN
        X = np.kron(np.kron(np.diag([1, -1]), np.diag([1, -1])), np.diag([1, -1])); keep = np.where(np.diag(X) > 0)[0]; h = lambda A: A[np.ix_(keep, keep)]; b = 2 / 3 * LW
        self.tz, base = h(TZ), h((M + 2 * b) * TZ - M * HOLD + D / 3 * PAIR); go = [h(-b / 2 * TZ + D / 6 * PAIR + D / 6j * RUN[i]) for i in range(2)]            # third axis: at rest, no light on it
        ring = [(0, 1, go[0]), (1, 2, go[1]), (2, 3, go[0].conj().T), (3, 0, go[1].conj().T)]                       # contact c: H from the place c+1 to c is go; places 00, 10, 11, 01
        self.one = lambda K: np.block([[(base + K * self.tz) if i == j else sum((g if (i, j) == (x, y) else g.conj().T if (j, i) == (x, y) else 0 * g) for x, y, g in ring) for j in range(4)] for i in range(4)])
        st = np.array([s for s in range(1 << 16) if bin(s).count("1") == 8]); self.st, self.dim = st, len(st); where = np.full(1 << 16, -1); where[st] = np.arange(len(st)); bits = (st[:, None] >> np.arange(16)) & 1
        def lift(A, pi, pj):
            r, c, v = [], [], []
            for x, y in zip(*np.nonzero(abs(A) > 1e-14)):
                p, q = 4 * pi + x, 4 * pj + y; ok = (bits[:, q] == 1) & ((bits[:, p] == 0) | (p == q)); s = st[ok]; t = (s & ~(1 << q)) | (1 << p); lo, hi = min(p, q), max(p, q); sign = 1 - 2 * (bits[ok][:, lo + 1:hi].sum(1) % 2) if hi > lo else 1
                r.append(where[t]); c.append(np.where(ok)[0]); v.append(A[x, y] * sign * np.ones(len(t)))
            return sp.csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), (len(st), len(st)))
        self.on = sum(lift(base, i, i) for i in range(4)); self.cost = sum(lift(self.tz, i, i) for i in range(4))
        self.fw = [lift(g.conj().T, y, x) for x, y, g in ring]; self.bw = [lift(g, x, y) for x, y, g in ring]        # a charge steps along the ring, or back
        m = self.m = np.arange(-reach, reach + 1); Q = np.stack([bits[:, 4 * i:4 * i + 4].sum(1) - 2 for i in range(4)], 1); n = np.stack([m[None, :] + Q[:, :1], m + Q[:, :1] + Q[:, 1:2], m + Q[:, :1] + Q[:, 1:2] + Q[:, 2:3], m + 0 * Q[:, :1]], 0)   # lines on the four contacts
        self.n = n; self.store = U / 2 * (n ** 2).sum(0); self.less, self.more = [up(-x, S) for x in n], [up(x, S) for x in n]; self.turn = -J / 2 * np.prod(self.more, 0)
        self.size = self.dim * len(m)

    def act(self, K):
        A = (self.on + K * self.cost).tocsr(); d, w = self.dim, len(self.m)
        def f(v):
            v = v.reshape(d, w); o = A @ v + self.store * v
            for c in range(4):
                a = self.fw[c] @ (self.less[c] * v); b = self.bw[c] @ (self.more[c] * v)                           # a charge that steps along contact c takes one line off it
                if c == 3: a, b = np.pad(a[:, 1:], ((0, 0), (0, 1))), np.pad(b[:, :-1], ((0, 0), (1, 0)))
                o += a + b
            t = self.turn * v; o[:, 1:] += t[:, :-1]; o[:, :-1] += self.turn[:, :-1] * v[:, 1:]; return o.ravel()
        return LinearOperator((d * w, d * w), matvec=f, dtype=complex)

    def least(self, K, v0=None, k=1):
        e, u = eigsh(self.act(K), k, which="SA", v0=v0, tol=1e-8, ncv=24); o = np.argsort(e); return e[o], u[:, o]


def run_block(lanes, U=U0, J=J0, span=.5, points=9):
    t0 = time.time(); B = Block(lanes / 2, U, J); r = np.random.default_rng(1); x = r.normal(size=(B.size, 2)) @ [1, 1j]
    ks = np.linspace(-3, 3, 6001); gap = np.array([(lambda e: e[8] - e[7])(np.linalg.eigvalsh(B.one(k))) for k in ks]); low = [i for i in range(1, 6000) if gap[i] < gap[i - 1] and gap[i] < gap[i + 1] and gap[i] < 5e-3]; k0 = float(ks[max(low)]); out = {"without light the state changes at K": [float(ks[i]) for i in low]}
    a = B.act(0.); y, z = x / np.linalg.norm(x), r.normal(size=(B.size, 2)) @ [1, 1j]; out["its own mirror to"] = float(abs(np.vdot(z, a @ y) - np.vdot(a @ z, y)) / abs(np.vdot(z, a @ y)))
    grid = (k0 + span * np.linspace(1, -1, int(points))).tolist(); got = {}; v = 0 * x
    mix = .2 * x / np.linalg.norm(x)                                                              # the start must hold some of every kind, or the search never leaves the kind it began with
    for K in grid: e, u = B.least(K, v + mix); v = u[:, 0]; got[K] = (e[0], v); print(round(K, 3), e[0], round(time.time() - t0), flush=True)
    over = [abs(np.vdot(got[p][1], got[q][1])) for p, q in zip(grid, grid[1:])]; out["overlap of neighbors"] = over; jumps = [i for i, o in enumerate(over) if o < .5]; out["changes"] = len(jumps); places = []
    for i in jumps:
        hi, lo = grid[i], grid[i + 1]
        while hi - lo > .004:
            K = (hi + lo) / 2; e, u = B.least(K, got[hi][1] + got[lo][1] + mix); v = u[:, 0]; same = abs(np.vdot(got[hi][1], v)) > abs(np.vdot(got[lo][1], v)); got[K] = (e[0], v); hi, lo = (K, lo) if same else (hi, K)
        places.append((hi + lo) / 2)
    v = got[grid[0]][1]; p = abs(v.reshape(B.dim, -1)) ** 2; out.update({"changes at K": places, "shift": [x_ - k0 for x_ in places], "lines on a contact, root mean square": [math.sqrt(float((p * n ** 2).sum())) for n in B.n], "weight at the end of the count of lines": float(p[:, [0, -1]].sum()), "store, stiffness, lanes": [U, J, lanes]}); return out


# ---------------------------------------------------------------- the voxels' surface with the lines frozen in a chance pattern

def run_frozen(first, draws, R=5, S=20):
    import om_ends as om
    out = []
    for d in range(first, first + draws):
        r = np.random.default_rng([20261225, d]); s = om.Ends(R); m = s.m; W = 2 * m; box = np.array(list(itertools.product(range(W), repeat=3))); at = s.index(box).reshape(W, W, W); f = 2 * math.pi * np.fft.fftfreq(W); q = np.stack(np.meshgrid(f, f, f, indexing="ij"), 0); k = 2 * np.sin(q / 2); k2 = (k ** 2).sum(0); k2[0, 0, 0] = 1; w = C0 * np.sqrt(k2)
        def field(power):                                                                         # real, without push or pull along its own wave, alike in every repeat of the net
            z = np.stack([np.fft.fftn(r.normal(size=s.N)[at]) for _ in range(3)], 0); z = z * np.exp(-1j * q / 2); z -= k * (k * z).sum(0) / k2; z *= np.sqrt(power); z[:, 0, 0, 0] = 0; x = np.fft.ifftn(z * np.exp(1j * q / 2), axes=(1, 2, 3)); assert abs(x.imag).max() < 1e-9 * abs(x.real).max() + 1e-9; o = np.zeros((3, s.N)); o[:, at.ravel()] = x.real.reshape(3, -1); return o
        A, n = field(U0 / (2 * w)), field(w / (2 * U0)); keep = s.step
        rest, fwd, back = s.half(s.side(0.)); I = sp.identity(4, format="csc"); row = [sp.kron(sp.diags(up(np.clip(n[i], -S, S - 1e-9), S) * np.exp(1j * A[i])), I, format="csc") for i in range(3)]
        B = (rest + sum(row[i] @ fwd[i] for i in range(3)) + sum((x := back[i]) @ row[i].conj() for i in range(3))).tocsc(); plain = (rest + sum(fwd) + sum(back)).tocsc()
        order = np.argsort(om.cut(s), kind="stable"); p = (order[:, None] * 4 + np.arange(4)).ravel()
        def lowest(B):
            lu = splu(B[p][:, p].tocsc(), permc_spec="NATURAL", diag_pivot_thresh=.001, options=dict(SymmetricMode=True)); inv = np.argsort(p); g = lambda v: lu.solve(lu.solve(np.asarray(v, complex)[p], "H"))[inv]
            e = eigsh(LinearOperator(B.shape, matvec=g, dtype=complex), 6, which="LM", ncv=30, tol=1e-10, v0=np.random.default_rng(1).normal(size=B.shape[0]) + 0j, return_eigenvectors=False); return np.sort(1 / np.sqrt(e)) * R
        got = {"draw": d, "levels, v/R, each up and down": lowest(B).tolist(), "without lines": lowest(plain).tolist() if d == 0 else None, "lines, root mean square": float(np.sqrt((n ** 2).mean())), "angle": float(np.sqrt((A ** 2).mean())), "a move, mean and spread": [float(up(n, S).mean()), float(up(n, S).std())]}; out.append(got); print(got, flush=True)
    return {"draws": out}


if __name__ == "__main__":
    t0 = time.time(); what, arg = sys.argv[1], sys.argv[2:]
    r = {"lanes": run_lanes, "weaker": run_weaker}[what]() if what in ("lanes", "weaker") else run_endless(int(arg[0])) if what == "endless" else run_block(int(arg[0]), *[float(x) for x in arg[1:]]) if what == "block" else run_frozen(int(arg[0]), int(arg[1]))
    r["seconds"] = round(time.time() - t0, 1); json.dump(r, open(os.path.join(HERE, "_".join(sys.argv[1:]) + ".json"), "w"), indent=1); print(json.dumps(r)[:1500])
