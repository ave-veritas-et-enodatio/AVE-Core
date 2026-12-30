"""The spin thread's own table with steps that reach wide in one set way: h = s (1 + V), V the phase part of s H at a price below the balance.
s = +1 for ends, -1 for missing opposite ends. mark = G (1 - V)/2, G the trade 'an end here' for 'no opposite end here'.
(1) Kelvin's foam, one voxel: for which prices is there a light electron at rest, how many, is the mark kept, how fast is it
(2) a foam without order, with any still phases of light on its walls: is the mark kept, how many levels rest at nought without light"""
import os, sys, time
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out")
sys.dont_write_bytecode = True; sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, scipy.linalg as sl, jo_common as jo
te = jo.te; rng = np.random.default_rng(11); big = lambda M: abs(M).max()
def parts(n):
    S = jo.swap_all(n, -1); s = np.r_[np.ones(2*n), -np.ones(2*n)]; return s, 1j*S*s
def wide(H, s):
    u, sv, vh = sl.svd(s[:, None]*H); V = u@vh; return s[:, None]*(np.eye(len(V)) + V), V, sv.min()
foam = te.Foam(*te.kelvin(3)); pl = jo.Places(foam); _, name = jo.one_voxel(foam, pl); b = np.load("/tmp/mark/out/mark.npz")["b"]
s, G = parts(24); zero = jo.fold(pl.table(price=0.), name, 24, foam.n); at = lambda k, p: zero.at(k) + p*np.diag(s)
e = -np.linalg.eigvals(s[:, None]*zero.at()); print("balances at rest:", np.round(np.sort(e[abs(e.imag) < 1e-5].real)[::-1][:12], 4))
ks = rng.uniform(size=(400, 3))@b
for p in (6.6, 6.45, 6.0, 5.4, 4.8, 4.4, 4.2):
    h, V, _ = wide(at(np.zeros(3), p), s); mark = G@(np.eye(96) - V)/2; rest = np.sort(abs(np.linalg.eigvalsh(h)))
    lows = []; miss = 0; gap = 9
    for k in ks:
        hk, Vk, g = wide(at(k, p), s); m = G@(np.eye(96) - Vk)/2; miss = max(miss, big(hk@m - m@hk)); lows.append(np.sort(abs(np.linalg.eigvalsh(hk)))[0]); gap = min(gap, g)
    d = np.linalg.norm(((ks@np.linalg.inv(b) + .5) % 1 - .5)@b, axis=1); lows = np.array(lows); v = [np.sort(abs(np.linalg.eigvalsh(wide(at(1e-3*u, p), s)[0])))[0]/1e-3 for u in np.eye(3)]
    print(f"(1) price {p:4.2f}: levels at rest {np.round(rest[:6], 4)}; mark kept to {miss:.0e}; speed {np.round(v, 3)}; least level at 400 waves {lows.min():.2f}, at a wave of length {d[lows.argmin()]:.2f}; the row's own gap at least {gap:.2f}")
t0 = time.time()
for seed in (1, 2):
    f = te.Foam(*te.evened(12, seed)); P = jo.Places(f); n = P.n; s, G = parts(n); T = P.table(price=0.); vox = np.tile(P.voxel, 4)
    key = {}; ph = np.zeros(len(T.V))
    for i, (r, c, d) in enumerate(zip(vox[T.R], vox[T.C], np.round(T.D, 5) + 0.)):
        if abs(d).max() > 1e-6:
            K, Kb = (c, r) + tuple(d), (r, c) + tuple(np.round(-d, 5) + 0.)
            if Kb in key: ph[i] = -key[Kb]
            else: ph[i] = key.setdefault(K, rng.uniform(-1, 1))
    H0 = T.at(); e = -np.linalg.eigvals(s[:, None]*H0); bal = e[abs(e.imag) < .02]; bal = bal[np.argsort(-bal.real)][:4]; print(f"(2) foam {seed}, {f.n} voxels, {len(H0)} rows; first balance at rest near {bal[0].real:.3f} (within {abs(bal[0].imag):.3f}); walls with a phase {len(key)} of {f.nw}")
    p = 5.4; h, V, g = wide(H0 + p*np.diag(s), s); m = G@(np.eye(len(V)) - V)/2; ev = np.sort(abs(np.linalg.eigvalsh(h)))
    print("    prices with a light electron at rest:", [(q, int((abs(np.linalg.eigvalsh(wide(H0 + q*np.diag(s), s)[0])) < 1e-6).sum())) for q in (6.8, 6.2, 5.8, 5.0)])
    print(f"    price {p:.3f}, no light: lowest levels {np.round(ev[:6], 5)}; mark kept to {big(h@m - m@h):.0e}; the table with steps to neighbors only, same price: {np.round(np.sort(abs(np.linalg.eigvalsh(H0 + p*np.diag(s))))[:6], 3)}")
    T.V = T.V*np.exp(1j*ph); HL = T.at() + p*np.diag(s); print("    with phases of light up to 1 radian: own adjoint to", f"{big(HL - HL.conj().T):.0e}", end="; "); h, V, g = wide(HL, s); m = G@(np.eye(len(V)) - V)/2
    Xi = np.linalg.inv(h) - .5*np.diag(s); print(f"mark kept to {big(h@m - m@h):.0e}; answer to a slow push, less the voxel's own part, keeps the plain hand to {big(Xi@G - G@Xi)/big(Xi):.0e} of its largest entry; {time.time() - t0:.0f} s")
