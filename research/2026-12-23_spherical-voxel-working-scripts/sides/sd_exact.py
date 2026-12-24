"""Light's two waves on the exact balanced four-port film (closed form, no covering), with the film of the folder `recheck`, written by another thread.
Usage: sd_exact.py <points a side> <cap of the currents' waves> <softness> <direction: edge, face or long> <wave number times R> ...  Writes exact_<arguments>.json here."""
import json, os, sys
import numpy as np, scipy.linalg as la

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "recheck"))
from rc_surface import film
from rc_waves import DIR, axes, lattice


def run(n, cap, soft, way, *kr):
    X, N, w, A, _ = film(n); V = abs(np.linalg.det(A)); G, B = lattice(A, cap); d = np.array(DIR[way]) @ axes(A); d = d / np.linalg.norm(d); s = np.sqrt(w); P = np.eye(3)[None] - N[:, :, None] * N[:, None, :]; big, _ = lattice(A, 3.4 * soft); out = {"points": len(X), "waves of the currents": len(G), "waves summed": len(big), "direction": way, "rows": []}
    for q in kr:
        k = q * d; ph = np.exp(1j * X @ (G + k).T) * s[:, None]; F = np.concatenate([P[:, :, j, None] * ph[:, None, :] for j in range(3)], 2).reshape(3 * len(X), -1); S = np.einsum("pij,pg,gj->pig", P, ph, G + k).reshape(3 * len(X), -1)
        e, u = la.eigh(S.conj().T @ S); g = S @ (u[:, e > 1e-8 * e[-1]] / np.sqrt(e[e > 1e-8 * e[-1]])); F = F - g @ (g.conj().T @ F)                # no charge piles up
        e, u = la.eigh(F.conj().T @ F); j = e > 1e-7 * e[-1]; J = (F @ (u[:, j] / np.sqrt(e[j]))).reshape(len(X), 3, -1); M = np.eye(J.shape[2]) / (soft * np.sqrt(np.pi)) + 0j; W = (J * s[:, None, None]).transpose(1, 0, 2)
        for z in np.array_split(big + k, max(1, len(big) // 400)):
            f = np.exp(-1j * z @ X.T); q2 = (z ** 2).sum(1); g_ = np.sqrt(np.exp(-q2 / soft ** 2) / q2 / V)[:, None]; h = np.concatenate([(f @ W[i]) * g_ for i in range(3)]); M += h.conj().T @ h
        t = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(M), 1e-14, None)))[:2]; out["rows"].append({"wave number times R": q, "rates": t.tolist(), "parting": float((t[1] - t[0]) / t.mean()), "over the square of wave number times R": float((t[1] - t[0]) / t.mean() / q ** 2)})
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = run(int(a[0]), float(a[1]), float(a[2]), a[3], *[float(x) for x in a[4:]]); json.dump(r, open(os.path.join(HERE, "exact_" + "_".join(a) + ".json"), "w"), indent=1); print(json.dumps(r))
