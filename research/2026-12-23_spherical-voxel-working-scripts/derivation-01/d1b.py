"""Derivation 1, attempt 2: rotation-only gear model (centres held, twist and roll free) on ths, mirror srs, srs + mirror."""
import numpy as np, itertools
from math import sqrt, pi
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=220)
s3 = sqrt(3)
def net2(name):
    if name == 'ths':
        A = np.array([[s3, 0, 0], [0, s3, 0], [s3/2, s3/2, 3.0]])
        B = np.array([[0, 0, 0], [s3/2, 0, -0.5], [0, 0, 1.0], [0, s3/2, 1.5]])
    elif name == 'srs':
        A, B = net('srs')
    elif name == 'srs_mirror':
        A, B = net('srs'); B = -B
    elif name == 'srs_pair':
        A, B = net('srs'); B = np.vstack([B, -B])
    return A, B
def pol(vec, N, kh):
    th = vec.reshape(N, 3); wt = (abs(th)**2).sum()
    along = (abs(th @ kh)**2).sum()/max(wt, 1e-300)
    return along
D = dirs()
if __name__ == '__main__':
    for name in ('ths', 'srs_mirror', 'srs_pair'):
        A_, B_ = net2(name); N = len(B_); bl = bonds(A_, B_); R = rows(bl, N); G = 2*pi*np.linalg.inv(A_).T
        print("=====", name, "spheres per cell", N, "contacts per sphere", len(bl)/N)
        for beta in (0.1, 1/6):
            par = (1.0, 1.0, 0.0, 0.0, beta)
            zs = []
            for c in itertools.product(range(8), repeat=3):
                k = (np.array(c)/8) @ G
                w = np.linalg.eigvalsh(Dk(R, N, k, par, ROT(N)))
                nz = int((w < 1e-9*max(1, w.max())).sum())
                if nz: zs.append((np.array(c)/8, nz))
            multi = [z for z in zs if z[1] >= 3]
            print(f" beta={beta:.4f}: grid points with zero frequency: {len(zs)} of 512; points with three or more: {[(tuple(z[0]), z[1]) for z in multi]}")
            for z0, nz0 in multi:
                k0 = z0 @ G
                extra = [np.array([0, 0, 1.0])] if name == 'ths' else []
                V = []; worstT = 0; flatmin = 1; cnt = set()
                lab = ['100', '110', '111'] + ['r']*200 + ['001']*len(extra)
                for i, kh in enumerate(D + extra):
                    e, U, nz, first, w0 = longwave(R, N, k0, kh, par, ROT(N))
                    o = np.argsort(e); e = e[o]; U = U[:, o]
                    trav = [j for j in range(len(e)) if e[j] > 1e-9]; cnt.add(len(trav))
                    V.append(e)
                    for j in trav: worstT = max(worstT, pol(U[:, j], N, kh))
                    if lab[i] != 'r': print(f"   about {tuple(z0)} dir {lab[i]}: v2 = {np.round(e, 9)}  along-k fractions {[round(pol(U[:, j], N, kh), 6) for j in range(len(e))]}")
                V = np.array(V)
                print(f"   travelling branches per direction: {sorted(cnt)}; v2 ranges per branch: {[(round(V[:, j].min(), 9), round(V[:, j].max(), 9)) for j in range(V.shape[1])]}; worst along-k fraction of travelling branches {worstT:.2e}; v2*beta ranges {[(round(V[:, j].min()*beta, 6), round(V[:, j].max()*beta, 6)) for j in range(V.shape[1])]}")
        # handedness by direct diagonalization near the alternating point(s)
        par = (1.0, 1.0, 0.0, 0.0, 0.1)
        for z0, nz0 in multi:
            k0 = z0 @ G
            for lab, kh in (('100', D[0]), ('111', D[2])) + ((('001', np.array([0, 0, 1.0])),) if name == 'ths' else ()):
                out = []
                for q in (0.02, 0.01, 0.005):
                    w2 = np.linalg.eigvalsh(Dk(R, N, k0 + q*np.array(kh), par, ROT(N)))
                    w = np.sqrt(np.clip(w2, 0, None)); lin = [x for x in w if x > 0.2*q][:4]
                    out.append((q, [round(x/q, 6) for x in lin]))
                print(f"   near {tuple(z0)} dir {lab}: lowest w/q with w > 0.2 q: {out}")
