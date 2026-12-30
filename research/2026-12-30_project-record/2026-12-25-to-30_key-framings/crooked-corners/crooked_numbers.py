# Question 157q, Grant's flip rule at a crooked corner: the simple numbers worked again.
# My own way: one corner with its four seams (a star of five corners), all of it in the fourth order in one over an end's price, by operators, no shared code.
# Then a foam of my own (test 7's): how many corners break the two conditions, and four ports that turn until they lose least.
# Not worked here: a light electron, the lead of 325 to 341 J itself, whole voxels, the runs with very many kinds.
# Usage: python3 -I crooked_numbers.py ../matched-handoff      (that folder has the foam, handoff_numbers.py)
import itertools, math, sys, time
import numpy as np
import scipy.sparse as sp
t0 = time.time()
J = 1769.0                                                                            # a pair on a seam at voxels 3.5e-29 m apart, taken over from the thread
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
rng = np.random.default_rng(157)

# ------------------------------------------------------------------ the star: corner 0 in the middle, 1 to 4 round it. Ends: electron up, down, positron up, down at each
N = 5
def sort(k): return (k % (4 * N)) // 4, (k % 4) // 2                                  # corner, charge; the second kind sits behind the first
def build(kinds=1, most=2):
    st, M = [0], 4 * N * kinds
    el = [k for k in range(M) if k % 4 < 2]; po = [k for k in range(M) if k % 4 >= 2]
    for p in range(1, most + 1):
        for a in itertools.combinations(el, p):
            for b in itertools.combinations(po, p):
                if sorted(k // (4 * N) for k in a) == sorted(k // (4 * N) for k in b): st.append(sum(1 << k for k in a + b))
    return st, {s: i for i, s in enumerate(st)}
def use(kinds):
    global ST, AT, G, M
    M = 4 * N * kinds; ST, AT = build(kinds); pairs = np.array([bin(s).count("1") // 2 for s in ST])
    G = np.where(pairs > 0, -1 / np.maximum(2 * pairs, 1), 0.0)                         # price of an end: 1
def swapsign(way):                                                                   # what two ends count when they trade: at two corners, alike charge at one corner, unlike at one corner
    m = []
    for k in range(M):
        x = 0
        for j in range(k + 1, M):
            w = way[0] if sort(j)[0] != sort(k)[0] else way[1] if sort(j)[1] == sort(k)[1] else way[2]
            x |= (w == "-") << j
        m.append(x)
    return m
def act(s, k, up, later):                                                            # an end comes (up) or goes
    if bool(s >> k & 1) == up: return None, 0
    return s ^ (1 << k), -1 if bin(s & later[k]).count("1") % 2 else 1
def seams(way, g, t, n, other=1):
    """One matrix for each seam: pairs that come and go, and ends that step. other = -1: a positron steps with the other sign."""
    later, out, back = swapsign(way), [], -1 if way[0] == "-" else 1                   # with a plus between corners it is only a name which positron is called alike: here as with ports that don't turn at all
    for e in range(4):
        a, b, r, c, v = 0, e + 1, [], [], []
        X = g[e] * np.einsum("c,cst->st", n[e], SIG)
        moves = [(4 * a + k, 4 * b + 2 + l, X[k, l], True) for k in (0, 1) for l in (0, 1)] + [(4 * b + k, 4 * a + 2 + l, back * X[k, l], True) for k in (0, 1) for l in (0, 1)]
        moves += [(4 * b + k, 4 * a + k, -t[e], False) for k in (0, 1)] + [(4 * a + k, 4 * b + k, -t[e], False) for k in (0, 1)]
        moves += [(4 * b + 2 + k, 4 * a + 2 + k, -other * t[e], False) for k in (0, 1)] + [(4 * a + 2 + k, 4 * b + 2 + k, -other * t[e], False) for k in (0, 1)]
        moves = [(4 * N * q + x, 4 * N * q + y, z, p) for q in range(M // (4 * N)) for x, y, z, p in moves]
        for first, second, z, pair in moves:
            if z == 0: continue
            for i, s in enumerate(ST):
                q, x = act(s, second, pair, later)                                     # the right one acts first
                if not x: continue
                q, y = act(q, first, True, later)
                if not y or q not in AT: continue
                j = AT[q]; r.append(j), c.append(i), v.append(z * x * y)
                if pair: r.append(i), c.append(j), v.append(np.conj(z * x * y))
        out.append(sp.csr_matrix((v, (r, c)), (len(ST), len(ST))))
    return out
use(1)
def fourth(V):
    """The vacuum's level in the fourth order, plain numbers."""
    H = sum(V); one = G * (H[:, [0]].toarray()[:, 0]); e2 = (H[0] @ one).item()
    two = H @ one; two[0] = 0
    return ((two.conj() * G * two).sum() - e2 * (abs(one) ** 2).sum()).real

def corner_sums(g, t, n):
    P = ((g * t)[:, None] * n).sum(0); R = ((g * t) ** 2).sum(); Q = sum(g[i] ** 2 * g[j] ** 2 for i in range(4) for j in range(i))
    return P @ P, R, Q
TABLE = {("---", -1): lambda p, r, q: r - 2 * p, ("--+", 1): lambda p, r, q: 2 * q - p, ("--+", -1): lambda p, r, q: 2 * q + r - p, ("+--", 1): lambda p, r, q: 3 * q + r - p,
         ("+--", -1): lambda p, r, q: 3 * q - p, ("+-+", 1): lambda p, r, q: q + r - 2 * p, ("+-+", -1): lambda p, r, q: q}
worst = 0
for d in range(3):
    g, t = rng.uniform(.2, 2, 4), rng.uniform(.1, 2, 4); n = rng.normal(size=(4, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
    base = fourth(seams("---", g, t, n))
    mid = corner_sums(g, t, n); rim = [((g[e] * t[e]) ** 2, (g[e] * t[e]) ** 2, 0.0) for e in range(4)]   # each corner at the rim has one seam
    for (way, other), f in TABLE.items():
        mine = fourth(seams(way, g, t, n, other)) - base; table = f(*mid) + sum(f(*x) for x in rim)
        worst = max(worst, abs(mine - table));
        if d == 0: print(f"  way ({way}) positrons {'alike' if other == 1 else 'other'}: mine {mine:9.5f}  table by hand {table:9.5f}")
print(f"one crooked corner, three draws, seven ways: off by at most {worst:.0e}  [{time.time()-t0:.0f} s]")

# ------------------------------------------------------------------ ports that can turn: each port has a place on the unit ball in the space of four
def kron(*m):
    o = np.eye(1)
    for x in m: o = np.kron(o, x)
    return o
X, Y, Z, I2 = SIG[0], SIG[1], SIG[2], np.eye(2)
ETA = [kron(*[Z] * j, m, *[I2] * (3 - j)) for j in range(4) for m in (X, Y)]           # eight that all count a minus with each other: four in the middle corner, one at each at the rim
def level_with_ports(W, g, t, n):
    U = [1j * sum(W[e, m] * ETA[m] for m in range(4)) @ ETA[4 + e] for e in range(4)]
    V = seams("---", g, t, n); D = len(ST)
    def H(x): return sum(V[e] @ (x @ U[e].T) for e in range(4))                        # x: states of the ends by states of the corners
    z = np.zeros((D, 16, 16), complex); z[0] = np.eye(16)                              # sixteen states to start with, all without an end
    def HH(x): return np.stack([H(x[:, :, i]) for i in range(16)], 2)
    one = G[:, None, None] * HH(z); e2 = np.einsum("dsi,dsj->ij", HH(z).conj(), one)
    two = HH(one); two[0] = 0
    h4 = np.einsum("dsi,d,dsj->ij", two.conj(), G, two) - e2[0, 0] * np.einsum("dsi,dsj->ij", one.conj(), one)
    assert abs(e2 - e2[0, 0] * np.eye(16)).max() < 1e-9
    w = np.linalg.eigvalsh(h4); return w[0], w[-1]
def ball(rng):
    w = rng.normal(size=(4, 4)); return w / np.linalg.norm(w, axis=1)[:, None]
g, t = rng.uniform(.4, 1.6, 4), rng.uniform(.3, 1.2, 4); n = rng.normal(size=(4, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
ij = [(a, b) for a in range(4) for b in range(a)]; keep = {}
for kinds, draws in ((1, 8), (2, 4)):
    use(kinds); q = np.linalg.qr(rng.normal(size=(4, 4)))[0]
    right, _ = level_with_ports(q, g, t, n)
    if kinds == 1:
        print(f"four ports at right angles: {right:.9f}, the flip rule itself {fourth(seams('---', g, t, n)):.9f}")
        p, r, Q_ = corner_sums(g, t, n); same = level_with_ports(np.tile(ball(rng)[:1], (4, 1)), g, t, n)[0] - right
        print(f"four ports that don't turn at all: {same:.9f} above, the way (+--) with positrons alike 3Q + R - P^2 = {3*Q_ + r - p:.9f}")
    rows, z = [], []
    for i in range(draws):
        W = ball(rng); lo, hi = level_with_ports(W, g, t, n); o = W @ W.T
        rows.append([sum(o[a, b] ** 2 * g[a] ** 2 * g[b] ** 2 for a, b in ij), sum(o[a, b] ** 2 * g[a] * t[a] * g[b] * t[b] * (n[a] @ n[b]) for a, b in ij)]); z.append((lo - right) / kinds)
        assert abs(hi - lo) < 1e-9                                                     # all sixteen states alike: the loss is a plain number
    co = keep[kinds] = np.linalg.lstsq(np.array(rows), np.array(z), rcond=None)[0]
    print(f"what crooked ports lose for each of {kinds} kind(s), {draws} draws: sum over pairs of ports of overlap^2 x ({co[0]:.6f} pull^2 pull^2 {co[1]:+.6f} pull step pull step cos(angle between seams)); off by {abs(np.array(rows) @ co - z).max():.0e}  [{time.time()-t0:.0f} s]")
co = keep[1]
s = 1 + np.linspace(0, 8, 80001); even = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / math.sqrt(3)
gt = .75 * np.stack([s, 1 + 0 * s, 1 + 0 * s, 1 + 0 * s], 1); P2 = ((gt[:, :, None] * even).sum(1) ** 2).sum(1); R_ = (gt ** 2).sum(1)
print("an even corner with one seam whose step is stronger: " + ", ".join(f"{name} gains from {s[np.argmax(v < 0)]:.2f} times" for name, v in (("the positron's other sign", R_ - 2 * P2), ("(--+)", 12 - P2), ("(+-+)", 6 + R_ - 2 * P2))))

# ------------------------------------------------------------------ a third of a turn about each seam
th = np.radians(rng.uniform(0, 180, 6)); off = 0
for x in th:
    a, b = np.array([0, 0, 1.0]), np.array([math.sin(x), 0, math.cos(x)])
    R = [math.cos(math.pi / 3) * I2 - 1j * math.sin(math.pi / 3) * np.einsum("c,cst->st", v, SIG) for v in (a, b)]
    off = max(off, abs(np.trace(R[0].conj().T @ R[1]).real / 2 - (1 + 3 * math.cos(x)) / 4))
print(f"overlap of two thirds of a turn about seams at an angle: (1 + 3 cos)/4 to {off:.0e}, nought at {math.degrees(math.acos(-1/3)):.2f} degrees")

# ------------------------------------------------------------------ my own foam, as it falls
src = open(sys.argv[1] + "/handoff_numbers.py").read().split("rng = np.random.default_rng(20261227)")[0]
ns = {}; exec(src, ns); foam = ns["foam"]
r2 = np.random.default_rng(57); LONG = 2 ** (1 / 3) * math.sqrt(2) / 4
tot = {"triangle": np.zeros(3), "over the length": np.zeros(3)}; part = {law: {} for law in tot}; miss = []; ang = []; N_ = 0; lossthird = []
hold = []
for b in range(4):
    f = foam(216, r2); nb = f["room"][f["other"]]; g = .5 * f["w"] / np.sqrt(f["room"][:, None] * nb) / (.5 * 6 * 2 ** (2 / 3) * math.sqrt(2) / 4); d = f["d"]; N_ += len(g)
    c = np.einsum("nic,njc->nij", d, d)[:, *np.triu_indices(4, 1)]; ang.append(np.degrees(np.arccos(np.clip(c, -1, 1))).ravel())
    for law in tot:
        t = .75 * g * (1 if law == "triangle" else LONG / np.maximum(f["l"], 1e-9))
        P = (np.einsum("nf,nfc->nc", g * t, d) ** 2).sum(1); R = ((g * t) ** 2).sum(1); s = g ** 2; Q = (s.sum(1) ** 2 - (s ** 2).sum(1)) / 2
        for kinds in (1, 2, 3, 12):
            pairs = np.stack([(g[:, i] * g[:, j]) ** 2 * (4 * kinds - 1) - 2 * g[:, i] * t[:, i] * g[:, j] * t[:, j] * (d[:, i] * d[:, j]).sum(1) for i, j in zip(*np.triu_indices(4, 1))], 1)
            part[law][kinds] = part[law].get(kinds, 0) + (pairs.min(1) < 0).sum()
        tot[law] += [(2 * P >= R).sum(), (P >= 2 * Q).sum(), 0]
    miss.append(np.linalg.norm((g[:, :, None] * d).sum(1), axis=1) / g.sum(1))
    hold.append((g, d, f["l"]))
for law, v in tot.items(): print(f"step by the triangle{'' if law == 'triangle' else ' over the length'}, {N_} corners of my own: {100*v[0]/N_:.1f} in 100 break (A), {100*v[1]/N_:.2f} break (B); with a pair of ports that would rather not part: " + ", ".join(f"{100*x/N_:.2f} for {k} kind(s)" for k, x in part[law].items()))
print(f"four pulls miss by {100*np.median(np.concatenate(miss)):.0f} in 100 of their sum in the middle")
ang = np.concatenate(ang); print(f"angles between seams: nine in ten between {np.percentile(ang,5):.0f} and {np.percentile(ang,95):.0f} degrees")

# four ports let go: they roll down what they lose, from nearly no turn
def let_go(g, d, l, law, turns, rng):
    t = .75 * g * (1 if law == "triangle" else LONG / np.maximum(l, 1e-9)); m = len(g)
    K = co[0] * np.einsum("ni,nj->nij", g ** 2, g ** 2) + co[1] * np.einsum("ni,nj->nij", g * t, g * t) * np.einsum("nic,njc->nij", d, d)
    K[:, range(4), range(4)] = 0; K /= abs(K).max((1, 2))[:, None, None]
    W = np.zeros((m, 4, 4)); W[..., 0] = 1; W += .05 * rng.normal(size=W.shape); W /= np.linalg.norm(W, axis=-1)[..., None]
    for _ in range(turns):
        o = np.einsum("nim,njm->nij", W, W); W = W - .3 * np.einsum("nij,njm->nim", K * o, W); W /= np.linalg.norm(W, axis=-1)[..., None]
    o = abs(np.einsum("nim,njm->nij", W, W)); o[:, range(4), range(4)] = 0; return o.max((1, 2))
g, d, l = (np.concatenate(x) for x in zip(*hold))
for law in tot:
    o = let_go(g, d, l, law, 4000, r2); print(f"dear electron, ports let go from nearly no turn, step by the triangle{'' if law == 'triangle' else ' over the length'}: {100*(o<.01).mean():.2f} of 100 corners end within half a degree of right angles, {100*(o<.1).mean():.2f} within six  [{time.time()-t0:.0f} s]")

# ------------------------------------------------------------------ joules
print("pairs to joules at 3.5e-29 m, 1,769 J a pair:")
for name, xs in (("lead, uneven foams, by the triangle", (.184, .193)), ("even nets", (.161, .2125)), ("stretched voxels in full", (.195, .203)), ("over the length", (.018, .079)), ("voxels over the length", (.034, .146)),
                 ("dear electron, lead", (.031, .034)), ("thirds about their own seams", (.158, .2725))): print(f"  {name}: {xs[0]*J:.0f} to {xs[1]*J:.0f} J")
