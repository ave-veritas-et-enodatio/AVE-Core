"""What picks one pattern on the cage: the tests V1 to V6 of the note of 2026-12-23.
Static: counts, closed-form first and second differences of the frame law F at fixed patterns, eigenvalues of fixed
matrices, and static searches (for points of vanishing first difference in V4 and V5, for a least energy under
fixed sign conditions in V2; the path of a search means nothing). Nothing is stepped in time.
Run: python3 pick_tests.py (about seven minutes on four cores; writes pick_tests.json and pick_list.json)."""
import json, os, math, itertools, collections, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize

HERE0 = os.path.dirname(os.path.abspath(__file__)); STORE = os.path.join(HERE0, "..", "cage-store"); SEVEN = os.path.join(HERE0, "..", "cage-of-seven"); BOTH = os.path.join(HERE0, "..", "roll-and-agree")
exec(open(os.path.join(STORE, "store_tests.py")).read().split("# ---- W1")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = STORE"))   # the 201 arrangements of seven
exec(open(os.path.join(SEVEN, "cage_tests.py")).read().split("# ---- self-check")[0].split("rng = np.random.default_rng(2026122303)")[1])                   # the frame law and its differences
J = 1.0; LAW = "F"; rng = np.random.default_rng(2026122315); B = {}; lk7 = wheel(7, LAW); t00 = time.time()
PAIRS = [(j, (j+1) % 7) for j in range(7)] + [(7, j) for j in range(7)]; PI = np.array([p[0] for p in PAIRS]); PJ = np.array([p[1] for p in PAIRS])
ONE = np.array([1.0, 0, 0, 0])


def dots(Q): return np.einsum("ij,ij->i", Q[PI], Q[PJ])
def efast(Q): return float((2*(1 - dots(Q)**2)).sum())
def qconj(q): return np.array([q[0], -q[1], -q[2], -q[3]])
def qexp(v):
    n = np.linalg.norm(v); return ONE.copy() if n < 1e-300 else np.r_[math.cos(n/2), math.sin(n/2)*np.asarray(v)/n]
def rot(q):
    w, x, y, z = q
    return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)], [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)], [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])
def turns(Q):
    d = np.minimum(1.0, abs(dots(Q))); t = np.degrees(2*np.arccos(d)); return list(t[:7]), list(t[7:])
def signs(Q):
    """Chain sign and the seven triangle signs (None where a contact involved is at a half turn)."""
    d = dots(Q); ch, hb = turns(Q); s = np.sign(d)
    chain = None if any(abs(v - 180) < 1e-4 for v in ch) else int(np.prod(s[:7]))
    tri = None if any(abs(v - 180) < 1e-4 for v in ch + hb) else [int(s[j]*s[7+j]*s[7+(j+1) % 7]) for j in range(7)]
    return chain, tri
def canon(ch, hb):
    best = None
    for r in range(7):
        for rev in (False, True):
            if not rev: c = [ch[(j+r) % 7] for j in range(7)]; h = [hb[(j+r) % 7] for j in range(7)]
            else: c = [ch[(-j-1+r) % 7] for j in range(7)]; h = [hb[(-j+r) % 7] for j in range(7)]
            k = tuple(round(v, 3) + 0.0 for v in c + h)
            if best is None or k < best: best = k
    return best
def kabsch(a, b):
    M = b.T @ a; U, S, Vt = np.linalg.svd(M); D = np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))]); A = U @ D @ Vt; return A, float(np.sqrt(((a @ A.T - b)**2).sum(1).mean()))
def even_misfit(Q):
    """Least misfit of 'chain frame k+1 = A (chain frame k) A^-1 with the trapped frame the reference' (B3, even)."""
    P = np.array([qmul(qconj(Q[7]), Q[k]) for k in range(7)]); P = P*np.where(P[:, 0] < 0, -1, 1)[:, None]; th = 2*np.arccos(np.minimum(1, P[:, 0])); spread = float(th.max() - th.min())
    if th.max() < 1e-6: return 0.0
    if spread > 1e-6: return spread
    n = P[:, 1:]/np.linalg.norm(P[:, 1:], axis=1)[:, None]
    if abs(th.mean() - math.pi) > 1e-6: return max(spread, kabsch(n, np.roll(n, -1, axis=0))[1])
    best = 9.0
    for eps in itertools.product((1, -1), repeat=7):                  # axes without heads: signs of frames 1..6 and of the closing step
        a = n*np.array((1,) + eps[:6])[:, None]; b = np.vstack([a[1:], a[:1]*eps[6]]); best = min(best, kabsch(a, b)[1])
    return max(spread, best)
def describe(Q):
    Q = np.asarray(Q, float); g = grad_turn(Q, lk7, LAW); w = np.linalg.eigvalsh(hess_turn(Q, lk7, LAW)); ch, hb = turns(Q); chain, tri = signs(Q)
    G = np.zeros((6, 24))
    for a in range(3):
        e = np.zeros(3); e[a] = 1
        for i in range(8): G[a, 3*i:3*i+3] = rot(Q[i]).T @ e; G[3+a, 3*i:3*i+3] = e
    sv = np.linalg.svd(G, compute_uv=False); rank = int((sv > 1e-8).sum()); flat = int((abs(w) <= 1e-7).sum()); em = even_misfit(Q)
    return dict(energy=energy(Q, lk7, LAW), greatest_first_difference=float(abs(g).max()), chain_turns=[round(v, 4) for v in ch], hub_turns=[round(v, 4) for v in hb],
                each_contact_at_rest=bool(all(min(abs(v), abs(v - 180)) < 1e-4 for v in ch + hb)), sign_round_the_chain=chain, triangle_signs=tri, even=bool(em < 1e-6), even_misfit=em,
                below_zero=int((w < -1e-7).sum()), flat=flat, common_turns=rank, single=bool(flat == rank), frames=[[round(float(x), 12) for x in q] for q in Q])


# ---- self-checks
Q0 = rand_q(8); assert abs(efast(Q0) - energy(Q0, lk7, LAW)) < 1e-12
Hc = hess_turn(Q0, lk7, LAW); Gc = np.zeros((6, 24))
for a in range(3):
    e = np.zeros(3); e[a] = 1
    for i in range(8): Gc[a, 3*i:3*i+3] = rot(Q0[i]).T @ e; Gc[3+a, 3*i:3*i+3] = e
h = 1e-5; dE = [abs(energy(turned(Q0, h*Gc[a]), lk7, LAW) - energy(Q0, lk7, LAW)) for a in range(6)]
B["self_check"] = dict(fast_energy=float(abs(efast(Q0) - energy(Q0, lk7, LAW))), energy_change_under_the_six_common_turns=float(max(dE)))
assert max(dE) < 1e-9, dE                                               # the six common turns of B2 leave the energy alone


# ---- V1 whole turns sort (bookkeeping)
def qmul_many(r, Q):
    w1, x1, y1, z1 = r.T; w2, x2, y2, z2 = Q.T
    return np.stack([w1*w2 - x1*x2 - y1*y2 - z1*z2, w1*x2 + x1*w2 + y1*z2 - z1*y2, w1*y2 - x1*z2 + y1*w2 + z1*x2, w1*z2 + x1*y2 - y1*x2 + z1*w2], axis=1)
lim = math.sin(0.025); changes = 0; product_wrong = 0; steps_taken = 0; refused = 0; kinds_seen = set()
for path in range(200):
    while True:
        Q = rand_q(8)
        if abs(dots(Q)).min() > lim: break
    d = dots(Q); s = np.sign(d); tri0 = s[:7]*s[7:]*np.roll(s[7:], -1); kinds_seen.add(tuple(int(v) for v in tri0))
    for step in range(2000):
        e = rng.normal(size=(8, 3)); e *= 0.01/np.linalg.norm(e, axis=1)[:, None]; r = np.c_[np.full(8, math.cos(0.01)), e*math.sin(0.01)/0.01]; Qn = qmul_many(r, Q); dn = dots(Qn)
        if abs(dn).min() <= lim: refused += 1; continue
        Q = Qn; steps_taken += 1; s = np.sign(dn); tri = s[:7]*s[7:]*np.roll(s[7:], -1)
        if (tri != tri0).any(): changes += 1; tri0 = tri
        if np.prod(tri) != np.prod(s[:7]): product_wrong += 1
allk = list(itertools.product((1, -1), repeat=7))
def orbit(k):
    out_ = set()
    for r in range(7):
        out_.add(tuple(k[(j+r) % 7] for j in range(7))); out_.add(tuple(k[(-j-1+r) % 7] for j in range(7)))
    return frozenset(out_)
orbs = set(orbit(k) for k in allk)
B["V1"] = dict(paths=200, steps_taken=steps_taken, steps_refused=refused, sign_changes=changes, product_mismatches=product_wrong, kinds_met_at_the_starts=len(kinds_seen), sets_of_signs=len(allk), up_to_stepping_or_reversing=len(orbs),
               of_those_with_the_chain_sign_reversed=sum(1 for o in orbs if np.prod(next(iter(o))) == -1), holds=bool(changes == 0 and product_wrong == 0 and len(allk) == 128 and len(orbs) == 18 and sum(1 for o in orbs if np.prod(next(iter(o))) == -1) == 9))
print("V1", {k: v for k, v in B["V1"].items()}, round(time.time() - t00), flush=True)


# ---- V2 the floor for a reversed sign
SG = np.ones(7); SG[6] = -1
def v2_obj(x): Q = x.reshape(8, 4); Q = Q/np.linalg.norm(Q, axis=1)[:, None]; return efast(Q)
def v2_con(x): Q = x.reshape(8, 4); Q = Q/np.linalg.norm(Q, axis=1)[:, None]; return SG*dots(Q)[:7]
def v2_one(i):
    r = np.random.default_rng([2026122316, i]); x0 = r.normal(size=32); res = minimize(v2_obj, x0, method="SLSQP", constraints=[dict(type="ineq", fun=v2_con)], options=dict(ftol=1e-15, maxiter=1000))
    return float(res.fun), float(v2_con(res.x).min()), res.x
# ---- V4 workers (inside the even patterns)
def even_pattern(x):
    qa = qexp(x[:3]); q0 = qexp(x[3:]); qai = qconj(qa); Q = []; q = q0.copy()
    for k in range(7): Q.append(q); q = qmul(qmul(qa, q), qai)
    rel = qmul(qconj(q0), q); return np.array(Q + [ONE]), 2*rel[1:]*(1 if rel[0] >= 0 else -1)
def even_res(x): Q, c = even_pattern(x); return np.r_[grad_turn(Q, lk7, LAW), c]
def rand_turn(r):
    v = r.normal(size=3); return v/np.linalg.norm(v)*r.uniform(0, math.pi)
def v4_one(i):
    r = np.random.default_rng([2026122317, i]); x0 = np.r_[rand_turn(r), rand_turn(r)]; res = least_squares(even_res, x0, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=3000)
    return float(abs(res.fun).max()), res.x
# ---- V5 worker
def find_point(Q, links, its=400):
    mu = 1e-3; g = grad_turn(Q, links, LAW); f = g @ g
    for _ in range(its):
        if abs(g).max() < 1e-12: break
        H = hess_turn(Q, links, LAW); step = -np.linalg.solve(H.T @ H + mu*np.eye(len(g)), H.T @ g); Qn = turned(Q, step); gn_ = grad_turn(Qn, links, LAW); fn = gn_ @ gn_
        if fn < f: Q, g, f = Qn, gn_, fn; mu = max(mu/3, 1e-12)
        else: mu = min(mu*4, 1e6)
    return Q, g
def v5_one(args):
    global rng
    b, i = args; rng = np.random.default_rng([2026122318, b, i]); Q, g = find_point(rand_q(8), lk7); return b, float(abs(g).max()), np.asarray(Q)

pool = Pool(4)
out2 = pool.map(v2_one, range(200), chunksize=10); ok2 = [o for o in out2 if o[1] > -1e-9]; best = min(ok2, key=lambda o: o[0]); Qb = best[2].reshape(8, 4); Qb = Qb/np.linalg.norm(Qb, axis=1)[:, None]
db = dots(Qb); chb, hbb = turns(Qb); gb = grad_turn(Qb, lk7, LAW)
B["V2"] = dict(starts=200, starts_that_kept_the_conditions=len(ok2), least_energy=best[0], starts_within_1e_6_of_it=sum(1 for o in ok2 if o[0] < best[0] + 1e-6), chain_turns=[round(v, 4) for v in chb], hub_turns=[round(v, 4) for v in hbb],
               cos_half_turn_on_the_chain=[float(abs(v)) for v in db[:7]], chain_contacts_at_a_half_turn=int((abs(db[:7]) < 1e-5).sum()), greatest_first_difference=float(abs(gb).max()), no_load=bool(abs(gb).max() < 1e-9),
               other_values_reached=sorted(set(round(o[0], 4) for o in ok2))[:12], frames=[[round(float(x), 12) for x in q] for q in Qb])
B["V2"]["holds"] = bool(B["V2"]["chain_contacts_at_a_half_turn"] >= 1)
print("V2", {k: v for k, v in B["V2"].items() if k != "frames"}, round(time.time() - t00), flush=True)


# ---- V3 no evenness in space for seven
def space_misfit(P):
    P = np.asarray(P, float); nb = [float(P[k] @ P[(k+1) % len(P)]) for k in range(len(P))]; M = np.roll(P, -1, axis=0).T @ P; U, S, Vt = np.linalg.svd(M); Qm = U @ Vt
    return float(np.sqrt(((P @ Qm.T - np.roll(P, -1, axis=0))**2).sum(1).mean())), nb
mis7 = []; nbs = []
for P in sevens:
    m_, nb = space_misfit(P[:7]); mis7.append(m_); nbs += nb
lam = math.acos(math.sqrt(1.5/(1 + math.cos(math.pi/4)))); Z8 = np.array([[math.cos(lam)*math.cos(k*math.pi/4), math.cos(lam)*math.sin(k*math.pi/4), (-1)**k*math.sin(lam)] for k in range(8)]); m8, nb8 = space_misfit(Z8)
B["V3"] = dict(arrangements=len(sevens), neighbour_cosines_min_max=[float(min(nbs)), float(max(nbs))], misfit_seven_least=float(min(mis7)), misfit_seven_greatest=float(max(mis7)), misfit_seven_median=float(np.median(mis7)),
               zigzag_of_eight=dict(misfit=m8, neighbour_cosines_min_max=[float(min(nb8)), float(max(nb8))], least_angle_between_others_deg=float(min(math.degrees(math.acos(Z8[i] @ Z8[j])) for i in range(8) for j in range(i+2, 8) if (i, j) != (0, 7)))),
               by_head=dict(sin_rho=[0.5/math.sin(math.pi*j/7) for j in (1, 2, 3)], angle_between_centres_next_on_the_circle_deg=[None] + [math.degrees(2*math.asin(0.5/math.sin(math.pi*j/7)*math.sin(math.pi/7))) for j in (2, 3)]))
B["V3"]["holds"] = bool(min(mis7) > 1e-6 and m8 < 1e-9 and abs(min(nbs) - 0.5) < 1e-6 and abs(max(nbs) - 0.5) < 1e-6)
print("V3", B["V3"], round(time.time() - t00), flush=True)


# ---- V4 the even no-load patterns
c7 = math.cos(math.pi/7); gg = -1/(2*(1 + c7)); uu = (2*gg - 1 + c7)/(1 + c7); E_d = 7*((1 - uu) + 2*(1 - gg*gg)); th0 = math.acos(uu)
expected = {"(a) all agree": 0.0, "(b) every chain frame the same half turn": 14.0, "(c) wound, m = 1": 14 + 7*(1 - math.cos(2*math.pi/7)), "(c) wound, m = 2": 14 + 7*(1 - math.cos(4*math.pi/7)), "(c) wound, m = 3": 14 + 7*(1 - math.cos(6*math.pi/7)),
            "(d) the hill": E_d, "(e) all fourteen at a half turn, step 4 pi/7": 28.0, "(e) all fourteen at a half turn, step 6 pi/7": 28.0}
def built(name):
    if name.startswith("(a)"): ch = [ONE]*7
    elif name.startswith("(b)"): ch = [np.array([0.0, 1, 0, 0])]*7
    elif name.startswith("(c)"): m = int(name[-1]); ch = [np.array([0.0, math.cos(j*math.pi*m/7), math.sin(j*math.pi*m/7), 0.0]) for j in range(7)]
    elif name.startswith("(d)"): ch = [np.array([math.cos(th0/2), math.sin(th0/2)*math.cos(6*math.pi*j/7), math.sin(th0/2)*math.sin(6*math.pi*j/7), 0.0]) for j in range(7)]
    else:
        ph = (4 if "4 pi" in name else 6)*math.pi/7; be = math.atan(math.sqrt(-1/math.cos(ph))); ch = [np.array([0.0, math.sin(be)*math.cos(j*ph), math.sin(be)*math.sin(j*ph), math.cos(be)]) for j in range(7)]
    return np.array(list(ch) + [ONE])
V4 = dict(expected_energies=expected, theta0_deg=math.degrees(th0), u=uu, g=gg, built={})
for name in expected:
    d = describe(built(name)); d["expected_energy"] = expected[name]; d["energy_as_expected"] = bool(abs(d["energy"] - expected[name]) < 1e-9); d["no_load"] = bool(d["greatest_first_difference"] < 1e-9); V4["built"][name] = d
out4 = pool.map(v4_one, range(2000), chunksize=20); levels4 = collections.Counter(); off = []; pts4 = 0; even_bad = 0
for res, x in out4:
    if res >= 1e-9: continue
    Q, c = even_pattern(x); E = energy(Q, lk7, LAW); pts4 += 1; lv = round(E, 6) + 0.0; levels4[lv] += 1
    if even_misfit(Q) >= 1e-6: even_bad += 1
    if min(abs(E - v) for v in expected.values()) >= 1e-6: off.append(E)
V4.update(starts=2000, points_found=pts4, points_not_even_by_the_test=even_bad, levels_found={f"{k:.6f}": v for k, v in sorted(levels4.items())}, points_off_the_expected_energies=len(off), off_energies=sorted(set(round(v, 6) for v in off))[:20],
          expected_levels_the_search_found=[bool(any(abs(k - v) < 1e-6 for k in levels4)) for v in expected.values()])
V4["holds"] = bool(len(off) == 0 and all(d["energy_as_expected"] and d["no_load"] and d["even"] for d in V4["built"].values()))
B["V4"] = V4
print("V4", {k: v for k, v in V4.items() if k != "built"}, {n: (round(d["energy"], 6), d["greatest_first_difference"], d["even"], d["single"], d["sign_round_the_chain"], d["below_zero"], d["flat"], d["common_turns"]) for n, d in V4["built"].items()}, round(time.time() - t00), flush=True)


# ---- V5 the list and how far it reaches
stored = json.load(open(os.path.join(BOTH, "both_tests.json")))["T5"]; stored_levels = sorted(set(round(v, 6) for v in stored["energies_of_those"] + stored["energies_of_the_others"]))
tasks = [(b, i) for b in range(4) for i in range(3000)]; groups = {}; per_batch = []; seen_levels = set(); lost = collections.Counter(); found = collections.Counter(); old_groups = set()
res5 = pool.map(v5_one, tasks, chunksize=25); pool.close()
for b in range(4):
    lv_b = set()
    for (bb, gmax, Q) in res5:
        if bb != b: continue
        if gmax >= 1e-9: lost[b] += 1; continue
        found[b] += 1; E = energy(Q, lk7, LAW); ch, hb = turns(Q); key = (round(E, 6) + 0.0, canon(ch, hb)); lv_b.add(key[0]); old_groups.add((key[0], tuple(sorted(round(v, 3) for v in ch)), tuple(sorted(round(v, 3) for v in hb))))
        if key not in groups: groups[key] = describe(Q); groups[key]["times_found"] = 0; groups[key]["first_search"] = b
        groups[key]["times_found"] += 1
    new = lv_b - seen_levels; per_batch.append(dict(search=b + 1, points=found[b], starts_that_did_not_reach_a_point=lost[b], levels=len(lv_b), levels_new_to_these_searches=len(new), levels_not_in_the_stored_list=len([v for v in new if not any(abs(v - s) < 2e-6 for s in stored_levels)])))
    seen_levels |= lv_b
GL = sorted(groups.values(), key=lambda d: (d["energy"], -d["times_found"])); levels = sorted(seen_levels)
def has(E, cond=lambda d: True): return bool(any(abs(d["energy"] - E) < 1e-6 and cond(d) for d in GL))
B["V5"] = dict(starts=12000, per_search=per_batch, groups=len(GL), groups_by_the_grouping_of_the_last_result=len(old_groups), levels=len(levels), lightest_level=levels[0], heaviest_level=levels[-1], stored_levels=len(stored_levels),
               stored_levels_found_again=sum(1 for s in stored_levels if any(abs(v - s) < 2e-6 for v in levels)), levels_not_in_the_stored_list=sum(1 for v in levels if not any(abs(v - s) < 2e-6 for s in stored_levels)),
               stored_levels_not_found_again=[s for s in stored_levels if not any(abs(v - s) < 2e-6 for v in levels)], patterns_of_B7_found={n: has(v, lambda d: d["even"]) for n, v in expected.items()},
               single_patterns=sum(d["single"] for d in GL), family_members=sum(not d["single"] for d in GL), level_list=levels)
print("V5", {k: v for k, v in B["V5"].items() if k != "level_list"}, round(time.time() - t00), flush=True)


# ---- V6 what each rule leaves
def level_report(members):
    if not members: return None
    nz = [d for d in members if d["energy"] > 1e-6]
    if not nz: return dict(levels=len(set(round(d["energy"], 6) for d in members)), groups=len(members), only_all_agree=True)
    lv = sorted(set(round(d["energy"], 6) for d in nz)); at = [d for d in nz if abs(d["energy"] - lv[0]) < 1e-6]; sing = [d for d in nz if d["single"]]
    rep = dict(levels=len(set(round(d["energy"], 6) for d in members)), groups=len(members), single_patterns=len(sing), lightest_level=lv[0], groups_at_it=len(at), single_at_it=sum(d["single"] for d in at), family_members_at_it=sum(not d["single"] for d in at),
               lightest_level_holds="one single pattern" if len(at) == 1 and at[0]["single"] else ("several single patterns" if all(d["single"] for d in at) else "a family"),
               lightest_level_example=dict(chain_turns=at[0]["chain_turns"], hub_turns=at[0]["hub_turns"], below_zero=at[0]["below_zero"], flat=at[0]["flat"], common_turns=at[0]["common_turns"], even=at[0]["even"], sign=at[0]["sign_round_the_chain"], times_found=sum(d["times_found"] for d in at)))
    if sing:
        Es = min(d["energy"] for d in sing); s_at = [d for d in nz if abs(d["energy"] - Es) < 1e-6]; s0 = [d for d in s_at if d["single"]][0]
        rep.update(lightest_single=Es, single_patterns_at_that_level=sum(d["single"] for d in s_at), family_members_at_that_level=sum(not d["single"] for d in s_at), lightest_single_alone_at_its_level=bool(len(s_at) == 1),
                   lightest_single_example=dict(chain_turns=s0["chain_turns"], hub_turns=s0["hub_turns"], below_zero=s0["below_zero"], flat=s0["flat"], even=s0["even"], sign=s0["sign_round_the_chain"], each_contact_at_rest=s0["each_contact_at_rest"], times_found=s0["times_found"]),
                   next_single_levels=sorted(set(round(d["energy"], 6) for d in sing))[:8])
    return rep
RULES = dict(rest=lambda d: d["each_contact_at_rest"], sign=lambda d: d["sign_round_the_chain"] == -1, even=lambda d: d["even"])
def table(lst):
    T = {}
    for r in range(4):
        for combo in itertools.combinations(("rest", "sign", "even"), r):
            T["no load" + "".join(" + " + c for c in combo)] = level_report([d for d in lst if all(RULES[c](d) for c in combo)])
    return T
B["V6"] = table(GL)
extra = [dict(V4["built"][n], times_found=0) for n in expected if not has(expected[n], lambda d: d["even"])]
B["V6_with_the_patterns_of_B7_added"] = dict(added=[n for n in expected if not has(expected[n], lambda d: d["even"])], table=table(GL + extra))
sg = [d for d in GL if d["sign_round_the_chain"] == -1]
B["sign_reversed_levels"] = [dict(level=lv, groups=sum(1 for d in sg if abs(d["energy"] - lv) < 1e-6), single=sum(1 for d in sg if abs(d["energy"] - lv) < 1e-6 and d["single"]), every_hub_turn_a_half_turn=sum(1 for d in sg if abs(d["energy"] - lv) < 1e-6 and all(abs(v - 180) < 1e-4 for v in d["hub_turns"])))
                             for lv in sorted(set(round(d["energy"], 6) for d in sg))]
B["counts"] = dict(sign_reversed=len(sg), sign_unchanged=sum(1 for d in GL if d["sign_round_the_chain"] == 1), sign_not_defined=sum(1 for d in GL if d["sign_round_the_chain"] is None), each_contact_at_rest=sum(d["each_contact_at_rest"] for d in GL), even=sum(d["even"] for d in GL),
                   inside_a_kind=sum(d["triangle_signs"] is not None for d in GL), kinds_met_inside=len(set(min(orbit(tuple(d["triangle_signs"]))) for d in GL if d["triangle_signs"] is not None)))
for k, v in B["V6"].items(): print("V6", k, v, flush=True)
print("V6+", B["V6_with_the_patterns_of_B7_added"]["added"], {k: (v and (v.get("lightest_level"), v.get("lightest_level_holds"), v.get("lightest_single"), v.get("lightest_single_alone_at_its_level"))) for k, v in B["V6_with_the_patterns_of_B7_added"]["table"].items()}, flush=True)
print("counts", B["counts"], "sign-reversed levels", len(B["sign_reversed_levels"]), B["sign_reversed_levels"][:6], flush=True)

# the list as stored: every single pattern with its frames; of each family at most three members a level with frames, the rest counted
keep = []; fam_seen = collections.Counter()
for d in GL:
    if d["single"]: keep.append(d)
    else:
        lv = round(d["energy"], 6); fam_seen[lv] += 1
        if fam_seen[lv] <= 3: keep.append(d)
json.dump(dict(note="every single pattern found, and at most three members of the families at each level; family_members_per_level counts all", family_members_per_level={f"{k:.6f}": v for k, v in sorted(fam_seen.items())}, patterns=keep), open(os.path.join(HERE0, "pick_list.json"), "w"), separators=(",", ":"))
B["seconds"] = round(time.time() - t00); json.dump(B, open(os.path.join(HERE0, "pick_tests.json"), "w"), indent=1)
print("done", B["seconds"], "s; stored patterns", len(keep), flush=True)
