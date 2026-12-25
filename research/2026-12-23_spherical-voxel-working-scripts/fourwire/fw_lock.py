"""When do marks lock the strands? Each voxel's turn sits in the mean pull of its neighbors; what keeps it in motion is the cost of an uneven load (Q735, Q736).
The even state gives way by itself at a certain pull. The locked state can be the lower one a little before that, by a jump. Both are found here for N strands.
"odd": one strand differs on all contacts, D = 1 - N |odd><odd|. "own": on contact p the strand p differs, D_p = N |p><p| - 1. Cost in units of a carrier's load on one voxel. The state is a power series in u, which says how far a turn is lined up.
Usage: fw_lock.py draw <strands> odd|own <seed> <draws> | solve"""
import glob, json, sys
import numpy as np

ORDER = 9


def draw(N, which, seed, draws):
    """Overlaps, cost of motion and the pull's matrix in powers of u, from turns drawn at random, none preferred."""
    rng = np.random.default_rng(seed); S, K, W = (np.zeros((ORDER, ORDER)) for _ in range(3)); n = np.arange(ORDER); c = np.ones(N) if which == "own" else np.eye(N)[-1]
    for _ in range(draws // 50000):
        q, r = np.linalg.qr(rng.normal(size=(50000, N, N)) + 1j * rng.normal(size=(50000, N, N))); d = np.einsum("nii->ni", r); V = q * (d / abs(d))[:, None, :]; d = np.einsum("npp->np", V); u = ((abs(d) ** 2 - 1 / N) * c).sum(1); Y = V * d.conj()[:, None, :] * c; H = (Y - Y.conj().transpose(0, 2, 1)) / 2j
        slope = 2 * (np.einsum("nab,nba->n", H, H).real - np.einsum("naa->n", H).real ** 2 / N); p = u[:, None] ** n; dp = np.zeros_like(p); dp[:, 1:] = n[1:] * p[:, :-1]; S += p.T @ p; K += (dp * slope[:, None]).T @ dp / N; W += (p * u[:, None]).T @ p
    json.dump({"draws": draws, "S": S.tolist(), "K": K.tolist(), "W": W.tolist()}, open("lock_%d_%s_%d.json" % (N, which, seed), "w"))


def known(N):
    """One odd strand, from the known levels n (n + N - 1) / N on its share x."""
    g, w = np.polynomial.legendre.leggauss(80); x, w = (g + 1) / 2, w * (1 - (g + 1) / 2) ** (N - 2) * (N - 1) / 2; Q, _ = np.linalg.qr(np.vander(2 * x - 1, 24, increasing=True) * np.sqrt(w)[:, None]); return np.eye(24), np.diag([n * (n + N - 1) / N for n in range(24)]), Q.T @ (Q * (x - 1 / N)[:, None])


def give_way(S, K, W, N, times):
    """The pull at which the even state gives way by itself, the pull at which the locked state is as low, and how far it is lined up there."""
    e, v = np.linalg.eigh(S); T = v / np.sqrt(e); K, W = T.T @ K @ T, T.T @ W @ T; ground = lambda f: np.linalg.eigvalsh(K - f * W)[0]; h = 1e-3; zero = ground(0); soft = times / (-(ground(h) + ground(-h) - 2 * zero) / h ** 2); ms = np.linspace(.02, 1 - 1 / N, 150); state = lambda k: [ground(k * m) - zero + k * times * m * m / 2 for m in ms]; a, b = soft * .3, soft * 1.05
    for _ in range(30): c = (a + b) / 2; a, b = (a, c) if min(state(c)) < 0 else (c, b)
    return {"gives way by itself": float(soft), "locked state as low": float(b), "ratio of the marks": float((b / soft) ** .5), "lined up there, of what is possible": float(ms[int(np.argmin(state(b)))] / (1 - 1 / N))}


if __name__ == "__main__":
    if sys.argv[1] == "draw": draw(int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]))
    else:
        out = {}
        for N, which in ((3, "own"), (4, "odd"), (4, "own")):
            runs = [json.load(open(f)) for f in sorted(glob.glob("lock_%d_%s_*.json" % (N, which)))]; tot = lambda rs, o: [sum(np.array(r[k])[:o, :o] for r in rs) / sum(r["S"][0][0] for r in rs) for k in "SKW"]
            out["%d strands, %s" % (N, which)] = {"draws": sum(r["draws"] for r in runs), **{"powers up to %d" % (o - 1): give_way(*tot(runs, o), N, N if which == "own" else 1) for o in (3, 5, 6, 7, 8)}, "half the draws each, powers up to 5": [give_way(*tot(runs[i::2], 6), N, N if which == "own" else 1)["ratio of the marks"] for i in (0, 1) if len(runs) > 1]}
        for N in (3, 4): out["%d strands, odd, from the known levels" % N] = {"by hand": N ** 2 * (N + 1) / (2 * (N - 1)), **give_way(*known(N), N, 1)}
        json.dump(out, open("lock.json", "w"), indent=1); print(json.dumps(out, indent=1))
