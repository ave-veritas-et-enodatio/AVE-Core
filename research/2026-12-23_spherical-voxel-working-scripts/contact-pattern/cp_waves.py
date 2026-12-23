"""Wave count on the one-number-per-contact medium. Units d = kappa = rho = 1.
Static linear algebra on 6 by 6 matrices; one check against the corpus's 4-cube block."""
import json, sys
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
from corpus_loader import build_srs_dec

C = Cell()
B = 2 * np.pi * PINV.T            # rows: reciprocal vectors of the repeating cell
out = {}

def freqs(k):
    """all six frequencies at k (singular values of contacts->rings), ascending"""
    s = np.linalg.svd(C.d1(k), compute_uv=False)
    return np.sort(s)

# ---- 0. check against the corpus's block: same list of squared frequencies ----
L = 4
dec = build_srs_dec(L=L)
D2 = dec.D2.toarray()
ev_block = np.sort(np.linalg.eigvalsh(D2 @ D2.T))
ev_bloch = []
for n1 in range(2 * L):
    for n2 in range(L):
        for n3 in range(L):
            k = 2 * np.pi / (L * A_CUBE) * np.array([n1, n2, n3], float)
            ev_bloch.extend(freqs(k) ** 2)
ev_bloch = np.sort(np.array(ev_bloch))
out["block_vs_wavevector_form_max_diff"] = float(np.abs(ev_block - ev_bloch).max())
out["block_number_of_values"] = int(len(ev_block))

# ---- 1. T1 / T3: number of nonzero branches over the whole cell of wave vectors ----
N = 16
counts = {}
top = 0.0; low_nonzero = 1e9; big_zero = 0.0
ks = [((np.array([i, j, l]) + 0.5) / N) @ B for i in range(N) for j in range(N) for l in range(N)]
rng = np.random.default_rng(7)
ks += [rng.uniform(0, 1, 3) @ B for _ in range(1000)]
for k in ks:
    s = freqs(k); lam = s ** 2
    n = int((lam > 1e-10 * lam.max()).sum())
    counts[n] = counts.get(n, 0) + 1
    top = max(top, s.max()); low_nonzero = min(low_nonzero, s[-2]); big_zero = max(big_zero, s[-3])
out["T1_T3_wave_vectors_sampled"] = len(ks)
out["T1_T3_nonzero_branch_count_histogram"] = {str(a): b for a, b in counts.items()}
out["largest_frequency"] = float(top)
out["smallest_of_the_two_moving_frequencies_sampled"] = float(low_nonzero)
out["largest_of_the_four_still_frequencies_sampled"] = float(big_zero)

# ---- 2. long waves ----
dirs = {"[100]": [1, 0, 0], "[110]": [1, 1, 0], "[111]": [1, 1, 1], "[210]": [2, 1, 0], "[321]": [3, 2, 1]}
for i in range(20):
    v = rng.normal(size=3); dirs[f"random{i+1}"] = list(v)
lw = {}
c_all = []
for name, v in dirs.items():
    n = np.array(v, float); n /= np.linalg.norm(n)
    rec = {}
    sp = {}
    for kd in (1e-3, 2e-3):
        s = freqs(kd * n)
        sp[kd] = s[-2:] / kd
        rec[f"speeds_kd={kd:g}"] = [float(x) for x in sp[kd]]
        rec[f"third_largest_frequency_kd={kd:g}"] = float(s[-3])
    c0 = (4 * sp[1e-3] - sp[2e-3]) / 3
    rec["speeds_leading_order"] = [float(x) for x in c0]
    rec["g=(w+-w-)/(w_mean k d) at kd=1e-3"] = float((sp[1e-3][1] - sp[1e-3][0]) / np.mean(sp[1e-3]) / 1e-3)
    # polarization fit at kd = 1e-3
    k = 1e-3 * n
    U, S, Vh = np.linalg.svd(C.d1(k))
    order = np.argsort(S)[-2:]
    fr = []; res = []
    G = np.array([C.evec[e] * np.exp(1j * (k @ C.emid[e])) for e in range(6)])
    for o in order:
        a = Vh[o].conj()
        Afit, *_ = np.linalg.lstsq(G, a, rcond=None)
        res.append(float(np.linalg.norm(G @ Afit - a) ** 2 / np.linalg.norm(a) ** 2))
        fr.append(float(abs(Afit @ n) ** 2 / np.linalg.norm(Afit) ** 2))
    rec["along_k_fraction_of_fitted_vector"] = fr
    rec["fit_residual_fraction"] = res
    # next order: w/(c0 k) - 1 = beta (kd)^2
    nxt = {}
    cm = float(np.mean(c0))
    for kd in (0.02, 0.05, 0.1, 0.2):
        s = freqs(kd * n)[-2:]
        nxt[f"kd={kd:g}"] = [float((x / (cm * kd) - 1) / kd ** 2) for x in s]
    rec["(w/(c k)-1)/(kd)^2 for the two waves"] = nxt
    lw[name] = rec; c_all.extend(c0)
c_all = np.array(c_all)
out["long_waves"] = lw
out["speed_mean"] = float(c_all.mean())
out["speed_squared_mean"] = float((c_all ** 2).mean())
out["speed_relative_spread_all_directions_both_waves"] = float((c_all.max() - c_all.min()) / c_all.mean())
out["max_abs_g_100_111"] = float(max(abs(lw["[100]"]["g=(w+-w-)/(w_mean k d) at kd=1e-3"]), abs(lw["[111]"]["g=(w+-w-)/(w_mean k d) at kd=1e-3"])))
out["max_abs_g_all_directions"] = float(max(abs(r["g=(w+-w-)/(w_mean k d) at kd=1e-3"]) for r in lw.values()))
out["max_along_k_fraction"] = float(max(max(r["along_k_fraction_of_fitted_vector"]) for r in lw.values()))
out["max_fit_residual"] = float(max(max(r["fit_residual_fraction"]) for r in lw.values()))

# ---- 3. the two waves along the axes at all wavelengths: are they exactly equal? ----
ax = {}
for name in ("[100]", "[111]", "[110]"):
    n = np.array(dirs[name], float); n /= np.linalg.norm(n)
    d = []
    for kd in np.linspace(0.05, 6.0, 120):
        s = freqs(kd * n)[-2:]
        d.append(abs(s[1] - s[0]) / np.mean(s))
    ax[name] = float(max(d))
out["max_relative_difference_of_the_two_waves_for_kd_up_to_6"] = ax

# ---- 4. a cost for the number itself: mu2 * sum a^2 ----
mu2 = 0.01
k = 0.3 * np.array([0.3, -0.5, 0.8])
M = C.d1(k).conj().T @ C.d1(k) + mu2 * np.eye(6)
out["with_a_cost_0.01_for_the_number_itself_squared_frequencies"] = [float(x) for x in np.sort(np.linalg.eigvalsh(M))]
out["same_wave_vector_without_it"] = [float(x) for x in freqs(k) ** 2]
print(json.dumps(out))
