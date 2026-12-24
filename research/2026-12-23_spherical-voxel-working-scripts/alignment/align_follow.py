"""Fixed lines Q28, Q29, Q30 and Q31: how far neighbors follow; rows of paired fourth ports; whole numbers; weights.
Usage: align_follow.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json>"""
import os, sys
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "align_defs.py")).read(), "align_defs", "exec"), globals())
D, _ = stiffness(dia, T120, T120)
sites = [(0, (0, 0, 0))] + [(b, T) for (b, T, v) in dia.nb[0]] + [(s, (n, 0, 0)) for n in range(1, 10) for s in (0, 1)] + [(s, (n, n, -n)) for n in range(1, 6) for s in (0, 1)] + [(s, (n, -n, 0)) for n in range(1, 8) for s in (0, 1)]
def green(N):
    """response of a voxel to a push on voxel 0, on a block of N^3 cells whose far sides are joined with a change of sign"""
    f = (np.arange(N) + 0.5) / N; K = np.array(list(itertools.product(f, f, f))); K = K[K[:, 0] < 0.5]; ks = K @ dia.G; Q = np.array([np.linalg.inv(D(k))[:, :3] for k in ks]); out_ = []
    for s, R in sites: ph = np.exp(1j * (ks @ (np.array(R) @ dia.A))); out_.append(2 * np.einsum("k,kab->ab", ph, Q[:, 3 * s:3 * s + 3, :]).real / N ** 3)
    return np.array(out_)
def limit(N): a, b, c = green(N), green(2 * N), green(4 * N); ab, bc = 2 * b - a, 2 * c - b; return (8 * bc - ab) / 7, bc      # the far sides enter as 1/width and as 1/width^3; both removed
g, ones = limit(12); check = float(np.abs(limit(10)[0] - g).max() / np.trace(g[0]) * 3)
own = np.array([fr(s, R).T @ g[i] for i, (s, R) in enumerate(sites)]); g0 = np.trace(own[0]) / 3; nb = [np.trace(own[i]) / 3 / g0 for i in range(1, 5)]; off = max(np.abs(own[i] - np.trace(own[i]) / 3 * np.eye(3)).max() for i in range(len(sites))) / g0
rows = []
for i, (s, R) in enumerate(sites):
    r = float(np.linalg.norm(dia.B[s] + np.array(R) @ dia.A - dia.B[0]))
    if 4 <= r <= 10: rows.append((r, float(np.trace(own[i]) / 3 / g0), float(r * np.trace(own[i]) / 3 / g0)))
pr = [x[2] for x in rows]; res["Q28"] = dict(change_with_block_sizes=check, neighbors_follow_by=[float(x) for x in nb], other_axes_over_same=float(off), distance_turn_product=rows, product_range=[min(pr), max(pr)], smooth_formula_product=float(1 / (4 * np.pi * A_ * g0)), own_response_times_K=float(g0), holds=bool(all(round(x, 2) == 0.44 for x in nb) and max(pr) / min(pr) < 1.1)); log("Q28", {k: v for k, v in res["Q28"].items() if k != "distance_turn_product"})
# ---- Q29: rows
def pairings(n):
    """ways to pair every voxel of a closed row of n with one of its two neighbors on the row"""
    return sum(all((c[i] == 1) == (c[(i + 1) % n] == 0) for i in range(n)) for c in itertools.product((0, 1), repeat=n))
P_ = [pairings(n) for n in (2, 4, 6, 8, 10, 12)]; one_change = [min(sum(a != b for a, b in zip(x, y)) for x, y in [((0, 1) * (n // 2), (1, 0) * (n // 2))]) for n in (2, 4, 6)]
res["Q29"] = dict(ways_for_a_row_of_2_to_12=P_, voxels_that_change=one_change, ways_on_the_block_of_32=2 ** 16, holds=bool(all(p == 2 for p in P_) and one_change == [2, 4, 6])); log("Q29", res["Q29"])
# ---- Q30, Q31: on the three-sphere, angles eta, alpha, beta
def shape(p, q, ne=400, nb_=720):
    x, w = np.polynomial.legendre.leggauss(ne); eta = (x + 1) * np.pi / 4; we = w * np.pi / 4; c, s = np.cos(eta), np.sin(eta); a, b = c ** p, s ** q; n2 = a * a + b * b; th = np.arctan2(b, a); dth = (a * (q * s ** (q - 1) * c) - b * (-p * c ** (p - 1) * s)) / n2
    number = (we * np.cos(th) * np.sin(th) * dth).sum() * p * q * (2 * np.pi) ** 2 / (2 * np.pi ** 2); dens = dth ** 2 + (p * np.cos(th) / c) ** 2 + (q * np.sin(th) / s) ** 2
    be = 2 * np.pi * (np.arange(nb_) + 0.5) / nb_; inv = np.array([(1 / (1 - s_ * np.sin(be))).mean() for s_ in s]); inv = np.where(s < 1, 1 / np.sqrt(1 - s * s), inv)             # mean over beta of 1/(1 - X4)
    return float(number), float((we * c * s * dens * inv).sum() * (2 * np.pi) ** 2)                 # whole number; integral of |grad U|^2 over space, in units of the size
sh = {f"({p},{q})": shape(p, q) for p, q in ((1, 1), (2, 3), (1, 2), (3, 2))}
turns = {name: float((0.5 * np.trace(spin(np.array([0, 0, 1.0]), 2 * np.pi * m)).real)) for name, m in (("two turns", 2), ("three turns", 3), ("one turn", 1))}
res["Q30"] = dict(shapes=sh, sign_after=turns, holds=bool(abs(sh["(1,1)"][0] - 1) < 1e-3 and abs(sh["(2,3)"][0] - 6) < 6e-3 and turns["two turns"] > 0.999 and turns["three turns"] < -0.999)); log("Q30", res["Q30"], "12 pi^2 =", 12 * np.pi ** 2)
lam = 3.8615926744e-13; d = 5e-28; KC = 14.501274586570007                                     # grip in hbar c / d, carried from Q23
wt = {k: float(2 * A_ * KC * v[1] * (lam / d) ** 2) for k, v in sh.items()}; res["Q31"] = dict(stiffness_A_in_K_over_d=A_, weight_in_electrons=wt, holds=bool(min(wt["(1,1)"], wt["(2,3)"]) > 1e30)); log("Q31", res["Q31"])
json.dump(res, open(OUTFILE, "w"), indent=1, default=float); log("written")
