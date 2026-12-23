"""Both hands at one level: figures added AFTER the fixed tests were worked. Not tests.
Usage: hands_extra.py <folder holding cp_bloch.py and corpus_loader.py> <hands_tests.py> <out json>
Static: eigenvalues of fixed matrices only. It takes its definitions from the first part of hands_tests.py, unchanged."""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize
SRC, OUT = sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0], sys.argv[1], OUT]
exec(compile(open(SRC).read().split("# ------------------------------------------------------------------ build")[0], "hands_tests_definitions", "exec"), globals())
nets = build_nets()
ex = {}

def lay(net, bits_wanted=None):
    """all ring patterns alike by kind that can be laid in the doubled cell: list of (bits, neighbour-matrix function), with the rings"""
    net2, offs = doubled(net)
    L = 3
    while True:
        rings = find_rings(net, L)
        if rings: break
        L += 1
    rows = ring_rows(net, net2, offs, rings); Rr, Tm, piv = gf2_reduce(rows)
    hop_edge = []
    for s in range(net2.n):
        for (b, T, v) in net2.nb[s]:
            key = (s, b, T); hop_edge.append(net2.eidx[key] if key in net2.eidx else net2.eidx[(b, s, tuple(-t for t in T))])
    hop_edge = np.array(hop_edge); res = []
    for bits in itertools.product((0, 1), repeat=len(rings)):
        if bits_wanted is not None and tuple(bits) != tuple(bits_wanted): continue
        F = np.repeat(np.array(bits, np.uint8), 8); Fp = (Tm.astype(int) @ F.astype(int)) % 2
        if Fp[len(piv):].any(): continue
        x = np.zeros(len(net2.edges), np.uint8)
        for r_, c_ in enumerate(piv): x[c_] = Fp[r_]
        res.append((bits, plain_fn(net2, sign=1.0 - 2.0 * x[hop_edge])))
    return res, rings, net2

def refined_overlap(M, G, nu):
    K = GRID @ G; W = np.array([lev(M, k) for k in K])
    top = max(-nm(lambda k: -lev(M, k)[nu - 1], K[i])[1] for i in np.argsort(-W[:, nu - 1])[:6])
    bot = min(nm(lambda k: lev(M, k)[nu], K[i])[1] for i in np.argsort(W[:, nu])[:6])
    return float(top - bot)

# X1. our net, the four-pattern kind of ring pattern: its largest level on grids of three sizes and refined
pats, rings, net2 = lay(nets["srs"], (0, 0, 0, 1, 1, 1)); M = pats[0][1]; x1 = {}
for n in (8, 12, 24):
    fr = np.array(list(itertools.product(np.arange(n) / n, repeat=3))); x1[f"largest level on a centred grid of {n} each way"] = float(max(lev(M, f @ net2.G)[-1] for f in fr))
ex["X1"] = x1; log("X1", x1)

# X2. the two-state unit at 120 degrees: the earlier step's net was the mirror image of the spin step's net
x2 = {}
for label, net, ang in (("carried net of the spin step, -120 degrees", nets["srs"], -120.0), ("its mirror image, +120 degrees", nets["srs mirror"], 120.0),
                        ("carried net of the spin step, +120 degrees", nets["srs"], 120.0)):
    M = turn_fn(net, np.radians(ang)); rng = np.random.default_rng(5)
    pts = find_meetings(M, net.G, 4, [rng.random(3) @ net.G for _ in range(300)], [])
    pts += find_meetings(M, net.G, 4, [rng.random(3) @ net.G for _ in range(300)], pts)
    rec = []
    for p in pts:
        k0 = p @ net.G; w = lev(M, k0)
        kk = min((k0 + np.array(T) @ net.G for T in itertools.product(range(-2, 3), repeat=3)), key=lambda v: np.linalg.norm(v))
        u = kk * A_CUBE / TWO_PI; L = 0.5 * (w[3] + w[4]); mult = int((np.abs(w - L) < 1e-6).sum())
        rec.append(dict(k_in_2pi_over_a=[float(x) for x in u], level=float(L), levels_meeting=mult,
                        turning=float(turning(M, k0, 4, rad=0.004 if mult == 2 else 0.01)),
                        on_body_diagonal=bool(np.abs(np.abs(u) - np.abs(u).mean()).max() < 1e-6), distance_along=float(np.abs(u).mean())))
    two = [r for r in rec if r["levels_meeting"] == 2]
    x2[label] = dict(places=len(rec), two_level_places=len(two), other_places=[(r["levels_meeting"], round(r["level"], 6), round(r["turning"])) for r in rec if r["levels_meeting"] != 2],
                     levels=sorted(set(round(r["level"], 5) for r in two)),
                     turning_by_level={str(lv): sorted(set(round(r["turning"]) for r in two if round(r["level"], 5) == lv)) for lv in sorted(set(round(r["level"], 5) for r in two))},
                     count_by_level={str(lv): sum(1 for r in two if round(r["level"], 5) == lv) for lv in sorted(set(round(r["level"], 5) for r in two))},
                     distance_by_level={str(lv): sorted(set(round(r["distance_along"], 4) for r in two if round(r["level"], 5) == lv)) for lv in sorted(set(round(r["level"], 5) for r in two))},
                     all_on_body_diagonals=bool(all(r["on_body_diagonal"] for r in two)), points=rec)
    log("X2", label, {k: v for k, v in x2[label].items() if k != "points"})
ex["X2"] = x2

# X3. how sharply the angle must be set: overlap of the filled over the empty levels a little off the special angle
x3 = {"diamond, first of four levels filled": {}, "simple cubic, first of two levels filled": {}}
for a in (112.5, 119.0, 119.9, 120.0, 120.1, 121.0, 127.5):
    x3["diamond, first of four levels filled"]["%.1f" % a] = refined_overlap(turn_fn(nets["diamond"], np.radians(a)), nets["diamond"].G, 1)
for a in (172.5, 179.0, 179.9, 180.0):
    x3["simple cubic, first of two levels filled"]["%.1f" % a] = refined_overlap(turn_fn(nets["simple cubic"], np.radians(a)), nets["simple cubic"].G, 1)
ex["X3"] = x3; log("X3", x3)

# X4. the face-centred pattern that passes: which triangles carry the half turn
fcc = nets["face-centred"]; pats, rings, net2 = lay(fcc)
a_f = np.sqrt(2.0); tri = []
for ring in rings:
    P = np.array([fcc.B[s] + np.array(R) @ fcc.A for (s, R) in ring]); cen = P.mean(0)
    nrm = np.cross(P[1] - P[0], P[2] - P[0]); nrm /= np.linalg.norm(nrm)
    apex = None
    for sg in (+1, -1):
        c = cen + sg * np.sqrt(2.0 / 3.0) * nrm; fr = c @ fcc.Ainv
        if np.abs(fr - np.round(fr)).max() < 1e-6: apex = c
    tc = (P.sum(0) + apex) / 4.0 * 4.0 / a_f            # centre of the tetrahedron the triangle is a face of, in quarter cube sides
    odd3 = int(sum(int(round(x)) % 4 == 3 for x in tc))
    nn_ = np.round(nrm * np.sqrt(3)).astype(int); nn_ = nn_ * (1 if nn_[0] > 0 else -1)
    tri.append(dict(plane_normal=[int(x) for x in nn_],
                    tetrahedron="one way" if odd3 % 2 == 0 else "the other way"))
x4 = dict(triangles=tri, patterns={})
want = [(0, 0, 1, 1, 0, 1, 0, 1), (1, 1, 0, 0, 1, 0, 1, 0)]
for bits, M in pats:
    if tuple(bits) in want:
        halves = [tri[i]["tetrahedron"] for i, b in enumerate(bits) if b]
        rgen = np.random.default_rng(2); dev = 0.0
        for _ in range(20):
            k = rgen.random(3) @ net2.G; m = M(k); m2 = m @ m; dev = max(dev, float(np.abs(m2 - (np.trace(m2).real / 8) * np.eye(8)).max()))
        x4["patterns"][str(bits)] = dict(half_turn_triangles_are_faces_of_tetrahedra=sorted(set(halves)), count=len(halves), square_of_matrix_off_a_multiple_of_unity=dev)
ex["X4"] = x4; log("X4", x4["patterns"], [t["tetrahedron"] for t in tri])

# X5. body-centred and face-centred, two-state unit at half a turn: the two levels meet along lines
x5 = {}
for name in ("body-centred", "face-centred"):
    net = nets[name]; M = turn_fn(net, np.pi); rng = np.random.default_rng(9)
    pts = find_meetings(M, net.G, 1, [rng.random(3) @ net.G for _ in range(120)], [])
    x5[name] = dict(starts=120, distinct_places_found=len(pts))
bcc = nets["body-centred"]; M = turn_fn(bcc, np.pi)
nvec = np.array([v for (b, T, v) in bcc.nb[0]]); n4 = [nvec[0]]
for v in nvec[1:]:
    if all(np.linalg.norm(v + w) > 1e-6 and np.linalg.norm(v - w) > 1e-6 for w in n4): n4.append(v)
n4 = np.array(n4)
# choose signs so that the four add to zero
for sg in itertools.product((1, -1), repeat=3):
    cand = np.vstack([n4[0]] + [s_ * v for s_, v in zip(sg, n4[1:])])
    if np.linalg.norm(cand.sum(0)) < 1e-9: n4 = cand; break
worst = 0.0
for al in np.linspace(0.1, 3.0, 30):
    u = np.array([al, al, np.pi - al, -np.pi - al]); k = np.linalg.lstsq(n4, u, rcond=None)[0]
    assert np.abs(n4 @ k - u).max() < 1e-9
    worst = max(worst, float(np.diff(lev(M, k))[0]))
x5["body-centred, greatest gap along the reasoned line"] = worst
ex["X5"] = x5; log("X5", x5)

# X6. where the fastest wave is, for the cases that pass with something faster than the cone
x6 = {}
for name, bits, nu in (("diamond", (1, 1, 1, 1), 4), ("simple cubic", (1, 1, 1), 4), ("face-centred", (0, 0, 1, 1, 0, 1, 0, 1), 4)):
    pats, rings, net2 = lay(nets[name], bits); M = pats[0][1]; rgen = np.random.default_rng(4); h = 1e-5; best = (0.0, None, None)
    for _ in range(4000):
        k = rgen.random(3) @ net2.G
        g = np.array([(lev(M, k + h * e) - lev(M, k - h * e)) / (2 * h) for e in np.eye(3)]); sp = np.sqrt((g ** 2).sum(0)); i = int(np.argmax(sp))
        if sp[i] > best[0]: best = (float(sp[i]), i, float(lev(M, k)[i]))
    x6[name] = dict(largest_slope_found=best[0], level_index=best[1], level_there=best[2], levels_in_all=net2.n)
ex["X6"] = x6; log("X6", x6)

# X7. the two-state unit carried once round each kind of shortest ring: is it the unit matrix with a sign?
x7 = {}
for name, ang in (("simple cubic", 180.0), ("diamond", 120.0), ("ths", 120.0), ("srs", float(np.degrees(np.arccos(-1 / 3)))), ("srs", -120.0)):
    net = nets[name]; L = 3
    while True:
        rings = find_rings(net, L)
        if rings: break
        L += 1
    c, s_ = np.cos(np.radians(ang) / 2), np.sin(np.radians(ang) / 2); recs = []
    for ring in rings:
        W = I2.copy()
        for a_, c_ in zip(ring, ring[1:] + ring[:1]):
            v = net.B[c_[0]] + np.array(c_[1]) @ net.A - net.B[a_[0]] - np.array(a_[1]) @ net.A
            W = W @ (c * I2 - 1j * s_ * (v[0] * SX + v[1] * SY + v[2] * SZ))
        tr = float(np.trace(W).real / 2); recs.append(dict(half_trace=tr, off_a_signed_unit=float(np.abs(W - tr * I2).max())))
    x7["%s at %.4f degrees" % (name, ang)] = dict(half_traces=sorted(set(round(r["half_trace"], 9) for r in recs)), worst_off_a_signed_unit=max(r["off_a_signed_unit"] for r in recs))
ex["X7"] = x7; log("X7", x7)

ex["seconds"] = time.time() - T0
json.dump(ex, open(OUT, "w"), indent=1); log("done")
