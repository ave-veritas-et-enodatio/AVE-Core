"""The cage with rolling contact: the tests L1 to L6 of the note of 2026-12-23, as fixed beforehand.
Static only: ranks of fixed tables built from fixed arrangements of equal spheres (diameter 1), and
static searches for those arrangements. Nothing is stepped in time.
Reads the stored arrangement of seven from ../electron-object/eobj_tests.json.
Usage: roll_tests.py        (writes roll_tests.json beside this file)"""
import json, os, math, itertools, collections
import numpy as np
from scipy.optimize import linprog, least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(2026122311)
out = {}


def fixes(dirs, tol=1e-9):
    n = np.asarray(dirs, float); best = 1e9
    for k in range(3):
        for s in (1.0, -1.0):
            A = np.c_[n, -np.ones(len(n))]; Aeq = np.zeros((1, 4)); Aeq[0, k] = 1.0
            r = linprog([0, 0, 0, 1.0], A_ub=A, b_ub=np.zeros(len(n)), A_eq=Aeq, b_eq=[s], bounds=[(-1, 1)]*3 + [(None, None)], method="highs")
            best = min(best, r.fun)
    return bool(best > tol)


def family(n, want):
    """Closed chains of n equal spheres round one: neighbours touching, no two centres nearer than a diameter,
    the contacts fixing the trapped sphere's place."""
    nonadj = [(i, j) for i in range(n) for j in range(i+1, n) if (i - j) % n not in (1, n-1)]
    def pts(a):
        a = a.reshape(n, 2); return np.c_[np.sin(a[:, 0])*np.cos(a[:, 1]), np.sin(a[:, 0])*np.sin(a[:, 1]), np.cos(a[:, 0])]
    def resid(a):
        q = pts(a)
        return np.array([np.linalg.norm(q[j] - q[(j+1) % n]) - 1 for j in range(n)] + [max(0.0, 1.0 - np.linalg.norm(q[i] - q[j])) for (i, j) in nonadj])
    kept = []; tried = 0
    while len(kept) < want and tried < 20000:
        tried += 1
        a0 = np.c_[np.arccos(rng.uniform(-1, 1, n)), rng.uniform(0, 2*np.pi, n)].ravel()
        r = least_squares(resid, a0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400); q = pts(r.x)
        if max(abs(np.linalg.norm(q[j] - q[(j+1) % n]) - 1) for j in range(n)) < 1e-9 and min(np.linalg.norm(q[i] - q[j]) for (i, j) in nonadj) >= 1 - 1e-6 and fixes(q):
            kept.append(q)
    return kept, tried


def cage(points, chain=True, hub=True, all_touching=False):
    """Centres and contacts (a, b, unit vector from a to b). The trapped sphere, if present, is last, at the origin."""
    P = np.asarray(points, float); n = len(P); X = np.vstack([P, np.zeros(3)]) if hub else P.copy(); C = []
    if all_touching:
        for i in range(n):
            for j in range(i+1, n):
                if abs(np.linalg.norm(P[i] - P[j]) - 1) < 1e-6: C.append((i, j, P[j] - P[i]))
    elif chain:
        for j in range(n): C.append((j, (j+1) % n, P[(j+1) % n] - P[j]))
    if hub:
        for j in range(n): C.append((n, j, P[j]))
    return X, [(a, b, u/np.linalg.norm(u)) for a, b, u in C]


def skew(u): return np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]])


def table(X, C, centres_free, twist):
    ns = len(X); per = 6 if centres_free else 3; rows = []
    for a, b, u in C:
        R = np.zeros((3, per*ns)); S = -skew(u)                    # theta x u = -[u]x theta
        if centres_free:
            R[:, 6*b:6*b+3] = np.eye(3); R[:, 6*a:6*a+3] = -np.eye(3)
            R[:, 6*a+3:6*a+6] = -0.5*S; R[:, 6*b+3:6*b+6] = -0.5*S
        else:
            R[:, 3*a:3*a+3] = S; R[:, 3*b:3*b+3] = S
        rows.append(R)
        if twist:
            t = np.zeros((1, per*ns)); o = 3 if centres_free else 0
            t[0, per*b+o:per*b+o+3] = u; t[0, per*a+o:per*a+o+3] = -u; rows.append(t)
    return np.vstack(rows)


def count(A):
    s = np.linalg.svd(A, compute_uv=False); rank = int((s > 1e-9*s[0]).sum())
    return A.shape[1] - rank, float(s[min(len(s), A.shape[1]) - 1]/s[0]) if len(s) >= A.shape[1] else 0.0


stored7 = np.array(json.load(open(os.path.join(HERE, "..", "electron-object", "eobj_tests.json")))["B4"]["its_points"])
lam = math.acos(math.sqrt(1.5/(1 + math.cos(math.pi/4))))
zig8 = np.array([[math.cos(lam)*math.cos(j*math.pi/4), math.cos(lam)*math.sin(j*math.pi/4), math.sin(lam)*(1 if j % 2 == 0 else -1)] for j in range(8)])
fam7, tried7 = family(7, 200); fam8, tried8 = family(8, 200)
sevens = [stored7] + fam7; eights = [zig8] + fam8
out["arrangements"] = dict(seven=len(sevens), eight=len(eights), searches_for_seven=tried7, searches_for_eight=tried8)

# ---- L1, L2, L3 (centres held)
def tally(cages, centres_free, twist, minus=0):
    cnt = collections.Counter(); least = []
    for P in cages:
        X, C = cage(P); n, sv = count(table(X, C, centres_free, twist)); cnt[n - minus] += 1; least.append(sv)
    return {str(k): v for k, v in sorted(cnt.items())}, [float(min(least)), float(max(least))]

L1c, L1s = tally(sevens, False, False)
out["L1"] = dict(free_turning_motions_by_number_of_arrangements=L1c, stored_arrangement=count(table(*cage(stored7), False, False))[0],
                 least_singular_value_over_largest_min_max=L1s)
out["L1_holds"] = bool(L1c == {"0": len(sevens)})
L2c, _ = tally(eights, False, False); worst = 0.0; hub_turn = 0.0
for P in eights:
    X, C = cage(P); A = table(X, C, False, False); u, s, vt = np.linalg.svd(A); v = vt[-1]
    stated = np.concatenate([(-1)**j*P[j] for j in range(8)] + [np.zeros(3)]); stated /= np.linalg.norm(stated)
    worst = max(worst, min(np.abs(v - stated).max(), np.abs(v + stated).max())); hub_turn = max(hub_turn, float(np.abs(v[24:]).max()))
out["L2"] = dict(free_turning_motions_by_number_of_arrangements=L2c, zigzag=count(table(*cage(zig8), False, False))[0],
                 worst_difference_from_the_stated_motion=float(worst), largest_turn_of_the_trapped_sphere_in_it=hub_turn)
out["L2_holds"] = bool(L2c == {"1": len(eights)} and worst < 1e-9)
L3a, _ = tally(sevens, False, True); L3b, _ = tally(eights, False, True)
out["L3"] = dict(seven=L3a, eight=L3b); out["L3_holds"] = bool(L3a == {"0": len(sevens)} and L3b == {"0": len(eights)})

# ---- L4 (centres free; the six motions of the whole cage taken out)
L4 = {}
for name, cages in (("seven", sevens), ("eight", eights)):
    for tw in (False, True):
        c, sv = tally(cages, True, tw, minus=6); L4[f"{name}, twist {'gripped' if tw else 'free'}"] = dict(extra_free_motions_by_number_of_arrangements=c)
    X, C = cage(cages[0]); L4[f"{name}, first arrangement, twist free"] = count(table(X, C, True, False))[0] - 6
out["L4"] = L4

# ---- L5 (what the trapped sphere adds; centres held, twist free)
tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], float)/math.sqrt(3)
hexa = np.array([[math.cos(k*math.pi/3), math.sin(k*math.pi/3), 0] for k in range(6)])
co = np.array([p for p in itertools.product((-1, 0, 1), repeat=3) if sum(abs(c) for c in p) == 2], float)/math.sqrt(2)
bare7 = collections.Counter(count(table(*cage(P, hub=False), False, False))[0] for P in sevens)
bare8 = collections.Counter(count(table(*cage(P, hub=False), False, False))[0] for P in eights)
out["L5"] = {"bare chain of seven": {str(k): v for k, v in bare7.items()}, "bare chain of eight": {str(k): v for k, v in bare8.items()},
             "four round one": count(table(*cage(tet, chain=False), False, False))[0],
             "flat six round one": count(table(*cage(hexa), False, False))[0],
             "flat six round one, twist gripped": count(table(*cage(hexa), False, True))[0],
             "shell of twelve round one": count(table(*cage(co, all_touching=True), False, False))[0],
             "shell of twelve, contacts": len(cage(co, all_touching=True)[1])}

# ---- L6 (how stiff the lock is; units of k_t d^2 / (4 I))
def rates(P):
    X, C = cage(P); A = table(X, C, False, False); return np.linalg.eigvalsh(A.T @ A)
r7 = np.array([rates(P) for P in sevens]); r8 = rates(zig8)
out["L6"] = dict(seven_least_min_max=[float(r7[:, 0].min()), float(r7[:, 0].max())], seven_greatest_min_max=[float(r7[:, -1].min()), float(r7[:, -1].max())],
                 seven_stored=[float(x) for x in rates(stored7)], seven_ratio_greatest_to_least_min_max=[float((r7[:, -1]/r7[:, 0]).min()), float((r7[:, -1]/r7[:, 0]).max())],
                 eight_zigzag=[float(x) for x in r8], eight_zigzag_least_nonzero=float(r8[1]), eight_zigzag_greatest=float(r8[-1]))
json.dump(out, open(os.path.join(HERE, "roll_tests.json"), "w"), indent=1)
for k in ("arrangements", "L1", "L1_holds", "L2", "L2_holds", "L3", "L3_holds", "L4", "L5"): print(k, json.dumps(out[k]))
print("L6", json.dumps({k: (v if not isinstance(v, list) or len(v) < 5 else [round(x, 4) for x in v]) for k, v in out["L6"].items()}))
