"""Roll and agree together on the cage: the tests T1 to T7 of the note of 2026-12-23.
Static: closed-form first and second differences of the frame law F at fixed patterns, the rolling tables of the
earlier cage steps, eigenvalues of fixed matrices, least-squares solutions, and static searches (for the trapped
sphere's frame in T4, for points of vanishing first difference in T5; the path of a search means nothing).
Nothing is stepped in time. Run: python3 both_tests.py (about five minutes; writes both_tests.json)."""
import json, os, math, itertools, collections
import numpy as np
from scipy.optimize import linprog, least_squares, minimize
from scipy.linalg import eigh

HERE0 = os.path.dirname(os.path.abspath(__file__)); STORE = os.path.join(HERE0, "..", "cage-store"); SEVEN = os.path.join(HERE0, "..", "cage-of-seven")
exec(open(os.path.join(STORE, "store_tests.py")).read().split("# ---- W1")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = STORE"))   # cages and rolling tables
exec(open(os.path.join(SEVEN, "cage_tests.py")).read().split("# ---- self-check")[0].split("rng = np.random.default_rng(2026122303)")[1])                   # the frame law and its differences
J = 1.0; rng = np.random.default_rng(2026122314); B = {"arrangements": dict(seven=len(sevens), eight=len(eights))}
LAW = "F"


def rot(q):
    w, x, y, z = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)], [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)], [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])


def blk(Q):
    n = len(Q); R = np.zeros((3*n, 3*n))
    for i, q in enumerate(Q): R[3*i:3*i+3, 3*i:3*i+3] = rot(q)
    return R


def space(Q, links):
    """First and second differences of F per unit turn of each sphere about the axes of space (the frame is the sphere's orientation)."""
    R = blk(Q); return R @ grad_turn(Q, links, LAW), R @ hess_turn(Q, links, LAW) @ R.T


def turned_in_space(Q, th):
    out_ = []
    for i, q in enumerate(Q):
        e = th[3*i:3*i+3]; n = np.linalg.norm(e); r = np.array([1.0, 0, 0, 0]) if n < 1e-300 else np.r_[math.cos(n/2), math.sin(n/2)*e/n]
        out_.append(qmul(r, q))
    return np.array(out_)


def setq(g, Q): return np.array([qmul(g, q) for q in Q])


# ---- self-check: the differences in the frame of space against central differences
Q0 = rand_q(8); lk7 = wheel(7, LAW); g0, H0 = space(Q0, lk7); h = 1e-4; n = 24; gn = np.zeros(n); Hn = np.zeros((n, n)); f0 = energy(Q0, lk7, LAW)
for a in range(n):
    e = np.zeros(n); e[a] = h; fp = energy(turned_in_space(Q0, e), lk7, LAW); fm = energy(turned_in_space(Q0, -e), lk7, LAW); gn[a] = (fp - fm)/(2*h); Hn[a, a] = (fp - 2*f0 + fm)/h**2
for a in range(n):
    for b in range(a+1, n):
        e = np.zeros(n); e[a] = h; e[b] = h; fpp = energy(turned_in_space(Q0, e), lk7, LAW); e[b] = -h; fpm = energy(turned_in_space(Q0, e), lk7, LAW)
        e[a] = -h; fmm = energy(turned_in_space(Q0, e), lk7, LAW); e[b] = h; fmp = energy(turned_in_space(Q0, e), lk7, LAW); Hn[a, b] = Hn[b, a] = (fpp - fpm - fmp + fmm)/(4*h*h)
B["self_check_in_the_frame_of_space"] = dict(first=float(abs(g0 - gn).max()), second=float(abs(H0 - Hn).max()), total_moment=float(np.linalg.norm(g0.reshape(8, 3).sum(0))))
assert B["self_check_in_the_frame_of_space"]["first"] < 1e-6 and B["self_check_in_the_frame_of_space"]["second"] < 1e-5

settings = [rand_q() for _ in range(20)]


def wound(N, m):
    gam = math.pi*m/N; return np.array([[0.0, math.cos(j*gam), math.sin(j*gam), 0.0] for j in range(N)] + [[1.0, 0, 0, 0]])


def sign_round(Q, N):
    q = Q[0].copy(); s = 1.0
    for j in range(1, N+1):
        nx = Q[j % N]*s
        if q @ nx < 0: s = -s; nx = -nx
        q = nx
    return "reversed" if (q @ Q[0]) < 0 else "unchanged"


# ---- T1 wound patterns that load no contact
T1 = {}
for m in (1, 2, 3):
    Q = wound(7, m); g = grad_turn(Q, lk7, LAW); E = energy(Q, lk7, LAW); want = 14 + 7*(1 - math.cos(2*math.pi*m/7))
    T1[str(m)] = dict(greatest_first_difference=float(abs(g).max()), energy=E, expected_energy=want, energy_off=abs(E - want), two_valued_form_round_the_chain=sign_round(Q, 7))
B["T1"] = T1; B["T1_holds"] = bool(all(v["greatest_first_difference"] < 1e-9 and v["energy_off"] < 1e-9 for v in T1.values()) and [T1[str(m)]["two_valued_form_round_the_chain"] for m in (1, 2, 3)] == ["reversed", "unchanged", "reversed"])

# ---- T2 agreement alone lets them go
T2 = {}
for m in (1, 2, 3):
    w = np.linalg.eigvalsh(hess_turn(wound(7, m), lk7, LAW)); T2[str(m)] = dict(least_second_difference=float(w[0]), number_below_minus_1e_7=int((w < -1e-7).sum()), number_within_1e_7_of_zero=int((abs(w) <= 1e-7).sum()), all=[float(v) for v in w])
B["T2"] = T2; B["T2_holds"] = bool(all(v["least_second_difference"] < -1e-6 for v in T2.values()))

# ---- T3 rolling keeps them
tables7 = []
for Pp in sevens:
    Xc, C = cage(Pp); A = conditions(Xc, C, False)[0]; G = A.T @ A; assert np.linalg.eigvalsh(G)[0] > 1e-9; tables7.append((Xc, C, A, G))
T3 = {}
for m in (1, 2, 3):
    Q = wound(7, m); figs = []; stored = []
    for gi, g in enumerate(settings):
        _, Hs = space(setq(g, Q), lk7)
        for ai, (Xc, C, A, G) in enumerate(tables7):
            lam = eigh(-Hs, G, eigvals_only=True)[-1]; figs.append(float(lam))
            if ai == 0: stored.append(float(lam))
    figs = np.array(figs)
    # check of the figure: just above it nothing is below -1e-7, just below it something is (stored arrangement, first setting)
    _, Hs = space(setq(settings[0], Q), lk7); G = tables7[0][3]; f = stored[0]
    T3[str(m)] = dict(cases=len(figs), all_finite=bool(np.isfinite(figs).all()), least=float(figs.min()), greatest=float(figs.max()), median=float(np.median(figs)), stored_arrangement_min_max=[min(stored), max(stored)],
                      check_least_second_difference_at_1_01_times_the_figure=float(np.linalg.eigvalsh(Hs + 1.01*f*G)[0]), check_least_second_difference_at_0_99_times_the_figure=float(np.linalg.eigvalsh(Hs + 0.99*f*G)[0]))
B["T3"] = T3; B["T3_holds"] = bool(all(v["all_finite"] and v["check_least_second_difference_at_1_01_times_the_figure"] > -1e-7 for v in T3.values()))

# ---- T4 the (2,3) of the earlier notes under exact rolling
chain23 = pattern(7, 2, 3, math.pi/2, "E")
def with_hub(qn): return np.vstack([chain23, qn/np.linalg.norm(qn)])
def gnorm(qn): return float(np.linalg.norm(grad_turn(with_hub(qn), lk7, LAW)))
best = (1e9, None)
for _ in range(200):
    r = minimize(gnorm, rand_q(), method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-14, maxiter=4000))
    if r.fun < best[0]: best = (r.fun, r.x/np.linalg.norm(r.x))
Q23 = with_hub(best[1]); gb = grad_turn(Q23, lk7, LAW)
spread = [gnorm(rand_q()) for _ in range(2000)]
T4 = dict(measure="the trapped sphere's frame was chosen to make the root of the sum of squares of all first differences least", energy=energy(Q23, lk7, LAW), root_sum_square_first_difference=best[0],
          over_random_frames_of_the_trapped_sphere_min_max=[min(spread), max(spread)], greatest_single_first_difference=float(abs(gb).max()),
          greatest_turning_moment_on_a_sphere=float(np.linalg.norm(gb.reshape(8, 3), axis=1).max()), turning_moment_on_the_trapped_sphere=float(np.linalg.norm(gb.reshape(8, 3)[7])),
          least_second_difference_of_agreement=float(np.linalg.eigvalsh(hess_turn(Q23, lk7, LAW))[0]))
held = collections.defaultdict(list); alone = collections.defaultdict(list)
for g in settings:
    gs, _ = space(setq(g, Q23), lk7)
    for (Xc, C, A, G) in tables7:
        f = np.linalg.lstsq(A.T, gs, rcond=None)[0]; assert np.linalg.norm(A.T @ f - gs) < 1e-8
        Aa, tag = conditions(Xc, C, True); sl = [i for i, t in enumerate(tag) if t[1] == "slide"]; pu = [i for i, t in enumerate(tag) if t[1] == "push"]
        Fc = (Aa[sl][:, [c for c in range(48) if c % 6 < 3]].T @ f).reshape(8, 3)
        held["greatest_slide_force"].append(float(np.linalg.norm(f.reshape(-1, 2), axis=1).max())); held["greatest_force_on_a_centre"].append(float(np.linalg.norm(Fc, axis=1).max()))
        rhs = np.zeros(48); rhs[[c for c in range(48) if c % 6 >= 3]] = gs
        lam = np.linalg.lstsq(Aa.T, rhs, rcond=None)[0]; assert np.linalg.norm(Aa.T @ lam - rhs) < 1e-7
        alone["greatest_push"].append(float(lam[pu].max())); alone["greatest_pull"].append(float(-lam[pu].min())); alone["sum_of_pushes"].append(float(lam[pu].sum()))
        alone["greatest_slide_force"].append(float(np.linalg.norm(lam[sl].reshape(-1, 2), axis=1).max())); alone["contacts_that_pull"].append(int((lam[pu] < -1e-9).sum()))
mm = lambda v: [float(min(v)), float(max(v))]
T4["centres_held"] = {k: mm(v) for k, v in held.items()}; T4["alone"] = {k: mm(v) for k, v in alone.items()}; T4["cases"] = len(held["greatest_slide_force"])
B["T4"] = T4


# ---- T5 the list of no-load patterns (static search for vanishing first differences, 3000 random starts)
def find_point(Q, links, its=400):
    mu = 1e-3; g = grad_turn(Q, links, LAW); f = g @ g
    for _ in range(its):
        if abs(g).max() < 1e-12: break
        H = hess_turn(Q, links, LAW); step = -np.linalg.solve(H.T @ H + mu*np.eye(len(g)), H.T @ g); Qn = turned(Q, step); gn_ = grad_turn(Qn, links, LAW); fn = gn_ @ gn_
        if fn < f: Q, g, f = Qn, gn_, fn; mu = max(mu/3, 1e-12)
        else: mu = min(mu*4, 1e6)
    return Q, g


def turns(Q, N):
    ch = [math.degrees(2*math.acos(min(1.0, abs(Q[j] @ Q[(j+1) % N])))) for j in range(N)]; hb = [math.degrees(2*math.acos(min(1.0, abs(Q[N] @ Q[j])))) for j in range(N)]; return ch, hb


groups = {}; found = 0; lost = 0
for s in range(3000):
    Q, g = find_point(rand_q(8), lk7)
    if abs(g).max() >= 1e-9: lost += 1; continue
    found += 1; E = energy(Q, lk7, LAW); ch, hb = turns(Q, 7); key = (round(E, 6), tuple(sorted(round(v, 3) for v in ch)), tuple(sorted(round(v, 3) for v in hb)))
    if key not in groups:
        w = np.linalg.eigvalsh(hess_turn(Q, lk7, LAW)); half = all(min(abs(v), abs(v - 180)) < 1e-4 for v in ch + hb)
        groups[key] = dict(energy=E, times_found=0, turns_round_the_chain_in_order=[round(v, 4) for v in ch], turns_to_the_trapped_sphere_in_order=[round(v, 4) for v in hb], every_turn_nothing_or_a_half_turn=bool(half),
                           contacts_that_differ=int(sum(v > 1e-4 for v in ch + hb)), sign_round_the_chain=None if any(abs(v - 180) < 1e-4 for v in ch) else sign_round(Q, 7),
                           second_differences_below_minus_1e_7=int((w < -1e-7).sum()), second_differences_within_1e_7_of_zero=int((abs(w) <= 1e-7).sum()), least_second_difference=float(w[0]))
    groups[key]["times_found"] += 1
gl = sorted(groups.values(), key=lambda d: (d["energy"], -d["times_found"]))
B["T5"] = dict(starts=3000, points_found=found, starts_that_did_not_reach_a_point=lost, groups=len(gl), groups_with_no_negative_second_difference=[dict(energy=d["energy"], times_found=d["times_found"], zero=d["second_differences_within_1e_7_of_zero"]) for d in gl if d["second_differences_below_minus_1e_7"] == 0],
               groups_whose_turns_are_all_nothing_or_half=sum(d["every_turn_nothing_or_a_half_turn"] for d in gl), energies_of_those=sorted(set(round(d["energy"], 6) for d in gl if d["every_turn_nothing_or_a_half_turn"])),
               groups_with_other_turns=sum(not d["every_turn_nothing_or_a_half_turn"] for d in gl), energies_of_the_others=sorted(set(round(d["energy"], 6) for d in gl if not d["every_turn_nothing_or_a_half_turn"])), list=gl)
want_T1 = [14 + 7*(1 - math.cos(2*math.pi*m/7)) for m in (1, 2, 3)]
B["T5"]["the_wound_patterns_of_T1_are_in_the_list"] = [bool(any(abs(d["energy"] - w_) < 1e-6 for d in gl)) for w_ in want_T1]

# ---- T6 eight round one
lk8 = wheel(8, LAW); tables8 = []
for Pp in eights:
    Xc, C = cage(Pp); A = conditions(Xc, C, False)[0]; U, s, Vt = np.linalg.svd(A); assert (s > 1e-9*s[0]).sum() == A.shape[1] - 1; tables8.append((A, Vt[-1]))
T6 = {}
pats = [("all agree", np.array([[1.0, 0, 0, 0]]*9))] + [(f"wound, m = {m}", wound(8, m)) for m in (1, 2, 3, 4)]
for name, Q in pats:
    g = grad_turn(Q, lk8, LAW); E = energy(Q, lk8, LAW); vals = []; drive = []
    for gq in settings:
        gs, Hs = space(setq(gq, Q), lk8)
        for (A, v) in tables8: vals.append(float(v @ Hs @ v)); drive.append(float(abs(v @ gs)))
    m_ = None if name == "all agree" else int(name.split("= ")[1])
    T6[name] = dict(greatest_first_difference=float(abs(g).max()), no_load=bool(abs(g).max() < 1e-9), energy=E, expected_energy=0.0 if m_ is None else 16 + 8*(1 - math.cos(2*math.pi*m_/8)),
                    second_difference_along_the_free_motion_min_max=mm(vals), cases_below_minus_1e_7=int(sum(x < -1e-7 for x in vals)), cases_within_1e_7_of_zero=int(sum(abs(x) <= 1e-7 for x in vals)), cases=len(vals),
                    least_second_difference_of_agreement_alone=float(np.linalg.eigvalsh(hess_turn(Q, lk8, LAW))[0]), two_valued_form_round_the_chain=None if m_ in (None, 4) else sign_round(Q, 8))
    T6[name]["kept_by_the_two_rules_together"] = bool(T6[name]["no_load"] and T6[name]["cases_below_minus_1e_7"] == 0 and T6[name]["cases_within_1e_7_of_zero"] == 0)
B["T6"] = T6

# ---- T7 small turns of everything at the all-agree state (k_t d^2 = J)
def all_agree_study(cages_, links, n):
    Q = np.array([[1.0, 0, 0, 0]]*(n+1)); H = hess_turn(Q, links, LAW); least = []; zero = []; free_roll = []; zero_agree = int((abs(np.linalg.eigvalsh(H)) < 1e-9).sum())
    for (Xc, C) in cages_:
        A = conditions(Xc, C, False)[0]; w = np.linalg.eigvalsh(H + A.T @ A); least.append(float(w[0])); zero.append(int((w < 1e-9).sum())); s = np.linalg.svd(A, compute_uv=False); free_roll.append(int(A.shape[1] - (s > 1e-9*s[0]).sum()))
    return dict(cages=len(cages_), least_second_difference_min_max=mm(least), motions_that_cost_nothing=tally(zero), motions_rolling_alone_leaves=tally(free_roll), motions_agreement_alone_leaves=zero_agree)
Xt, Ct = cage(two_tri, all_touching=True); lkt = [(a, b, 1.0) for (a, b, u) in Ct]
B["T7"] = {"seven round one": all_agree_study([cage(Pp) for Pp in sevens], lk7, 7), "eight round one": all_agree_study([cage(Pp) for Pp in eights], lk8, 8), "two triangles": all_agree_study([(Xt, Ct)], lkt, 6)}

B["S1"] = ("KEPT BY ROLLING, WEIGHED BY AGREEMENT" + (", WHICH AGREEMENT ALONE LETS GO" if B["T2_holds"] else "")) if (B["T1_holds"] and B["T3_holds"]) else ("NO SUCH PATTERN AS CONSTRUCTED" if not B["T1_holds"] else "NOT KEPT")
B = plain(B) if "plain" in globals() else B
json.dump(B["T5"].pop("list"), open(os.path.join(HERE0, "both_T5_list.json"), "w"), separators=(",", ":")); B["T5"]["list_stored_in"] = "both_T5_list.json"   # the long list is stored apart
json.dump(B, open(os.path.join(HERE0, "both_tests.json"), "w"), indent=1)
for k in ("T1_holds", "T2_holds", "T3_holds", "S1"): print(k, B[k])
