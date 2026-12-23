"""The cage with rolling contact: additions made AFTER the tests were worked (not part of what was fixed
beforehand). Static only: ranks of fixed tables and a two-colouring of the net.
Usage: roll_extra.py        (writes roll_extra.json beside this file)"""
import json, os, sys, math, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "roll_tests.py")).read().split("stored7 = ")[0]   # the functions only, none of the tests
exec(src)
rng = np.random.default_rng(2026122312)
X = {}
stored7 = np.array(json.load(open(os.path.join(HERE, "..", "electron-object", "eobj_tests.json")))["B4"]["its_points"])
lam = math.acos(math.sqrt(1.5/(1 + math.cos(math.pi/4))))
zig8 = np.array([[math.cos(lam)*math.cos(j*math.pi/4), math.cos(lam)*math.sin(j*math.pi/4), math.sin(lam)*(1 if j % 2 == 0 else -1)] for j in range(8)])

def rank(A):
    s = np.linalg.svd(A, compute_uv=False); return int((s > 1e-9*s[0]).sum())

# E1 conditions against freedoms (independent conditions a contact: 2 with centres held, 3 with centres free)
E1 = {}
for name, P in (("seven", stored7), ("eight", zig8)):
    Xc, C = cage(P); n = len(P)
    rh = rank(table(Xc, C, False, False)); rf = rank(table(Xc, C, True, False))
    E1[name] = dict(contacts=len(C), centres_held=dict(freedoms=3*(n+1), conditions=2*len(C), independent=rh, spare=2*len(C) - rh, free=3*(n+1) - rh),
                    centres_free=dict(freedoms_beyond_six=6*(n+1) - 6, conditions=3*len(C), independent=rf, spare=3*len(C) - rf, free_beyond_six=6*(n+1) - 6 - rf))
X["E1_conditions_against_freedoms"] = E1

# E2 eight, centres free: the one motion left is the same alternate spinning, with no centre moving
Xc, C = cage(zig8); A = table(Xc, C, True, False)
v = np.zeros(6*9)
for j in range(8): v[6*j+3:6*j+6] = (-1)**j*zig8[j]
rigid = []
for k in range(3):
    t = np.zeros(6*9); t[k::6] = 1; rigid.append(t)
    w = np.zeros(3); w[k] = 1; r = np.zeros(6*9)
    for s in range(9): r[6*s:6*s+3] = np.cross(w, Xc[s]); r[6*s+3:6*s+6] = w
    rigid.append(r)
R = np.array(rigid).T; resid_rigid = float(np.abs(A @ R).max())
proj = v - R @ np.linalg.lstsq(R, v, rcond=None)[0]
X["E2_eight_centres_free"] = dict(stated_motion_breaks_the_conditions_by=float(np.abs(A @ v).max()), rigid_motions_break_them_by=resid_rigid,
                                  part_of_it_that_is_not_a_rigid_motion=float(np.linalg.norm(proj)/np.linalg.norm(v)))

# E3 nine and ten round one (centres held, twist free): does odd lock and even leave one
E3 = {}
for n in (9, 10):
    fam, tried = family(n, 40); cnt = collections.Counter(count(table(*cage(P), False, False))[0] for P in fam)
    E3[str(n)] = dict(arrangements=len(fam), searches=tried, free_turning_motions_by_number_of_arrangements={str(k): v for k, v in sorted(cnt.items())})
X["E3_nine_and_ten"] = E3

# E4 open the chain of seven at one contact (trapped sphere kept)
def opened(P, drop):
    Xc, C = cage(P); C = [c for i, c in enumerate(C) if i != drop]; return count(table(Xc, C, False, False))[0]
X["E4_seven_with_one_chain_contact_opened"] = sorted(set(opened(stored7, k) for k in range(7)))
X["E4_seven_with_one_contact_to_the_trapped_sphere_opened"] = sorted(set(opened(stored7, 7 + k) for k in range(7)))
X["E4_eight_with_one_chain_contact_opened"] = sorted(set(opened(zig8, k) for k in range(8)))

# E7 smaller chains round one (centres held and centres free, twist free): is seven the first that locks the turning?
def family_any(n, want):
    nonadj = [(i, j) for i in range(n) for j in range(i+1, n) if (i - j) % n not in (1, n-1)]
    def pts(a):
        a = a.reshape(n, 2); return np.c_[np.sin(a[:, 0])*np.cos(a[:, 1]), np.sin(a[:, 0])*np.sin(a[:, 1]), np.cos(a[:, 0])]
    def resid(a):
        q = pts(a)
        return np.array([np.linalg.norm(q[j] - q[(j+1) % n]) - 1 for j in range(n)] + [max(0.0, 1.0 - np.linalg.norm(q[i] - q[j])) for (i, j) in nonadj])
    kept = []; tried = 0
    while len(kept) < want and tried < 5000:
        tried += 1
        a0 = np.c_[np.arccos(rng.uniform(-1, 1, n)), rng.uniform(0, 2*np.pi, n)].ravel()
        r = least_squares(resid, a0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400); q = pts(r.x)
        if max(abs(np.linalg.norm(q[j] - q[(j+1) % n]) - 1) for j in range(n)) < 1e-9 and (not nonadj or min(np.linalg.norm(q[i] - q[j]) for (i, j) in nonadj) >= 1 - 1e-6):
            kept.append(q)
    return kept, tried
E7 = {}
for n in (3, 4, 5, 6):
    fam, tried = family_any(n, 40)
    held = collections.Counter(count(table(*cage(P), False, False))[0] for P in fam)
    free = collections.Counter(count(table(*cage(P), True, False))[0] - 6 for P in fam)
    pinned = sum(1 for P in fam if fixes(P))
    E7[str(n)] = dict(arrangements=len(fam), searches=tried, place_of_trapped_sphere_fixed_in=pinned,
                      centres_held={str(k): v for k, v in sorted(held.items())}, centres_free_beyond_six={str(k): v for k, v in sorted(free.items())})
X["E7_three_to_six_round_one"] = E7

# E8 a cage that is not one closed chain: six round one in two triangles of three, on opposite sides
def rot(axis, ang):
    axis = np.asarray(axis, float)/np.linalg.norm(axis); K = skew(axis); return np.eye(3) + math.sin(ang)*K + (1 - math.cos(ang))*(K @ K)
al = math.asin(math.sqrt(1/3)); tri = np.array([[math.sin(al)*math.cos(t), math.sin(al)*math.sin(t), math.cos(al)] for t in (0, 2*math.pi/3, 4*math.pi/3)])
def two_triangles(R):
    P = np.vstack([tri, (-tri) @ R.T]); n = len(P)
    D = np.array([[np.linalg.norm(P[i] - P[j]) for j in range(n)] for i in range(n)])
    ok = all(D[i, j] >= 1 - 1e-9 for i in range(n) for j in range(i+1, n))
    Xc, C = cage(P, all_touching=True)
    return P, ok, len(C), int((np.abs(D - 1) < 1e-6).sum()//2)
E8 = {}; cases = {"second triangle turned a sixth of a turn (antiprism)": np.eye(3), "second triangle straight below the first (prism)": rot([0, 0, 1], math.pi/3)}
tally8 = collections.Counter(); tried8 = 0
for name, R in cases.items():
    P, ok, nc, touching = two_triangles(R); Xc, C = cage(P, all_touching=True)
    E8[name] = dict(no_overlap=bool(ok), contacts=nc, touching_pairs_among_the_six=touching, place_of_trapped_sphere_fixed=fixes(P),
                    free_turning_centres_held_twist_free=count(table(Xc, C, False, False))[0], beyond_six_centres_free=count(table(Xc, C, True, False))[0] - 6)
while sum(tally8.values()) < 60 and tried8 < 4000:
    tried8 += 1
    R = rot(rng.normal(size=3), rng.uniform(0, 0.9))
    P, ok, nc, touching = two_triangles(R)
    if not ok or touching != 6 or not fixes(P): continue
    Xc, C = cage(P, all_touching=True)
    tally8[(count(table(Xc, C, False, False))[0], count(table(Xc, C, True, False))[0] - 6)] += 1
E8["second triangle tilted at random, kept if nothing overlaps and the place is fixed"] = dict(kept=sum(tally8.values()), tried=tried8,
    by_free_turning_and_beyond_six={f"{a}, {b}": v for (a, b), v in sorted(tally8.items())})
# and the smallest cases by head: a triangle with one more sphere opposite
P = np.vstack([tri, [0, 0, -1.0]]); Xc, C = cage(P, all_touching=True)
E8["triangle of three and one sphere opposite"] = dict(contacts=len(C), place_of_trapped_sphere_fixed=fixes(P), free_turning_centres_held_twist_free=count(table(Xc, C, False, False))[0],
                                                       twist_gripped=count(table(Xc, C, False, True))[0])
X["E8_cages_that_are_not_one_closed_chain"] = E8

# E5 the net as built: can it be two-coloured (no closed chain with an odd number of spheres)?
sys.path.insert(0, os.path.join(HERE, "..", "electron-object"))
from corpus_loader import build_srs_dec  # noqa: E402
E5 = {}
for L in (6, 8):
    dec = build_srs_dec(L=L); V = dec.n_nodes; adj = [[] for _ in range(V)]
    for (i, j) in dec.edges: adj[i].append(j); adj[j].append(i)
    col = [-1]*V; ok = True; parts = 0
    for s in range(V):
        if col[s] >= 0: continue
        parts += 1; col[s] = 0; stack = [s]
        while stack:
            a = stack.pop()
            for b in adj[a]:
                if col[b] < 0: col[b] = 1 - col[a]; stack.append(b)
                elif col[b] == col[a]: ok = False
    E5[str(L)] = dict(spheres=V, contacts=len(dec.edges), two_colourable=bool(ok), connected_pieces=parts)
X["E5_net_two_colouring"] = E5

# E6 the rates of L6 in the first medium's own unit (c^2 = k_t d^4 / 16 I, so k_t d^2 / 4I = 4 c^2 / d^2)
J = json.load(open(os.path.join(HERE, "roll_tests.json")))["L6"]
X["E6_rates_in_c_over_d"] = dict(seven_lowest=[2*math.sqrt(x) for x in J["seven_least_min_max"]], seven_highest=[2*math.sqrt(x) for x in J["seven_greatest_min_max"]],
                                 eight_lowest=2*math.sqrt(J["eight_zigzag_least_nonzero"]), eight_highest=2*math.sqrt(J["eight_zigzag_greatest"]))
json.dump(X, open(os.path.join(HERE, "roll_extra.json"), "w"), indent=1)
for k, v in X.items(): print(k, json.dumps(v))
