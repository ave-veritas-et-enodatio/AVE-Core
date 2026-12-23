"""Added AFTER the frozen tests of the note of 2026-12-23 were run; none of this is a frozen test.
(a) the best arrangement of seven round one, checked a second way;
(b) closed chains of five and of six round one: does any fix the inner sphere?
(c) the frame law with the tilt held, on rings longer than fourteen.
Static only. Usage: eobj_extra.py   (reads eobj_tests.json beside it, writes eobj_extra.json)"""
import json, os, math
import numpy as np
from scipy.optimize import least_squares, linprog

HERE = os.path.dirname(os.path.abspath(__file__))
o = json.load(open(os.path.join(HERE, "eobj_tests.json")))
out = {}
rng = np.random.default_rng(7)


def fixes(dirs, tol=1e-9):
    n = np.asarray(dirs, float); best = 1e9
    for k in range(3):
        for s in (1.0, -1.0):
            A = np.c_[n, -np.ones(len(n))]; Aeq = np.zeros((1, 4)); Aeq[0, k] = 1.0
            r = linprog([0, 0, 0, 1.0], A_ub=A, b_ub=np.zeros(len(n)), A_eq=Aeq, b_eq=[s], bounds=[(-1, 1)] * 3 + [(None, None)], method="highs")
            best = min(best, r.fun)
    return bool(best > tol), float(best)


# (a)
p = np.array(o["B4"]["its_points"])
nb = [float(np.linalg.norm(p[j] - p[(j + 1) % 7])) for j in range(7)]
oth = [float(np.linalg.norm(p[i] - p[j])) for i in range(7) for j in range(i + 1, 7) if (i - j) % 7 not in (1, 6)]
v = rng.normal(size=(400000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
worst = float((v @ p.T).max(axis=1).min())      # the direction with the contacts least in its way
out["seven_best"] = dict(radii=[float(np.linalg.norm(q)) for q in p], neighbour_distances_min_max=[min(nb), max(nb)], nearest_other_pair_in_d=min(oth),
                         least_blocking_over_400000_directions=worst, fixed_by_sampling=bool(worst > 0),
                         heights_along_mean_axis=sorted(float(x) for x in (p @ (lambda w: w[:, np.argmin(np.linalg.eigvalsh(p.T @ p))])(np.linalg.eigh(p.T @ p)[1]))))


# (b)
def search(n, starts):
    nonadj = [(i, j) for i in range(n) for j in range(i + 1, n) if (i - j) % n not in (1, n - 1)]
    def pts(a):
        a = a.reshape(n, 2); return np.c_[np.sin(a[:, 0]) * np.cos(a[:, 1]), np.sin(a[:, 0]) * np.sin(a[:, 1]), np.cos(a[:, 0])]
    def resid(a):
        q = pts(a)
        return np.array([np.linalg.norm(q[j] - q[(j + 1) % n]) - 1 for j in range(n)] + [max(0.0, 1.0 - np.linalg.norm(q[i] - q[j])) for (i, j) in nonadj])
    found = 0; fx = 0; best = -9.0
    for t in range(starts):
        a0 = np.c_[np.arccos(rng.uniform(-1, 1, n)), rng.uniform(0, 2 * np.pi, n)].ravel()
        r = least_squares(resid, a0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        q = pts(r.x)
        if max(abs(np.linalg.norm(q[j] - q[(j + 1) % n]) - 1) for j in range(n)) < 1e-9 and min(np.linalg.norm(q[i] - q[j]) for (i, j) in nonadj) >= 1 - 1e-6:
            found += 1; f, m = fixes(q); fx += int(f); best = max(best, m)
    return dict(starts=starts, arrangements_found=found, that_fix_the_inner_sphere=fx, largest_margin=best)
out["five_round_one"] = search(5, 1000); out["six_round_one"] = search(6, 1000)

# (c) the frame law, tilt held, longer rings: closed formula for the table by central differences
SX = np.array([[0, 1], [1, 0]], complex); SY = np.array([[0, -1j], [1j, 0]]); SZ = np.array([[1, 0], [0, -1]], complex)
def energy_restricted(N, a, b, reading, d1, d2):
    x = 2 * np.pi * np.arange(N) / N
    if reading == "E":        # phases of the two-valued form: half the sum and half the difference
        al = -0.5 * ((a * x + d1) + (b * x + d2)); be = 0.5 * ((a * x + d1) - (b * x + d2)); sgn = (-1) ** (a + b)
    else:
        al = a * x + d1; be = b * x + d2; sgn = 1
    dal = np.diff(np.r_[al, al[0] + (-0.5 * 2 * np.pi * (a + b) if reading == "E" else 2 * np.pi * a)])
    dbe = np.diff(np.r_[be, be[0] + (0.5 * 2 * np.pi * (a - b) if reading == "E" else 2 * np.pi * b)])
    c = 0.5 * (np.cos(dal) + np.cos(dbe))
    return float(np.sum(2 * (1 - c * c)))
def least(N, reading, h=2e-4):
    n = 2 * N
    def f(e): return energy_restricted(N, 2, 3, reading, e[:N], e[N:])
    f0 = f(np.zeros(n)); H = np.zeros((n, n))
    for i in range(n):
        e = np.zeros(n); e[i] = h; fp = f(e); e[i] = -h; fm = f(e); H[i, i] = (fp - 2 * f0 + fm) / h ** 2
    for i in range(n):
        for j in range(i + 1, n):
            e = np.zeros(n); e[i] = h; e[j] = h; fpp = f(e); e[j] = -h; fpm = f(e); e[i] = -h; fmm = f(e); e[j] = h; fmp = f(e)
            H[i, j] = H[j, i] = (fpp - fpm - fmp + fmm) / (4 * h ** 2)
    z = np.array([np.r_[np.ones(N), np.zeros(N)], np.r_[np.zeros(N), np.ones(N)]]).T
    u, s, vt = np.linalg.svd(z, full_matrices=True); comp = u[:, 2:]
    return float(np.linalg.eigvalsh(comp.T @ H @ comp)[0])
fl = {}
for reading in ("E", "K"):
    row = {str(N): least(N, reading) for N in list(range(7, 31))}
    ok = [int(k) for k, v in row.items() if v > 1e-6]
    fl[reading] = dict(least_second_difference=row, smallest_ring_above_mark=min(ok) if ok else None)
    # agreement with the frozen run on 7..14
    fl[reading]["max_difference_from_frozen_run_7_to_14"] = max(abs(row[str(N)] - o["H2"][f"{reading}/frame"][str(N)]["least_second_difference"]) for N in range(7, 15))
out["frame_law_tilt_held"] = fl
json.dump(out, open(os.path.join(HERE, "eobj_extra.json"), "w"), indent=1)
print(json.dumps(out, indent=0)[:3000])
