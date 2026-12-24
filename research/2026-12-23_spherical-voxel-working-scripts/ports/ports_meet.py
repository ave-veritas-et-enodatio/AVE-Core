"""Fixed line Q18: a unit on the contacts of our net, against conditions P1 to P4 at every whole filling.
Usage: ports_meet.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json> pierced <0..7> | own <0..9> [fillings]"""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports_defs.py")).read(), "ports_defs", "exec"), globals())
OUT, KIND, IDX = sys.argv[3], sys.argv[4], int(sys.argv[5]); srs = nets["srs"]
if KIND == "pierced":
    sig = [(0,) + t for t in itertools.product((0, 1), repeat=3)][IDX]                              # the other eight are these moved by one step
    R10 = find_rings(srs, 10); S2, offs = doubled(srs); C = Contacts(S2)
    rows, tgt = [], []
    for ring in R10:
        for r0 in offs:
            row = np.zeros(C.m + len(C.passes), np.uint8); cyc = [wrap(srs, offs, s, tuple(x + y for x, y in zip(R, r0))) for s, R in ring]
            for i in range(10):
                a, b, c = cyc[i], cyc[(i + 1) % 10], cyc[(i + 2) % 10]; row[S2.edge_of(a[0], a[1], b[0], b[1])[0]] ^= 1
                pt = [next(j for j, (bb, T, v) in enumerate(S2.nb[b[0]]) if (bb, tuple(x + y for x, y in zip(b[1], T))) == o) for o in (a, c)]; row[C.m + C.pidx[(b[0], min(pt), max(pt))]] ^= 1
            rows.append(row); tgt.append(1)
    for v in range(S2.n):
        row = np.zeros(C.m + len(C.passes), np.uint8)
        for q, (s, i, j) in enumerate(C.passes): row[C.m + q] = s == v
        rows.append(row); tgt.append((sig[v % srs.n] + sum(offs[v // srs.n])) % 2)
    x = solve2(np.array(rows), np.array(tgt, np.uint8)); assert x is not None
    # a contact's own sign is carried by one of its two ends: at the sphere where its numbering starts
    first = [e[0] for e in S2.edges]; con = x[:C.m]; pas = x[C.m:]
    def U(s, i, j):
        z = pas[C.pidx[(s, min(i, j), max(i, j))]]
        for p in (i, j): z = z ^ (con[C.ports[s][p][0]] & (first[C.ports[s][p][0]] == s))
        return np.array([[(-1.0) ** z]], complex)
    M = C.matrix(U); G = S2.G; N = C.m; name = "pierced choice " + "".join(map(str, sig))
else:
    C = Contacts(srs); R10 = find_rings(srs, 10); th = np.radians(1.4712206344906916 + 36 * IDX)
    def U(s, i, j):
        a, b = -C.ports[s][i][2], C.ports[s][j][2]; ax = np.cross(a, b); sn = np.linalg.norm(ax)
        return spin(b, th / 2) @ spin(ax / sn, np.arctan2(sn, a @ b)) @ spin(a, th / 2)
    M = C.matrix(U); G = srs.G; N = 2 * C.m; name = "own turn, twist %.4f" % np.degrees(th)
k = np.random.default_rng(1).random(3) @ G; herm = float(np.abs(M(k) - M(k).conj().T).max())
if len(sys.argv) > 6:                                                                              # these fillings only
    NUS = list(map(int, sys.argv[6].split(","))); src = open(HT).read(); src = src[src.index("def analyse("):src.index("def summary(")]
    exec(compile(src.replace("for nu in range(1, N):", "for nu in NUS:"), "analyse", "exec"), globals())
r, Wv = analyse(M, G, N, label=name); s = summary(r)
json.dump(dict(name=name, levels=N, hermitian_miss=herm, per_filling={str(a): b for a, b in r.items()}, **s), open(OUT, "w"), indent=1, default=float)
from collections import Counter
for a, b in r.items():
    if len(sys.argv) > 6: log(a, {q: v for q, v in b.items() if q != "points"}, [(np.round(p["frac"], 4).tolist(), p["levels_meeting"], round(p["least_over_greatest_gap"][0], 4), round(p["growth"], 3), round(p.get("turning", 9), 3)) for p in b.get("points", [])][:8])
log(name, "hermitian", herm, Counter(s["verdicts"].values()), "found", s["found"], "undecided", s["undecided"], "least overlap", s["least_overlap"])
