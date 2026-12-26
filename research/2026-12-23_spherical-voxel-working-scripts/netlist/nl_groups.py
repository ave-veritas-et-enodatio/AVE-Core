"""Q970, Q971: the six kinds of good order in four directions that treat all directions alike, and what may still differ on them.
Each group is found from its table of lengths alone (Gram matrix G): all whole-number changes of basis X with X^T G X = G.
What stays the same is counted by averaging characters over the group (Molien)."""
import itertools
import numpy as np
A2 = np.array([[2, -1], [-1, 2]]); I2 = np.eye(2, dtype=int)
A4 = 2*np.eye(4, dtype=int) - np.eye(4, k=1, dtype=int) - np.eye(4, k=-1, dtype=int)
A4s = np.rint(5*np.linalg.inv(A4)).astype(int)
D4 = np.array([[2, -1, 0, 0], [-1, 2, -1, -1], [0, -1, 2, 0], [0, -1, 0, 2]])
nets = {"cube": np.eye(4, dtype=int), "24 neighbors": D4, "five directions, differences": A4, "five directions, themselves": A4s,
        "two planes side by side": np.kron(I2, A2), "two planes multiplied": np.kron(A2, A2)}

def vectors(G, top):
    r = int(np.ceil(np.sqrt(top*np.max(np.diag(np.linalg.inv(G))))))
    X = np.array(list(itertools.product(range(-r, r+1), repeat=4))); n = np.einsum('ij,jk,ik->i', X, G, X); k = (n > 0) & (n <= top); return X[k], n[k]

def group(G):
    V, n = vectors(G, G.diagonal().max()); VG = V @ G; out = []
    def go(cols):
        j = len(cols)
        if j == 4: out.append(np.array(cols).T); return
        ok = n == G[j, j]
        for i, c in enumerate(cols): ok &= VG @ c == G[j, i]
        for v in V[ok]: go(cols + [v])
    go([]); return np.array(out)

def sym(powers, n):
    """characters of the n-th symmetric power from traces of powers"""
    h = [np.ones(len(powers[0]))]
    for m in range(1, n+1): h.append(sum(powers[i-1]*h[m-i] for i in range(1, m+1))/m)
    return h

def counts(X):
    p = []; Y = X.astype(float)
    for _ in range(12): p.append(np.trace(Y, axis1=1, axis2=2)); Y = Y @ X
    h = sym(p, 12); e2 = (p[0]**2 - p[1])/2; e22 = (p[1]**2 - p[3])/2; det = np.linalg.det(X); rot = det > 0
    light = ((e2**2 + e22)/2).mean() - (det > 0).mean()*0  # symmetric square of light's sheets
    return dict(order=len(X), plain=h[2].mean(), light=light, wedge=det.mean(), half=(p[0]**2)[rot].mean(), powers=[h[n].mean() for n in (4, 6, 8, 10, 12)])

if __name__ == '__main__':
    print("net                           wires  order  plain wave  light  half  | what stays the same at powers 4, 6, 8, 10, 12 (a round law has 1 each) | mirror square to a wire")
    for name, G in nets.items():
        X = group(G); c = counts(X); V, n = vectors(G, G.diagonal().max()); W = V[n == n.min()]
        S = {x.tobytes() for x in X}; mir = []
        for v in W:
            R = np.eye(4) - 2*np.outer(v, v @ G)/(v @ G @ v); Ri = np.rint(R).astype(int); mir.append(np.allclose(R, Ri) and Ri.tobytes() in S)
        first = next((q for q, k in zip((4, 6, 8, 10, 12), c['powers']) if round(k) > 1), None)
        print(f"{name:30s} {len(W):4d}  {c['order']:5d}  {c['plain']:6.3f}   {c['light'] - c['wedge']*0:6.3f}  {c['half']:5.3f} | {' '.join(f'{k:5.2f}' for k in c['powers'])}  first uneven power {first} | {'yes' if all(mir) else 'no' if not any(mir) else 'some'}    (det averages to {c['wedge']:+.2f})")
    print("wires that one wire becomes under changes of names (all of them: no wire can be marked): " + "; ".join(f"{name} {len(np.unique(group(G) @ (lambda V, n: V[n == n.min()][0])(*vectors(G, G.diagonal().max())), axis=0))}" for name, G in nets.items()))
    # the 120 directions that never repeat
    t = (1+5**.5)/2; Q = [s*np.eye(4)[i] for i in range(4) for s in (1, -1)] + [np.array(s)/2 for s in itertools.product((1, -1), repeat=4)]
    even = [p for p in itertools.permutations(range(4)) if round(np.linalg.det(np.eye(4)[list(p)])) == 1]
    for p in even:
        for s in itertools.product((1, -1), repeat=3): v = np.array([s[0]*t, s[1]*1, s[2]/t, 0])/2; Q.append(v[list(p)])
    Q = np.unique(np.round(np.array(Q), 12), axis=0); assert len(Q) == 120
    L = lambda a: np.array([[a[0], -a[1], -a[2], -a[3]], [a[1], a[0], -a[3], a[2]], [a[2], a[3], a[0], -a[1]], [a[3], -a[2], a[1], a[0]]])
    R = lambda a: np.array([[a[0], -a[1], -a[2], -a[3]], [a[1], a[0], a[3], -a[2]], [a[2], -a[3], a[0], a[1]], [a[3], a[2], -a[1], a[0]]])
    LL = np.array([L(q) for q in Q]); RR = np.array([R(q) for q in Q]); C = np.diag([1., -1, -1, -1]); X = np.einsum('aij,bjk->abik', LL, RR).reshape(-1, 4, 4); X = np.concatenate([X, X @ C]); c = counts(X)
    print(f"120 directions, never repeats  {len(Q):4d}  {len(X)//2:5d}  {c['plain']:6.3f}   {c['light']:6.3f}  {c['half']:5.3f} | {' '.join(f'{k:5.2f}' for k in c['powers'])}  first uneven power {next((q for q, k in zip((4, 6, 8, 10, 12), c['powers']) if round(k) > 1), None)}")
    rng = np.random.default_rng(1); u = rng.normal(size=(4000, 4)); u /= np.linalg.norm(u, axis=1)[:, None]
    D = np.array([v for v in itertools.product((1, 0, -1), repeat=4) if sum(map(abs, v)) == 2])/2**.5
    print("\nsecond way: spread over directions of the sum over wires of (p.q)^n, largest over smallest")
    for name, W in (("8 wires", np.concatenate([np.eye(4), -np.eye(4)])), ("24 wires", D), ("120 wires", Q)):
        print(f"   {name:10s}" + "  ".join(f"n={n}: {((u @ W.T)**n).sum(1).max()/((u @ W.T)**n).sum(1).min() - 1:.1e}" for n in (2, 4, 6, 8, 10, 12)))
    print("\nlight on the two-plane nets, its two numbers a (inside the planes) and b (across): speeds of the two waves")
    J = [np.zeros((4, 4)) for _ in range(2)]; J[0][0, 1] = 1; J[0][1, 0] = -1; J[1][2, 3] = 1; J[1][3, 2] = -1
    pairs = list(itertools.combinations(range(4), 2))
    def speeds(a, b, k):
        chi = np.diag([a if p in ((0, 1), (2, 3)) else b for p in pairs]); T = np.zeros((6, 4, 4))  # F_p = i(p_m A_n - p_n A_m)
        for i, (m, n) in enumerate(pairs): T[i, m, n] = 1; T[i, n, m] = -1
        out = []
        # time is direction 0, gauge A0 = 0, p0 = i w: solve the 3x3 law K(w^2) A = 0
        def law(w2): 
            w = np.sqrt(w2 + 0j); p = np.array([1j*w, *k]); F = np.einsum('imn,m->in', T, p); return (F.T @ chi @ F)[1:, 1:]
        from numpy.polynomial import polynomial as P
        x = np.linspace(.1, 3, 5); d = np.array([np.linalg.det(law(v)).real for v in x]); c = np.polynomial.polynomial.polyfit(x, d, 3); r = np.roots(c[::-1]); return np.sqrt(np.sort(r.real[(np.abs(r.imag) < 1e-6) & (r.real > 1e-6)]))
    for a in (1., 1.1, 2.):
        print(f"   a/b = {a}: along the plane that holds time {np.round(speeds(a, 1, (1, 0, 0)), 4)}, square to it {np.round(speeds(a, 1, (0, 1, 0)), 4)}, slantwise {np.round(speeds(a, 1, (3**-.5,)*3), 4)}")
