"""Added after the lines Q46 to Q53 were worked: how many ports of one voxel have to lock before a level is caught, where that level sits, and how near the voxel it lives.
Usage: neutral_after.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <rest rate in hops> <folder of align_defs.py and neutral_tests.py>
Static responses of the endless net at fixed energies, by sums over its waves. Nothing is stepped in time or relaxed."""
import os, sys
_t = open(os.path.join(sys.argv[7], "neutral_tests.py")).read(); exec(compile(_t[:_t.index('if PART == "level":')], "neutral_definitions", "exec"), globals())
m = float(sys.argv[6]); n = {0.1: 32, 0.05: 48, 0.025: 64}.get(m, 64); V = ripple_for(m); lo, hi = edges_fast(V); mid, hw = (lo + hi) / 2, (hi - lo) / 2; xs = np.linspace(-0.95, 0.95, 39); Es = mid + xs * hw
VOX = (0, 1, 2, 3); S = {}
for a in VOX: S[a] = [(a, np.zeros(3), 0.0)] + [(int(net2.hB[i]), net2.hT[i], sg[i]) for i in range(len(sg)) if net2.hS[i] == a]
def greens(n):
    K = grid(n); K = K[K @ net2.A[0] < np.pi]; acc = {a: np.zeros((len(Es), 5, 5)) for a in VOX}
    for q in np.array_split(K, max(1, len(K) // 4000)):
        w, U = np.linalg.eigh(bigH(q, V)); d = 1 / (Es[None, :, None] - w[:, None, :])
        for a in VOX: B = np.stack([U[:, s, :] * np.exp(1j * q @ T)[:, None] for s, T, _ in S[a]], 1); acc[a] += np.einsum("kim,kem,kjm->eij", B, d, B.conj(), optimize=True).real
    return {a: acc[a] / len(K) for a in VOX}
def roots(f):
    out_ = []
    for i in range(len(xs) - 1):
        if f[i] * f[i + 1] < 0: out_.append(float(xs[i] - f[i] * (xs[i + 1] - xs[i]) / (f[i + 1] - f[i])))
    return out_
g = greens(n); gs = greens(n - 12); rows = []
for a in VOX:
    for k in (1, 2, 3, 4):
        for shut in itertools.combinations(range(1, 5), k):
            W = np.zeros((5, 5))
            for j in shut: W[0, j] = W[j, 0] = -S[a][j][2]
            f = np.array([np.linalg.det(np.eye(5) - W @ g[a][e]) for e in range(len(Es))]); f2 = np.array([np.linalg.det(np.eye(5) - W @ gs[a][e]) for e in range(len(Es))]); rows.append(dict(voxel=a, ripple=float(RIP[a]), ports_shut=k, level_at=roots(f), level_on_smaller_grid=roots(f2), least_size_of_the_test_number=float(np.abs(f).min())))
summ = {}
for k in (1, 2, 3, 4): r = [x for x in rows if x["ports_shut"] == k]; summ[k] = dict(cases=len(r), with_a_level_inside=sum(len(x["level_at"]) > 0 for x in r), places=sorted(set(round(y, 3) for x in r for y in x["level_at"])), least_test_number=min(x["least_size_of_the_test_number"] for x in r))
near_ = []
for a in VOX:
    x = [r for r in rows if r["voxel"] == a and r["ports_shut"] == 4][0]["level_at"]
    if x: i = int(np.argmin(abs(xs - x[0]))); dg = (g[a][i + 1][0, 0] - g[a][i - 1][0, 0]) / (Es[i + 1] - Es[i - 1]); near_.append(dict(voxel=a, at=x[0], share_on_the_four_neighbours=float((g[a][i][0, 1:] ** 2).sum() / -dg)))
res.update(rest_rate=m, by_ports_shut=summ, level_of_a_lone_voxel=near_, sizes=[n, n - 12]); log(json.dumps(res)); json.dump(res, open(OUTFILE, "w"), indent=1, default=float)
