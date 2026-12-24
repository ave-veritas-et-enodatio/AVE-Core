"""Describe the three copy-splitting rest-rate parts on simple cubic (half a turn through every square)
as patterns of hops, and test rank-one (one copy linkless) constructions."""
import itertools
import numpy as np
from a_sc_staggered import (sites, idx, E, eta, sign_of_step, bloch_from_hops, base_hops, k0, G, eps,
                            rest_part, copy_rates, time_reverse, coords, HB)
np.set_printoptions(precision=4, suppress=True, linewidth=200)
odd_comm = np.load("sc_odd_comm.npy")
# build imaginary face-diagonal hop patterns plane by plane, and project on rest-rate space
planes = ((0, 1), (1, 2), (0, 2))
for (i, j) in planes:
    # all imaginary hops across the diagonals in plane (i,j): 8 sites x 2 diagonals
    mats = []
    labels = []
    for a in sites:
        for sj in (1, -1):
            d = E[i] + sj * E[j]
            mats.append(bloch_from_hops([(tuple(a), d, 1j)], k0))
            labels.append((tuple(a), sj))
    R = [rest_part(M) for M in mats]
    C = np.array([coords(M) for M in R])
    s = np.linalg.svd(C, compute_uv=False)
    print(f"plane {i}{j}: rest-rate parts reachable: {int(np.sum(s > 1e-9))}")
    # the combination: least-squares coefficients giving a clean rest-rate matrix S with S^2 = 1
    # find coefficient vector c (16) s.t. sum c_n mats_n is purely rest-rate: maximise rest fraction
    A = np.array([coords(M) for M in mats])      # 16 x 64
    P = np.array([coords(M) for M in R])         # rest parts
    # generalized: maximise |P^T c|^2 / |A^T c|^2
    AtA = A @ A.T
    PtP = P @ P.T
    w, V = np.linalg.eigh(AtA)
    keep = w > 1e-9
    W = V[:, keep] / np.sqrt(w[keep])
    w2, V2 = np.linalg.eigh(W.T @ PtP @ W)
    c = W @ V2[:, -1]
    S = sum(cn * M for cn, M in zip(c, mats))
    S = S / np.sqrt(np.real(np.trace(S @ S)) / 8)
    c = c / np.sqrt(np.real(np.trace((sum(cn * M for cn, M in zip(c, mats))) @ (sum(cn * M for cn, M in zip(c, mats))))) / 8)
    print("  clean fraction:", round(w2[-1], 6), " S^2 = 1:", np.abs(S @ S - np.eye(8)).max() < 1e-9,
          " commutes with two-colour level:", np.abs(S @ eps - eps @ S).max() < 1e-9,
          " anticommutes with slopes:", max(np.abs(S @ g + g @ S).max() for g in G) < 1e-9)
    print("  rest rates of level + S:", np.unique(np.round(copy_rates(eps + S), 6)), " of level + 0.5 S:", np.unique(np.round(copy_rates(eps + 0.5 * S), 6)))
    # minimal-norm coefficients reproducing S (the map is many-to-one): least squares
    cmin, *_ = np.linalg.lstsq(A.T, coords(S), rcond=None)
    for lab, cn in zip(labels, cmin):
        print(f"    from sphere {lab[0]} across diagonal e{i}{'+' if lab[1]>0 else '-'}e{j}: imaginary hop {cn:+.4f}")
    # single-diagonal-family version: use only sj=+1 hops
    for fam_sj in (1, -1):
        sel = [n for n, lab in enumerate(labels) if lab[1] == fam_sj]
        c1, res, rk, sv = np.linalg.lstsq(A[sel].T, coords(S), rcond=None)
        S1 = sum(cn * mats[n] for cn, n in zip(c1, sel))
        print(f"  one diagonal family ({'+' if fam_sj>0 else '-'}): reproduces S: {np.abs(S1 - S).max() < 1e-9}; hop sizes {np.round(np.abs(c1), 4)}")
