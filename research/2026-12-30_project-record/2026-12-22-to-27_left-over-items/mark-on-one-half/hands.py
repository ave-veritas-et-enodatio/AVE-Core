"""With cuts alone each of the two marked halves runs by itself. Where is it weightless, and with which hand?  Every crossing at nought is found by going downhill from many starts, its hand from the slopes."""
import os, sys
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out")
sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, scipy.optimize as so
import jo_common as jo
te = jo.te; rng = np.random.default_rng(5); foam = te.Foam(*te.kelvin(3)); pl = jo.Places(foam); _, name = jo.one_voxel(foam, pl)
z = np.load("/tmp/mark/out/mark.npz"); up, b = z["up"], z["b"]; cuts = jo.fold(pl.table(price=0., walk=(0, 0), tie=(0, 0), cut=1.), name, 24, foam.n)
h = lambda k: up.conj().T@cuts.at(k)@up
lev = np.array([np.linalg.eigvalsh(h(k)) for k in rng.uniform(-.5, .5, (300, 3))@b]); w = lev.shape[1]
print("levels of one half:", w, "; over 300 waves: highest filled", round(lev[:, w//2-1].max(), 4), ", lowest empty", round(lev[:, w//2].min(), 4), "; levels at rest", np.unique(np.round(np.linalg.eigvalsh(h(np.zeros(3))), 4)))
f = lambda k: np.linalg.eigvalsh(h(k))[w//2] - np.linalg.eigvalsh(h(k))[w//2-1]
best = [so.minimize(f, k, method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-10, maxiter=1500)) for k in rng.uniform(-.5, .5, (24, 3))@b]
print("least gap in the middle, 24 starts:", np.sort([round(float(x.fun), 6) for x in best])[:12])
