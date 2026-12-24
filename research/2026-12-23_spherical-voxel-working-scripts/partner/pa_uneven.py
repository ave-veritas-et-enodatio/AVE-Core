"""Uneven voxels. A box of L x L x L places that repeats, with no boundary in it; every place gets a level of its own, 0.2 (xi - 1) v/a with xi drawn from exp(-xi), the same law for black and white places.
Grain of two waves: the spread of the eight levels and the signed weight, which is up on black and down on white. Grain of one wave: the signed weight along beta.
Usage: pa_uneven.py two <L> <draws> <seed> [unevenness] | one <L> <draws> <seed> [unevenness] | gather         Levels in v/a."""
import glob, json, math, os, re, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__)); ONE = np.eye(3, dtype=int); SIGMA = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]


def places(L): x = np.arange(L); return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)


def step(L, X, i): N = L ** 3; y = (X + ONE[i]) % L; return sp.csr_matrix((np.ones(N), (np.arange(N), (y[:, 0] * L + y[:, 1]) * L + y[:, 2])), (N, N))


def grain(kind, L):
    """The even medium with real numbers where possible, its waves at nought in the middle, and what is up and down for a weight."""
    X = places(L); N = L ** 3; T = [step(L, X, i) for i in range(3)]
    if kind == "two":
        assert L % 4 == 0; sign = [np.ones(N), (-1.) ** X[:, 0], (-1.) ** (X[:, 0] + X[:, 1])]; H = sum(sp.diags(s / 2) @ t for s, t in zip(sign, T)); H = (H + H.T).tocsr(); black = (-1.) ** X.sum(1)
        turn = (1j ** (-X.sum(1) % 4)); P = np.stack([((X % 2) == c).all(1) * turn for c in np.stack(np.meshgrid((0, 1), (0, 1), (0, 1), indexing="ij"), -1).reshape(-1, 3)], 1) * math.sqrt(8 / N)
        return H, P, sp.diags(black), 1
    A = [np.kron(SIGMA[0], s) for s in SIGMA]; B = np.kron(SIGMA[2], np.eye(2)); H = sum(sp.kron((t - t.T) / 2j, a) + sp.kron(sp.identity(N) - (t + t.T) / 2, B) for t, a in zip(T, A)).tocsr()
    return H, np.kron(np.ones((N, 1)) / math.sqrt(N), np.eye(4)), sp.kron(sp.identity(N), B).tocsr(), 4


def draws(kind, L, n, seed, w=.2):
    H, P, UD, parts = grain(kind, L); assert abs(H @ P).max() < 1e-12; g = np.random.default_rng(1000 * L + seed); rows = []; m = P.shape[1]
    for _ in range(n):
        V = np.repeat(w * (g.exponential(size=L ** 3) - 1), parts); K = (H + sp.diags(V)).tocsc()
        e, u = eigsh(K, m, sigma=V.mean() + 1.7e-5, which="LM", v0=g.normal(size=len(V)), ncv=40, tol=1e-12); O = P.conj().T @ u; a, s, b = np.linalg.svd(O); Q = a @ b; F = (Q * e) @ Q.conj().T; S = P.conj().T @ (UD @ P)
        rows.append([float(np.sqrt(((e - e.mean()) ** 2).mean())), float(np.trace(S @ F).real / m), float(s.min())])
    return {"kind": kind, "box": L, "unevenness": w, "rows (spread, signed weight, least overlap with the even medium's waves)": rows}


def gather():
    out = {}
    for kind in ("two", "one"):
        by = {}
        for f in glob.glob(os.path.join(HERE, "uneven_%s_*.json" % kind)):
            d = json.load(open(f)); by.setdefault((d["unevenness"], d["box"]), []).extend(d["rows (spread, signed weight, least overlap with the even medium's waves)"])
        out[kind] = {}
        for (w, L), r in sorted(by.items()):
            r = np.array(r); s = r[:, 1]; out[kind]["%g, %d" % (w, L)] = {"draws": len(r), "spread, root mean square": float(np.sqrt((r[:, 0] ** 2).mean())), "signed weight, mean": float(s.mean()), "its standard error": float(s.std(ddof=1) / math.sqrt(len(s))), "mean over unevenness squared": float(s.mean() / w ** 2), "mean over standard error": float(s.mean() / s.std(ddof=1) * math.sqrt(len(s))), "least overlap": float(r[:, 2].min())}
    b = {int(k.split(",")[1]): v["spread, root mean square"] for k, v in out["two"].items() if k.startswith("0.2,")}; x = np.log(sorted(b)); y = np.log([b[k] for k in sorted(b)]); out["power of the box in the spread"] = float(np.polyfit(x, y, 1)[0]); out["by head, 0.2 sqrt 7 L^-1.5 over the spread"] = {k: .2 * math.sqrt(7) * k ** -1.5 / b[k] for k in sorted(b)}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "gather": r = gather(); name = "uneven"
    else: r = draws(a[0], int(a[1]), int(a[2]), int(a[3]), *[float(x) for x in a[4:]]); name = "uneven_" + "_".join(a)
    json.dump(r, open(os.path.join(HERE, name + ".json"), "w"), indent=1); print(name, json.dumps(r)[:300 if a[0] != "gather" else 6000])
