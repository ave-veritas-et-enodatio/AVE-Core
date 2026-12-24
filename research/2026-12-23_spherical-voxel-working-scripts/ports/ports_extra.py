"""Reported items after the fixed lines: which pierced choices are one choice turned; the same levels by hop signs and by twist; the hand left by shutting a port.
Usage: ports_extra.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json> <ports_shut json>"""
import os, sys
_o = sys.argv[3]; _here = os.path.dirname(os.path.abspath(__file__))
_a = list(sys.argv); src = open(os.path.join(_here, "ports_dial.py")).read().split('if PART == "dial":')[0]; sys.argv = _a + ["none"]; exec(compile(src, "ports_dial", "exec"), globals()); sys.argv = _a
R10 = find_rings(srs, 10); cells = cells_srs(srs, R10)
# the twenty-four turns of our net, acting on the sixteen alternating choices that repeat with eight spheres
def site(x):
    for b in range(srs.n):
        f = (x - srs.B[b]) @ srs.Ainv
        if np.allclose(f, np.round(f), atol=1e-6): return b, tuple(np.round(f).astype(int))
def cube():
    for p in itertools.permutations(range(3)):
        for s in itertools.product((1, -1), repeat=3): M = np.zeros((3, 3)); M[range(3), p] = s; yield M
ops = []
for O in cube():
    if np.linalg.det(O) < 0: continue
    for b0 in range(4):
        t = srs.B[b0] - O @ srs.B[0]; im = [site(O @ x + t) for x in srs.B]
        if None in im: continue
        nb0 = {site(O @ (srs.B[0] + v) + t) for (_, _, v) in srs.nb[0]}; w = site(O @ srs.B[0] + t); have = {(b, tuple(np.array(w[1]) + T)) for (b, T, _) in srs.nb[w[0]]}
        if nb0 == have: ops.append((O, t))
val = lambda sig, v: (sig[v[0]] + sum(v[1])) % 2
def turned(sig, op):
    O, t = op; out_ = [None] * 4; good = True
    for s in range(4):
        for R in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)):
            q = site(O @ (srs.B[s] + np.array(R) @ srs.A) + t); z = (val(sig, (s, R)) + sum(q[1])) % 2
            if out_[q[0]] is None: out_[q[0]] = z
            good &= out_[q[0]] == z
    assert good; return tuple(out_)
left = set(itertools.product((0, 1), repeat=4)); classes = []
while left:
    o = {min(left)}
    while True:
        n_ = o | {turned(s, op) for s in o for op in ops} | {tuple(1 - x for x in s) for s in o}
        if n_ == o: break
        o = n_
    classes.append(sorted("".join(map(str, s)) for s in o)); left -= o
res["turns"] = len(ops); res["classes"] = classes; log(len(ops), classes)
# the same levels by hop signs and by a twist of 120 degrees, on the block of eight and its double
net, lost = block(ex[0]); G8 = net.G; rows = {}
for x in (0.0, 0.02, 0.3, 1.0):
    Mt = twisted(net, lost, x); Ms, S2, _ = signed(net, lost, x); best = 9
    for sh_ in itertools.product((0, 1), repeat=3):
        for sh2 in itertools.product((0, 0.25), repeat=3):
            dev = 0
            for f in np.random.default_rng(5).random((3, 3)):
                k = f @ S2.G; fold = np.sort(np.concatenate([lev(Mt, k + (np.array(r) * 0.5 + np.array(sh2)) @ G8) for r in itertools.product((0, 1), repeat=3)])); dev = max(dev, np.abs(fold - np.repeat(lev(Ms, k), 2)).max())
            best = min(best, dev)
        break
    rows[str(x)] = float(best)
res["signs against twist, largest difference of levels"] = rows; log(rows)
# the hand: turning sense of every walk of three contacts that is not flat, in what is left of diamond
hands = []
for e in ex:
    net, lost = block(e); cnt = {1: 0, -1: 0}
    for s in range(8):
        P = [(b, v) for (b, T, v) in net.nb[s] if net.edge_of(s, (0, 0, 0), b, T)[0] not in lost]
        for b, v in P:
            Q = [w for (c, T, w) in net.nb[b] if net.edge_of(b, (0, 0, 0), c, T)[0] not in lost and not np.allclose(w, -v)]
            for _, u in P:
                if np.allclose(u, v): continue
                for w in Q:
                    z = np.dot(np.cross(-u, v), w)
                    if abs(z) > 1e-6: cnt[int(np.sign(z))] += 1
    hands.append(dict(removed=e["removed"], right=cnt[1], left=cnt[-1]))
S = {1: 0, -1: 0}
for (b, T, v) in srs.nb[0]:
    for (_, _, u) in srs.nb[0]:
        for (_, _, w) in srs.nb[b]:
            if np.allclose(u, v) or np.allclose(w, -v): continue
            z = np.dot(np.cross(-u, v), w)
            if abs(z) > 1e-6: S[int(np.sign(z))] += 1
res["hand of what is left"] = hands; res["our net, one sphere"] = {str(k): v for k, v in S.items()}; log(hands, S)
json.dump(res, open(_o, "w"), indent=1); log("written")
