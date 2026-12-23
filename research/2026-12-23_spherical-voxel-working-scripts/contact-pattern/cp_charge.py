"""Charge count, static part. Units d = kappa = rho = 1.
Least energy of two counts on the sphere net (reading R) from the 4 by 4 matrix
(zero-mark shifts -> contacts)^dagger (same), summed over N^3 wave vectors; the same matrix for
the net of cells (reading S). Static linear algebra and sums only."""
import json, sys
import numpy as np
from cp_bloch import Cell, PRIM, PINV, A_CUBE
C = Cell(); B = 2 * np.pi * PINV.T
out = {}
VCELL = abs(np.linalg.det(PRIM))
out["volume_of_repeating_cell"] = float(VCELL)

# reading S uses cells x rings; its 4x4 matrix has the same eigenvalues as the sphere net's
rng = np.random.default_rng(3)
w = 0.0
for _ in range(300):
    k = rng.uniform(0, 1, 3) @ B
    e0 = np.sort(np.linalg.eigvalsh(C.d0(k).conj().T @ C.d0(k)))
    e2 = np.sort(np.linalg.eigvalsh(C.d2(k) @ C.d2(k).conj().T))
    w = max(w, np.abs(e0 - e2).max())
out["sphere_net_vs_cell_net_matrix_eigenvalues_max_diff"] = float(w)

# long-wave stiffness of the sphere net
sig = {}
for name, v in (("[100]", [1, 0, 0]), ("[110]", [1, 1, 0]), ("[111]", [1, 1, 1]), ("[321]", [3, 2, 1])):
    n = np.array(v, float); n /= np.linalg.norm(n)
    kd = 1e-3
    lam = np.sort(np.linalg.eigvalsh(C.d0(kd * n).conj().T @ C.d0(kd * n)))[0]
    sig[name] = float(4 * lam / kd ** 2 / VCELL)
out["sigma_by_direction"] = sig
sigma = np.mean(list(sig.values()))
out["sigma"] = float(sigma)
out["1/(4 pi sigma)"] = float(1 / (4 * np.pi * sigma))

def greens(N, Rs):
    """G[alpha][R] = potential at sphere (alpha, R) from a unit count on sphere (alpha, 0), N^3 grid"""
    idx = np.arange(N) / N
    res = np.zeros((4, len(Rs)))
    Tedge = np.array([np.array(T) @ PRIM for (a, b, T) in C.edges])
    for i in range(N):                      # slab by slab to keep memory small
        n2, n3 = np.meshgrid(idx, idx, indexing="ij")
        frac = np.stack([np.full_like(n2, idx[i]), n2, n3], axis=-1).reshape(-1, 3)
        k = frac @ B
        Lm = np.zeros((len(k), 4, 4), complex)
        for e, (a, b, T) in enumerate(C.edges):
            ph = np.exp(1j * (k @ Tedge[e]))
            Lm[:, a, a] += 1; Lm[:, b, b] += 1
            Lm[:, a, b] -= ph; Lm[:, b, a] -= ph.conj()
        if i == 0:
            Lm[0] = np.eye(4)               # k = 0 is left out below
        Gk = np.linalg.inv(Lm)
        if i == 0:
            Gk[0] = 0.0
        for j, R in enumerate(Rs):
            ph = np.exp(1j * (k @ R))
            for a in range(4):
                res[a, j] += (ph * Gk[:, a, a]).sum().real
    return res / N ** 3

a1, a2, a3 = PRIM
sep = []
for n in range(1, 7): sep.append(("[100]", n * (a2 + a3)))
for n in range(1, 5): sep.append(("[110]", n * (a1 + a2 + 2 * a3)))
for n in range(1, 8): sep.append(("[111]", n * (a1 + a2 + a3)))
sep.append(("zero", np.zeros(3)))
Rs = [s[1] for s in sep]
N1, N2 = int(sys.argv[1]), int(sys.argv[2])
G1 = greens(N1, Rs); G2 = greens(N2, Rs)
Ginf = (N2 * G2 - N1 * G1) / (N2 - N1)
# extra: remove the known next term of a periodic block, R^2/(6 sigma V), before extrapolating
rr = np.array([np.dot(R, R) for R in Rs])
H1 = G1 - rr / (6 * sigma * VCELL * N1 ** 3); H2 = G2 - rr / (6 * sigma * VCELL * N2 ** 3)
Ginf2 = (N2 * H2 - N1 * H1) / (N2 - N1)
rows = []
for j, (name, R) in enumerate(sep):
    r = float(np.linalg.norm(R))
    g = Ginf[:, j]
    rows.append({"direction": name, "R": r, "G_by_sublattice": [float(x) for x in g],
                 "R*G": [float(r * x) for x in g], "R*G*4*pi*sigma": [float(r * x * 4 * np.pi * sigma) for x in g],
                 "extra: R*G*4*pi*sigma with the block term removed": [float(r * x * 4 * np.pi * sigma) for x in Ginf2[:, j]],
                 f"G_N{N1}": float(G1[0, j]), f"G_N{N2}": float(G2[0, j])})
out["pairs"] = rows
far = [x for row in rows if row["R"] >= 8 for x in row["R*G*4*pi*sigma"]]
out["R*G*4*pi*sigma for R>=8: min, max"] = [float(min(far)), float(max(far))]
out["R*G for R>=8: min, max, spread/mean"] = [float(min(far) / (4 * np.pi * sigma)), float(max(far) / (4 * np.pi * sigma)), float((max(far) - min(far)) / np.mean(far))]
far2 = [x for row in rows if row["R"] >= 8 for x in row["extra: R*G*4*pi*sigma with the block term removed"]]
out["extra: with the block term removed, R*G*4*pi*sigma for R>=8: min, max"] = [float(min(far2)), float(max(far2))]
print(json.dumps(out))
