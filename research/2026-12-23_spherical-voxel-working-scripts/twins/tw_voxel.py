"""Line Q829 (section 9HC): one voxel that holds both sets of twins of one family, and one fast quaternion.
For each strand and spin four places: the two label values (psi) and the two bare waves (chi). A fast quaternion leaves H = -g sum_a Phi_a^2,
Phi_a = 1/2 sum (psi^dagger q_a chi + h.c.), q = (1, i sigma). Eight kinds (four strands times two spins). Writes out/voxel.json. Run as: python3 tw_voxel.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1.])]
Q = [np.eye(2, dtype=complex)] + [1j * s for s in S]


def one_kind():
    """The sixteen states of one kind's four places; Phi_a and the count, as matrices."""
    lo, z = np.array([[0, 1.], [0, 0]]), np.diag([1., -1.])
    c = []
    for i in range(4):
        m = np.eye(1)
        for j in range(4):
            m = np.kron(m, z if j < i else lo if j == i else np.eye(2))
        c.append(m)
    psi, chi = c[:2], c[2:]
    P = []
    for q in Q:
        m = .5 * sum(q[i, j] * psi[i].T @ chi[j] for i in range(2) for j in range(2))
        P.append(m + m.conj().T)
    n = sum(x.T @ x for x in c)
    return P, np.round(np.diag(n)).astype(int)


PHI, CNT = one_kind()
SEC = {n: [m[np.ix_(CNT == n, CNT == n)] for m in PHI] for n in range(5)}


def basis2():
    """Two waves of one kind: a basis in which all four Phi_a are real (one state is left alone by all of them)."""
    P = SEC[2]
    e, v = np.linalg.eigh(sum(p @ p for p in P))
    alone = v[:, 0]
    assert abs(e[0]) < 1e-12 and e[1] > .5
    five = v[:, abs(e - 4) < 1e-9]
    assert five.shape[1] == 1
    U = np.column_stack([p @ five[:, 0] for p in P] + [five[:, 0], alone])
    assert abs(U.conj().T @ U - np.eye(6)).max() < 1e-12
    R = [U.conj().T @ p @ U for p in P]
    assert max(abs(r.imag).max() for r in R) < 1e-12
    return [r.real for r in R]


def apply_H(v, mats):
    """-sum_a Phi_a^2 on a block v of shape (d1, ..., dp, block); mats[f][a] are the matrices of kind f."""
    out = np.zeros_like(v)
    def phi(a, x):
        y = np.zeros_like(x)
        for f, m in enumerate(mats):
            xs, ys = np.moveaxis(x, f, 0), np.moveaxis(y, f, 0)
            for i, j in zip(*np.nonzero(abs(m[a]) > 1e-13)):
                ys[i] += m[a][i, j] * xs[j]
        return y
    for a in range(4):
        out -= phi(a, phi(a, v))
    return out


def lowest(mats, block=8, steps=14, seed=0):
    dims = [m[0].shape[0] for m in mats]
    dt = complex if any(np.iscomplexobj(m[0]) for m in mats) else float
    rng = np.random.default_rng(seed)
    n = int(np.prod(dims))
    B = rng.normal(size=(n, block)).astype(dt)
    if dt is complex:
        B = B + 1j * rng.normal(size=(n, block))
    H = lambda b: apply_H(b.reshape(*dims, b.shape[1]), mats).reshape(n, b.shape[1])
    V, HV = [], []
    B = np.linalg.qr(B)[0]
    for s in range(steps):                                     # a block of waves, stepped with H and kept apart from all before
        V.append(B)
        W = H(B)
        HV.append(W)
        W = W.copy()
        for _ in range(2):
            for v in V:
                W -= v @ (v.conj().T @ W)
        B, r = np.linalg.qr(W)
        if abs(np.diag(r)).min() < 1e-9:
            break
    k = len(V)
    T = np.block([[V[i].conj().T @ HV[j] for j in range(k)] for i in range(k)])
    e, u = np.linalg.eigh((T + T.conj().T) / 2)
    y = u[:, :block].reshape(k, block, block)
    x = sum(V[i] @ y[i] for i in range(k))
    miss = np.linalg.norm(H(x) - x * e[:block], axis=0)
    return e[:block], miss


if __name__ == '__main__':
    R = basis2()
    res = dict(by_symmetry={}, few={}, eight={}, rotor=[])
    c5 = lambda l1, l2: l1 * (l1 + 3) + l2 * (l2 + 1)
    c4 = lambda r1, r2: r1 * (r1 + 2) + r2 * r2
    for p in (1, 2, 4, 8):
        res['by_symmetry'][p] = dict(lowest=-c5(p, 0), next=-c5(p, 0) + 3, then=-c5(p, 0) + 8, one_wave_fewer=-(c5(p - .5, .5) - c4(.5, .5)))
    # all levels for a few kinds, every filling
    for p in (1, 2, 3):
        d = 16**p
        def full(a):
            m = np.zeros((d, d), complex)
            for f in range(p):
                m += np.kron(np.kron(np.eye(16**f), PHI[a]), np.eye(16**(p - f - 1)))
            return m
        F = [full(a) for a in range(4)]
        H = -sum(x @ x for x in F)
        assert abs(H - H.conj().T).max() < 1e-12
        n = np.zeros(1, int)
        for f in range(p):
            n = (n[:, None] + CNT[None, :]).ravel()
        row = {}
        for k in (2 * p, 2 * p - 1, 2 * p + 1, 2 * p - 2):
            e = np.linalg.eigvalsh(H[np.ix_(n == k, n == k)])
            lv, ct = np.unique(np.round(e, 8), return_counts=True)
            row[k] = [(float(a), int(b)) for a, b in zip(lv[:4], ct[:4])]
        res['few'][p] = row
        print('kinds', p, row)
    # eight kinds
    e, miss = lowest([R] * 8)
    res['eight']['two_waves_each'] = dict(states=6**8, levels=e.tolist(), miss=float(miss.max()))
    print('eight kinds, two waves each:', np.round(e, 6), 'miss', miss.max())
    e, miss = lowest([SEC[1]] + [R] * 7, block=6, steps=14)
    res['eight']['one_fewer'] = dict(states=4 * 6**7, levels=e.tolist(), miss=float(miss.max()))
    print('eight kinds, one wave fewer:', np.round(e, 6), 'miss', miss.max())
    # the quaternion itself put back, for one and two kinds: levels K r(r+2)/3, u_a joins neighbors in r
    RM = 7
    def rotor(rm):
        """u_a and the level on polynomials: harmonics on the sphere of unit quaternions, by left and right half turns."""
        st = [(r, m, n) for r in range(rm + 1) for m in range(r + 1) for n in range(r + 1)]
        ix = {s: i for i, s in enumerate(st)}
        def cg(j2, m2, s2, J2):                                  # <j m; 1/2 s | J m+s>, all doubled
            M2 = m2 + s2
            if abs(M2) > J2:
                return 0.
            if J2 == j2 + 1:
                return np.sqrt((j2 + s2 * M2 + 1) / (2 * (j2 + 1)))
            return -s2 * np.sqrt((j2 - s2 * M2 + 1) / (2 * (j2 + 1)))
        D = {}
        for s in (1, -1):
            for t in (1, -1):
                m = np.zeros((len(st), len(st)))
                for (r, a, b), i in ix.items():
                    for r2 in (r - 1, r + 1):
                        if r2 < 0 or r2 > rm:
                            continue
                        m2, n2 = 2 * a - r + s, 2 * b - r + t
                        if abs(m2) > r2 or abs(n2) > r2:
                            continue
                        m[ix[(r2, (m2 + r2) // 2, (n2 + r2) // 2)], i] += np.sqrt((r + 1) / (r2 + 1)) * cg(r, 2 * a - r, s, r2) * cg(r, 2 * b - r, t, r2)
                D[s, t] = m
        u = [(D[1, 1] + D[-1, -1]) / 2, None, None, (D[1, 1] - D[-1, -1]) / 2j]
        u[1] = (D[1, -1] + D[-1, 1]) / 2j
        u[2] = (D[-1, 1] - D[1, -1]) / 2 * 1
        return np.array([r for r, _, _ in st]), D, u
    r, D, u = rotor(RM)
    inner = r < RM
    sq = sum(x.conj().T @ x for x in u)
    good = float(abs(sq[np.ix_(inner, inner)] - np.eye(inner.sum())).max())
    res['rotor_check_sum_of_squares'] = good
    print('sum of u_a^2 is one to', good)
    for p in (1, 2):
        P = [sum(np.kron(np.kron(np.eye(6**f), R[a]), np.eye(6**(p - f - 1))) for f in range(p)) for a in range(4)]
        for K in (20., 5., 1.) if p == 2 else (20., 5., 1., .2):
            H = np.kron(np.diag(K * r * (r + 2) / 3), np.eye(6**p)).astype(complex) + 2 * sum(np.kron(u[a], P[a]) for a in range(4))
            assert abs(H - H.conj().T).max() < 1e-10
            e = np.linalg.eigvalsh(H)
            lv, ct = np.unique(np.round(e, 7), return_counts=True)
            res['rotor'].append(dict(kinds=p, K_over_y=K, lowest=float(lv[0]), times=int(ct[0]), next=float(lv[1] - lv[0]), next_times=int(ct[1]), lowest_times_K=float(lv[0] * K)))
            print(res['rotor'][-1])
    json.dump(res, open(os.path.join(HERE, 'out', 'voxel.json'), 'w'), indent=1)
