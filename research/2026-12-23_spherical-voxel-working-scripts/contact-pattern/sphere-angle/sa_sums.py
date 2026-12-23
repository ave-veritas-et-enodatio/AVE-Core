"""One angle on each sphere, on the one-number-per-contact medium: the sums behind S2 to S6.
Units: contact length d = 1; for the checks of S2, kappa = rho = 1; energies of the moving unit in
units of the hop t, then in hbar c / d.  Eigenvalues of small matrices at sampled wave vectors and
sums over wave vectors.  No time step."""
import sys, json, math
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
B = 2 * np.pi * PINV.T
ALPHA = 1 / 137.035999
T_LAST = 0.0653350050439322          # (1/6) < sum over the two waves of lambda^(-1/2) >, last result
G0 = 0.7821982576764865              # potential of one unit at its own place, last result
C = Cell(); out = {}
rng = np.random.default_rng(5)

# ---------- S2: the ten motions with the angles in step ----------
def ten(k, J, I):
    d0, d1 = C.d0(k), C.d1(k)
    assert np.abs(d1 @ d0).max() < 1e-10
    Bm = np.hstack([np.eye(6), -d0])                         # b = a - D theta
    K = J * Bm.conj().T @ Bm
    K[:6, :6] += d1.conj().T @ d1                            # kappa = 1
    Minv = np.diag([1.0] * 6 + [1.0 / math.sqrt(I)] * 4)     # rho = 1
    w2 = np.sort(np.linalg.eigvalsh(Minv @ K @ Minv))
    lam = np.sort(np.linalg.eigvalsh(d1.conj().T @ d1))[-2:]
    mu = np.sort(np.linalg.eigvalsh(d0.conj().T @ d0))
    pred = np.sort(np.concatenate([np.zeros(4), lam + J, J + (J / I) * mu]))
    return w2, pred, lam, mu
rec = []
for (J, I) in ((0.05, 0.3), (1.0, 1.0), (7.0, 12.0)):
    dev = 0.0; zero = 0.0; gap = 1e9
    for _ in range(200):
        k = rng.uniform(-3, 3, 3)
        w2, pred, lam, mu = ten(k, J, I)
        dev = max(dev, float(np.abs(w2 - pred).max() / max(1.0, pred.max())))
        zero = max(zero, float(np.abs(w2[:4]).max())); gap = min(gap, float(w2[4]))
    rec.append({"J_over_kappa": J, "I_over_rho": I, "max_relative_dev_from_paper": dev,
                "largest_of_the_four_free_motions": zero, "lowest_other_omega2_times_rho_over_J": gap / J})
out["S2_ten_motions"] = rec

# ---------- the neighbour matrix and its four levels ----------
def neighbour(k):
    """k: (M,3).  A[k,a,b] = sum over contacts of the phase; also its three derivatives"""
    M = len(k); A = np.zeros((M, 4, 4), complex); dA = np.zeros((3, M, 4, 4), complex)
    for (a, b, T) in C.edges:
        v = np.array(T) @ PRIM; ph = np.exp(1j * (k @ v))
        A[:, a, b] += ph; A[:, b, a] += ph.conj()
        for i in range(3):
            dA[i][:, a, b] += 1j * v[i] * ph; dA[i][:, b, a] += -1j * v[i] * ph.conj()
    return A, dA
k = rng.uniform(-3, 3, (50, 3)); A, _ = neighbour(k)
dev = max(float(np.abs(A[i] - (3 * np.eye(4) - C.d0(k[i]).conj().T @ C.d0(k[i]))).max()) for i in range(50))
out["neighbour_matrix_vs_3_minus_DtD_max_dev"] = dev

def grid(N, shift):
    idx = (np.arange(N) + shift) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    return np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
def survey(N, shift):
    k = grid(N, shift); res = {"lo": [9] * 4, "hi": [-9] * 4, "s": 0.0, "s_band": [0.0] * 4, "s_at": None}
    for chunk in np.array_split(np.arange(len(k)), 40):
        A, dA = neighbour(k[chunk]); w, u = np.linalg.eigh(A)
        v = np.stack([np.einsum("man,mab,mbn->mn", u.conj(), dA[i], u).real for i in range(3)], axis=-1)
        sp = np.linalg.norm(v, axis=-1)                       # (M, 4)
        for n in range(4):
            res["lo"][n] = min(res["lo"][n], float(w[:, n].min())); res["hi"][n] = max(res["hi"][n], float(w[:, n].max()))
            res["s_band"][n] = max(res["s_band"][n], float(sp[:, n].max()))
        j = np.unravel_index(sp.argmax(), sp.shape)
        if sp[j] > res["s"]: res["s"] = float(sp[j]); res["s_at"] = [float(x) for x in k[chunk][j[0]]] + [int(j[1])]
    return res
N = int(sys.argv[1]) if len(sys.argv) > 1 else 96
g0, g1 = survey(N, 0.0), survey(N, 0.5)
out["levels_grid_%d" % N] = {"lowest_of_each": g0["lo"], "highest_of_each": g0["hi"]}
out["levels_shifted_grid_%d" % N] = {"lowest_of_each": g1["lo"], "highest_of_each": g1["hi"]}
out["largest_group_speed_in_t_d_over_hbar"] = {"grid": g0["s"], "shifted_grid": g1["s"], "by_level_grid": g0["s_band"],
                                              "by_level_shifted_grid": g1["s_band"], "where_grid": g0["s_at"], "where_shifted": g1["s_at"]}

# two-colouring: levels at k + H are minus the levels at k
H = (2 * np.pi / A_CUBE) * np.array([1.0, 0, 0])
k = rng.uniform(-3, 3, (200, 3))
w = np.linalg.eigvalsh(neighbour(k)[0]); wH = np.linalg.eigvalsh(neighbour(k + H)[0])
out["two_colouring_levels_at_k_plus_H_are_minus_those_at_k_max_dev"] = float(np.abs(np.sort(-wH, axis=1) - w).max())

# special wave vectors
def cluster(w, tol=1e-9):
    w = np.sort(w)[::-1]; groups = []
    for x in w:
        if groups and abs(groups[-1][0] - x) < tol: groups[-1][1] += 1
        else: groups.append([float(x), 1])
    return groups
pts = {"Gamma": np.zeros(3), "H": H, "P": (np.pi / A_CUBE) * np.array([1.0, 1, 1]), "N": (np.pi / A_CUBE) * np.array([1.0, 1, 0]),
       "minus_P": -(np.pi / A_CUBE) * np.array([1.0, 1, 1])}
sp_out = {}
for name, kp in pts.items():
    A, dA = neighbour(kp[None, :]); w, u = np.linalg.eigh(A[0]); groups = cluster(w)
    slopes = []
    for (val, mult) in groups:
        if mult == 1: continue
        P = u[:, np.abs(w - val) < 1e-9]
        sl = set()
        for nvec in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [0.3, -0.5, 0.81]):
            nv = np.array(nvec, float); nv /= np.linalg.norm(nv)
            Mx = sum(nv[i] * (P.conj().T @ dA[i][0] @ P) for i in range(3))
            sl.add(tuple(np.round(np.sort(np.linalg.eigvalsh(Mx)), 6)))
        slopes.append({"level": val, "fold": mult, "slopes_along_four_directions": [list(x) for x in sorted(sl)]})
    sp_out[name] = {"levels_and_fold": groups, "straight_line_slopes_in_t_d_over_hbar": slopes}
out["special_wave_vectors"] = sp_out

# the lowest level near k = 0: 3 - c2 k^2 - c4 k^4
def top(kv): return float(np.linalg.eigvalsh(neighbour(kv[None, :])[0])[0, -1])
dirs = {"[100]": [1, 0, 0], "[110]": [1, 1, 0], "[111]": [1, 1, 1]}
for i in range(20): dirs["random_%02d" % i] = list(rng.normal(size=3))
c2, c4 = {}, {}
for name, v in dirs.items():
    n = np.array(v, float); n /= np.linalg.norm(n)
    e1, e2 = 3 - top(0.02 * n), 3 - top(0.04 * n)
    a2 = (16 * e1 / 0.02 ** 2 - e2 / 0.04 ** 2) / 15 * 1.0       # removes the k^4 term
    a4 = (e2 / 0.04 ** 2 - e1 / 0.02 ** 2) / (0.04 ** 2 - 0.02 ** 2)
    c2[name] = a2; c4[name] = a4
out["curvature_c2_min_max"] = [min(c2.values()), max(c2.values())]
out["curvature_c2_three_directions"] = {n: c2[n] for n in ("[100]", "[110]", "[111]")}
out["next_term_c4_three_directions"] = {n: c4[n] for n in ("[100]", "[110]", "[111]")}
out["next_term_c4_min_max"] = [min(c4.values()), max(c4.values())]

# potential of one unit at a neighbouring sphere, against the identity 3 G(0) - 3 G(1) = 1
def g01(N):
    k = grid(N, 0.0); A, _ = neighbour(k); L = 3 * np.eye(4)[None] - A; L[0] = np.eye(4)
    Gk = np.linalg.inv(L); Gk[0] = 0.0
    Gr0 = Gk.mean(axis=0).real                               # G at zero shift, [a, b]
    vals = []
    for (a, b, T) in C.edges:
        ph = np.exp(-1j * (k @ (np.array(T) @ PRIM)))
        vals.append(float((Gk[:, a, b] * ph).mean().real))
    return float(Gr0[0, 0]), vals
ga, na = g01(48); gb, nb = g01(96)
out["G_same_place_grids"] = [ga, gb]
out["G_neighbour_grid_96_six_contacts"] = nb
out["G0_minus_G1_grid_96"] = gb - float(np.mean(nb)); out["G0_minus_G1_identity"] = 1 / 3

# the self-consistent edge of the spread state: one sphere, z = 3 neighbours, U = 1
nmax = 30; n = np.arange(-nmax, nmax + 1)
cosm = np.zeros((len(n), len(n))); 
for i in range(len(n) - 1): cosm[i, i + 1] = cosm[i + 1, i] = 0.5
def chi(Ugap):
    h = 1e-5; Hm = np.diag(0.5 * Ugap * n ** 2) - h * cosm
    w, u = np.linalg.eigh(Hm); return float(u[:, 0] @ cosm @ u[:, 0]) / h
out["self_consistent_edge_J_over_U"] = 1.0 / (3 * chi(1.0)); out["paper_value"] = 1 / 6

# ---------- numbers in hbar c / d, with the sphere unit as the charge ----------
g2 = 4 * math.pi * ALPHA
hb2_rho = g2 / (4 * math.sqrt(2)); kappa = 1 / (4 * math.sqrt(2) * g2); f = G0 * g2 / (8 * math.sqrt(2))
F = math.exp(-g2 * T_LAST / 4)
num = {"g2": g2, "hbar2_over_rho": hb2_rho, "kappa": kappa, "field_of_one_unit_f": f, "f_over_alpha": f / ALPHA,
       "hop_factor_F": F, "exponent_g2_T_over_4": g2 * T_LAST / 4, "top_of_light_band": math.sqrt(48 * kappa * hb2_rho) }
c2v = 0.5
# S5 by choice: 1/(2 c2 t) = U/2 + f - 3 t, and the edge t = U F / 12
a_ = 6 / F - 3
t_edge = (-f + math.sqrt(f * f + 4 * a_ / (2 * c2v))) / (2 * a_)
num["S5_by_choice_at_the_edge"] = {"t": t_edge, "rest_energy": 1 / (2 * c2v * t_edge), "U": 12 * t_edge / F,
                                   "contact_length_for_electron_fm": 386.159268 / (2 * c2v * t_edge)}
rows = []
for U in (0.01, 0.1, 1.0, 10.0, 100.0):
    for frac in (0.1, 0.5, 1.0):                           # J as a fraction of the edge U/6
        J = frac * U / 6; t = 0.5 * J * F
        rest = 0.5 * U + f - 3 * t
        Wlo, Whi = U + hb2_rho / 3, U + hb2_rho / 2
        rows.append({"U": U, "J_over_edge": frac, "t": t, "rest_energy": rest, "rest_over_f": rest / f,
                     "inertia_times_c2": 1 / (2 * c2v * t), "inertia_c2_over_rest": 1 / (2 * c2v * t) / rest,
                     "all_energies_span_6t_over_rest": 6 * t / rest,
                     "rise_of_rho_fraction_range": [J * J * hb2_rho / Whi ** 3, J * J * hb2_rho / Wlo ** 3],
                     "rest_frequency_if_in_step_sqrt_J_hb2rho": math.sqrt(J * hb2_rho)})
num["table"] = rows
num["span_over_rest_upper_bound_below_edge"] = 6 / (3 * (2 / F - 1))
num["electron_rest_energy_needs_d_at_least_fm"] = 386.159268 * f
num["LEP_ratio_needed"] = 204500
out["numbers_in_hbar_c_over_d"] = num
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
