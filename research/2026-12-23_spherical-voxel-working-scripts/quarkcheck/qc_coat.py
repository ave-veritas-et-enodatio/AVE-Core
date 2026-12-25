"""Tests of what an independent check found in section 9GH (voxels that make the vacuum's coat). Every command answers one fault and writes one file in out/.
Usage: qc_coat.py <command>
  quiet <V> <N>   nothing turns: N kinds of load on V voxels, exactly. How much of the common wave lies between voxels that do not touch, and the same by averages
  still           nothing turns, on the endless net by averages: which of two patterns lies lower, and the coat in each
  simple          the simple rule with two kinds, exactly on 8 voxels: which common wave is there before the second kind follows
  latch           the voxel of section 9CG, whose number of loads is its latch, with a load that crosses without a turn: is it the same medium?
  idle            how often every level of the bare turns comes: the part of a voxel that nothing touches
  rings           which six-rings hold half a turn in the two patterns of the block of 16, and what those patterns cost on the endless net
  many            averages with every voxel free, for four to six kinds: does the coat stay when plain crossing gets easy?
  ports <N>       averages on the endless net with the four ports free to differ, N kinds, p from t/4 to 8 t: from where on do voxels rather pair off through one port?
  faint           averages on a fine net with the four ports alike, five to eight kinds: coats too faint for the scan over the ports, which has 16 waves a side only
  slow            slow waves of a coat of one kind out of eight, and how many of them the carriers take up
It uses the blocks and sums of ../owncoat/ (oc_voxel.py, oc_net.py, oc_check.py)."""
import itertools, json, math, os, sys
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "owncoat"))
import oc_check as check, oc_net as net, oc_voxel as vox                                                   # noqa: E402


def save(name, data):
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True); json.dump(data, open(os.path.join(HERE, "out", name + ".json"), "w"), indent=1); print(name, json.dumps(data)[:1800], flush=True)


def contacts(V):
    return vox.block(8) if V == 8 else vox.row(V)


# ---------------------------------------------------------------- nothing turns

def averages_quiet(speeds, N, level=False):
    """Strength of the coat by averages when nothing turns, all voxels alike; speeds of one turning load on the net or block, with their weights."""
    g, w = speeds; best = (0.0, 0.0)
    F = float((w * g).sum() / 4)
    for x in np.concatenate([[0], np.geomspace(1e-3, 1e4, 6000)]):
        root = np.sqrt(g * g + x * x); d, q = float((w * g * g / root).sum() / 4), float((w * x / root).sum())
        e = -((N - 1) * d * F + (d + F) * d / 2 + q * q / 2)
        if e < best[0]: best = (e, q * q)
    return best if level else best[1]


def run_still():
    """Nothing turns, endless net, by averages: rings at rest with all ports alike, against a pattern in which all waves are equally fast. The second is what the best rings of the small blocks are, and what the scan over the ports ends in when p is large."""
    flat = (np.array([2.0]), np.array([1.0])); out = {}
    for N in (1, 2, 3, 4):
        w = {"%s" % k: averages_quiet(v, N, True) for k, v in (("rings at rest, ports alike", (net.G, net.W)), ("all waves equally fast", flat))}; e, f, r = port_averages(N, 1e3, {"go": -np.ones(4) * .45, "gf": -np.ones(4) * .45, "run": np.ones(4) * .45, "pa": .8, "pb": .8, "x": np.zeros(4), "y": np.zeros(4)}, tol=1e-7, rounds=600)
        out["%d kinds" % N] = {k: {"level per contact": v[0], "coat": v[1]} for k, v in w.items()}; out["%d kinds" % N]["ports free to differ, p = 1000 t"] = {"level per contact": e / 2e3, "coat": float(abs(f["pa"] * f["pb"])), "how the loads that stay out run, port by port": np.round(-f["gf"], 3).tolist()}
    save("still", out)


def run_quiet(V, N):
    V, N = int(V), int(N); c = contacts(V); u = np.ones(len(c)); kind = np.float32 if V + 3 * N > 18 else float
    B = vox.Loads(c, V, (V // 2,) * N, "mixed", u, "without", kind)
    H = LinearOperator((B.size,) * 2, matvec=lambda y: B.act(y, 0.0, 1.0), dtype=B.kind)
    e, x = eigsh(H, k=1, which="SA", v0=np.random.default_rng(1).normal(size=B.size).astype(B.kind), tol=1e-4 if B.size > 1e6 else 1e-9, ncv=12)
    wave, apart, unsettled = B.common(x[:, 0])
    many = np.array(list(vox.patterns(c, V))) if V < 14 else np.random.default_rng(3).choice([1.0, -1.0], size=(20000, len(c)))
    g = vox.sums(c, V, many); g = g[g.sum(1).argmax()]
    save("quiet_%d_%d" % (V, N), {"voxels": V, "kinds": N, "states": B.size, "level per contact": float(e[0]) / len(c), "common wave between voxels that do not touch": apart, "by averages on the same block, its best rings": averages_quiet((g, np.ones(len(g)) / len(g)), N), "by averages on the endless net": averages_quiet((net.G, net.W), N)})


# ---------------------------------------------------------------- the simple rule

def run_simple():
    u = np.array(json.load(open(os.path.join(HERE, "..", "owncoat", "rings.json")))["block of 8"]["signs"]); rows = []
    for p in (0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.5):
        found = []
        for even in (True, False):
            B = vox.Loads(vox.block(8), 8, (4, 4), "simple", u, even); e, x = B.lowest(1.0, p, tol=1e-8); found.append((float(e[0]), B, x[:, 0]))
        e, B, x = min(found, key=lambda f: f[0]); plain = B.common(x)[1]
        B.rule = "mixed"; signed = B.common(x)[1]                                                          # the same hop with the other kind's odd or even as a sign: in step with it
        rows.append({"p": p, "level": e, "plain loads": plain, "loads times the other kind's odd-or-even": signed}); print(rows[-1], flush=True)
    by_averages = [{"p": r[0], "first pair": r[1], "second pair": r[2], "plain loads' own wave, squared": None if r[2] == 0 else r[1] * r[2]} for r in json.load(open(os.path.join(HERE, "..", "owncoat", "net.json")))["simple rule, two kinds"]["p, first pair, second pair, level"] if round(r[0] * 50) % 5 == 0]
    save("simple", {"exactly, 8 voxels, common wave between voxels that do not touch": rows, "by averages, endless net": by_averages})


# ---------------------------------------------------------------- the latch

def run_latch():
    """One kind of load, two of them on four voxels. The voxel of section 9CG: count and seat; it turns right if its count becomes odd."""
    c, V, out = vox.block(4), 4, {}
    into, seat = np.array([[0, 0], [1, 0]]), np.eye(2)
    def own(t, p):
        H = 0
        for a, b, k in c:
            turning = vox.at({a: np.kron(into, vox.turned(0.5, vox.PORTS[k], 120)), b: np.kron(into.T, vox.turned(0.5, -vox.PORTS[k], -120))}, 4, V)
            plain = vox.at({a: np.kron(into, seat), b: np.kron(into.T, seat)}, 4, V); part = t * turning + p * plain; H = H - part - part.conj().T
        return H
    count = np.array(sum(vox.at({v: np.kron(np.diag([0, 1]), seat)}, 4, V) for v in range(V)).diagonal().real).round().astype(int); two = np.flatnonzero(count == 2)
    for p in (0.0, 0.1, 0.37, 1.0):
        mine = min(np.linalg.eigvalsh(vox.Loads(c, V, (2,), "mixed", u).matrix(1.0, p))[0] for u in vox.patterns(c, V))
        out["p = %g" % p] = {"lowest level, the count is the latch": float(np.linalg.eigvalsh(own(1.0, p)[two][:, two].toarray())[0]), "lowest level, a latch of its own": float(mine)}
    whole = lambda a, b, k: vox.at({a: vox.click(vox.PORTS[k]), b: vox.click(-vox.PORTS[k])}, 4, V)         # click: right if the count (or latch) goes up, left if it goes down
    a, b, k = c[0]; other = next(x for x in c if x[0] == a and x[1] != b); third = next(x for x in c if x[1] == other[1] and x[0] != a); last = next(x for x in c if x[0] == third[0] and x[1] == b)
    ring = whole(*c[0]) @ whole(*other) @ whole(*third) @ whole(*last); step = vox.at({a: np.kron(into, seat), b: np.kron(into.T, seat)}, 4, V); step = step + step.conj().T
    turn = vox.at({a: np.kron(into, vox.turned(0.5, vox.PORTS[k], 120)), b: np.kron(into.T, vox.turned(0.5, -vox.PORTS[k], -120))}, 4, V); turn = turn + turn.conj().T
    size = lambda m: float(np.linalg.svd(m.toarray(), compute_uv=False)[0]); out["the count is the latch: a ring of four and a plain crossing, order matters by"] = size(ring @ step - step @ ring); out["the same with a crossing that turns"] = size(ring @ turn - turn @ ring)
    save("latch", out)


# ---------------------------------------------------------------- the idle part

def run_idle():
    out, rng = {}, np.random.default_rng(4)
    for V in (4, 6):
        c = vox.block(4) if V == 4 else vox.row(6); H = sum(-s * vox.at({a: vox.click(vox.PORTS[k]), b: vox.click(-vox.PORTS[k])}, 4, V) for (a, b, k), s in zip(c, rng.uniform(.5, 1.5, len(c))))
        e = np.linalg.eigvalsh(H.toarray()); steps = np.flatnonzero(np.diff(e) > 1e-7) + 1; times = np.diff(np.concatenate([[0], steps, [len(e)]]))
        out["%d voxels" % V] = {"levels": len(e), "each comes at least": int(times.min()), "most come": int(np.bincount(times).argmax())}
    save("idle", out)


# ---------------------------------------------------------------- the rings of the block of 16

def run_rings():
    c = vox.sixteen(); saved = json.load(open(os.path.join(HERE, "..", "owncoat", "rings.json")))["block of 16"]; to = {(a, k): (b, i) for i, (a, b, k) in enumerate(c)}; back = {(b, k): (a, i) for i, (a, b, k) in enumerate(c)}; out = {}
    cells = list(itertools.product(range(2), repeat=3))
    for name, key in (("the block's best pattern", "signs"), ("rings at rest", "signs, at rest")):
        u = np.array(saved[key]); half = many = 0
        for a in range(8):
            for x, y, z in itertools.permutations(range(4), 3):
                v, sign = a, 1.0
                for go, k in ((to, x), (back, y), (to, z), (back, x), (to, y), (back, z)): v, i = go[v, k]; sign *= u[i]
                assert v == a; many += 1; half += sign < 0
        q = np.linspace(0, 2 * math.pi, 12, endpoint=False) + .1; total = []                                # the pattern repeated without end: a phase for every step out of the block
        for ph in itertools.product(q, repeat=3):
            M = np.zeros((8, 8), complex)
            for i, (a, b, k) in enumerate(c):
                out_of = k > 0 and cells[a][k - 1] == 1; M[a, b - 8] += u[i] * (np.exp(1j * ph[k - 1]) if out_of else 1)
            total.append(np.linalg.svd(M, compute_uv=False).sum())
        out[name] = {"six-rings with half a turn, share": half / many, "sum of speeds on the block": float(vox.sums(c, 16, u[None])[0].sum()), "level of one turning kind on the endless net, per voxel, t": -float(np.mean(total)) / 16 }
    e = {r["p"]: r["level"] for r in json.load(open(os.path.join(HERE, "..", "owncoat", "sixteen_best.json")))["rows"]}; h = {r["p"]: r["level"] for r in json.load(open(os.path.join(HERE, "..", "owncoat", "sixteen_rest.json")))["rows"]}
    endless = {r[0]: r[2] * 2 for r in json.load(open(os.path.join(HERE, "..", "owncoat", "net.json")))["one kind"]["p, strength of the coat, level, low points"]}
    out["level at p = 0.5, per voxel: best pattern, rings at rest, endless net by averages"] = [e[.5] / 16, h[.5] / 16, endless[.5]]
    for name, key in (("best", "signs"), ("at rest", "signs, at rest")):                                    # where averages put the onset on the block itself
        g = vox.sums(c, 16, np.array(saved[key])[None])[0]; d, P = (lambda x: float((g * g / np.sqrt(g * g + x * x)).mean() / 4)), (lambda x: float((x / np.sqrt(g * g + x * x)).mean())); F = d(0.)
        f = lambda x, p: -(d(x) + F) / 2 - p * ((d(x) + F) * d(x) / 2 + P(x) ** 2 / 2); on = next(p for p in np.arange(.1, 1, .002) if min(f(x, p) for x in np.geomspace(.02, 50, 400)) < f(0., p) - 1e-7); out["averages on the block of 16 set in at, " + name] = float(on)
    save("rings", out)


# ---------------------------------------------------------------- many kinds and easy plain crossing

def run_many():
    c = vox.sixteen(); u = np.array(json.load(open(os.path.join(HERE, "..", "owncoat", "rings.json")))["block of 16"]["signs, at rest"]); rng, out = np.random.default_rng(6), {}
    for N, p in ((1, 4.0), (2, 4.0), (3, 4.0), (4, 2.0), (4, 4.0), (5, 4.0), (6, 4.0)):
        tries = []
        for i in range(6):
            S = 2 * N + 1; E, pair, r = check.settle(c, 16, u, N, p, rng.normal(size=(S * 16, S * 16)) * .3, rounds=1500); tries.append((2 * float(E), float((pair ** 2).sum(1).mean())))
        even = min((2 * net.one(x, p, 0., N), net.P(x) ** 2) for x in net.GRID); tries.sort(); out["%d kinds, p = %g" % (N, p)] = {"lowest found, per voxel": tries[0][0], "its coat": tries[0][1], "even state on the endless net": even[0], "its coat there": even[1], "all tries": [x[0] for x in tries]}; print(N, p, out[list(out)[-1]], flush=True)
    save("many", out)


def port_averages(N, p, f, n=16, rounds=4000, keep=0.4, tol=1e-9):
    """The endless net by averages, mixed rule, t = 1: all voxels of one sort alike, but the four ports free to differ. f holds the averages to begin with: go (the held kind's half that may pair), gf (each of the 2N - 1 others),
    run (the bare twist), port by port; pa, pb (the pair on either sort of voxel); x, y (the pair across a contact). Every contraction is kept. Returns the level per voxel, the averages and the rounds."""
    q = 2 * math.pi * (np.arange(n) + .5) / n; th = np.stack(np.meshgrid(q[:n // 2], q, q, indexing="ij"), -1).reshape(-1, 3); ph = np.concatenate([np.ones((len(th), 1)), np.exp(1j * th)], 1); many = 2 * N - 1; f = dict(f)
    for r in range(rounds):
        go, gf, run, pa, pb, x, y = (f[k] for k in ("go", "gf", "run", "pa", "pb", "x", "y")); level = .5 * (go + many * gf).sum() + p / 2 * ((go + many * gf) * run - pa * pb + x * y).sum()
        M = np.zeros((len(ph), 4, 4), complex); h = ph @ (-1 - p * run); v = ph @ (-p * (go + many * gf)); a = ph @ (-p * y); b = ph.conj() @ (-p * x)
        for (i, j), z in (((0, 1), h), ((2, 3), v), ((0, 2), 4 * p * pb), ((1, 3), 4 * p * pa), ((0, 3), a), ((1, 2), b)): M[:, i, j], M[:, j, i] = z, -np.conj(z)
        w, u = np.linalg.eigh(1j * M); g = -1j * np.einsum("kab,kb,kcb->kac", u, np.sign(w), u.conj()); mean = lambda z, e: (z[:, None] * e).mean(0).real
        new = {"go": mean(g[:, 0, 1], ph.conj()), "gf": mean(h / abs(h), ph.conj()), "run": mean(g[:, 2, 3], ph.conj()), "pa": float(g[:, 0, 2].mean().real), "pb": float(g[:, 1, 3].mean().real), "x": mean(g[:, 0, 3], ph.conj()), "y": mean(g[:, 1, 2], ph)}
        change = max(np.abs(np.asarray(new[k]) - np.asarray(f[k])).max() for k in f); f = {k: keep * np.asarray(f[k]) + (1 - keep) * np.asarray(new[k]) for k in f}
        if change < tol: break
    return float(level) / 2, f, r


def run_ports(N):
    """From p = t/4 to 8 t: is the lowest state by averages even over the four ports, and has it a coat? Four starts: even or all through one port, each with and without a coat."""
    N, rows = int(N), []; even, one = np.ones(4) * .45, np.array([1, .05, .05, .05])
    for p in (.25, .5, .75, 1., 1.5, 2., 2.5, 3., 3.5, 4., 5., 6., 8.):
        found = []
        for w, c in ((even, 0.), (even, .6), (one, 0.), (one, .3)):
            e, f, r = port_averages(N, p, {"go": -w, "gf": -w, "run": w, "pa": c, "pb": c, "x": np.zeros(4), "y": np.zeros(4)}, tol=1e-8); found.append({"level per voxel": e, "coat": float(abs(f["pa"] * f["pb"])), "strongest port less weakest": float(np.ptp(abs(f["gf"]))), "rounds": r})
        best = min(found, key=lambda x: x["level per voxel"]); alike = [x for x in found if x["strongest port less weakest"] < .02]; apart = [x for x in found if x["strongest port less weakest"] >= .02]
        rows.append({"p": p, "lowest": ("pairs off through one port" if best["strongest port less weakest"] >= .02 else "ports alike") + (", with a coat" if best["coat"] > 1e-4 else ", no coat"), "best with ports alike": min(alike, key=lambda x: x["level per voxel"]) if alike else None, "best with one port ahead": min(apart, key=lambda x: x["level per voxel"]) if apart else None}); print(N, p, rows[-1]["lowest"], [None if x is None else [round(x["level per voxel"], 4), round(x["coat"], 4)] for x in (rows[-1]["best with ports alike"], rows[-1]["best with one port ahead"])], flush=True)
    save("ports_%d" % N, {"kinds": N, "rows": rows})


def run_faint():
    save("faint", {"%d kinds" % N: [{"p": p, "coat": float(min((net.one(x, p, 0., N), net.P(x) ** 2) for x in net.GRID)[1])} for p in (1., 1.5, 2., 2.5, 2.8, 3.)] for N in (5, 6, 7, 8)})


# ---------------------------------------------------------------- the slow waves

def run_slow():
    """Eight kinds: four strands, two labels of the hand that the coat has. One kind is in step: a pointer in sixteen directions, so fifteen slow waves. Which of them do the 21 carriers take up?"""
    units = []
    for i in range(4):
        for j in range(4):
            if i < j: m = np.zeros((4, 4), complex); m[i, j] = m[j, i] = .5; units.append(m); m = np.zeros((4, 4), complex); m[i, j], m[j, i] = -.5j, .5j; units.append(m)
    units += [np.diag(d) / math.sqrt(2 * sum(x * x for x in d)) + 0j for d in ((1, -1, 0, 0), (1, 1, -2, 0), (1, 1, 1, -3))]
    labels = [np.array([[0, 1], [1, 0]]) / 2 + 0j, np.array([[0, -1j], [1j, 0]]) / 2, np.diag([.5, -.5]) + 0j]
    acts = [np.kron(m, np.eye(2)) for m in units] + [np.kron(np.eye(4), m) for m in labels] + [np.zeros((8, 8), complex)] * 3      # the other hand's labels do not touch this coat
    held = np.zeros(8, complex); held[6] = 1                                                                # neutral strand, label up
    real = lambda v: np.concatenate([v.real, v.imag]); taken = np.array([real(1j * a @ held) for a in acts]); s = np.linalg.svd(taken, compute_uv=False); rank = int((s > 1e-9).sum())
    U, _, _ = np.linalg.svd(taken.T); rest = U[:, rank:]; rest = rest - np.outer(real(held), real(held) @ rest); w, _, _ = np.linalg.svd(rest); left = w[:, :16 - rank - 1]
    charge = np.kron(np.diag([1 / 6, 1 / 6, 1 / 6, -.5]), np.eye(2)) + np.kron(np.eye(4), labels[2])
    size = (left[:8] ** 2).sum(1) + (left[8:] ** 2).sum(1)
    save("slow", {"slow waves": 15, "taken up by carriers": rank, "left over": left.shape[1], "where the left ones sit": {"strand %d, label %s, charge %.3f" % (i // 2 + 1, "up" if i % 2 == 0 else "down", charge[i, i].real): round(float(size[i]), 6) for i in range(8) if size[i] > 1e-9}})


if __name__ == "__main__":
    globals()["run_" + sys.argv[1]](*sys.argv[2:])
