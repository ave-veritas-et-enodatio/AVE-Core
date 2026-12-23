"""Static facts about the nets named in the graph review. Counting and geometry on fixed
nets only; nothing is stepped in time and nothing is relaxed.
Usage: python3 graph_facts.py <contact-pattern folder> <hands_tests.py> <out.json>"""
import sys, json, itertools
import numpy as np
CP, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, CP)
exec(compile(open(SRC).read().split("# ------------------------------------------------------------------ build")[0], SRC, "exec"), globals())
nets = build_nets()
out = {}

# 1. can the spheres be given two colours so that every contact joins unlike colours
def two_colour(net, reps):
    n = net.n; N = reps ** 3 * n
    def idx(s, T): return (((T[0] % reps) * reps + (T[1] % reps)) * reps + (T[2] % reps)) * n + s
    adj = [[] for _ in range(N)]
    for s in range(n):
        for (b, T, v) in net.nb[s]:
            for c in itertools.product(range(reps), repeat=3):
                adj[idx(s, c)].append(idx(b, (c[0] + T[0], c[1] + T[1], c[2] + T[2])))
    col = [-1] * N; ok = True
    for start in range(N):
        if col[start] >= 0: continue
        col[start] = 0; st = [start]
        while st:
            u = st.pop()
            for w in adj[u]:
                if col[w] < 0: col[w] = 1 - col[u]; st.append(w)
                elif col[w] == col[u]: ok = False
    return ok
for name in ("srs", "diamond", "simple cubic", "body-centred", "face-centred", "ths"):
    net = nets[name]
    out["two colours possible on blocks of 1, 2, 4 cells a side: " + name] = [bool(two_colour(net, r)) for r in (1, 2, 4)]
    out["contacts to a sphere: " + name] = sorted(set(net.coord()))

# 2. our net and its mirror form in one cell: the nearest places of the other net
pair = nets["srs pair"]; srs = nets["srs"]
A = pair.A; Bp = pair.B
near = []
for s in range(4):
    lst = []
    for b in range(4, 8):
        for T in itertools.product(range(-3, 4), repeat=3):
            v = Bp[b] + np.array(T) @ A - Bp[s]
            lst.append((np.linalg.norm(v), b, T, v))
    dmin = min(x[0] for x in lst)
    nn = [x for x in lst if x[0] < dmin + 1e-6]
    own = [v for (b, T, v) in srs.nb[s]]
    normal = np.cross(own[0], own[1]); normal /= np.linalg.norm(normal)
    near.append(dict(distance=float(dmin), how_many=len(nn),
                     along_the_axis_square_to_its_three_contacts=[float(abs(np.dot(x[3] / x[0], normal))) for x in nn],
                     which_places_of_the_other_net=sorted(set(int(x[1]) for x in nn))))
out["pair: nearest places of the other net, by sphere"] = near
# next shell between the nets
d2 = sorted(set(round(float(np.linalg.norm(Bp[b] + np.array(T) @ A - Bp[0])), 6) for b in range(4, 8) for T in itertools.product(range(-3, 4), repeat=3)))[:4]
out["pair: first four separations between the nets"] = d2

# 3. does each contact of the mirror net pass through the middle of one ten-ring of ours
rings = find_rings(srs, 10)
cents = []
for ring in rings:
    pts = np.array([srs.B[s] + np.array(R) @ srs.A for (s, R) in ring])
    cents.append(pts.mean(axis=0))
cents = np.array(cents)
mids = []
for (s, b, T) in pair.edges:
    if s >= 4 and b >= 4:
        mids.append(0.5 * (Bp[s] + Bp[b] + np.array(T) @ A))
mids = np.array(mids)
Ainv = np.linalg.inv(A)
def red(x):
    f = x @ Ainv; return f - np.round(f)
match = []
for m in mids:
    dd = [np.linalg.norm(red(m - c) @ A) for c in cents]
    match.append((int(np.argmin(dd)), float(min(dd))))
out["ten-rings of our net in one repeating cell"] = len(rings)
out["contacts of the mirror net in one repeating cell"] = len(mids)
out["each mirror-net contact's middle against the nearest ten-ring's middle: largest distance"] = max(x[1] for x in match)
out["distinct ten-rings matched"] = len(set(x[0] for x in match))
# and the other way: each of our contacts through a ten-ring of the mirror net
mir = Net(A, Bp[4:])
rings_m = find_rings(mir, 10)
cents_m = np.array([np.array([mir.B[s] + np.array(R) @ mir.A for (s, R) in ring]).mean(axis=0) for ring in rings_m])
mids_o = np.array([0.5 * (srs.B[s] + srs.B[b] + np.array(T) @ A) for (s, b, T) in srs.edges])
match2 = []
for m in mids_o:
    dd = [np.linalg.norm(red(m - c) @ A) for c in cents_m]
    match2.append((int(np.argmin(dd)), float(min(dd))))
out["each of our contacts' middles against the nearest mirror-net ten-ring's middle: largest distance"] = max(x[1] for x in match2)
out["distinct mirror-net ten-rings matched"] = len(set(x[0] for x in match2))

# 4. contacts as points: how many other contacts share a sphere with one contact
out["other contacts sharing a sphere with one contact (our net)"] = sorted(set(
    sum(1 for (b2, T2, v2) in srs.nb[s]) - 1 + sum(1 for x in srs.nb[b]) - 1 for (s, b, T) in srs.edges))
print(json.dumps(out, indent=1))
json.dump(out, open(OUT, "w"), indent=1)
