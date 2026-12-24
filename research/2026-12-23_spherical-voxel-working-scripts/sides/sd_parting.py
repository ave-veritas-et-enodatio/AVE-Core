"""Why light's two straight-polarized waves part on a balanced film, and why left- and right-turning light do not at first order. Theory found after the lines were fixed; written against the waves worked out in sd_light.py and sd_exact.py.

With the electric part on the surface and the magnetic part through voxels and gaps alike, a slow wave drives the average current; the surface bends away from it, and the charge that would pile up is driven back. For a wave number k the square of that work is k^2 a, where a is the integral over the film of f (-Laplace)^-1 f and f is the product of the outward direction along the current and along the wave.
  parting:  c = (a44 - aE) / (2 mu0),  a44 from f = nx ny, aE from f = (nx^2 - ny^2)/2, mu0 = 2/3 of the film's area; what the magnetic part adds is alike in every direction on a net with the cube's turns
  hand:     at first order in the bend it needs t(ij,k), the integral of ni nj (-Laplace)^-1 nk, which is alike under i <-> j; the cube's proper turns then leave it nothing
Usage: sd_parting.py covering <net> <grid> | ball <highest order> <points> | ways | gather          Writes <arguments>.json here."""
import glob, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "film"))
AREA_FOUR = 15.389                                                                               # area over radius squared of the balanced four-port film in one repeat, sections 9AN and 9AQ


def covering(net, grid):
    """On the triangles of the film folder, whose own unevenness is the error."""
    import scipy.sparse as sp
    from scipy.sparse.linalg import splu
    from fm_tests import Film
    s = Film(net, 0, grid); f = s.f; N = s.normals(); one = f.mass; K = s.flat(np.zeros(3)).real.tocsc(); lu = splu(sp.bmat([[K, sp.csc_matrix(one[:, None])], [sp.csc_matrix(one[None]), None]], format="csc"))
    def back(g): return lu.solve(np.r_[one * (g - (g * one).sum() / one.sum()), 0.])[:-1]
    def a(g): return float((one * (g - (g * one).sum() / one.sum()) * back(g)).sum())
    x, y, z = N.T; mu0 = 2 * s.area / 3; a44 = [a(x * y) / mu0 / s.R ** 2, a(y * z) / mu0 / s.R ** 2, a(z * x) / mu0 / s.R ** 2]; aE = [a((x * x - y * y) / 2) / mu0 / s.R ** 2, a((y * y - z * z) / 2) / mu0 / s.R ** 2, a((z * z - x * x) / 2) / mu0 / s.R ** 2]
    u = [back(q) for q in N.T]; t = np.array([[[(one * N[:, i] * N[:, j] * u[k]).sum() for k in range(3)] for j in range(3)] for i in range(3)]) / mu0 / s.R ** 2
    return {"net": net, "grid": grid, "area over radius squared": s.area / s.R ** 2, "a44 along the three": a44, "aE along the three": aE, "c": (np.mean(a44) - np.mean(aE)) / 2, "first order of the hand, largest entry": float(abs(t).max()), "square root of what the same entry could be": math.sqrt(max(a44) * max(a(q) / mu0 / s.R ** 2 for q in N.T))}


def ball(L, n):
    """On the ball of directions, to which the film is laid flat with a stretch known in closed form; the film covers it twice, alike."""
    from scipy.special import sph_harm_y
    z, wz = np.polynomial.legendre.leggauss(n); ph = (np.arange(2 * n) + .5) * math.pi / n; Z, P = np.meshgrid(z, ph, indexing="ij"); W = np.outer(wz, np.full(2 * n, math.pi / n)); s = np.sqrt(1 - Z ** 2); N = np.stack([s * np.cos(P), s * np.sin(P), Z], -1)
    c = np.array([[a, b, d] for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]) / math.sqrt(3); rho = 1 / np.prod([np.linalg.norm(N - q, axis=-1) for q in c], 0); A = 2 * (rho * W).sum(); out = {}; m = np.fft.fftfreq(2 * n, 1 / (2 * n)).astype(int)
    for name, f in (("a44", N[..., 0] * N[..., 1]), ("aE", (N[..., 0] ** 2 - N[..., 1] ** 2) / 2)):
        F = np.fft.fft(rho * f * W, axis=1); tot = 0.
        for l in range(1, L + 1):
            for q in range(-l, l + 1):
                if q % 2: continue
                y = sph_harm_y(l, q, np.arccos(z), 0.).real; tot += abs((y * F[:, q % (2 * n)] * np.exp(-1j * q * ph[0])).sum()) ** 2 / l / (l + 1)
        out[name] = 2 * tot / (2 * A / 3) * AREA_FOUR / A
    return {"highest order": L, "a44": out["a44"], "aE": out["aE"], "c": (out["a44"] - out["aE"]) / 2}


def ways():
    """How the parting goes with the wave's own direction, against a face diagonal: a net with the cube's turns leaves only one shape."""
    z, wz = np.polynomial.legendre.leggauss(200); ph = (np.arange(400) + .5) * math.pi / 200; Z, P = np.meshgrid(z, ph, indexing="ij"); W = np.outer(wz, np.full(400, 1 / 400) / 2).ravel(); s = np.sqrt(1 - Z ** 2); n = np.stack([s * np.cos(P), s * np.sin(P), Z], -1).reshape(-1, 3)
    a = np.stack([-n[:, 1], n[:, 0], 0 * n[:, 0]], 1); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(n, a); q = n ** 2; aa, bb, ab = (q * a * a).sum(1), (q * b * b).sum(1), (q * a * b).sum(1); part = 2 * np.hypot(aa - bb, 2 * ab); o = np.argsort(part); cum = np.cumsum(W[o])
    four = (n ** 4).sum(1) - .6
    return {"largest over a face diagonal": float(part.max()), "where": np.sort(abs(n[part.argmax()])).tolist(), "half of all directions have more than": float(part[o][np.searchsorted(cum, .5)]), "nine in ten have more than": float(part[o][np.searchsorted(cum, .1)]), "average of the fourth-order shape of the hand": float((four * W).sum()), "that shape on a cube axis, face and body diagonal": [.4, -.1, 1 / 3 - .6]}


def gather():
    return {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(os.path.join(HERE, "parting_*_*.json")) + glob.glob(os.path.join(HERE, "parting_ways.json")))}


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[int(x) if x.isdigit() else x for x in a[1:]]); json.dump(r, open(os.path.join(HERE, "parting_" + "_".join(a) + ".json" if a[0] != "gather" else "parting.json"), "w"), indent=1); print(json.dumps(r))
