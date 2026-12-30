"""Third set of checks, on Kelvin's foam and on an uneven one, area-over-gap parts, lines along seams
(electric number on each seam, magnetic flux through each wall).
 a. Circular light along a seam: do the three walls round it run in three-phase?
 b. What do four seams add to at a corner, and a voxel's walls add to?
 c. Energy: half in the seams, half in the walls?
 d. One unit of line cut along one seam: what is left at the corners?
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import foam_waves as fw
from foam_checks2 import polygon_area


def parts(f):
    g = f.geometry()
    seam_cor = [[] for _ in range(f.ns)]
    for ti, fi, s, sh in f.tet_tri:
        seam_cor[fi].append(f.corner_pos[ti] - np.array(sh) * f.box)
    wall_pts = [[] for _ in range(f.nw)]
    for fi, ei, s, sh in f.tri_edge:
        for x in seam_cor[fi]:
            wall_pts[ei].append(x - np.array(sh) * f.box)
    A = np.array([polygon_area(p) for p in wall_pts])
    mid = np.array([np.unique(np.round(p, 9), axis=0).mean(0) for p in wall_pts])
    return A, g["dist"], g["tri_area"], g["seam_len"], g["dvec"], mid, seam_cor


def light(f, k):
    A, d, T, L, dvec, mid, seam_cor = parts(f)
    d0, d1, d2 = f.d(k)
    rA, rT = np.sqrt(d / A), np.sqrt(L / T)          # magnetic store d/A per wall, electric T/L per seam
    X = rT[:, None] * d1 * rA[None, :]
    w, v = np.linalg.eigh(X.conj().T @ X)
    keep = np.where(w > 1e-9 * w[-1])[0][:2]
    om = np.sqrt(w[keep])
    b = v[:, keep] / rA[:, None]                     # flux through walls
    dflux = (d1 @ ((d / A)[:, None] * b)) / (-1j * om)  # electric flux along seams from the walls' sum
    return om, b, dflux, (A, d, T, L, dvec, mid, seam_cor), (d0, d1, d2)


sup = np.array(list(itertools.product((0, 1), repeat=3)))
bcc = np.array([[0, 0, 0], [.5, .5, .5]])
rng = np.random.default_rng(3)
kel = fw.Foam(np.concatenate([bcc + s for s in sup]) + 0.013, [2, 2, 2])
une = fw.Foam(rng.random((40, 3)), [1, 1, 1])
for name, f, k in (("Kelvin", kel, 0.02 * np.array([1, 1, 0]) / np.sqrt(2)), ("uneven", une, 0.02 * np.array([.36, .48, .8]))):
    om, b, D, (A, d, T, L, dvec, mid, seam_cor), (d0, d1, d2) = light(f, k)
    print(f"== {name}: rates over k: {om/np.linalg.norm(k)}")
    n = dvec / d[:, None]
    # uniform-field fit of each of the two waves, then make a circular one
    # phase convention: wall value belongs to the wall's first bubble; strip exp(ikx) of that bubble
    base = f.p[[e[0][0] for e in f.edges]]
    B = []
    for m in range(2):
        y = b[:, m] * np.exp(-1j * (mid - base) @ k * 0) * np.exp(0j)
        # strip the bubble phase: numbers are periodic parts with shift phases, so multiply by exp(-ik.(base)) convention
        best = None
        for sgn in (1, -1, 0):
            yy = y * np.exp(1j * sgn * (base @ k))
            M = A[:, None] * n * np.exp(1j * ((mid - (0 if sgn == 0 else 0)) @ k) * 0)[:, None]
            sol, *_ = np.linalg.lstsq(M.astype(complex), yy, rcond=None)
            r = np.linalg.norm(M @ sol - yy) / np.linalg.norm(yy)
            best = (r, sol) if best is None or r < best[0] else best
        B.append(best)
    print("   an even field fits the walls' flux to", [f"{x[0]:.1e}" for x in B], "(first order in k times size)")
    B1, B2 = B[0][1], B[1][1]
    kh = k / np.linalg.norm(k)
    e1 = np.cross(kh, [0.123, 0.456, 0.789]); e1 /= np.linalg.norm(e1)
    e2 = np.cross(kh, e1)
    target = (e1 + 1j * e2) / np.sqrt(2)
    co = np.linalg.lstsq(np.column_stack([B1, B2]), target, rcond=None)[0]
    bc, Dc = b @ co, D @ co
    # seam most nearly along k
    tdir = np.array([c[1] - c[0] for c in seam_cor])
    tdir /= np.linalg.norm(tdir, axis=1)[:, None]
    s = int(np.argmax(np.abs(tdir @ kh) - 1e-3 * (L < 0.2 * L.mean())))
    rows = [(ei, sg, np.array(sh)) for fi, ei, sg, sh in f.tri_edge if fi == s]
    val = np.array([sg * bc[ei] / A[ei] * np.exp(1j * k @ (sh * f.box)) for ei, sg, sh in rows])
    nn = np.array([sg * n[ei] for ei, sg, sh in rows])
    ang = np.degrees(np.unwrap(np.arctan2(nn @ e2, nn @ e1)))
    ph = np.degrees(np.angle(val))
    order = np.argsort(ang % 360)
    da = np.diff(np.append(ang[order], ang[order][0]) % 360) % 360
    dp = np.diff(np.append(ph[order], ph[order][0]) % 360) % 360
    print(f"   seam along the light: cos {abs(tdir[s] @ kh):.4f}; walls stand at {np.round(da, 2)} degrees, "
          f"their fluxes run {np.round(dp, 2)} degrees apart; sizes {np.round(abs(val)/abs(val).max(), 3)}")
    hsum = sum(sg * d[ei] / A[ei] * bc[ei] * np.exp(1j * k @ (sh * f.box)) for ei, sg, sh in rows)
    hmax = max(abs(d[ei] / A[ei] * bc[ei]) for ei, sg, sh in rows)
    print(f"   sum of the three (flux times gap over area) over the largest: {abs(hsum)/hmax:.1e}")
    print(f"   four seams at a corner add to {abs(d2 @ Dc).max()/abs(Dc).max():.1e} of the largest; "
          f"a voxel's walls add to {abs(d0.conj().T @ bc).max()/abs(bc).max():.1e}")
    Ue = np.sum(L / T * abs(Dc) ** 2)
    Um = np.sum(d / A * abs(bc) ** 2)
    print(f"   energy: seams {Ue/(Ue+Um):.6f}, walls {Um/(Ue+Um):.6f}")
    # d. one unit cut along one seam
    d2r = f.d(np.zeros(3))[2].real
    one = np.zeros(f.ns); one[s] = 1
    left = d2r @ one
    print(f"   one unit on one seam leaves {left[np.abs(left) > 1e-9]} at its ends, nothing at the other {np.sum(np.abs(left) < 1e-9)} corners")
