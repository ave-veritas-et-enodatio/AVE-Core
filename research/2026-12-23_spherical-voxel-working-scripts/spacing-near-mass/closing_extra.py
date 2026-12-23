"""Added after the tests were worked: what the free motions of the fixed-pull net are.
Static linear algebra only. Usage: closing_extra.py <folder holding cp_bloch.py> <out json>"""
import sys, json, itertools
import numpy as np
sys.path.insert(0, sys.argv[1])
from cp_bloch import Cell, PRIM, PINV, A_CUBE
cell = Cell(); bpos, edges, evec = cell.bpos, cell.edges, cell.evec
PROJ = np.array([np.eye(3) - np.outer(n, n) for n in evec])
TVEC = np.array([np.array(T, float) @ PRIM for (_, _, T) in edges])
def kmat(ks):
    N = len(ks); K = np.zeros((N, 12, 12), complex)
    for e, (a, b, T) in enumerate(edges):
        ph = np.exp(1j * ks @ TVEC[e]); sa, sb = slice(3*a, 3*a+3), slice(3*b, 3*b+3)
        K[:, sa, sa] += PROJ[e]; K[:, sb, sb] += PROJ[e]
        K[:, sa, sb] -= PROJ[e][None] * ph[:, None, None]; K[:, sb, sa] -= PROJ[e][None] * ph.conj()[:, None, None]
    return K
out = {}
# 1. where on the grid are the free motions: in units of 2 pi / cube side, k = (h, k, l)
n = 12
idx = np.stack(np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing="ij"), -1).reshape(-1, 3)
ks = 2 * np.pi * (idx / n) @ PINV.T
ev = np.linalg.eigvalsh(kmat(ks))
hkl = ks * A_CUBE / (2 * np.pi)                    # Cartesian components in units of 2 pi / a
free = ev[:, 0] < 1e-9
nz = ~np.all(idx == 0, axis=1)
diags = [np.array(v) for v in ([1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1])]
h12 = np.round(hkl * 12).astype(int)
on_plane = np.array([any((v @ g) % 24 == 0 for g in diags) for v in h12])     # k . diagonal a whole multiple of 2 (units 2 pi / a)
out["grid"] = {"points": int(nz.sum()), "with_free_motion": int((free & nz).sum()),
               "on_a_plane_across_a_body_diagonal": int((on_plane & nz).sum()),
               "free_and_on_plane": int((free & on_plane & nz).sum()), "free_off_plane": int((free & ~on_plane & nz).sum()),
               "on_plane_not_free": int((on_plane & ~free & nz).sum()),
               "most_free_motions_at_one_point": int((ev[nz] < 1e-9).sum(1).max())}
axes = []
for a in range(4):
    dd = np.array([bpos[b] + np.array(T) @ PRIM - bpos[a] for (b, T) in cell.nb[a]])
    nrm = np.cross(dd[0], dd[1]); axes.append([float(x) for x in np.round(nrm / np.linalg.norm(nrm) * np.sqrt(3), 6)])
out["axis_of_each_spheres_three_contacts"] = axes
pl = {}
rng0 = np.random.default_rng(5)
for g in diags:
    pts = []
    for _ in range(300):
        v = rng0.normal(size=3) * 1.3; v = v - (v @ g) / 3 * g; pts.append(v)
    e = np.linalg.eigvalsh(kmat(2 * np.pi / A_CUBE * np.array(pts)))
    pl[str(g.tolist())] = {"largest_lowest": float(e[:, 0].max()), "smallest_second": float(e[:, 1].min())}
out["planes_300_random_points_each"] = pl
kv = 2 * np.pi / A_CUBE * np.array([0.31, -0.11, -0.20])
w_, v_ = np.linalg.eigh(kmat(kv[None])[0]); U_ = v_[:, 0].reshape(4, 3); g_ = np.array([1, 1, 1]) / np.sqrt(3)
ch = []
for e, (a, b, T) in enumerate(edges):
    du = U_[b] * np.exp(1j * kv @ TVEC[e]) - U_[a]
    ch.append({"contact_direction_times_sqrt2": [int(round(x)) for x in evec[e] * np.sqrt(2)], "length_change": float(abs(du @ evec[e])), "turning": float(np.linalg.norm(PROJ[e] @ du))})
out["free_motion_sample"] = {"hkl": [0.31, -0.11, -0.20], "lowest_three": [float(x) for x in w_[:3]],
                             "share_along_the_diagonal": float(sum(abs(U_[a] @ g_) ** 2 for a in range(4))), "contacts": ch}
# 2. lowest branch along lines and its power law
def lowest(kv): return np.linalg.eigvalsh(kmat(np.atleast_2d(kv)))[0][:4]
lines = {}
rng = np.random.default_rng(7)
dirs = {"100": [1, 0, 0], "110": [1, 1, 0], "111": [1, 1, 1], "generic_a": [0.37, 0.81, 0.45], "generic_b": [0.12, -0.58, 0.80]}
for name, v in dirs.items():
    v = np.array(v, float); v /= np.linalg.norm(v)
    row = []
    for q in (0.01, 0.02, 0.05, 0.1, 0.2, 0.4, 0.8):
        e = lowest(q * v); row.append({"q": q, "lowest": float(e[0]), "next": float(e[1]), "third": float(e[2])})
    p = np.polyfit(np.log([r["q"] for r in row[:4]]), np.log([max(r["lowest"], 1e-300) for r in row[:4]]), 1)[0] if row[3]["lowest"] > 1e-13 else None
    lines[name] = {"rows": row, "power_small_q": None if p is None else float(p)}
out["lines"] = lines
# 3. the free motion itself at one grid point on a plane and its character
def mode(kv):
    w, v = np.linalg.eigh(kmat(np.atleast_2d(kv))[0]); return w, v
samples = []
for hk in ([1, 0.3, 0.2], [0, 0.3, 0.2], [0.25, 0.25, 0.1], [0.5, 0.2, 0.1], [0.3, 0.3, 0.3], [0.2, 0.1, 0.0]):
    kv = 2 * np.pi / A_CUBE * np.array(hk, float)
    w, v = mode(kv)
    U = v[:, 0].reshape(4, 3)
    # share of the motion along the wave-vector, and whether every contact only changes length
    khat = kv / np.linalg.norm(kv)
    along = float(sum(abs(U[a] @ khat) ** 2 for a in range(4)))
    turn = 0.0; leng = 0.0
    for e, (a, b, T) in enumerate(edges):
        du = U[b] * np.exp(1j * kv @ TVEC[e]) - U[a]
        leng += abs(du @ evec[e]) ** 2; turn += np.linalg.norm(PROJ[e] @ du) ** 2
    samples.append({"hkl": hk, "lowest_four": [float(x) for x in w[:4]], "share_along_k": along, "length_change_sq": float(leng), "turning_sq": float(turn)})
out["samples"] = samples
# 4. random directions: is the lengthwise long wave's speed zero in every direction, and what are the two others
sp = []
for _ in range(200):
    v = rng.normal(size=3); v /= np.linalg.norm(v); q = 1e-3
    e = lowest(q * v) / q ** 2; sp.append(e[:3])
sp = np.array(sp)
out["long_waves_200_directions"] = {"lowest_max": float(sp[:, 0].max()), "second_min": float(sp[:, 1].min()), "second_max": float(sp[:, 1].max()),
                                     "third_min": float(sp[:, 2].min()), "third_max": float(sp[:, 2].max())}
# 5. share of the zone where the lowest branch is under given levels (random sample of 200,000)
fr = rng.random((200000, 3)); kr = 2 * np.pi * fr @ PINV.T
lo = np.concatenate([np.linalg.eigvalsh(kmat(kr[i:i + 20000]))[:, 0] for i in range(0, 200000, 20000)])
out["lowest_branch_distribution"] = {"median": float(np.median(lo)), "max": float(lo.max()), "share_below_1e-6": float((lo < 1e-6).mean()),
                                     "share_below_1e-4": float((lo < 1e-4).mean()), "share_below_1e-2": float((lo < 1e-2).mean()), "share_below_1e-1": float((lo < 1e-1).mean())}
# 6. the two sideways long waves: mean speed squared and the split between them, against wavelength
spl = []
for name, v in (("100", [1, 0, 0]), ("110", [1, 1, 0]), ("111", [1, 1, 1]), ("generic_a", [0.37, 0.81, 0.45])):
    v = np.array(v, float); v /= np.linalg.norm(v)
    for q in (1e-3, 1e-2, 1e-1):
        e = lowest(q * v) / q ** 2
        spl.append({"dir": name, "q": q, "mean": float((e[1] + e[2]) / 2), "split_over_q": float((e[2] - e[1]) / q)})
out["sideways_waves"] = {"rows": spl, "rotation_only_value": 0.25,
                         "note": "0.25 = [F0/(8 sqrt2 d^2)] / [m/(2 sqrt2 d^3)]: the turning part of the average-strain energy, kept in full"}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out["grid"], indent=0)); print(json.dumps(out["long_waves_200_directions"])); print(json.dumps(out["lowest_branch_distribution"]))
print(json.dumps(out["planes_300_random_points_each"])); print(json.dumps(out["free_motion_sample"])); print(json.dumps(out["sideways_waves"]["rows"]))
for k, v in lines.items(): print(k, "power", v["power_small_q"], [(r["q"], "%.3e" % r["lowest"], "%.4f" % r["next"]) for r in v["rows"]])
for s in samples: print(s["hkl"], np.round(s["lowest_four"], 6).tolist(), "along k %.3f" % s["share_along_k"], "length %.3e turning %.3e" % (s["length_change_sq"], s["turning_sq"]))
