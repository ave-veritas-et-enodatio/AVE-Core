"""Does the end of a line with two wires (the table of joint/jo_common.py, sections 9PG and 9CR) carry a mark that one half has and the other has not?
On Kelvin's foam, folded to one voxel: 24 places, four kinds.
(a) what is kept at a voxel, that is every 96 by 96 table that commutes with all steps at once; (b) the one trade that tells the two halves apart, and what it allows;
(c) if only what it allows is left: the weightless waves and their hands."""
import os, sys, itertools
os.environ.setdefault("AVE_SCRIPTS", "/home/user/ave-core/research/2026-12-23_spherical-voxel-working-scripts"); os.environ.setdefault("JO_OUT", "/tmp/mark/out"); os.makedirs("/tmp/mark/out", exist_ok=True)
sys.path.insert(0, os.environ["AVE_SCRIPTS"] + "/joint")
import numpy as np, scipy.linalg as sl
import jo_common as jo
te = jo.te; rng = np.random.default_rng(3)
foam = te.Foam(*te.kelvin(3)); pl = jo.Places(foam); _, name = jo.one_voxel(foam, pl); side = foam.side/3
b = 2*np.pi*np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)/side
small = lambda **kw: jo.fold(pl.table(**kw), name, 24, foam.n)
n = 24; S = jo.swap_all(n, -1); s = np.diag(np.r_[np.ones(2*n), -np.ones(2*n)]); G = 1j*S@s
P = float(sys.argv[1]) if len(sys.argv) > 1 else None
full0 = small(price=0.); e = -np.linalg.eigvals(s@full0.at()); top = np.sort(e[abs(e.imag) < 1e-5].real)[::-1]; print("balances from the top:", np.round(top[:6], 4)); P = top[0]
full = small(price=P)

def kept(tab, tries=6):
    """dimension of what commutes with the table at all wave numbers, voxel by voxel"""
    k0 = rng.normal(size=3)*2; H = tab.at(k0); w, v = np.linalg.eigh(H); groups = np.split(np.arange(len(w)), np.flatnonzero(np.diff(w) > 1e-7) + 1)
    basis = [np.outer(v[:, i], v[:, j].conj()) for g in groups for i in g for j in g]; M = []
    for _ in range(tries):
        K = tab.at(rng.normal(size=3)*2); M.append(np.stack([(B@K - K@B).ravel() for B in basis], 1))
    A = np.concatenate(M); sv = np.linalg.svd(A.conj().T@A, compute_uv=False); return len(basis), int((sv < 1e-10*sv[0]).sum())
print("(a) what is kept at a voxel, all steps and the price at its balance:", kept(full), "(unknowns, dimension); one means nothing but the count of charge")
for nm, kw in (("price alone", dict(price=1., walk=(0, 0), tie=(0, 0), cut=0.)), ("steps in the same wire", dict(price=0., walk=(1, 1), tie=(0, 0), cut=0.)), ("changes of wire", dict(price=0., walk=(0, 0), tie=(1, 1), cut=0.)), ("cuts alone", dict(price=0., walk=(0, 0), tie=(0, 0), cut=1.))):
    H = small(**kw).at(rng.normal(size=3)); print(f"(b) the trade 'an end here' for 'no opposite end here', against {nm:24s} commutes {abs(G@H - H@G).max():.0e}, anticommutes {abs(G@H + H@G).max():.0e}")
cuts = small(price=0., walk=(0, 0), tie=(0, 0), cut=1.); print("    kept at a voxel with cuts alone:", kept(cuts))
g, U = np.linalg.eigh((G + G.conj().T)/2 if abs(G - G.conj().T).max() < 1e-9 else G); up = U[:, g > 0]
low = []
for k in rng.normal(size=(40, 3))*3: low.append(np.sort(abs(np.linalg.eigvalsh(up.conj().T@cuts.at(k)@up)))[:4])
print("(c) one half alone, cuts only: four lowest sizes at 40 waves, smallest and largest", np.round(np.min(low, 0), 4), np.round(np.max(low, 0), 4), "; at rest", np.round(np.sort(abs(np.linalg.eigvalsh(up.conj().T@cuts.at()@up)))[:8], 4))
np.savez("/tmp/mark/out/mark.npz", up=up, b=b)
