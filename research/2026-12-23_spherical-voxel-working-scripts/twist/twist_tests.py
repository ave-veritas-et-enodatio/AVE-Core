"""The ring as the source of the missing partner: the fixed lines K0 to K6 and the reported line R1.
Usage: twist_tests.py <folder holding cp_bloch.py and corpus_loader.py> <hands_tests.py> <hands_extra.json> <tw_geom.json> <out json>
Static: eigenvalues of fixed matrices, closed curves, arithmetic. Nothing is stepped in time.
It takes its definitions (the net, the neighbour matrices, the turning number) from the first part of hands_tests.py, unchanged."""
import sys, json, itertools, time, math
import numpy as np
from scipy.optimize import minimize
SRC, XJ, GJ, OUT = sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
sys.argv = [sys.argv[0], sys.argv[1], OUT]
exec(compile(open(SRC).read().split("# ------------------------------------------------------------------ build")[0], "hands_tests_definitions", "exec"), globals())
nets = build_nets(); srs = nets["srs"]; res = {}
Ms = plain_fn(srs); Ppt = (np.pi / A_CUBE) * np.array([1.0, 1.0, 1.0])

def hop_fn(net, amp_by_edge):
    """neighbour matrix with one amplitude on each contact (its reverse hop gets the complex conjugate)"""
    amp = np.zeros(len(net.hS), complex); q = 0
    for s in range(net.n):
        for (b, T, v) in net.nb[s]:
            if (s, b, T) in net.eidx: amp[q] = amp_by_edge[net.eidx[(s, b, T)]]
            else: amp[q] = np.conj(amp_by_edge[net.eidx[(b, s, tuple(-t for t in T))]])
            q += 1
    S, Bc, Tv, n = net.hS, net.hB, net.hT, net.n
    def M(k):
        m = np.zeros((n, n), complex); np.add.at(m, (S, Bc), amp * np.exp(1j * (Tv @ k))); return m
    return M
def herm_err(M, k): m = M(k); return float(np.abs(m - m.conj().T).max())

# ------------------------------------------------------------------ K0 soundness
cube = Net(A_CUBE * np.eye(3), np.vstack([srs.B, srs.B + SRS_PRIM[0]])); Mc = plain_fn(cube); Rpt = Ppt.copy()
def sphere_gap(M, k0, rad, lo, hi, n=400):
    """least gap between level hi and level lo over n directions on a sphere, then refined by a search over the sphere"""
    d = fib(n); g = np.array([(lambda w: w[hi] - w[lo])(lev(M, k0 + rad * x)) for x in d]); i = int(np.argmin(g))
    def f(a):
        x = np.array([np.sin(a[0]) * np.cos(a[1]), np.sin(a[0]) * np.sin(a[1]), np.cos(a[0])]); w = lev(M, k0 + rad * x); return w[hi] - w[lo]
    a0 = np.array([np.arccos(np.clip(d[i][2], -1, 1)), np.arctan2(d[i][1], d[i][0])])
    r = minimize(f, a0, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-13, maxfev=400))
    return float(min(g.min(), r.fun))
K0 = dict(levels_P=[float(x) for x in lev(Ms, Ppt)],
          turning_P=float(turning(Ms, Ppt, 3, rad=0.05, nth=48, nph=96)), turning_minus_P=float(turning(Ms, -Ppt, 3, rad=0.05, nth=48, nph=96)),
          cube_spheres=cube.n, cube_contacts=len(cube.edges), cube_coordination=sorted(set(cube.coord())),
          cube_levels_corner=[float(x) for x in lev(Mc, Rpt)],
          cube_gap_on_sphere_between_upper_two_and_lower_two=sphere_gap(Mc, Rpt, 0.3, 5, 6),
          cube_turning_upper_two_radius_0p3=float(turning(Mc, Rpt, 6, rad=0.3, nth=48, nph=96)))
res["K0"] = K0; log("K0", K0)

# ------------------------------------------------------------------ K1 prograde and retrograde at one level
rng = np.random.default_rng(101); K1 = {}
kk = [rng.random(3) @ srs.G for _ in range(200)]
K1["plain hop"] = float(max(np.abs(lev(Ms, k) - lev(Ms, -k)).max() for k in kk))
net2, offs = doubled(srs); kk2 = [rng.random(3) @ net2.G for _ in range(200)]; worst = 0.0
for p in range(40):
    sg = rng.choice([-1.0, 1.0], size=len(net2.edges)); M = hop_fn(net2, sg)
    worst = max(worst, max(np.abs(lev(M, k) - lev(M, -k)).max() for k in kk2))
K1["40 sign patterns on the doubled cell"] = float(worst); K1["doubled_cell_spheres"] = net2.n; K1["doubled_cell_contacts"] = len(net2.edges)
ang = [60.0, -60.0, math.degrees(math.acos(-1 / 3)), -math.degrees(math.acos(-1 / 3)), 120.0, -120.0, 180.0, -180.0]; K1["two-state unit"] = {}
for a in ang:
    M = turn_fn(srs, np.radians(a)); K1["two-state unit"]["%.2f" % a] = float(max(np.abs(lev(M, k) - lev(M, -k)).max() for k in kk))
K1["worst"] = float(max([K1["plain hop"], K1["40 sign patterns on the doubled cell"]] + list(K1["two-state unit"].values())))
res["K1"] = K1; log("K1", K1)

# ------------------------------------------------------------------ K2 of one hand
K2 = dict(plain_level_P=float(lev(Ms, Ppt)[3]), plain_level_minus_P=float(lev(Ms, -Ppt)[3]), plain_turning_P=K0["turning_P"], plain_turning_minus_P=K0["turning_minus_P"])
X2 = json.load(open(XJ))["X2"]["carried net of the spin step, -120 degrees"]["points"]; Mt = turn_fn(srs, np.radians(-120.0)); rows = []
for p in X2:
    k0 = np.array(p["k_in_2pi_over_a"]) * TWO_PI / A_CUBE
    w, wr = lev(Mt, k0), lev(Mt, -k0)
    rows.append(dict(level=float(0.5 * (w[3] + w[4])), gap_here=float(w[4] - w[3]), gap_at_reverse=float(wr[4] - wr[3]), levels_difference=float(np.abs(w - wr).max()),
                     turning_stored=p["turning"], turning_here=float(turning(Mt, k0, 4, rad=0.004)), turning_at_reverse=float(turning(Mt, -k0, 4, rad=0.004))))
K2["two_state_points"] = rows; K2["two_state_places"] = len(rows)
K2["two_state_worst_levels_difference"] = float(max(r["levels_difference"] for r in rows))
K2["two_state_worst_turning_difference"] = float(max(abs(r["turning_at_reverse"] - r["turning_stored"]) for r in rows))
K2["two_state_turning_by_level"] = {("%+.5f" % lv): sorted(set(round(r["turning_at_reverse"]) for r in rows if abs(r["level"] - lv) < 1e-6)) for lv in sorted(set(round(r["level"], 5) for r in rows))}
res["K2"] = K2; log("K2", {k: v for k, v in K2.items() if k != "two_state_points"})

# ------------------------------------------------------------------ K3 a link that keeps the count
rng = np.random.default_rng(202); K3 = []
def inside_gap(M, k0, rad, lo, hi, starts=40):
    best = 9.0; rg = np.random.default_rng(7)
    def f(x):
        d = x - k0; r = np.linalg.norm(d)
        w = lev(M, x); return (w[hi] - w[lo]) + (10.0 * (r - rad) if r > rad else 0.0)
    for _ in range(starts):
        v = rg.normal(size=3); v *= rad * rg.random() ** (1 / 3) / np.linalg.norm(v)
        x, fv = nm(f, k0 + v, scale=0.03, maxfev=500); best = min(best, fv)
        if best < 1e-9: break
    return float(best)
for kind in ("real", "complex"):
    for t in range(20):
        g = rng.normal(size=len(cube.edges)); h = rng.normal(size=len(cube.edges))
        amp = 1.0 + 0.02 * g + (0.02j * h if kind == "complex" else 0.0)
        M = hop_fn(cube, amp)
        rec = dict(kind=kind, trial=t, hermitian_error=herm_err(M, Rpt + 0.1), largest_change=float(np.abs(amp - 1).max()),
                   levels_corner=[float(x) for x in lev(M, Rpt)[4:]],
                   gap_on_sphere=sphere_gap(M, Rpt, 0.3, 5, 6), turning_upper_two=float(turning(M, Rpt, 6, rad=0.3, nth=48, nph=96)),
                   least_middle_gap_inside=inside_gap(M, Rpt, 0.3, 5, 6))
        K3.append(rec)
    log("K3", kind, "least gap on sphere", min(r["gap_on_sphere"] for r in K3 if r["kind"] == kind), "turning", sorted(set(round(r["turning_upper_two"], 6) for r in K3 if r["kind"] == kind)),
        "least middle gap inside: worst", max(r["least_middle_gap_inside"] for r in K3 if r["kind"] == kind))
res["K3"] = K3
# for comparison, reported: the same sphere with the two points of opposite hand of the simple cubic case would allow a gap; not worked here

# ------------------------------------------------------------------ K4 a turn of travel
rng = np.random.default_rng(303); K4 = []
for t in range(20):
    a = rng.normal(size=3); a /= np.linalg.norm(a); b = np.cross(a, rng.normal(size=3)); b /= np.linalg.norm(b); c = np.cross(a, b)
    U = []
    for j in range(400):
        th = TWO_PI * j / 400; w, V = np.linalg.eigh(Ms(Ppt + 1e-3 * (np.cos(th) * b + np.sin(th) * c))); U.append(V[:, 3])
    prod = 1.0 + 0j
    for j in range(400): prod *= np.vdot(U[j], U[(j + 1) % 400])
    opp = max(abs(np.vdot(U[j], U[j + 200])) for j in range(200))
    K4.append(dict(plane_normal=[float(x) for x in a], product_modulus=float(abs(prod)), product_phase_over_pi=float(abs(np.angle(prod)) / np.pi), largest_overlap_with_reverse=float(opp)))
res["K4"] = K4; log("K4 phase/pi", min(r["product_phase_over_pi"] for r in K4), max(r["product_phase_over_pi"] for r in K4), "largest overlap with reverse", max(r["largest_overlap_with_reverse"] for r in K4),
                    "modulus", min(r["product_modulus"] for r in K4))

# ------------------------------------------------------------------ K5 a one-sided band
K5 = []
for r in (0.1, 0.3, 0.5):
    ph = np.linspace(0, TWO_PI, 2000, endpoint=False)
    e = lambda p: np.stack([np.cos(p), np.sin(p), 0 * p], -1); f = lambda p: np.stack([-np.sin(p), np.cos(p), 0 * p], -1); z = np.array([0, 0, 1.0])
    wdir = lambda p: np.cos(1.5 * p)[:, None] * e(p) + np.sin(1.5 * p)[:, None] * z          # the line across the tube
    band = lambda p, u: e(p) + (u * r) * wdir(p)                                              # ring radius 1
    wind = lambda s: np.stack([(1 + r * np.cos(3 * s)) * np.cos(2 * s), (1 + r * np.cos(3 * s)) * np.sin(2 * s), r * np.sin(3 * s)], -1)
    # the edge u = +1 over two turns of the axis is the (2,3) winding; the edge u = -1 is the same line, one turn on
    edge_err = float(np.abs(band(2 * ph, 1.0) - wind(ph)).max()); other = float(np.abs(band(ph, -1.0) - band(ph + TWO_PI, 1.0)).max())
    nrm = lambda p: np.cross(f(p), wdir(p))                                                   # normal on the centre line
    flip = float(np.einsum('ij,ij->i', nrm(ph), nrm(ph + TWO_PI)).max()); flip_min = float(np.einsum('ij,ij->i', nrm(ph), nrm(ph + TWO_PI)).min())
    th = 0.7; out_n = lambda p: np.cos(th) * e(p) + np.sin(th) * z
    same = float(np.einsum('ij,ij->i', out_n(ph), out_n(ph + TWO_PI)).min())
    K5.append(dict(tube_over_ring=r, edge_against_winding=edge_err, second_edge_is_first_one_turn_on=other, band_normal_dot_after_one_turn=[flip_min, flip], torus_outward_normal_dot_after_one_turn=same))
res["K5"] = K5; log("K5", K5)

# ------------------------------------------------------------------ K6 a held standing wave in motion
K6 = []; c = 299792458.0; h = 6.62607015e-34; hbar = h / TWO_PI; me = 9.1093837015e-31; w0 = me * c * c / hbar
for beta in (0.1, 0.5, 0.9):
    gam = 1 / math.sqrt(1 - beta * beta)
    # a wave exp(i(k x - w t)) with k = +w0/c or -w0/c, seen from a frame moving at +beta c: w' = gam (w - beta c k), k' = gam (k - beta w / c)
    w1, k1 = gam * (w0 - beta * c * (w0 / c)), gam * (w0 / c - beta * w0 / c)
    w2, k2 = gam * (w0 - beta * c * (-w0 / c)), gam * (-w0 / c - beta * w0 / c)
    half_sum_k = 0.5 * (k1 + k2); m = hbar * w0 / c ** 2; debroglie = gam * m * beta * c / hbar
    K6.append(dict(beta=beta, rates_over_w0=[w1 / w0, w2 / w0], rates_expected=[gam * (1 - beta), gam * (1 + beta)], half_sum_of_wave_numbers=half_sum_k,
                   gamma_m_v_over_hbar=debroglie, relative_difference=float(abs(abs(half_sum_k) - debroglie) / debroglie),
                   rates_relative_difference=float(max(abs(w1 / w0 - gam * (1 - beta)), abs(w2 / w0 - gam * (1 + beta))))))
res["K6"] = K6; log("K6", K6)

# ------------------------------------------------------------------ R1 reported
lam = hbar / (me * c); link = 1.06e-15
res["R1"] = dict(geometry=json.load(open(GJ))["rows"],
                 two_state_gap_between_hands_in_hops=0.02904, link_over_hop=link, gap_over_link=0.02904 / link,
                 reduced_compton_length_m=lam,
                 held_ring=dict(no_sign_reversal=dict(radius_over_lambda_bar=1.0, radius_m=lam, next_state_over_lowest=2.0),
                                sign_reversed_after_a_lap=dict(radius_over_lambda_bar=0.5, radius_m=0.5 * lam, next_state_over_lowest=3.0)),
                 tunnelling_action_over_hbar=float(-math.log(link)), muon_ratio=206.7682830, action_difference_for_the_ratio=float(math.log(206.7682830)))
log("R1", {k: v for k, v in res["R1"].items() if k != "geometry"})
res["seconds"] = time.time() - T0
json.dump(res, open(OUT, "w"), indent=1); log("written")
