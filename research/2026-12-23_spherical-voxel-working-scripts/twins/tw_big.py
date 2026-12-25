"""Section 9HC, a look after the fact at the right-handed clause of Q830: the round with a spread label on 16 voxels a side, 8192 states.
How many levels lie below the middle, and the 140 levels nearest it. Waves of either hand lie so close together there that single levels have no clear hand;
so the hand is read from the whole set within a tenth of the waves at rest. Writes out/big_LAM.json. Run as: python3 tw_big.py LAM"""
import json, os, sys
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))
l = float(sys.argv[1])
sys.path.insert(0, HERE)
sys.argv = ['x', '16']
import tw_spread as s

D, GL, _ = s.tw.matrices(s.KIND, l)
D0, GR, _ = s.tw.matrices(s.KIND, 0.)
I = sp.identity(D.shape[0], format='csc')
PL, PR = (I - GL) / 2, (I + GR) / 2
H = (PL @ D @ PL + PR @ D0 @ PR).tocsc()
n, sh, k, more = H.shape[0], 1.234e-4, 140, 120
assert abs(H - H.conj().T).max() < 1e-12
A = H.toarray(order='F')
lu, piv, info = la.lapack.zhetrf(A, lower=1, overwrite_a=1, lwork=64 * n)
assert info == 0
below, i = 0, 0
d, e = np.diag(lu).real, np.diag(lu, -1)
while i < n:                                                   # signs of the blocks of D in L D L^+
    if piv[i] > 0:
        below += d[i] < 0
        i += 1
    else:
        below += int((np.linalg.eigvalsh(np.array([[d[i], np.conj(e[i])], [e[i], d[i + 1]]])) < 0).sum())
        i += 2
del A, lu
M = H.toarray(order='F')
M[np.arange(n), np.arange(n)] -= sh
f = la.lu_factor(M, overwrite_a=True, check_finite=False)
rng = np.random.default_rng(1)
B = np.linalg.qr(rng.normal(size=(n, k + more)) + 1j * rng.normal(size=(n, k + more)))[0]
for it in range(25):
    Z = la.lu_solve(f, B, check_finite=False)
    Q = np.linalg.qr(np.hstack([B, Z]))[0]
    Z = la.lu_solve(f, Q, check_finite=False)
    m, W = np.linalg.eigh((Q.conj().T @ Z + Z.conj().T @ Q) / 2)
    o = np.argsort(-abs(m))[:k + more]
    B, m = Q @ W[:, o], m[o]
    E = sh + 1 / m[:k]
    miss = np.linalg.norm(H @ B[:, :k] - B[:, :k] * E, axis=0).max()
    if miss < 1e-7:
        break
o = np.argsort(E)
E, v = E[o], B[:, :k][:, o]
rest = np.sqrt(3) * np.sin(np.pi / 16) * (1 + np.cos(np.pi / 16)**6) / 2          # the lowest waves at rest
out = []
for name, sg in (('below', -1), ('above', 1)):
    w = v[:, abs(E - sg * rest) < rest / 10]
    e = E[abs(E - sg * rest) < rest / 10]
    h, u = np.linalg.eigh(w.conj().T @ (GR @ w))
    right = w @ u[:, h > .5]
    spread = np.linalg.norm(H @ right - right * sg * rest, axis=0)
    out.append(dict(side=name, at_rest=float(sg * rest), levels=len(e), lowest=float(e.min()), highest=float(e.max()), right_handed=int((h > .5).sum()), left_handed=int((h < -.5).sum()), hand=[float(h.min()), float(h.max())],
                    right_handed_waves_off_their_level_by_at_most=float(spread.max())))
cross = [float(x) for x in E if abs(x) < .9 * rest]
json.dump(dict(N=16, lam=l, states=n, below=int(below), miss=float(miss), sets=out, others_nearer_the_middle=cross, levels=E.tolist()), open(os.path.join(HERE, 'out', f'big_{l:g}.json'), 'w'), indent=1)
print(l, 'below the middle', below, 'of', n, 'miss', miss, 'steps', it + 1, 'nearer the middle', np.round(cross, 4))
for r in out:
    print('   ', r)
