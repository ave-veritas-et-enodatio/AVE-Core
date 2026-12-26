"""Q2514. A block of foam whose walls carry a load, between two even half-spaces of foam. How far should its seams follow so that least comes back, for waves that come straight in and for waves that come at an angle?

Slices one cube thick (14 walls). The even half-spaces enter through their end response (repeated doubling); power is counted with both polarizations.
"""
from lr_foam_lib import *


def slices(f, k, lnC, lnL, M):
    D = f.turn(k); K = (D.conj().T * np.exp(-lnL)) @ D; n = 14
    return [K[n * m:n * m + n, n * m:n * m + n] for m in range(M)], [K[n * m:n * m + n, n * (m + 1):n * (m + 1) + n] for m in range(M - 1)], [np.exp(lnC[n * m:n * m + n]) for m in range(M)]


def end_response(E, H0, H1):
    """Response of the last slice of an even half-space that runs on through H1 (Sancho and others)."""
    a, b = H1.copy(), H1.conj().T.copy(); e = H0.copy(); es = H0.copy(); I = np.eye(len(H0))
    for _ in range(200):
        g = np.linalg.solve(E * I - e, np.hstack([a, b])); ga, gb = g[:, :len(H0)], g[:, len(H0):]; es = es + a @ gb; e = e + a @ gb + b @ ga; a, b = a @ ga, b @ gb
        if max(abs(a).max(), abs(b).max()) < 1e-15: break
    return np.linalg.inv(E * I - es)


def sent_back(theta, k, xC, xL, depth=4, pad=2, phi=0.):
    """Power that comes back when one unit comes in with each of the two polarizations."""
    M = depth + 2 * pad; f = Foam(1, 1, M); lo, hi = 2 * pad - .25, 2 * (pad + depth) - .25                                              # the block, in half edges; the edges lie between layers
    kv = k * np.array([math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)]); w = Foam(1, 1, 1).modes(kv)[0][2:4].mean(); E = w * w + 1e-11j; side = np.array([kv[0], kv[1], 0.])
    zero = np.zeros; H, U, _ = slices(f, side, zero(f.nw), zero(f.ns), M); H0, H1 = H[M // 2], U[M // 2]
    inw = lambda z: (z > lo) & (z < hi)
    lc, ll = np.where(inw(f.wall_at[:, 2]), math.log1p(xC), 0.), np.where(inw(f.seam_at[:, 2]), math.log1p(xL), 0.)
    H, U, C = slices(f, side, lc, ll, M); n = 14; A = np.zeros((n * M, n * M), complex)
    for m in range(M): A[n * m:n * m + n, n * m:n * m + n] = np.diag(E * C[m]) - H[m]
    for m in range(M - 1): A[n * m:n * m + n, n * m + n:n * m + 2 * n] = -U[m]; A[n * m + n:n * m + 2 * n, n * m:n * m + n] = -U[m].conj().T
    gR = end_response(E, H0, H1); gL = end_response(E, H0, H1.conj().T); sR = H1 @ gR @ H1.conj().T; sL = H1.conj().T @ gL @ H1
    A[:n, :n] -= sL; A[-n:, -n:] -= sR; G = np.linalg.solve(A, np.eye(n * M)[:, -n:])[:n]; GL, GR = 1j * (sL - sL.conj().T), 1j * (sR - sR.conj().T)
    return float(2 - np.real(np.trace(GL @ G @ GR @ G.conj().T)))


def follow(theta, k, x=.05, phi=0.):
    r = np.linspace(-1.5, 1.5, 13); p = np.array([sent_back(theta, k, x, x * v, phi=phi) for v in r]); i = int(np.clip(p.argmin(), 1, len(r) - 2)); a, b, _ = np.polyfit(r[i - 1:i + 2], p[i - 1:i + 2], 2)
    return -b / (2 * a), p


if __name__ == "__main__":
    k = .4 / WIDTH; out = {"nothing changed: power back, straight in and at 60 degrees": [sent_back(0., k, 0., 0.), sent_back(math.pi / 3, k, 0., 0.)]}
    for deg in (0, 15, 30, 45, 60):
        t = math.radians(deg); best, p = follow(t, k); T = math.tan(t) ** 4
        out["%d degrees" % deg] = {"share by which the seams follow, for least back": best, "law": (1 - T) / (1 + T), "power back over x^2/4 at shares -1.5, -1.25, ... 1.5": list(p / .05 ** 2 * 4)}
    out["45 and 60 degrees, turned 45 degrees round the axis"] = [follow(math.radians(d), k, phi=math.pi / 4)[0] for d in (45, 60)]
    out["straight in and 45 degrees, waves twice as long"] = [follow(math.radians(d), k / 2)[0] for d in (0, 45)]
    save("slab", out)
