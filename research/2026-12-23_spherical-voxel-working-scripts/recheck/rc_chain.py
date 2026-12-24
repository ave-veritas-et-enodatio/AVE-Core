"""The chain of hopping charges, second method: the exact whole-number equations for closed rings of L sites, half a charge a site, carried on to an endless
chain. Charge speed: step the outermost whole number by one. Sum of the two speeds: how the lowest energy of a ring nears its endless value."""
import sys, json, numpy as np
at = np.arctan
def ring(L, u, I, J, k=None, v=None):
    N, M = len(I), len(J); k = 2 * np.pi * I / L if k is None else k.copy(); v = np.sin(k[-1]) * 1.2 * np.sin(np.pi * J / (M + 1)) if v is None else v.copy()
    for it in range(200):
        a = np.sin(k)[:, None] - v[None]; b = v[:, None] - v[None]; f = np.concatenate([L * k - 2 * np.pi * I + 2 * at(a / u).sum(1), 2 * at(-a / u).sum(0) - 2 * np.pi * J - 2 * at(b / (2 * u)).sum(1)]); K = 2 * u / (u * u + a * a); B = 4 * u / (4 * u * u + b * b)
        D = np.zeros((N + M, N + M)); D[:N, :N] = np.diag(L + np.cos(k) * K.sum(1)); D[:N, N:] = -K; D[N:, :N] = -(K * np.cos(k)[:, None]).T; D[N:, N:] = np.diag(K.sum(0) - B.sum(1)) + B; s = np.linalg.solve(D, f); m = min(1, .3 / np.abs(s).max()); k -= m * s[:N]; v -= m * s[N:]
        if np.abs(s).max() < 1e-13: break
    assert np.abs(s).max() < 1e-10, (L, u); return k, v, float(-2 * np.cos(k).sum())
out = {}
for U in (1.0, 4.0, 8.0, 20.0):
    u = U / 4; row = []
    for M in (25, 35, 49, 69, 99, 139):
        L, N = 4 * M, 2 * M; I = np.arange(N) - (N - 1) / 2; J = np.arange(M) - (M - 1) / 2; k, v, E = ring(L, u, I, J); I2 = I.copy(); I2[-1] += 1; E2 = ring(L, u, I2, J, k, v)[2]
        J1 = np.arange(M - 1) - (M - 2) / 2; I1 = I + .5; k1, v1, E3 = ring(L, u, I1, J1); J2 = J1.copy(); J2[-1] += 1; E4 = ring(L, u, I1, J2, k1, v1)[2]                # one spin turned over: two gaps among the whole numbers; one gap moved by one
        row.append((L, E, (E2 - E) * L / (2 * np.pi), (E4 - E3) * L / (2 * np.pi)))
    r = np.array(row); x = 1 / r[:, 0]; c = np.polyfit(x, r[:, 2], 3)[-1]; e = np.linalg.lstsq(np.stack([np.ones(len(x)), x ** 2, x ** 4], 1), r[:, 1] * x, rcond=None)[0]; tot = -6 / np.pi * e[1]; pair = [-6 / np.pi * (r[i + 1, 1] * x[i + 1] - r[i, 1] * x[i]) / (x[i + 1] ** 2 - x[i] ** 2) for i in range(len(x) - 1)]
    out[U] = dict(rows=row, charge=float(c), both=float(tot), both_pairs=pair, spin=float(tot - c), spin_other=r[:, 3].tolist(), ratio=float(c / (tot - c)), ratio_last_pair=float(c / (pair[-1] - c))); print(U, {a: np.round(b, 5).tolist() for a, b in out[U].items() if a != "rows"}, flush=True)
json.dump(out, open(sys.argv[1], "w"), indent=1)
