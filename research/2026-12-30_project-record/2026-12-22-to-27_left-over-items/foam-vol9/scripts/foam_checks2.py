"""Second set of checks.
 1. Volume 9's bond taken at its word: a matched line with one delay, joined at a node that stores
    nothing, scatter S = (2/n)J - 1. Count the long waves on its own nets and on foam frames.
 2. Uneven foam: all parts alike against area over gap. Speed of light's two waves by direction.
 3. The two readings (lines along seams, lines through walls) give the same rates.
 4. How evenly a steady field passes an uneven foam, alike parts against area over gap.
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import foam_waves as fw

rng = np.random.default_rng(7)
dirs = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 1, 1], [.3, .5, .81], [-.6, .2, .77]], float)
dirs = dirs / np.linalg.norm(dirs, axis=1)[:, None]


def tlm_modes(nn, bonds, box, q):
    """bonds: (i, j, shift) i->j. Arrivals on directed bonds. One step = scatter then connect."""
    ne = len(bonds)
    N = 2 * ne
    at = [[] for _ in range(nn)]
    for k, (i, j, s) in enumerate(bonds):
        at[i].append(2 * k)      # port of bond k at i
        at[j].append(2 * k + 1)  # port of bond k at j
    S = np.zeros((N, N), complex)
    for ports in at:
        n = len(ports)
        for a in ports:
            for b in ports:
                S[a, b] = 2 / n - (a == b)
    C = np.zeros((N, N), complex)
    for k, (i, j, s) in enumerate(bonds):
        ph = np.exp(1j * np.dot(q, np.array(s) * box))
        C[2 * k + 1, 2 * k] = np.conj(ph)   # leaves i, arrives at j
        C[2 * k, 2 * k + 1] = ph
    ev = np.linalg.eigvals(C @ S)
    assert abs(abs(ev) - 1).max() < 1e-9
    return np.sort(np.angle(ev))


def count_tlm(nn, bonds, box, dirs, q0=0.02):
    res = []
    for n in dirs[:5]:
        a1 = tlm_modes(nn, bonds, box, q0 * n)
        a2 = tlm_modes(nn, bonds, box, q0 / 2 * n)
        p1 = np.sort(a1[(a1 > 1e-7) & (a1 < np.pi / 2)])
        p2 = np.sort(a2[(a2 > 1e-7) & (a2 < np.pi / 2)])
        m = min(len(p1), len(p2), 8)
        soft = np.abs(p1[:m] / p2[:m] - 2) < 0.05
        res.append((int(soft.sum()), [round(float(x) / (q0 / 2), 4) for x in p2[:m][soft]]))
    return res


print("== 1. matched lines and joints that store nothing (Volume 9's bond at its word)")
for kind in ("diamond", "srs"):
    pos, bonds, d = fw.net(kind)
    r = count_tlm(len(pos), bonds, np.ones(3), dirs)
    print(f"{kind:24s} long waves {[x[0] for x in r]}  speed over the line's own speed "
          f"{[round(v / d, 4) for x in r for v in x[1]]}  (1/sqrt3 = {1/np.sqrt(3):.4f})")
sup = np.array(list(itertools.product((0, 1), repeat=3)))
bcc = np.array([[0, 0, 0], [.5, .5, .5]])
kel = fw.Foam(np.concatenate([bcc + s for s in sup]) + 0.013, [2, 2, 2])
une = fw.Foam(rng.random((40, 3)), [1, 1, 1])
for name, f in (("Kelvin frame", kel), ("uneven frame", une)):
    ends = [[] for _ in range(f.ns)]
    for ti, fi, s, sh in f.tet_tri:
        ends[fi].append((ti, s, np.array(sh)))
    bonds = []
    for a, b in ends:
        # corner a's own simplex sits at -sh from the seam's reference
        bonds.append((a[0], b[0], tuple(int(x) for x in (a[2] - b[2]))))
    r = count_tlm(f.nc, bonds, f.box, dirs)
    print(f"{name:24s} long waves {[x[0] for x in r]}  speeds {[v for x in r for v in x[1]]}")


def polygon_area(pts):
    pts = np.unique(np.round(np.array(pts), 12), axis=0)
    c = pts.mean(0)
    u, s, vt = np.linalg.svd(pts - c)
    xy = (pts - c) @ vt[:2].T
    o = np.argsort(np.arctan2(xy[:, 1], xy[:, 0]))
    x, y = xy[o].T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


print("\n== 2 to 4. uneven foams")
for N in (40, 80):
    f = fw.Foam(rng.random((N, 3)), [1, 1, 1])
    g = f.geometry()
    seam_cor = [[] for _ in range(f.ns)]
    for ti, fi, s, sh in f.tet_tri:
        seam_cor[fi].append(f.corner_pos[ti] - np.array(sh) * f.box)
    wall_pts = [[] for _ in range(f.nw)]
    for fi, ei, s, sh in f.tri_edge:
        for x in seam_cor[fi]:
            wall_pts[ei].append(x - np.array(sh) * f.box)
    A = np.array([polygon_area(p) for p in wall_pts])
    d, T, L = g["dist"], g["tri_area"], g["seam_len"]
    print(f"bubbles {N}: volume check sum A d/3 = {(A * d).sum() / 3:.10f}, seams L T check {(L * T).sum() / 3:.10f}")

    def speeds(Mw, Ks, q0=0.02):
        out = []
        for n in dirs:
            d1 = f.d(q0 * n)[1]
            X = np.sqrt(Ks)[:, None] * d1 / np.sqrt(Mw)[None, :]
            w = np.linalg.eigvalsh(X.conj().T @ X)
            w = w[w > 1e-9 * w[-1]][:2]
            out.append(np.sqrt(w) / q0)
        return np.array(out)

    al = speeds(np.ones(f.nw), np.ones(f.ns))
    ag = speeds(A / d, L / T)
    print(f"   alike parts:   speeds {al.min():.4f} to {al.max():.4f} (spread {np.ptp(al)/al.mean():.1%}), "
          f"two waves apart by up to {np.max(np.ptp(al, axis=1)/al.mean(1)):.2%}")
    print(f"   area over gap: speeds {ag.min():.6f} to {ag.max():.6f} (spread {np.ptp(ag)/ag.mean():.1e}), light's speed put in 1")
    # duality: seam reading
    q = np.array([.7, -.4, .9])
    d1 = f.d(q)[1]
    X = np.sqrt(L / T)[:, None] * d1 / np.sqrt(A / d)[None, :]
    e1 = np.linalg.eigvalsh(X.conj().T @ X)
    e2 = np.linalg.eigvalsh(X @ X.conj().T)
    k = min(np.sum(e1 > 1e-9 * e1[-1]), np.sum(e2 > 1e-9 * e2[-1]))
    print(f"   lines through walls against lines along seams: {np.sum(e1 > 1e-9*e1[-1])} and {np.sum(e2 > 1e-9*e2[-1])} waves, "
          f"largest difference of rates {abs(e1[-k:] - e2[-k:]).max()/e1[-1]:.1e}")
    # steady even field: what is left over at each bubble
    E = np.array([.36, .48, .8])
    d0 = f.d(np.zeros(3))[0].real
    drop = g["dvec"] @ E
    sgn = np.sign(np.einsum("ij,ij->i", d0, d0))
    for lab, C in (("alike", np.ones(f.nw)), ("area over gap", A / d)):
        left = d0.T @ (C * drop)
        inflow = 0.5 * np.abs(d0).T @ (C * np.abs(drop))
        print(f"   even field, {lab:13s}: left over at a bubble, rms over what passes it {np.sqrt(np.mean((left/inflow)**2)):.1e}")
