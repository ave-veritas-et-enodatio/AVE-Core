"""Simple cubic with the two-state unit at half a turn (four four-part copies): the sign table of the
run-backwards-even clean links, and single objects seated on cubes and on squares."""
import numpy as np, io, contextlib, itertools
with contextlib.redirect_stdout(io.StringIO()):
    import f_sc_two_state as S
np.set_printoptions(precision=4, suppress=True, linewidth=170)
sites, idx, E3, I2, k0 = S.sites, S.idx, S.E3, S.I2, S.k0
eps = np.array([(-1.0) ** s.sum() for s in sites])
lev = sum(eps[i] * S.fam["level on a sphere (8)"][i] for i in range(8))
def plane(i, j):
    h = np.zeros((16, 16), complex)
    for a in sites:
        for sj in (1, -1):
            S.add(h, a, E3[i] + sj * E3[j], (-1.0) ** a.sum() * I2 / 2, k0)
    return h
P = {"xy": plane(0, 1), "yz": plane(1, 2), "zx": plane(0, 2)}
mats = [lev, P["xy"], P["yz"], P["zx"]]
names = ["two-colour level", "two-colour sign on second-neighbour hops in xy squares", "... in yz squares", "... in zx squares"]
for nm, M in zip(names, mats):
    R, L, rem = S.split(M)
    print(f"{nm:58s} clean: {np.abs(M - R).max() < 1e-9}")
comm = max(np.abs(A @ B - B @ A).max() for A in mats for B in mats)
print("the four commute with one another to", f"{comm:.1e}")
# common eigen-decomposition: signs of each on the four copies
rng = np.random.default_rng(0); w = rng.normal(size=4)
ev, U = np.linalg.eigh(sum(x * M for x, M in zip(w, mats)))
table = np.array([[np.real(U[:, c].conj() @ M @ U[:, c]) for M in mats] for c in range(16)])
# group by sign of the level (take the +level half) and unique rows
rows = sorted({tuple(np.round(r / r[0], 3)) for r in table if abs(r[0]) > 1e-6})
print("sign table (columns: level, xy, yz, zx) for the four copies, relative to the level's own sign:")
for r in rows: print("   ", r)
def rates(M): return np.round(S.rates(S.split(M)[0]), 4)
print("cube-seated two-colour level (felt evenly through a cube's four same-colour corners) = 2 level + (xy+yz+zx):", rates(2 * lev + P["xy"] + P["yz"] + P["zx"]))
print("sphere level minus the cube mean = level - (2 level + sum)/8:", rates(lev - (2 * lev + P["xy"] + P["yz"] + P["zx"]) / 8))
print("square-seated two-colour level, squares normal to z only = 2 level + xy:", rates(2 * lev + P["xy"]))
wts = (0.2, 0.7, 1.9)
print("square-seated levels with weights", wts, "for squares normal to z, x, y:", rates(wts[0] * (2 * lev + P["xy"]) + wts[1] * (2 * lev + P["yz"]) + wts[2] * (2 * lev + P["zx"])), " (4w each, and 4 times their sum)")
