"""Q1660 to Q1662: two mixes, one with the weak label (1) and one without (2).
part ties:  the tie between a half on 1 and a half on 2, for the electron and for the two partners left over, same walls
part apart: the second mix moved by d; the strongest tie over every phase of the 174 GeV, for the best d
part label: the value of 'one voxel over, with the sign of the true left half turned' along one repeat of the order"""
import sys, itertools, time
import numpy as np
import scipy.fft as sf
from halves import Sponge, split, inside, Wave, G5, B0, BQ, AL

part = sys.argv[1]
XLR = (B0 + B0 @ G5)/2; XRL = (B0 - B0 @ G5)/2                                # true right to true left, and back
sv = lambda x: np.linalg.svd(x, compute_uv=False)
br = lambda a, O, b: np.einsum('iag,ab,jbg->ij', a.conj(), O, b)
if part == 'ties':
    for name in ('D', 'K1', 'K2', 'G'):
        S = Sponge(name)
        for m in (.5, 1., 3., 6.):
            S.balanced(m); r = split(S.V0); R, L = r['waveR'], r['waveL']; g = r['gR']
            el = sv(br(L, XLR, R)); pa = sv(br(R, XLR, L)); bo = sv(br(L, B0, R)); bq = sv(br(L, BQ, R)); bp = sv(br(R, BQ, L)); bi = sv(br(R, B0, L))
            print(f"mix {name}, {m:3.1f} depths, purity {g:.4f}: one pair of true halves joined: electron {el.mean():.4f} [(1+g)/2 = {(1+g)/2:.4f}], partners {pa.mean():.4f} [(1-g)/2 = {(1-g)/2:.4f}]; both pairs alike: electron {bo.mean():.4f}, partners {bi.mean():.4f}; both, a quarter turn from the rails: {bq.mean():.6f}, {bp.mean():.6f}", flush=True)
if part == 'apart':
    name = sys.argv[2]; S = Sponge(name, int(sys.argv[3]) if len(sys.argv) > 3 else None); n = 8
    B = 2*np.pi*np.linalg.inv(S.A).T; gr = np.stack(np.meshgrid(*[sf.fftfreq(S.N, 1/S.N)]*3, indexing='ij'), -1).reshape(-1, 3)
    out = {}
    for m in [float(x) for x in sys.argv[4].split(',')]:
        t = time.time(); S.balanced(m); r = split(S.V0); R, L = r['waveR'], r['waveL']; res = []
        for h in itertools.product(range(n), repeat=3):
            if h > tuple((-np.array(h)) % n): continue
            f = np.exp(-2j*np.pi*(gr @ (np.array(h)/n)))
            a, b = br(L, XLR, R*f), br(L, XRL, R*f)                           # tie = e^{i t} a + e^{-i t} b
            best = max(sv(np.exp(1j*x)*a + np.exp(-1j*x)*b)[0] for x in np.arange(24)*np.pi/24); low = min(sv(np.exp(1j*x)*a + np.exp(-1j*x)*b)[0] for x in np.arange(24)*np.pi/24)
            res.append((best, low, h))
        res.sort(); out[m] = res[0]
        print(f"mix {name}, grid {S.N}^3, {m:4.1f} depths: moved by {res[0][2]} eighths of the repeat the strongest tie (over all phases) is least: {res[0][0]:.4f}; next {', '.join(f'{x[0]:.4f} at {x[2]}' for x in res[1:4])}; median {res[len(res)//2][0]:.4f}   [{time.time()-t:.0f} s]", flush=True)
    k = sorted(out); print("   falls between", "; ".join(f"{a} and {b} depths by a factor {out[a][0]/out[b][0]:.2f}, power {np.log(out[a][0]/out[b][0])/np.log(b/a):.2f}" for a, b in zip(k, k[1:])))
if part == 'label':
    # Kelvin order K1 on an even grid, so that one voxel over is a whole number of points
    N = 12; a = 2/np.sqrt(3); A = a*np.eye(3); x = np.stack(np.meshgrid(*[np.arange(N)/N]*3, indexing='ij'), -1)
    w = lambda c: np.min([((x - c - np.array(s))**2).sum(-1) for s in itertools.product((-1, 0, 1), repeat=3)], 0)
    M = 3*np.clip((w(np.array([.5]*3)) - w(np.zeros(3)))*3, -1, 1); t = a*np.array([.5]*3); b = 2*np.pi/a
    print("shift by one voxel turns the pattern's sign to", np.abs(np.roll(M, (N//2,)*3, (0, 1, 2)) + M).max())
    G = np.stack(np.meshgrid(*[sf.fftfreq(N, 1/N)]*3, indexing='ij'), -1)*b; V = None
    for f in (.05, .15, .25, .35, .5, .65, .75, .85, .95):
        k = f*b*np.array([1., 0, 0]); W = Wave(A, M, k); e, V, r = W.lowest(8, it=250, tol=1e-9, strict=4)
        Y = V.reshape(8, 4, -1); H = np.einsum('iag,jag->ij', Y.conj(), W.H(V).reshape(8, 4, -1)); lev, C = np.linalg.eigh((H + H.conj().T)/2)
        Y = np.einsum('js,jag->sag', C, Y); ph = np.exp(1j*(G @ t)).reshape(-1)    # shift by t acts on e^{i(k+G)r}; its e^{ikt} is left out on purpose
        T = br(Y, G5, Y*ph); pos = np.abs(lev - lev[lev > 0].min()) < 1e-6
        w2 = np.linalg.eigvals(T[np.ix_(pos, pos)])
        print(f"   k = {f:.2f} of a repeat: lowest forward level {lev[lev>0].min():.4f}, {pos.sum()} waves, 'one voxel over with sign' {np.round(w2.real, 5)} (rest from being exact {np.abs(np.abs(w2)-1).max():.0e}); with the phase of the run {np.round(w2*np.exp(1j*k@t), 3)}")
