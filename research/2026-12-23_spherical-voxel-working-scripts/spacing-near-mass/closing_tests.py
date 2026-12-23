"""Why the spacing closes near a mass: the tests F1, F2, F3 and G1 of the test note.
Static linear algebra on the regular srs net: eigenvalues of fixed matrices and static
linear solves by sums over wave-vectors. No stepping in time, no relaxation.
Usage: closing_tests.py <folder holding cp_bloch.py> <out json>
Units: F0 = 1 (the fixed pull), d = 1 (spacing), f = 1 (extra pull), B = 1, m = 1."""
import sys, json
import numpy as np
sys.path.insert(0, sys.argv[1])
from cp_bloch import Cell, PRIM, PINV

cell = Cell()
bpos, edges, evec, emid = cell.bpos, cell.edges, cell.evec, cell.emid
assert np.allclose(np.linalg.norm(evec, axis=1), 1.0, atol=1e-12)
out = {"units": "F0 = d = f = B = m = 1"}

# ---------- F1: balance on the stored net ----------
f1 = []
for a in range(4):
    dirs = np.array([bpos[b] + np.array(T) @ PRIM - bpos[a] for (b, T) in cell.nb[a]])
    dirs = dirs / np.linalg.norm(dirs, axis=1)[:, None]
    M = dirs.T                                   # columns are the three directions
    sv = np.linalg.svd(M, compute_uv=False)
    _, _, vt = np.linalg.svd(M)
    null = vt[-1] / vt[-1][np.argmax(np.abs(vt[-1]))]
    f1.append({"sphere": a, "sum_norm": float(np.linalg.norm(dirs.sum(0))),
               "singular_values": [float(x) for x in sv],
               "n_small": int((sv < 1e-12).sum()),
               "null_spread": float(np.abs(null - null.mean()).max())})
out["F1"] = {"per_sphere": f1,
             "holds": bool(all(x["sum_norm"] < 1e-12 and x["n_small"] == 1 and x["null_spread"] < 1e-12 for x in f1))}

# ---------- the fixed-pull net's second-order energy at wave-vector k ----------
PROJ = np.array([np.eye(3) - np.outer(n, n) for n in evec])       # resists turning, not lengthening
TVEC = np.array([np.array(T, float) @ PRIM for (_, _, T) in edges])

def kmat(ks):
    """ks: (N,3) Cartesian wave-vectors -> (N,12,12) Hermitian matrices"""
    N = len(ks); K = np.zeros((N, 12, 12), complex)
    for e, (a, b, T) in enumerate(edges):
        ph = np.exp(1j * ks @ TVEC[e])
        sa, sb = slice(3 * a, 3 * a + 3), slice(3 * b, 3 * b + 3)
        K[:, sa, sa] += PROJ[e]; K[:, sb, sb] += PROJ[e]
        K[:, sa, sb] -= PROJ[e][None] * ph[:, None, None]
        K[:, sb, sa] -= PROJ[e][None] * ph.conj()[:, None, None]
    return K

def grid(n):
    idx = np.stack(np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing="ij"), -1).reshape(-1, 3)
    return idx, 2 * np.pi * (idx / n) @ PINV.T

# ---------- F2: does the fixed-pull net hold its shape ----------
idx, ks = grid(12)
ev = np.linalg.eigvalsh(kmat(ks))
zero = np.all(idx == 0, axis=1)
ev0 = ev[zero][0]
low_grid = ev[~zero][:, 0]
rng = np.random.default_rng(1)
fr = rng.random((2000, 3)); kr = 2 * np.pi * fr @ PINV.T
evr = np.linalg.eigvalsh(kmat(kr))
i_min = int(np.argmin(low_grid))
n_free_grid = (ev[~zero] < 1e-6).sum(1)
out["F2"] = {"eig_at_zero": [float(x) for x in ev0], "n_below_1e-9_at_zero": int((ev0 < 1e-9).sum()),
             "smallest_on_grid": float(low_grid.min()), "where_frac": [float(x) for x in idx[~zero][i_min] / 12],
             "grid_points_with_free_motions": int((n_free_grid > 0).sum()), "grid_points": int((~zero).sum()),
             "free_motions_per_point_hist": {str(int(k)): int((n_free_grid == k).sum()) for k in np.unique(n_free_grid)},
             "smallest_random": float(evr[:, 0].min()), "random_points_with_free_motions": int((evr[:, 0] < 1e-6).sum()),
             "largest": float(ev.max())}
out["F2"]["holds"] = bool(out["F2"]["smallest_on_grid"] > 1e-6 and out["F2"]["smallest_random"] > 1e-6
                          and out["F2"]["n_below_1e-9_at_zero"] == 3)

# reported: long-wave speeds squared (units F0 d / m)
sp = {}
for name, v in (("100", [1, 0, 0]), ("110", [1, 1, 0]), ("111", [1, 1, 1])):
    v = np.array(v, float); v /= np.linalg.norm(v); q = 1e-3
    e = np.linalg.eigvalsh(kmat((q * v)[None]))[0]
    sp[name] = [float(x) for x in e[:4] / q ** 2]
out["long_wave_speed_squared_lowest_four"] = sp

# ---------- F3: shifts round an extra pull on one contact ----------
def solve_block(n, mats, rhs, tol=1e-9):
    """static solve per wave-vector; free motions (eigenvalue < tol) left out"""
    w, v = np.linalg.eigh(mats)
    inv = np.where(w > tol, 1.0 / np.where(w > tol, w, 1.0), 0.0)
    coef = np.einsum("nij,ni->nj", v.conj(), rhs)
    return np.einsum("nij,nj->ni", v, inv * coef), int((w <= tol).sum())

n = 24
idx, ks = grid(n)
a0, b0, T0 = edges[0]; n0 = evec[0]
rhs = np.zeros((len(ks), 12), complex)
rhs[:, 3 * a0:3 * a0 + 3] += n0                                   # pull on sphere a0 toward b0
rhs[:, 3 * b0:3 * b0 + 3] += -n0[None] * np.exp(-1j * ks @ TVEC[0])[:, None]
U, n_left_out = solve_block(n, kmat(ks), rhs)
u = np.fft.ifftn(U.reshape(n, n, n, 12), axes=(0, 1, 2))
assert np.abs(u.imag).max() < 1e-9 * max(1.0, np.abs(u.real).max())
u = u.real.reshape(n, n, n, 4, 3)
R = np.stack(np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing="ij"), -1)   # (n,n,n,3) cell indices
Rw = (R + n // 2) % n - n // 2                                    # wrapped to the block about the source
dl_all, r_all = [], []
for e, (a, b, T) in enumerate(edges):
    ub = np.roll(u[..., b, :], shift=(-T[0], -T[1], -T[2]), axis=(0, 1, 2))   # sphere b in cell R + T
    dl = (ub - u[..., a, :]) @ evec[e]                            # fractional change of length (d = 1)
    mid = Rw @ PRIM + emid[e] - emid[0]
    r = np.linalg.norm(mid, axis=-1)
    dl_all.append(dl.ravel()); r_all.append(r.ravel())
dl_all = np.concatenate(dl_all); r_all = np.concatenate(r_all)
shells = []
for rr in range(1, 15):
    m = (r_all >= rr - 0.5) & (r_all < rr + 0.5)
    shells.append({"r": rr, "contacts": int(m.sum()), "rms": float(np.sqrt((dl_all[m] ** 2).mean())),
                   "mean_closing": float(-3 * dl_all[m].mean()), "r_times_rms": float(rr * np.sqrt((dl_all[m] ** 2).mean()))})
c2 = shells[1]["r_times_rms"]; c12 = shells[11]["r_times_rms"]
src = r_all < 1e-9
# power of the fall-off of the rms between 4d and 12d (reported)
rs = np.array([s["r"] for s in shells[3:12]], float); rm = np.array([s["rms"] for s in shells[3:12]])
slope = float(np.polyfit(np.log(rs), np.log(rm), 1)[0])
out["F3"] = {"block": n, "free_motions_left_out": n_left_out, "own_contact_change": float(dl_all[src][0]),
             "shells": shells, "ratio_12_to_2": float(c12 / c2), "rms_power_4_to_12": slope,
             "sum_of_all_length_changes": float(dl_all.sum()),
             "holds": bool(c12 < 0.1 * c2)}

# ---------- G1: Gauss's law on the net ----------
n = 32
idx, ks = grid(n)
Lm = np.zeros((len(ks), 4, 4), complex)
for e, (a, b, T) in enumerate(edges):
    ph = np.exp(1j * ks @ TVEC[e])
    Lm[:, a, a] += 1; Lm[:, b, b] += 1; Lm[:, a, b] -= ph; Lm[:, b, a] -= ph.conj()
rhs = np.zeros((len(ks), 4), complex); rhs[:, 0] = 1.0
S, n_left = solve_block(n, Lm, rhs)
s = np.fft.ifftn(S.reshape(n, n, n, 4), axes=(0, 1, 2))
assert np.abs(s.imag).max() < 1e-9
s = s.real
R = np.stack(np.meshgrid(np.arange(n), np.arange(n), np.arange(n), indexing="ij"), -1)
Rw = (R + n // 2) % n - n // 2
r = np.stack([np.linalg.norm(Rw @ PRIM + bpos[a] - bpos[0], axis=-1) for a in range(4)], -1)
Fperm = 1.0 / (4 * np.sqrt(2.0))
def shell(lo, hi):
    m = (r >= lo) & (r < hi); return float(s[m].mean()), float((1.0 / r[m]).mean()), int(m.sum())
s1, i1, c1 = shell(5.5, 6.5); s2, i2, c2n = shell(11.5, 12.5)
want = (i1 - i2) / (4 * np.pi * Fperm)
prof = []
for rr in range(2, 15):
    sm, im, cn = shell(rr - 0.5, rr + 0.5)
    prof.append({"r": rr, "spheres": cn, "mean_s": sm, "mean_inverse_r": im})
out["G1"] = {"block": n, "uniform_parts_left_out": n_left, "F_by_head": float(Fperm),
             "shell_6": {"mean_s": s1, "mean_inverse_r": i1, "spheres": c1},
             "shell_12": {"mean_s": s2, "mean_inverse_r": i2, "spheres": c2n},
             "difference_found": float(s1 - s2), "difference_wanted": float(want),
             "ratio": float((s1 - s2) / want), "profile": prof,
             "holds": bool(abs((s1 - s2) / want - 1) < 0.05)}

# ---------- reported by counting dimensions only ----------
hbar, cl, G, alpha_inv = 1.054571817e-34, 299792458.0, 6.67430e-11, 137.035999177
lP = np.sqrt(hbar * G / cl ** 3)
out["dimension_counting"] = {"c4_over_4piG_newton": float(cl ** 4 / (4 * np.pi * G)), "c4_over_G_newton": float(cl ** 4 / G),
                             "F0_times_b_newton": float(np.sqrt(2) / np.pi * cl ** 4 / G),
                             "grain_over_planck_times_sqrt_n5_over_b": float(np.sqrt(alpha_inv / (16 * np.sqrt(2) * np.pi) * np.pi / np.sqrt(2))),
                             "planck_length_m": float(lP)}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for k in ("F1", "F2", "F3", "G1"):
    print(k, "holds" if out[k]["holds"] else "FAILS")
print("F2:", {k: v for k, v in out["F2"].items() if k not in ("eig_at_zero",)})
print("F2 eig at zero:", np.round(out["F2"]["eig_at_zero"], 6))
print("long-wave speeds squared:", {k: np.round(v, 5).tolist() for k, v in sp.items()})
print("F3: left out", out["F3"]["free_motions_left_out"], "own contact", out["F3"]["own_contact_change"], "ratio", out["F3"]["ratio_12_to_2"], "power", slope)
for sh in shells: print("  r", sh["r"], "contacts", sh["contacts"], "rms %.4e" % sh["rms"], "mean closing %+.4e" % sh["mean_closing"], "r*rms %.4e" % sh["r_times_rms"])
print("G1: found", s1 - s2, "wanted", want, "ratio", (s1 - s2) / want)
print("dimension counting:", out["dimension_counting"])
