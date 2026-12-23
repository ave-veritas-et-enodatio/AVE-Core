"""Whole turns and h on the one-number-per-contact medium: the sums behind H2 to H6.
Units d = kappa = rho = 1 for the sums; g^2 = hbar / sqrt(kappa rho) is put in at the end.
Static sums over wave vectors and one eigenvalue problem on the corpus's 4-cube block. No time step."""
import sys, json, math, collections
import numpy as np
from cp_bloch import Cell, PRIM, PINV
from lk_field import ENT as CELL_ENT, cell_ctr, C          # cells x rings, cells oriented alike
B = 2 * np.pi * PINV.T
ALPHA = 1 / 137.035999
out = {}

# ---------- the two nets as node x link lists: (node, link, shift, sign) ----------
SPH_ENT = []
for e, (a, b, T) in enumerate(C.edges):
    SPH_ENT.append((a, e, (0, 0, 0), -1.0)); SPH_ENT.append((b, e, tuple(-t for t in T), +1.0))
NETS = {"net_of_spheres": (SPH_ENT, C.bpos), "net_of_cells": (CELL_ENT, cell_ctr)}

def greens(N, ent):
    """G[c][n1,n2,n3,c2]: potential at node (c2, R) from one unit at node (c, 0); and the k-sum of G(0)"""
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    M = len(k)
    phase = {S: np.exp(1j * (k @ (np.array(S) @ PRIM))) for S in set(S for (_, _, S, _) in ent)}
    L = np.zeros((M, 4, 4), complex)
    for (c, g, S, s) in ent:
        for (c2, g2, S2, s2) in ent:
            if g2 == g: L[:, c, c2] += s * s2 * phase[S] * np.conj(phase[S2])
    L[0] = np.eye(4)
    Gk = np.linalg.inv(L); Gk[0] = 0.0
    return np.fft.ifftn(Gk.reshape(N, N, N, 4, 4), axes=(0, 1, 2)).real      # [R, c2, c]

N1, N2 = int(sys.argv[1]), int(sys.argv[2])
for name, (ent, pos) in NETS.items():
    Ga, Gb = greens(N1, ent), greens(N2, ent)
    rec = {"G0_grid_%d" % N1: float(Ga[0, 0, 0, 0, 0]), "G0_grid_%d" % N2: float(Gb[0, 0, 0, 0, 0])}
    rec["G0_extrapolated"] = float((N2 * Gb[0, 0, 0, 0, 0] - N1 * Ga[0, 0, 0, 0, 0]) / (N2 - N1))
    # all pairs from node (0,0) to (c2,R) with 8 <= distance <= 16
    rng = range(-9, 10); vals = []
    for i in rng:
        for j in rng:
            for l in rng:
                Rv = np.array([i, j, l]) @ PRIM
                for c2 in range(4):
                    r = np.linalg.norm(pos[c2] + Rv - pos[0])
                    if 8.0 <= r <= 16.0:
                        ga = Ga[i % N1, j % N1, l % N1, c2, 0]; gb = Gb[i % N2, j % N2, l % N2, c2, 0]
                        vals.append((r, (N2 * gb - N1 * ga) / (N2 - N1)))
    rg = np.array([r * g for r, g in vals]) * math.pi / math.sqrt(2)
    rec["pairs_between_8_and_16"] = len(vals)
    rec["R_times_G_times_pi_over_sqrt2_min_max_mean"] = [float(rg.min()), float(rg.max()), float(rg.mean())]
    # the three frozen directions, same kind of node
    a1, a2, a3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    dirs = {"[100]": (0, 1, 1), "[110]": (1, 1, 2), "[111]": (1, 1, 1)}
    rows = []
    for dn, v in dirs.items():
        for n in range(1, 9):
            R = tuple(n * x for x in v); r = float(np.linalg.norm(np.array(R) @ PRIM))
            if not (8.0 <= r <= 16.0): continue
            ga = Ga[R[0] % N1, R[1] % N1, R[2] % N1, 0, 0]; gb = Gb[R[0] % N2, R[1] % N2, R[2] % N2, 0, 0]
            g = (N2 * gb - N1 * ga) / (N2 - N1)
            rows.append({"direction": dn, "R": r, "R_times_G_times_pi_over_sqrt2": float(r * g * math.pi / math.sqrt(2))})
    rec["three_directions"] = rows
    rec["three_directions_min_max"] = [min(x["R_times_G_times_pi_over_sqrt2"] for x in rows), max(x["R_times_G_times_pi_over_sqrt2"] for x in rows)]
    out[name] = rec
    del Ga, Gb

# ---------- H2: the product of the two strengths ----------
# alpha_cell = (2 pi)^2 kappa (R G)_cells / (hbar c); alpha_sphere = hbar (R G)_spheres / (rho c); c^2 = 32 kappa d^2 / rho
def product(rgc, rgs): return (2 * math.pi) ** 2 * rgc * rgs / 32.0
s2p = math.sqrt(2) / math.pi
c_ = out["net_of_cells"]["R_times_G_times_pi_over_sqrt2_min_max_mean"]; s_ = out["net_of_spheres"]["R_times_G_times_pi_over_sqrt2_min_max_mean"]
out["H2_product_of_strengths"] = {"lowest": product(c_[0] * s2p, s_[0] * s2p), "highest": product(c_[1] * s2p, s_[1] * s2p),
                                  "from_means": product(c_[2] * s2p, s_[2] * s2p), "exact_long_distance_value": product(s2p, s2p)}
t_ = out["net_of_spheres"]["three_directions_min_max"]; u_ = out["net_of_cells"]["three_directions_min_max"]
out["H2_product_three_directions"] = {"lowest": product(u_[0] * s2p, t_[0] * s2p), "highest": product(u_[1] * s2p, t_[1] * s2p)}

# ---------- H3, H4, H5: averages of sqrt(lambda) and 1/sqrt(lambda) over the wave vectors ----------
def lam_closed(k):
    X, Y, Z = (math.sqrt(2) * k[:, i] for i in range(3))
    return 30 - 24 * np.cos(X) * np.cos(Y) * np.cos(Z) - 2 * (np.cos(2 * X) + np.cos(2 * Y) + np.cos(2 * Z))
def averages(N):
    idx = np.arange(N) / N
    n1, n2, n3 = np.meshgrid(idx, idx, idx, indexing="ij")
    k = np.stack([n1, n2, n3], axis=-1).reshape(-1, 3) @ B
    lam = np.clip(lam_closed(k), 0, None)
    S = (2 / 6) * np.sqrt(lam).mean()
    inv = np.zeros_like(lam); nz = lam > 1e-9; inv[nz] = lam[nz] ** -0.5
    T = (2 / 6) * inv.sum() / len(lam)
    return float(S), float(T), int((~nz).sum())
Sa, Ta, za = averages(N1); Sb, Tb, zb = averages(N2)
out["S_grids"] = [Sa, Sb]; out["T_grids"] = [Ta, Tb]; out["wave_vectors_with_lambda_zero"] = [za, zb]
out["T_extrapolated_in_1_over_N2"] = float((N2 ** 2 * Tb - N1 ** 2 * Ta) / (N2 ** 2 - N1 ** 2))
out["S"] = Sb; out["T"] = out["T_extrapolated_in_1_over_N2"]
# closed form against the matrices at random wave vectors
rng = np.random.default_rng(11); dev = 0.0
for _ in range(200):
    kk = rng.uniform(-3, 3, 3)
    d1 = C.d1(kk); w = np.sort(np.linalg.eigvalsh(d1.conj().T @ d1))[-2:]
    dev = max(dev, float(np.abs(w - lam_closed(kk[None, :])[0]).max()))
out["closed_form_vs_matrix_max_dev"] = dev
# midpoint grid, an independent estimate that never touches k = 0
def midpoint(N):
    x = (np.arange(N) + 0.5) * 2 * np.pi / N
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    lam = 30 - 24 * np.cos(X) * np.cos(Y) * np.cos(Z) - 2 * (np.cos(2 * X) + np.cos(2 * Y) + np.cos(2 * Z))
    return float((2 / 6) * np.sqrt(lam).mean()), float((2 / 6) * (lam ** -0.5).mean())
out["S_T_midpoint_grid_160"] = midpoint(160); out["S_T_midpoint_grid_240"] = midpoint(240)

# cross-check on the corpus's 4-cube block
from corpus_loader import build_srs_dec
dec = build_srs_dec(L=4); D2 = dec.D2.toarray()
w = np.linalg.eigvalsh(D2.T @ D2); w = w[w > 1e-8]
out["block"] = {"rings": int(D2.shape[1]), "nonzero_modes": int(len(w)), "S": float(np.sqrt(w).sum() / D2.shape[1]), "T": float((w ** -0.5).sum() / D2.shape[1]),
                "largest_lambda": float(w.max())}
# shortest closed path of contacts on the block (for the opposite limit)
adj = collections.defaultdict(list)
for (i, j) in dec.edges: adj[i].append(j); adj[j].append(i)
def girth_from(src):
    best = 10 ** 9; dist = {src: 0}; par = {src: -1}; q = collections.deque([src])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist: dist[v] = dist[u] + 1; par[v] = u; q.append(v)
            elif par[u] != v: best = min(best, dist[u] + dist[v] + 1)
    return best
out["block"]["shortest_closed_path_of_contacts"] = int(min(girth_from(s) for s in range(0, 512, 37)))

# ---------- numbers for the two cases ----------
S, T, G0 = out["S"], out["T"], out["net_of_spheres"]["G0_extrapolated"]
def case(g2):
    sig2 = 0.5 * g2 * S; turn = math.sqrt(sig2) / (2 * math.pi)
    return {"g2": g2, "rms_swing_rad": math.sqrt(sig2), "rms_swing_turns": turn,
            "chance_beyond_half_turn": math.erfc(0.5 / (turn * math.sqrt(2))),
            "lowest_excitation_opposite_limit_in_hbar_c_over_d": 5 * g2 / (4 * math.sqrt(2)),
            "that_over_top_of_wave_band": (5 * g2 / (4 * math.sqrt(2))) / (4 * math.sqrt(3) / (4 * math.sqrt(2))),
            "opposite_limit_parameter_2_over_5g4": 2 / (5 * g2 ** 2),
            "cell_unit_passage_exponent": math.pi ** 2 * T / g2,
            "cell_unit_passage_factor": math.exp(-math.pi ** 2 * T / g2),
            "cell_unit_energy_in_hbar_c_over_d": math.pi ** 2 * G0 / (2 * math.sqrt(2) * g2),
            "sphere_unit_energy_in_hbar_c_over_d": G0 * g2 / (8 * math.sqrt(2))}
out["cell_unit_as_the_charge"] = case(math.pi / ALPHA)
out["sphere_unit_as_the_charge"] = case(4 * math.pi * ALPHA)
out["sphere_unit_energy_over_alpha_hbar_c_over_d"] = out["sphere_unit_as_the_charge"]["sphere_unit_energy_in_hbar_c_over_d"] / ALPHA
out["g2_at_which_swing_is_one_tenth_turn"] = 2 * (0.2 * math.pi) ** 2 / S
out["cubic_grid_change_over_swing_turns_by_equal_sharing"] = math.sqrt(1 / (2 * 0.643)) / (2 * math.pi)
json.dump(out, open("sums.json", "w"), indent=1)
print(json.dumps(out, indent=1))
