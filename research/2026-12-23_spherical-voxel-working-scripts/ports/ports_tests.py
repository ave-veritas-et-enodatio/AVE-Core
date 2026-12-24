"""Four ports or three and the inside: fixed lines Q14 to Q17.
Usage: ports_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <out json>
Levels of fixed matrices, products of turns round rings, solutions over two-valued numbers. Nothing is stepped in time."""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ports_defs.py")).read(), "ports_defs", "exec"), globals())
OUT = sys.argv[3]; res = {}; rng = np.random.default_rng(2024)
srs = nets["srs"]; R10 = find_rings(srs, 10); cells = cells_srs(srs, R10)
S2, offs = doubled(srs); C1 = Contacts(srs); C2 = Contacts(S2)
log("srs rings", len(R10), "cells", len(cells), "parting spheres", list(cells.values()))
RR = ring_rows(srs, S2, offs, R10)                                 # 8 places for each kind, in order
def ring_row(q, r0): return 8 * q + offs.index(tuple(x % 2 for x in r0))

# ---- Q14: an inside that is a dead end only shifts levels
pats = [p for p in itertools.product((0, 1), repeat=6) if all(sum(p[q] for q, _ in tri) % 2 == 0 for tri in cells)]
K20 = rng.random((20, 3)); worst = {"one part": 0.0, "two parts": 0.0}; cnt = 0
def small2(E, L, w, Hin):
    """two parts, levels not in pairs: a level of size one joined to an inside in pairs gives each level twice; compare each level once"""
    F = np.sort(np.concatenate([np.linalg.eigvalsh(np.block([[l * I2, w.conj().T], [w, Hin]])) for l in L])); return max(np.abs(F - e).min() for e in E)
over = 0; worst2 = {"one part": 0.0, "two parts": 0.0}
def off_line(E, L, s):
    """as fixed: the distance of E - s(E) from the nearest level without insides; counts the places where it passes 1e-8"""
    global over
    d = [np.abs(L - (e - s(e))).min() for e in E]; over += sum(x >= 1e-8 for x in d); return max(d)
def small(E, L, w, Hin):
    """added: the same statement without dividing by a small number. Every level is a level of one level L joined to one inside"""
    c = len(w[0]); m = len(Hin); F = np.sort(np.concatenate([np.linalg.eigvalsh(np.block([[l * np.eye(c), w.conj().T], [w, Hin]])) for l in L])); return np.abs(np.sort(E) - F).max()
for p in pats:
    x = solve2(RR, np.repeat(np.array(p, np.uint8), 8)); assert x is not None
    sg = np.array([(-1.0) ** x[S2.edge_of(s, (0, 0, 0), b, T)[0]] for s in range(S2.n) for (b, T, v) in S2.nb[s]]); M = plain_fn(S2, sg)
    for m in range(1, 6):
        A = rng.normal(size=(m, m)); Hin = (A + A.T); v = rng.uniform(0.3, 1.5, size=(m, 1)); n = S2.n
        s = lambda e: float((v.T @ np.linalg.solve(e * np.eye(m) - Hin, v))[0, 0])
        for f in K20:
            h = M(f @ S2.G); L = np.linalg.eigvalsh(h)
            W = np.block([[h, np.kron(np.eye(n), v.T)], [np.kron(np.eye(n), v), np.kron(np.eye(n), Hin)]]); E = np.linalg.eigvalsh(W); worst["one part"] = max(worst["one part"], off_line(E, L, s)); worst2["one part"] = max(worst2["one part"], small(E, L, v, Hin)); cnt += len(W)
M = turn_fn(srs, 2 * np.pi / 3); n = srs.n
for m in range(1, 6):
    A = rng.normal(size=(m, m)); H = np.kron(A + A.T, I2).astype(complex)
    for a in range(3): B = rng.normal(size=(m, m)); H = H + 1j * np.kron(B - B.T, SG[a])
    v = sum(np.kron(rng.uniform(0.2, 1.0, size=(m, 1)), (I2 if a == 3 else 1j * SG[a])) for a in range(4))
    def sm(e): return v.conj().T @ np.linalg.solve(e * np.eye(2 * m) - H, v)
    for f in K20:
        h = M(f @ srs.G); L = np.linalg.eigvalsh(h); W = np.block([[h, np.kron(np.eye(n), v.conj().T)], [np.kron(np.eye(n), v), np.kron(np.eye(n), H)]]); E = np.linalg.eigvalsh(W); cnt += len(E); worst2["two parts"] = max(worst2["two parts"], small(E, L[::2], v, H) if np.abs(L[::2] - L[1::2]).max() < 1e-9 else small2(E, L, v, H))
        worst["two parts"] = max(worst["two parts"], off_line(E, L, lambda e: float(sm(e)[0, 0].real)), max(np.abs(sm(e) - sm(e)[0, 0] * I2).max() for e in E))
res["Q14"] = dict(ring_patterns=len(pats), levels_checked=cnt, largest_miss=worst, levels_past_1e_8=over, largest_miss_without_dividing=worst2, holds=bool(len(pats) == 8 and max(worst.values()) < 1e-8), holds_without_dividing=bool(max(worst2.values()) < 1e-8)); log("Q14", res["Q14"])

# ---- Q15: twisted contacts and solid or bent material
def rsu():
    q = rng.normal(size=4); q /= np.linalg.norm(q); return q[0] * I2 + 1j * sum(q[i + 1] * SG[i] for i in range(3))
def walk(cyc, U, g):
    """turn picked up round a closed walk of (sphere, place): contact turns U, port frames g inside each sphere"""
    M = I2; L = len(cyc)
    for i in range(L):
        a, b = cyc[i], cyc[(i + 1) % L]; c = cyc[(i + 2) % L]; key = (a, b); u = U[key] if key in U else U[(b, a)].conj().T
        M = g[(b, c)] @ g[(b, a)].conj().T @ u @ M
    return M
w15 = 0.0; tested = 0; minall = []
for tri, part in cells.items():
    cyc = {}
    for q, r0 in tri: cyc[q, r0] = [(s, tuple(x + y for x, y in zip(R, r0))) for s, R in R10[q]]
    v1, v2 = part; paths = []
    for c in cyc.values():                                     # the two ways from one parting sphere to the other on each ring
        i = c.index(v1); d = c[i:] + c[:i]; j = d.index(v2); paths += [tuple(d[:j + 1]), tuple([d[0]] + d[1:][::-1][:len(d) - j])]
    paths = sorted(set(paths)); assert len(paths) == 3 and all(len(p) == 6 for p in paths)
    for _ in range(250):
        U, g = {}, {}
        for p in paths:
            for a, b in zip(p, p[1:]): U[(a, b)] = rsu(); g[(a, b)] = rsu(); g[(b, a)] = rsu()
        H = [walk(list(paths[i]) + list(paths[j][1:-1][::-1]), U, g) for i, j in ((0, 1), (1, 2), (2, 0))]
        # each walk starts by leaving v1 along path i; refer all three to one frame inside v1
        fr = [g[(paths[i][0], paths[i][1])] for i in range(3)]
        H = [fr[i].conj().T @ H[i] @ fr[i] for i in range(3)]
        w15 = max(w15, np.abs(H[2] @ H[1] @ H[0] - I2).max()); tested += 1; minall.append(max(0.5 * np.trace(h).real for h in H))
dia = nets["diamond"]; R6 = find_rings(dia, 6); D2, offd = doubled(dia); xd = solve2(ring_rows(dia, D2, offd, R6), np.ones(8 * len(R6), np.uint8))
def rt(net, ring, t):
    pos = [net.B[s] + np.array(R) @ net.A for s, R in ring]; M = I2
    for i in range(len(ring)): M = spin(pos[(i + 1) % len(ring)] - pos[i], t) @ M
    return M
d120 = max(np.abs(rt(dia, r, 2 * np.pi / 3) + I2).max() for r in R6)
res["Q15"] = dict(cells=len(cells), draws=tested, product_of_the_three_ring_turns_less_one=w15, least_over_draws_of_the_largest_half_trace=float(min(minall)),
                  diamond_ring_kinds=len(R6), diamond_all_reversed_by_hop_signs=xd is not None, diamond_all_reversed_at_120_miss=float(d120), holds=bool(w15 < 1e-12 and xd is not None and d120 < 1e-12)); log("Q15", res["Q15"])

# ---- Q16: pierced spheres
def ring_eqs(C, net, S, of, rings):
    """rows over (contacts, passes): a ring's sign is the product of its contacts' signs and its passes' signs"""
    rows = []
    for ring in rings:
        for r0 in of:
            row = np.zeros(C.m + len(C.passes), np.uint8); cyc = [wrap(net, of, s, tuple(x + y for x, y in zip(R, r0))) for s, R in ring]; L = len(cyc)
            for i in range(L):
                a, b, c = cyc[i], cyc[(i + 1) % L], cyc[(i + 2) % L]; row[S.edge_of(a[0], a[1], b[0], b[1])[0]] ^= 1
                pt = [next(j for j, (bb, T, v) in enumerate(S.nb[b[0]]) if (bb, tuple(x + y for x, y in zip(b[1], T))) == o) for o in (a, c)]
                row[C.m + C.pidx[(b[0], min(pt), max(pt))]] ^= 1
            rows.append(row)
    return np.array(rows)
E = ring_eqs(C2, srs, S2, offs, R10); Pr = np.zeros((S2.n, E.shape[1]), np.uint8)
for q, (s, i, j) in enumerate(C2.passes): Pr[s, C2.m + q] = 1
nc = 0; pairs = []
for tri, part in cells.items():
    for r0 in offs:
        rows = [ring_row(q, tuple(x + y for x, y in zip(r, r0))) for q, r in tri]; ends = [wrap(srs, offs, s, tuple(x + y for x, y in zip(R, r0)))[0] for s, R in part]
        nc += int(np.array_equal(E[rows].sum(0) % 2, (Pr[ends[0]] + Pr[ends[1]]) % 2)); pairs.append(tuple(sorted(ends)))
up = sorted(set(pairs)); one1 = np.ones(len(E), np.uint8)
def with_p(p): return solve2(np.vstack([E, Pr]), np.concatenate([one1, p]))
base = np.zeros(S2.n, np.uint8)
for a, b in up: base[a] = 1
s0 = with_p(base); hom = 0
for a, b in up:
    p = np.zeros(S2.n, np.uint8); p[[a, b]] = 1; hom += solve2(np.vstack([E, Pr]), np.concatenate([0 * one1, p])) is not None
none = with_p(np.zeros(S2.n, np.uint8)); allp = with_p(np.ones(S2.n, np.uint8))
A_ = np.array(sorted(cells.values(), key=str), dtype=object)
res["Q16"] = dict(rings=len(E), cells_checked=len(pairs), cells_whose_three_rings_add_to_their_two_parting_spheres=nc, parting_pairs=[list(map(int, p)) for p in up], pairs_cover_all_spheres=bool(sorted(x for p in up for x in p) == list(range(S2.n))),
                  parting_spheres_in_the_net=[[(int(s), list(map(int, R))) for s, R in v] for v in cells.values()], base_choice_solvable=s0 is not None, swaps_solvable=hom, swaps=len(up),
                  none_pierced_solvable=none is not None, all_pierced_solvable=allp is not None, choices=2 ** len(up))
res["Q16"]["holds"] = bool(nc == len(pairs) and res["Q16"]["pairs_cover_all_spheres"] and s0 is not None and none is None and allp is None)   # one swapped pair needs signs that repeat with a larger block: ports_pierced.py; log("Q16", res["Q16"])

# ---- Q17: the wave's own turn
def own(ring, net, t):
    pos = [net.B[s] + np.array(R) @ net.A for s, R in ring]; L = len(ring); d = [pos[(i + 1) % L] - pos[i] for i in range(L)]; M = I2; bend = []
    for i in range(L):
        a, b = d[i], d[(i + 1) % L]; ax = np.cross(a, b); s_ = np.linalg.norm(ax); bend.append(np.degrees(np.arctan2(s_, a @ b)))
        M = spin(ax / s_, np.arctan2(s_, a @ b)) @ spin(a, t) @ M
    return M, d[0], bend
rows17 = []
for ring in R10:
    M, d0, bend = own(ring, srs, 0.0); ang = 2 * np.degrees(np.arctan2(-(np.array([np.trace(M @ s).imag for s in SG]) @ d0) / 2, np.trace(M).real / 2)); th = sorted(((360 * m - ang) / 10) for m in range(-40, 41) if 0 <= (360 * m - ang) / 10 < 360)
    vals = [own(ring, srs, np.radians(t))[0] for t in th]; miss = max(min(np.abs(v - I2).max(), np.abs(v + I2).max()) for v in vals)
    scan = np.array([1 - (0.5 * np.trace(own(ring, srs, np.radians(t))[0]).real) ** 2 for t in np.arange(0, 360, 0.5)])
    rows17.append(dict(bend=[round(min(bend), 6), round(max(bend), 6)], turn_with_no_twist=float(ang), closes_at=[round(t, 6) for t in th], signs=[int(np.sign(np.trace(v).real)) for v in vals], miss=float(miss), least_by_scan=int(sum((scan < np.roll(scan, 1)) & (scan <= np.roll(scan, -1))))))
same = max(abs(np.array(r["closes_at"]) - np.array(rows17[0]["closes_at"])).max() for r in rows17)
res["Q17"] = dict(rings=rows17, same_for_all_rings=float(same), holds=bool(same < 1e-6 and all(len(r["closes_at"]) == 10 and r["miss"] < 1e-9 and sum(s < 0 for s in r["signs"]) == 5 and r["least_by_scan"] == 10 and abs(np.diff(r["closes_at"]) - 36).max() < 1e-6 for r in rows17))); log("Q17", res["Q17"])
json.dump(res, open(OUT, "w"), indent=1, default=float); log("written")
