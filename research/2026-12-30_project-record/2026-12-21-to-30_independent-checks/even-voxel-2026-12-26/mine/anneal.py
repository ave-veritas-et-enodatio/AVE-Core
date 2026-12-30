"""Iterated climb: from random signs, kick a small region, climb, keep if lower. usage: anneal.py kind(kel|vor) size rule(alike|area) r seconds seed"""
import sys, time
from vor import *
kind, size, rule, r, secs, seed = sys.argv[1], int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
if kind == "kel":
    net = kelvin(size); hexa = np.abs(net.nv).max(1) < .9; A = np.where(hexa, 3 * np.sqrt(3) / 2, 1.); area = A / A.mean(); ph = [np.array([.5, .5, .5]) * np.pi]
else: net = foam(size, 100 + seed); area = net.t; ph = [np.array([.5, .5, .5]) * np.pi]
net.t = area if rule == "area" else np.ones(len(area)); E = price(net, r)[0] if kind == "vor" else r * 2 * net.t.sum() / net.n
one = np.ones(len(net.t)); e0 = net.level(one, r, E, ph); rng = np.random.default_rng(seed); t0 = time.time(); ends = []; nb = [[] for _ in range(net.n)]
for w, (i, j) in enumerate(net.w): nb[i].append(w); nb[j].append(w)
# what single walls, turned over, cost from all plus
c = []
for w in rng.choice(len(one), min(12, len(one)), replace=False):
    s = one.copy(); s[w] = -1; c.append(((net.level(s, r, E, ph) - e0) * net.n, net.wrong(s).sum()))
print(sys.argv[1:], "voxels %d, walls %.2f, seams %.2f a voxel, price %.4f, all plus %.5f; one wall over: cost %.3f to %.3f p, a wrong seam %.4f to %.4f" % (net.n, len(one) / net.n, len(net.seams) / net.n, E, e0, min(x for x, _ in c), max(x for x, _ in c), min(x / y for x, y in c), max(x / y for x, y in c)), flush=True)
while time.time() - t0 < secs:
    s, e = net.climb(rng.choice([-1., 1.], len(one)), r, E, ph); still = 0; T = .02
    while still < 150 and time.time() - t0 < secs:
        v = rng.integers(net.n); z = s.copy(); ws = nb[v] if rng.random() < .5 else list({x for k in rng.choice(nb[v], 2) for x in nb[net.w[k][0]] + nb[net.w[k][1]]})
        z[ws] = np.where(rng.random(len(ws)) < .5, -z[ws], z[ws]); z, ez = net.climb(z, r, E, ph)
        if ez < e - 1e-9: s, e, still = z, ez, 0
        else:
            still += 1
            if rng.random() < np.exp(-(ez - e) * net.n / T): s, e = z, ez
    ends.append((round((e - e0) * net.n, 4), int(net.wrong(s).sum())))
ends.sort(); print(sys.argv[1:], "ends of", len(ends), "runs from random signs: (level of the whole box over all plus, wrong seams)", [(float(a), b) for a, b in ends[:14]], flush=True)
