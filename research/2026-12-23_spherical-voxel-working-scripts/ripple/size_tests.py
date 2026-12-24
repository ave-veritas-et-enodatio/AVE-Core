"""Fixed lines Q92 and Q93: the filled sea's energy against the rest rate, past the square term, for the ripple of the contacts.
Usage: size_tests.py <folder holding cp_bloch.py> <hands_tests.py> <link_tests.py> <linkage_tests.py> <out json> <list m:direction,...> <folder of align_defs.py and neutral_tests.py>
The ripple has one part for each of a voxel's four ports: along port j the contacts are 1 + m n_j and 1 - m n_j by turns, n a unit arrow with four parts. Direction: a, b (one port), d (all four alike), e (d with one sign turned), g (a slanted arrow), G (the slanted one reversed)."""
import os, sys, json, itertools, numpy as np
OUTK = sys.argv[5]; JOBS = sys.argv[6]; _s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ripple_tests.py")).read(); sys.argv[6] = "4"; exec(compile(_s[:_s.index("best = {k: []")], "ripple_definitions", "exec"), globals())
pos = net2.B; full = np.array([half[j] * 2 + pos[ends[j, 1]] - pos[ends[j, 0]] for j in range(nb)]); full = full * np.where(ends[:, 0] % 2 == 0, 1, -1)[:, None]; lab = [tuple(int(x) for x in np.sign(f)) for f in full]; dirs = sorted(set(lab)); assert len(dirs) == 4
P = answer(np.zeros(3)); x, y = np.linalg.eigh(P[n0:, n0:]); top = y[:, -4:]; X = np.zeros((4, nb))
for i, d_ in enumerate(dirs):
    js = [j for j in range(nb) if lab[j] == d_]; u, t, _ = np.linalg.svd(top[js]); assert t[1] < 1e-6 * t[0] or t[1] < 0.35 * t[0]; p = u[:, 0] * np.exp(-1j * np.angle(u[0, 0])); X[i, js] = np.sign(p.real)
M4 = [U.conj().T @ pattern(K, np.concatenate([np.zeros(n0), X[i]])) @ U for i in range(4)]; anti = max(abs(a @ b + b @ a - 2 * (i == j) * np.eye(8)).max() for i, a in enumerate(M4) for j, b in enumerate(M4)); anti_v = max(abs(a @ b + b @ a).max() for a in M4 for b in v)
ev, od = np.arange(0, n0, 2), np.arange(1, n0, 2); sel = [i for i in range(len(rows)) if rows[i] % 2 == 0]; assert all(cols[i] % 2 == 1 for i in sel)
def sea(xb, N, chunk=60000):
    """Energy of the filled sea per voxel (one label), and the rest rate."""
    f = (np.arange(N) + .5) / N; am = amps[sel] * (1 + xb[of[sel]]); s = 0.0; fz = np.array(list(itertools.product(f, f)))
    for a in f[: N // 2]:
        for c in range(0, len(fz), chunk):
            g = fz[c:c + chunk]; ks = np.column_stack([np.full(len(g), a), g]) @ net2.G; ph = np.exp(1j * ks @ disp[sel].T) * am; T = np.zeros((len(ks), 8, 8), complex)
            for i, q in enumerate(sel): T[:, rows[q] // 2, cols[q] // 2] += ph[:, i]
            w = np.linalg.eigvalsh(T @ T.conj().transpose(0, 2, 1)); s -= np.sqrt(w[:, 4:]).sum()
    e = np.linalg.eigvalsh(Md(K) + pattern(K, np.concatenate([np.zeros(n0), xb]))); return s / (N ** 3 / 2) / n0, float(e[4] - e[3]) / 2, float(e[4] + e[3]) / 2
D = dict(a=(1, 0, 0, 0), b=(0, 1, 0, 0), d=(1, 1, 1, 1), e=(1, 1, 1, -1), g=(.3, -.5, .7, .4), G=(-.3, .5, -.7, -.4), z=(0, 0, 0, 0))
out = dict(directions=dirs, four_parts_square_to_one_and_anticommute=float(anti), with_the_three_ways_of_moving=float(anti_v), jobs=[])
for job in JOBS.split(","):
    m, d_, N = job.split(":"); m = float(m); n = np.array(D[d_], float); n = n / max(np.linalg.norm(n), 1e-300); E, gap, mid = sea(m * n @ X, int(N)); out["jobs"].append(dict(m=m, direction=d_, side=int(N), energy=E, rest_rate=gap, middle=mid)); print(out["jobs"][-1], flush=True); json.dump(out, open(OUTK, "w"), indent=1, default=float)
