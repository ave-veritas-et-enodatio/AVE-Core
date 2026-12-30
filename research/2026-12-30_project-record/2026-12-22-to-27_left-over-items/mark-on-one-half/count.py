"""Kelvin's foam, the wide steps: is the light electron at rest the only one? Least level against the wave's length over 2,500 waves, and at the corners of the range of waves."""
import os, sys
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out")
sys.dont_write_bytecode = True; sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, jo_common as jo
te = jo.te; foam = te.Foam(*te.kelvin(3)); pl = jo.Places(foam); _, name = jo.one_voxel(foam, pl); b = np.load("/tmp/mark/out/mark.npz")["b"]
s = np.r_[np.ones(48), -np.ones(48)]; zero = jo.fold(pl.table(price=0.), name, 24, foam.n)
def low(ks, p):
    H = np.array([zero.at(k) for k in ks]) + p*np.diag(s); u, sv, vh = np.linalg.svd(s[:, None]*H); h = s[:, None]*(np.eye(96) + u@vh); return np.abs(np.linalg.eigvalsh(h)).min(1), sv.min(1)
rng = np.random.default_rng(2); fr = rng.uniform(-.5, .5, (2500, 3)); ks = fr@b; grid = np.array(list(np.ndindex(3, 3, 3))) - 1
d = np.min([np.linalg.norm(ks - g@b, axis=1) for g in grid], 0)
for p in (6.0, 5.4, 4.8):
    e, g = np.concatenate([np.array(low(ks[i:i+250], p)) for i in range(0, 2500, 250)], 1); far = d > .8
    c = low(np.array([(.5, .5, .5), (.5, 0, 0), (0, .5, 0), (.25, .25, .25), (.25, .25, -.75), (.5, .5, 0)])@b, p)[0]
    print(f"price {p}: least level over waves longer than 0.8: {e[far].min():.2f} ({far.sum()} waves), over all, divided by the wave's length: {(e/d).min():.2f}; at corners {np.round(c, 2)}; the row's own gap at least {g.min():.2f}")
