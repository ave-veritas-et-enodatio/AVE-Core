"""Spin one-half and exclusion as black boxes: tests of the six lines. Lengths in contact lengths, speeds in units of a plain line's own.
Usage: spin_tests.py turn | parts | light | swap | sea | speeds | zero"""
import sys, json, itertools, numpy as np
from store_net import E4, SG, G, hops, matrix
DIRS = [[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3], [3, -1, 2]]
def spin(j):
    m = np.arange(j, -j - 1, -1); up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)])
def expm(H, t): e, U = np.linalg.eigh(H); return (U * np.exp(-1j * t * e)) @ U.conj().T
def rot(ax, an): ax = np.array(ax, float) / np.linalg.norm(ax); K = np.cross(np.eye(3), ax); return np.eye(3) * np.cos(an) + (1 - np.cos(an)) * np.outer(ax, ax) - np.sin(an) * K
def turned(j, ax, an): ax = np.array(ax, float) / np.linalg.norm(ax); R = rot(ax, an); perm = np.array([[float(np.allclose(R @ E4[q], E4[p])) for q in range(4)] for p in range(4)]); return np.kron(perm, expm(np.tensordot(ax, spin(j), 1), an))
def ports(j, m):
    """The waves with turning m about each contact's own axis, inside a carrier of size j: one column for each port."""
    d = int(2 * j + 1); W = np.zeros((4 * d, 4), complex)
    for p in range(4): e, U = np.linalg.eigh(np.tensordot(E4[p], spin(j), 1)); W[p * d:p * d + d, p] = U[:, np.argmin(abs(e - m))]
    return W
def turn():
    out = {}
    for nm, j, m in (("none", 0, 0), ("one unit", 1, 1), ("half a unit", .5, .5), ("half a unit, other way", .5, -.5), ("one and a half", 1.5, 1.5)):
        W = ports(j, m); third = [np.linalg.matrix_power(turned(j, E4[p], 2 * np.pi / 3), 3) for p in range(4)]; one = [complex(W[:, p].conj() @ third[p] @ W[:, p]) for p in range(4)]; full = [np.linalg.matrix_power(turned(j, ax, np.pi), 2) for ax in np.eye(3)]; sg = one[0].real
        assert all(abs(x - sg) < 1e-9 for x in one) and all(np.allclose(W.conj().T @ f @ W, sg * np.eye(4)) for f in full) and all(np.allclose(f @ W, sg * W) for f in full); out[nm] = round(sg)
    return out
def modes(W, j):
    """The sets of modes that the voxel's twelve turns keep apart, from an average over the turns of a random rule."""
    rng = np.random.default_rng(1); H = rng.normal(size=(len(W), len(W))) + 1j * rng.normal(size=(len(W), len(W))); H = H + H.conj().T; g = [np.eye(len(W)), turned(j, [1, 0, 0], np.pi), turned(j, [0, 1, 0], np.pi), turned(j, [0, 0, 1], np.pi)]; c = turned(j, E4[0], 2 * np.pi / 3); g = [a @ b for a in g for b in (np.eye(len(W)), c, c @ c)]; A = W.conj().T @ sum(x @ H @ x.conj().T for x in g) @ W; e, U = np.linalg.eigh(A); cut = [0] + [i for i in range(1, len(e)) if e[i] - e[i - 1] > 1e-9] + [len(e)]; return [U[:, a:b] for a, b in zip(cut, cut[1:])]
def meet(W, j, A, B): return [np.round(np.linalg.svd(A.conj().T @ W.conj().T @ np.diag(np.repeat(E4 @ (np.array(d) / np.linalg.norm(d)), int(2 * j + 1))) @ W @ B, compute_uv=0), 9).tolist() for d in DIRS]
def parts():
    out = {}
    for nm, j, m in (("half a unit, one way round", .5, .5), ("one and a half, one way round", 1.5, 1.5)):
        W = ports(j, m); M = modes(W, j); out[nm] = {"sizes": [x.shape[1] for x in M], "speeds by direction": {"%d-%d" % (a, b): meet(W, j, M[a], M[b]) for a, b in itertools.combinations(range(len(M)), 2)}}
    W = np.hstack([ports(.5, .5), ports(.5, -.5)]); C = np.kron(np.ones((4, 1)) / 2, np.eye(2)); F = np.concatenate([np.tensordot(e, SG, 1) / 2 for e in E4]); out["both ways round"] = {"speeds by direction": meet(W, .5, W.conj().T @ C, W.conj().T @ F)}; return out
def light():
    T2 = np.concatenate([np.eye(3) - np.outer(e, e) for e in E4]); T1 = np.concatenate([-np.cross(np.eye(3), e) for e in E4]); T2, T1 = T2 / np.linalg.norm(T2[:, 0]), T1 / np.linalg.norm(T1[:, 0]); side = np.zeros((12, 12))
    for p, e in enumerate(E4): side[3 * p:3 * p + 3, 3 * p:3 * p + 3] = np.eye(3) - np.outer(e, e)
    assert np.allclose(T1.T @ T2, 0) and np.allclose(T1.T @ T1, np.eye(3)) and np.allclose(T2.T @ T2, np.eye(3)); u, s, _ = np.linalg.svd(side - T1 @ T1.T - T2 @ T2.T); E2 = u[:, s > .5]; assert E2.shape[1] == 2; out = {}
    for a, A, b, B in (("three", T2, "other three", T1), ("three", T2, "two", E2), ("other three", T1, "two", E2)): out["%s with %s" % (a, b)] = [np.round(np.linalg.svd(A.T @ np.diag(np.repeat(E4 @ (np.array(d) / np.linalg.norm(d)), 3)) @ B, compute_uv=0), 9).tolist() for d in DIRS]
    cross = []
    for d in DIRS: k = np.array(d) / np.linalg.norm(d); M = T2.T @ np.diag(np.repeat(E4 @ k, 3)) @ T1; u, s, vt = np.linalg.svd(M); cross.append(float(abs(u[:, :2].T @ k).max() + abs(vt[:2] @ k).max()))
    out["lengthwise share of the moving waves"] = max(cross); basis = np.linalg.svd(side)[0][:, :8]; S = basis.T @ (T2 @ T2.T - T1 @ T1.T + np.exp(1.1j) * E2 @ E2.T) @ basis; rng = np.random.default_rng(2); ks = np.vstack([np.zeros((1, 3)), rng.uniform(-.5, .5, (2000, 3)) @ G]); num = []
    for k in ks: U = basis.T @ np.diag(np.repeat(np.exp(1j * E4 @ k), 3)) @ basis; num.append(int((np.linalg.svd(np.eye(8) - U.conj().T @ S @ U @ S, compute_uv=0) < 1e-9).sum()))
    out["solutions in step"], out["most anywhere else"] = num[0], max(num[1:]); return out
def swap():
    """Hops through the ports of one voxel, written on the flows through its four contacts. eps = -1: two hops through different ports count opposite by their order."""
    rng = np.random.default_rng(3); out = {}
    def hop(state, p, up, eps):
        n, amp = state; s = 1
        if eps < 0: s = (-1) ** (sum(n[:p]) % 2)
        n = list(n); n[p] += 1 if up else -1; return (tuple(n), amp * (s if up else (1 if eps > 0 else (-1) ** (sum(n[:p]) % 2))))
    for eps in (1, -1):
        orders, swaps = set(), set()
        for _ in range(50):
            n = tuple(int(x) for x in rng.integers(-3, 4, 4))
            for p, q in itertools.permutations(range(4), 2):
                for a, b in itertools.product((True, False), repeat=2): x = hop(hop((n, 1), p, a, eps), q, b, eps); y = hop(hop((n, 1), q, b, eps), p, a, eps); assert x[0] == y[0]; orders.add(x[1] * y[1])
            for a, b, c in itertools.permutations(range(4), 3):
                st = (n, 1)
                for p, up in ((a, True), (c, False), (b, True), (a, False), (c, True), (b, False)): st = hop(st, p, up, eps)
                assert st[0] == n; swaps.add(st[1])
        for nm, j, m in (("no turning", 0, 0), ("half unit", .5, .5)):
            W = ports(j, m); full = np.linalg.matrix_power(turned(j, [0, 0, 1], np.pi), 2); out["%s, order sign %d" % (nm, eps)] = {"two orders differ by": sorted(orders), "swap gives": sorted(swaps), "full turn gives": round(complex(W[:, 0].conj() @ full @ W[:, 0]).real)}
    return out
def sea():
    N = 24; u = (np.arange(N) + .5) / N; ks = np.array(list(itertools.product(u, repeat=3))) @ G; h = hops(1.0); e = np.linalg.eigvalsh(matrix(h, 4.01, ks)); g = np.linalg.eigvalsh(matrix(h, 4.01, np.zeros(3))[0]); return {"levels in step": g.tolist(), "sea's average a unit": float(e[:, :4].mean()), "lowest level": float(min(g[0], e.min())), "falls by, a unit": float(e[:, :4].mean() - min(g[0], e.min()))}
def speeds():
    """Speeds read off the net itself: plain lines, one contact long, meeting at storeless joints. Unit: the line's own speed."""
    side = np.zeros((12, 12))
    for p, e in enumerate(E4): side[3 * p:3 * p + 3, 3 * p:3 * p + 3] = np.eye(3) - np.outer(e, e)
    basis = np.linalg.svd(side)[0][:, :8]; T2 = np.concatenate([np.eye(3) - np.outer(e, e) for e in E4]); T1 = np.concatenate([-np.cross(np.eye(3), e) for e in E4]); T2, T1 = T2 / np.linalg.norm(T2[:, 0]), T1 / np.linalg.norm(T1[:, 0]); C = np.kron(np.ones((4, 1)) / 2, np.eye(2)); F = np.concatenate([np.tensordot(e, SG, 1) / 2 for e in E4]); F = F / np.linalg.norm(F[:, 0]); out = {}
    for nm, A, B, Q, d in (("light", T2, T1, basis, 3), ("electron", C, F, np.eye(8), 2)):
        A, B = Q.conj().T @ A, Q.conj().T @ B; rows = []
        for phi in (.6, 1.1, 2.5):
            S = A @ A.conj().T - B @ B.conj().T + np.exp(1j * phi) * (np.eye(8) - A @ A.conj().T - B @ B.conj().T)
            for dr in DIRS:
                k = .002 * np.array(dr) / np.linalg.norm(dr); U = Q.conj().T @ np.diag(np.repeat(np.exp(1j * E4 @ k), d)) @ Q; th = np.angle(np.linalg.eigvals(U.conj().T @ S @ U @ S)); th = np.sort(th[abs(th) < .02]) / (2 * .002); rows.append(np.round(th, 4).tolist())
        out[nm] = rows
    return out
def zero():
    """Added after the lines were fixed. At zero frequency every mode of a lossless box is open or shorted. Speeds of light's modes with the third set, the pair, joined to either side."""
    T2 = np.concatenate([np.eye(3) - np.outer(e, e) for e in E4]); T1 = np.concatenate([-np.cross(np.eye(3), e) for e in E4]); T2, T1 = T2 / np.linalg.norm(T2[:, 0]), T1 / np.linalg.norm(T1[:, 0]); side = np.zeros((12, 12))
    for p, e in enumerate(E4): side[3 * p:3 * p + 3, 3 * p:3 * p + 3] = np.eye(3) - np.outer(e, e)
    u, s, _ = np.linalg.svd(side - T1 @ T1.T - T2 @ T2.T); E2 = u[:, s > .5]; out = {}
    for nm, A, B in (("pair with the first three", np.hstack([T2, E2]), T1), ("pair with the other three", T2, np.hstack([T1, E2]))): out[nm] = [np.round(np.linalg.svd(A.T @ np.diag(np.repeat(E4 @ (np.array(d) / np.linalg.norm(d)), 3)) @ B, compute_uv=0), 4).tolist() for d in DIRS]
    return out
if __name__ == "__main__": r = globals()[sys.argv[1]](); json.dump(r, open(sys.argv[1] + ".json", "w"), indent=1); print(sys.argv[1], json.dumps(r)[:2600])
