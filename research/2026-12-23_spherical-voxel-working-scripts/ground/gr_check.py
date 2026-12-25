"""Second ways for the figures of this folder. Usage: gr_check.py circuit | run | first
  circuit  Q738 again: the bonds as springs of chance strength between the sixteen terminals, and the waves of the five voltages that no spring holds
  run      Q740 by the closed formula, Q741 from the charges' own matrices and from a sum over waves
  first    Q743 again: every bond that sixteen states on one grain can have, 496 in all, and the four forces as one table on them"""
import collections, itertools, json, math, sys
import numpy as np


def circuit():
    import gr_circuit as gc
    rng = np.random.default_rng(738); T = gc.TERMINALS; row = {t: np.array([float(x) for x in gc.row(t)]) for t in T}; basis = np.zeros((6, 5)); basis[:3, :3] = np.eye(3); basis[3, :3] = -1; basis[4, 3] = basis[5, 4] = 1; stiff = lambda s, l, r: basis.T @ np.diag([s] * 4 + [l, r]) @ basis          # what a voltage stores, with a strength of its own for strands, left and right labels
    want = np.sort(np.array([2 / 3] * 6 + [-1 / 3] * 6 + [0] * 2 + [-1] * 2)); good = 0; same = True
    for g, (a, b) in itertools.product(T, itertools.combinations(T, 2)):
        seen = []
        for _ in range(2):
            C = stiff(*np.exp(rng.normal(size=3))); K = sum(math.exp(rng.normal()) * np.outer(v @ basis, v @ basis) for v in (row[g], row[a] - row[b])); L = np.linalg.cholesky(np.linalg.inv(C)); e, u = np.linalg.eigh(L.T @ K @ L); free = L @ u[:, e < 1e-10]                   # waves without weight, as voltages
            q = np.array([row[t] @ basis for t in T]) @ free; strands = [P for P in itertools.combinations(range(4), 3) if all(np.linalg.matrix_rank(np.column_stack([free, np.linalg.lstsq(basis, np.eye(6)[P[0]] - np.eye(6)[p], rcond=None)[0]]), 1e-8) == free.shape[1] for p in P[1:])]; ok = False
            if free.shape[1] == 3 and len(strands) == 1:
                P = strands[0]; d = np.array([np.linalg.lstsq(basis, np.eye(6)[P[0]] - np.eye(6)[p], rcond=None)[0] for p in P[1:]]); w = np.linalg.svd(d @ C @ free)[2][-1]; x = q @ w; x = x / abs(x).max()          # the free wave that stores nothing together with the two between the phases
                ok = any(abs(np.sort(s * x) - want).max() < 1e-8 for s in (1, -1))
            seen.append(ok)
        same &= seen[0] == seen[1]; good += seen[0]
    out = {"circuits with the measured charges": good, "the same for another draw of all strengths": bool(same)}; json.dump(out, open("check_circuit.json", "w"), indent=1); print(out)


def run():
    r = json.load(open("run.json")); r0, y0 = r["Q740"]["start: distance, m, and one over the strands' strength"]; N, n = 4, 6; b0, b1 = (11 * N - 2 * n) / 3, 34 * N * N / 3 - 10 * N * n / 3 - (N * N - 1) / N * n; c = b1 / (4 * math.pi * b0)
    x = 2 * math.pi / b0 * (y0 - 1 - c * math.log((y0 + c) / (1 + c))); out = {"Q740 by the closed formula, m": r0 * math.exp(x), "as run": r["Q740"]["no ground, takes hold at, m"]}
    m = 96; k = 2 * math.pi * (np.arange(m) + .5) / m; s = 2 - 2 * np.cos(k); total = lambda s: float((1 / (s[:, None, None] + s[None, :, None] + s[None, None, :])).mean()); a = total(s); k2 = 2 * math.pi * (np.arange(m // 2) + .5) / (m // 2); b = total(2 - 2 * np.cos(k2)); near = 2 * a - b          # the miss falls as one over the number of points
    S = []
    for i, j in itertools.combinations(range(4), 2): A = np.zeros((4, 4), complex); A[i, j] = A[j, i] = .5; B = np.zeros((4, 4), complex); B[i, j], B[j, i] = -.5j, .5j; S += [A, B]
    S += [np.diag([1.] * q + [-q] + [0] * (3 - q)) / math.sqrt(2 * q * (q + 1)) for q in (1, 2, 3)]; L = [np.array([[0, .5], [.5, 0]]), np.array([[0, -.5j], [.5j, 0]]), np.diag([.5, -.5])]; two = lambda G: sum(np.kron(g, g) for g in G); mixed = lambda G: -sum(np.kron(g, g.conj()) for g in G)          # two ends, and an end with a mirrored end
    lev = lambda M: sorted(set(np.linalg.eigvalsh(M).round(9))); out["charges multiplied: strands (odd, even), labels (odd, even), an end with a mirrored end"] = [lev(two(S)), lev(two(L)), lev(mixed(S))[0]]; meet = json.load(open("../cable/strengths.json"))["Q725"]["and at the second"]; gs, gl = 4 * math.pi / meet[2] * near, 4 * math.pi / meet[1] * near
    out["voltage on its own grain, from waves"] = near; out["Q741 again"] = {"two like ends on the neutral": gs * lev(two(S))[1] + gl * lev(two(L))[1], "two unlike ends": gs * lev(two(S))[0] + gl * lev(two(L))[0], "an end with a mirrored end of the other hand": gs * lev(mixed(S))[0]}; json.dump(out, open("check_run.json", "w"), indent=1); print(json.dumps(out, indent=1))


def first():
    from gr_first import ways
    T = json.load(open("first_table.json"))["strength of an order for a unit of each force"]; names, M = list(T), np.array(list(T.values())); size = np.array([30, 6, 30, 54, 1, 3, 3, 9, 15, 45, 45, 135]) * np.array([2] * 4 + [1] * 8); W = ways(); rng = np.random.default_rng(1743); miss = 0; firsts = collections.Counter()          # a pair counts twice: it has a phase
    H = [np.zeros((16, 16), complex) for _ in range(256)]; n = 0
    for i in range(16):
        H[n][i, i] = 1; n += 1
        for j in range(i): H[n][i, j] = H[n][j, i] = 2 ** -.5; H[n + 1][i, j], H[n + 1][j, i] = 1j * 2 ** -.5, -1j * 2 ** -.5; n += 2
    H = np.array(H); K = np.array([(np.outer(np.eye(16)[i], np.eye(16)[j]) - np.outer(np.eye(16)[j], np.eye(16)[i])) * f / 2 ** .5 for i, j in itertools.combinations(range(16), 2) for f in (1, 1j)])
    for _ in range(40):
        g = rng.normal(size=4); V = 2 * np.tensordot(g, W, 1); load = np.einsum("mca,abcd,ndb->mn", H, V, H, optimize=True).real; pair = np.einsum("mab,abcd,ncd->mn", K.conj(), V, K, optimize=True).real / 2; e = np.concatenate([np.linalg.eigvalsh(load), np.linalg.eigvalsh(pair)]); due = np.concatenate([np.repeat(M[4:] @ g, size[4:]), np.repeat(M[:4] @ g, size[:4])])
        miss = max(miss, abs(np.sort(e[:256]) - np.sort(due[:256])).max(), abs(np.sort(e[256:]) - np.sort(due[256:])).max()); firsts[names[int((M @ g).argmin())]] += 1; assert e[256:].min() >= e[:256].min() - 1e-9 or names[int((M @ g).argmin())].startswith("pairs: unlike strands, unlike")
    share = np.array([1, 1, 3, 3]) / 8; i = [names.index("loads: " + x) for x in ("strands alike, labels alike, spin 0", "strands alike, labels differ, spin 0", "strands differ, labels alike, spin 0", "strands differ, labels differ, spin 0")]
    out = {"bonds": 496, "largest miss between the two reckonings": float(miss), "like pairs as an average of the four loads without a direction, with the shares 1/8, 1/8, 3/8, 3/8": (share @ M[i]).tolist(), "media tried here": 40, "first": dict(firsts)}; json.dump(out, open("check_first.json", "w"), indent=1); print(json.dumps(out, indent=1))


if __name__ == "__main__": {"circuit": circuit, "run": run, "first": first}[sys.argv[1]]()
