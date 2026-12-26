"""Q976, Q977: how many free numbers a long wave of gravity has where places and moments are only names, and what it would weigh where a pattern can be felt.
Unknown: the law K(p) with two steps for ten numbers h at a place, K[(mn)(rs)] = sum over (ab) of K[(mn),(rs),(ab)] p_a p_b, alike under (mn) <-> (rs).
Demand: a change of names, h = p x + x p, costs nothing for any p and any x."""
import itertools
import numpy as np
S = list(itertools.combinations_with_replacement(range(4), 2)); ix = {s: i for i, s in enumerate(S)}; key = lambda a, b: ix[(min(a, b), max(a, b))]
pairs = list(itertools.combinations_with_replacement(range(10), 2)); un = {(u, v, s): 10*i + s for i, (u, v) in enumerate(pairs) for s in range(10)}; U = lambda u, v, s: un[(min(u, v), max(u, v), s)]
cub = list(itertools.combinations_with_replacement(range(4), 3)); cx = {c: i for i, c in enumerate(cub)}

def free_laws():
    A = np.zeros((4*10*20, 550))
    for m in range(4):            # K[(mn),(rs)](p) p_n = 0: the energy of h against a change of names along m
        for rs in range(10):
            for n in range(4):
                u = key(m, n)
                for s, (a, b) in enumerate(S): A[(m*10 + rs)*20 + cx[tuple(sorted((a, b, n)))], U(u, rs, s)] += 1   # h couples as sum over m,n of h_mn, each unlike pair counted twice in both slots alike
    sv = np.linalg.svd(A, compute_uv=True); r = (sv[1] > 1e-10*sv[1][0]).sum(); return sv[2][r:], 550 - r, sv[1][r-1]/sv[1][0]

def law(c, p):
    pp = np.array([p[a]*p[b] for a, b in S]); K = np.zeros((10, 10), complex)
    for i, (u, v) in enumerate(pairs): K[u, v] = K[v, u] = c[10*i:10*i+10] @ pp
    return K

eps = np.zeros((4,)*4)
for q in itertools.permutations(range(4)): eps[q] = round(np.linalg.det(np.eye(4)[list(q)]))

def from_table(N):
    """the law built from a symmetric table N: K[mn, rs] = eps[m a r g] eps[n b s d] N[g d] p_a p_b, made alike under m<->n and r<->s"""
    T = np.einsum('marg,nbsd,gd->mnrsab', eps, eps, N); T = T + T.transpose(1, 0, 2, 3, 4, 5); T = T + T.transpose(0, 1, 3, 2, 4, 5); T = T + T.transpose(2, 3, 0, 1, 4, 5); T = T + T.transpose(0, 1, 2, 3, 5, 4); c = np.zeros(550)
    for i, (u, v) in enumerate(pairs):
        for s, (a, b) in enumerate(S): c[10*i+s] = T[S[u] + S[v] + (a, b)]*(1 if a == b else 2)
    return c

if __name__ == '__main__':
    L, n, gap = free_laws(); print(f"laws of two steps for which a change of names costs nothing: {n} free numbers of 550 (smallest kept constraint {gap:.1e} of the largest)")
    tabs = np.array([from_table((lambda M: M + M.T)(np.eye(4)[[a]].T @ np.eye(4)[[b]])) for a, b in S]); r = np.linalg.matrix_rank(tabs, tol=1e-9); both = np.linalg.matrix_rank(np.concatenate([tabs, L]), tol=1e-9)
    print(f"laws built from a symmetric table of 4 by 4: {r} independent, together with the free ones still {both}. So the two are the same set: {r == both == n}")
    # which tables are left when names can be changed by a group
    from nl_groups import nets, group
    def tables(X, G=None):
        """symmetric tables that stay the same, X acting on the wave's numbers"""
        P = np.zeros((10, 10))
        for g in X:
            for s, (a, b) in enumerate(S):
                M = np.zeros((4, 4)); M[a, b] = M[b, a] = 1; M = g @ M @ g.T
                P[:, s] += [M[c, d] for c, d in S]
        return np.linalg.matrix_rank(P/len(X), tol=1e-8)
    space = [np.block([[np.eye(1)*t, np.zeros((1, 3))], [np.zeros((3, 1)), np.eye(3)[list(q)]*np.array(s)]]) for t in (1, -1) for q in itertools.permutations(range(3)) for s in itertools.product((1, -1), repeat=3)]
    print(f"voxels that last, x, y and z alike: {tables(space)} numbers; under the rule: " + ", ".join(f"{k} {tables(group(G))}" for k, G in nets.items()))
    print("\npace of gravity's waves (square), voxels that last, table diag(Nt, Ns, Ns, Ns); by hand Nt/Ns"); rng = np.random.default_rng(2)
    for nt in (1., .7, 1.3):
        c = from_table(np.diag([nt, 1, 1, 1])); res = []
        for _ in range(6):
            k = rng.normal(size=3); k /= np.linalg.norm(k); off = np.linalg.svd(law(c, [1j*.4321, *k]), compute_uv=False); on = np.linalg.svd(law(c, [1j*nt**.5, *k]), compute_uv=False)
            res.append(((off < 1e-9*off[0]).sum(), (on < 1e-9*on[0]).sum()))
        # scan the pace: where does another answer without a cost show up
        k = rng.normal(size=3); k /= np.linalg.norm(k); w = np.linspace(.3, 1.6, 2601); low = np.array([np.sort(np.linalg.svd(law(c, [1j*x, *k]), compute_uv=False))[4] for x in w]); hits = w[1:-1][(low[1:-1] < low[:-2]) & (low[1:-1] < low[2:]) & (low[1:-1] < 2e-3*low.max())]
        print(f"   Nt/Ns = {nt}: answers that cost nothing off the pace {sorted({int(a) for a, _ in res})}, at it {sorted({int(b) for _, b in res})}, in six directions; so waves {res[0][1] - res[0][0]}; paces found by a scan {np.round(hits**2, 3)}")
    M = rng.normal(size=(4, 4)); N = M @ M.T + np.eye(4); c = from_table(N); k = rng.normal(size=3); Ni = np.linalg.inv(N); a, b_, d = Ni[0, 0], 2*Ni[0, 1:] @ k, k @ Ni[1:, 1:] @ k; w = np.roots([a, b_, d]); on = np.linalg.svd(law(c, [w[0], *k]), compute_uv=False); print(f"   a table of ten chance numbers: one cone, given by the table turned over; waves on it {(on < 1e-8*on[0]).sum() - 4}")
    hc, lP = 1.973269804e-7, 1.616255e-35; print("\nwhat gravity's wave weighs where a pattern can be felt, over the root of the pattern's stiffness in beats a voxel")
    for a in (3.5e-29, 1e-31, lP): E = (16*np.pi)**.5*hc*lP/a**2; print(f"   {a:g} m: {E:.2e} eV; over the measured bound, 1.92e-23 eV (GWTC-4.0), by {E/1.92e-23:.0e}; so the stiffness must be under {(1.92e-23/E)**2:.0e} beats a voxel")
