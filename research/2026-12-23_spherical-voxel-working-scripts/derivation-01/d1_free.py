import numpy as np, sys
from math import sqrt
from d1 import *
np.set_printoptions(precision=6, suppress=True, linewidth=200)
D = dirs()
def run(name, r, kappa, beta=0.1, kn=1.0, verbose=True):
    A, B = net(name); N = len(B); bl = bonds(A, B); R = rows(bl, N)
    kt = r * abs(kn) if kn > 0 else r
    par = (kn, kt, kappa * kt, kappa * kt, beta)
    vol = abs(np.linalg.det(A)); rho = N / vol
    res = []
    for kh in D:
        e, U, nz, first, w0 = longwave(R, N, np.zeros(3), kh, par, ALL(N))
        info = [(e[i],) + describe(U[:, i], N, kh, ALL(N)) for i in range(len(e))]
        res.append((kh, e, info, nz, first))
    return res, rho, len(bl) // N, N
def summarize(name, r, kappa, beta=0.1, kn=1.0):
    res, rho, z, N = run(name, r, kappa, beta, kn)
    nz = res[0][3]; first = max(x[4] for x in res)
    # travelling branches: v2 > 1e-9
    counts = set(); negs = 0; Ls = []; Ts = []
    for kh, e, info, _, _ in res:
        trav = [x for x in info if x[0] > 1e-9]
        negs += sum(1 for x in info if x[0] < -1e-9)
        counts.add(len(trav))
        for x in trav:
            (Ls if x[2] > 0.5 else Ts).append(x[0])
    # cubic constants from [100] and [110]
    e100 = sorted(x[0] for x in res[0][2] if abs(x[0]) > 1e-9 or True)
    i100 = res[0][2]; i110 = res[1][2]
    L100 = [x[0] for x in i100 if x[2] > 0.5 and x[1] > 0.5]; T100 = [x[0] for x in i100 if x[2] < 0.5 and x[1] > 0.5]
    L110 = [x[0] for x in i110 if x[2] > 0.5 and x[1] > 0.5]; T110 = sorted(x[0] for x in i110 if x[2] < 0.5 and x[1] > 0.5)
    return dict(name=name, z=z, r=r, kappa=kappa, null=nz, first=first, counts=counts, negs=negs,
                Lmin=min(Ls) if Ls else None, Lmax=max(Ls) if Ls else None, Tmin=min(Ts) if Ts else None, Tmax=max(Ts) if Ts else None,
                L100=L100, T100=T100, L110=L110, T110=T110, rho=rho, info100=i100, info111=res[2][2])
if __name__ == '__main__':
    for name in ('fcc', 'bcc', 'sc', 'diamond', 'srs'):
        for kappa in (0.0, 0.01, 1.0):
            for r in (0.0, 0.25, 0.5, 2/3, 0.8235, 1.0, 2.0, 5.0, 10.0):
                s = summarize(name, r, kappa)
                f = lambda x: 'None' if x is None else f'{x:.6f}'
                print(f"{name:8s} z={s['z']:2d} kap={kappa:<5} r={r:<7.4f} null(G)={s['null']:2d} trav={sorted(s['counts'])} neg={s['negs']} "
                      f"vL2[{f(s['Lmin'])},{f(s['Lmax'])}] vT2[{f(s['Tmin'])},{f(s['Tmax'])}] | 100: L{np.round(s['L100'],6)} T{np.round(s['T100'],6)} | 110: L{np.round(s['L110'],6)} T{np.round(s['T110'],6)} PD1P={s['first']:.1e}")
        print()
