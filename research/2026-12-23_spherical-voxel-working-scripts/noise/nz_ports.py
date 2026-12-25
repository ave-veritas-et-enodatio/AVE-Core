"""Q860 and Q861: what one electron does at the ports of its voxel, against the jitter that is there anyway. Writes out/ports.json.

A contact holds a number of lines n. Energy (U/2) sum n^2 + (J/2) sum (twist round a ring)^2, and sqrt(J/U) = 1/(4 pi alpha) (section 9FB). Lowest state: <n n+> = 1/2 sqrt(J/U) sqrt(M), M = R R+, R: contacts against rings.
Averaged softly over a time T, a bell curve of width T, each wave counts with exp(-(rate T)^2).
First way: every contact and ring of the net, from the builder of section 9FB (equal/eq_work.py). Second way, four ports: the closed form of light's rates there, sqrt(UJ) sqrt(16 - |sum over ports of exp(i k d)|^2), twice."""
import json, math, os, sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "equal"))
from eq_work import net, rings

FAST = {"cubic": 1., "four-port": 4 / math.sqrt(3)}                                                # light's speed over d sqrt(UJ)


def grids(name, N):
    """Matrices places x contacts and contacts x rings for N^3 wave vectors, shifted off the middle of the zone. The cell is the cubic one."""
    a, P, C, n = net(name); Q = rings(P, C, n); q = (np.arange(N) + .5) * 2 * math.pi / N; K = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3)
    E = np.zeros((len(K), len(P), len(C)), complex); R = np.zeros((len(K), len(C), len(Q)), complex); ph = lambda s: np.exp(-1j * K @ np.array(s, float))
    for c, (i, j, s, v) in enumerate(C): E[:, i, c] -= 1; E[:, j, c] += ph(s)
    for r, way in enumerate(Q):
        for c, h, u in way: R[:, c, r] += u * ph(h)
    return a, P, C, K, E, R


def jitter(name, N, alpha, T):
    """Mean square of lines on a contact for each averaging time T (in hop times), the same for the sum over all ports of a voxel, and the electron's own share of a port."""
    a, P, C, K, E, R = grids(name, N); V, s, _ = np.linalg.svd(R, full_matrices=False); pre = 1 / (8 * math.pi * alpha); port, sums = [], []
    for t in T:
        w = pre * s * np.exp(-(s / FAST[name] * t) ** 2); cov = (V * w[:, None, :]) @ V.conj().transpose(0, 2, 1); port.append(float(np.einsum("kii->", cov).real / len(K) / len(C))); sums.append(float(np.abs(np.einsum("kpc,kcd,kpd->", E, cov, E.conj())) / len(K) / len(P)))
    own = np.linalg.solve(E @ E.conj().transpose(0, 2, 1), E)                                      # lines on every contact for one unit on a place
    share = [abs(float(own[:, i, c].mean().real)) for c, (i, j, _, _) in enumerate(C)]            # at the end where the contact leaves the place
    return np.array(port), np.array(sums), float(np.mean(share)), float(np.ptp(share))


def closed(alpha, T, N=60):
    """Four ports, second way: light's rates in closed form over the zone of the smallest cell."""
    d = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3); A = np.array([d[0] - d[3], d[1] - d[3], d[2] - d[3]]); B = 2 * math.pi * np.linalg.inv(A).T; q = (np.arange(N) + .5) / N
    k = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3) @ B; s = np.sqrt(16 - np.abs(np.exp(1j * k @ d.T).sum(1)) ** 2); return np.array([(s * np.exp(-(s / FAST["four-port"] * t) ** 2)).mean() / 2 / (8 * math.pi * alpha) for t in T])


def far(alpha, N=96, steps=(0, 1, 2, 3, 4)):
    """Four ports, along one port's direction: the electron's own lines on the contacts at r = 1/2 + 4 n hops, against their jitter averaged over the time light needs for r. Smallest cell, one contact in line with the direction."""
    d = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3); A = np.array([d[0] - d[3], d[1] - d[3], d[2] - d[3]]); B = 2 * math.pi * np.linalg.inv(A).T; q = np.fft.fftfreq(N); q = q + .5 / N
    k = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1).reshape(-1, 3) @ B; g = np.exp(-1j * k @ d.T).sum(1)       # one unit on place A at the origin; places B at d_j
    # potentials: 4 fA - g* fB = 1, 4 fB - g fA = 0 (g = sum exp(-i k d_j)); lines from A at x to B at x + d_0: fA(x) - fB(x + d_0)
    det = 16 - np.abs(g) ** 2; fA, fB = 4 / det, g / det; s = np.sqrt(det); out = []
    for n in steps:
        x = 4 * n * d[0]; r = .5 + 4 * n; e = np.exp(1j * k @ x); own = float((e * (fA - fB * np.exp(1j * k @ d[0]))).mean().real); T = r; jit = float((s * np.exp(-(s / FAST["four-port"] * T) ** 2)).mean() / 2 / (8 * math.pi * alpha))
        out.append({"distance, hops": r, "own lines": own, "own lines, Coulomb": 1 / (4 * math.pi * r * r) * 3 / (4 * 3 * math.sqrt(3) / 16), "jitter": math.sqrt(jit), "dB": 20 * math.log10(own / math.sqrt(jit))})
    return out


if __name__ == "__main__":
    out = {}; T = [0., 1., 2., 3., 4., 6., 8., 12., 16.]
    for name, N in (("four-port", 10), ("four-port", 14), ("cubic", 24), ("cubic", 32)):
        for inv in (137.036, 115.):
            p, s, share, spread = jitter(name, N, 1 / inv, T); rms = np.sqrt(p)
            f = lambda t: math.sqrt(jitter(name, N, 1 / inv, [t])[0][0]) - share / 10
            o = {"jitter of one port, lines": float(rms[0]), "own share of a port": share, "spread of that among ports": spread, "share under the jitter, dB": 20 * math.log10(rms[0] / share), "mean square of the sum over all ports, over that of one port": float(s[0] / p[0]),
                 "T, hop times": T, "jitter averaged over T": rms.tolist(), "times T^2": (rms * np.array(T) ** 2).tolist()}
            if N in (10, 24): o["share 20 dB above after, hop times"] = brentq(f, 2, 15, xtol=1e-3)
            out["%s N=%d 1/alpha=%g" % (name, N, inv)] = o; print(name, N, inv, {k: v for k, v in o.items() if not isinstance(v, list)}, "\n   T^2 x jitter", np.round(o["times T^2"], 4), flush=True)
    c = {inv: np.sqrt(closed(1 / inv, T)) for inv in (137.036, 115.)}; out["four-port, closed form"] = {str(i): x.tolist() for i, x in c.items()}; print("closed", {i: np.round(x, 5) for i, x in c.items()})
    t20 = {str(inv): brentq(lambda t: math.sqrt(closed(1 / inv, [t])[0]) - .025, 2, 15) for inv in (137.036, 115.)}; out["four-port, closed form, 20 dB after"] = t20; print(t20)
    out["smooth vacuum: T^2 x jitter, four ports"] = {str(inv): 4 / math.sqrt(3) * math.sqrt(inv / (48 * math.pi ** 3)) for inv in (137.036, 115.)}; print(out["smooth vacuum: T^2 x jitter, four ports"])
    out["own lines against jitter, T = the time light needs"] = {str(n): far(1 / 137.036, n) for n in (64, 96)}; out["smooth vacuum, 3 pi alpha, dB"] = 10 * math.log10(3 * math.pi / 137.036)
    for n in (64, 96): print(n, [(x["distance, hops"], round(x["own lines"], 6), round(x["own lines, Coulomb"], 6), round(x["dB"], 2)) for x in out["own lines against jitter, T = the time light needs"][str(n)]])
    out["any lossless circuit of light's impedance: its charge at rest jitters by, electrons"] = 1 / math.sqrt(8 * math.pi / 137.036); print(out["any lossless circuit of light's impedance: its charge at rest jitters by, electrons"])
    print(out["smooth vacuum, 3 pi alpha, dB"]); json.dump(out, open(os.path.join(HERE, "out", "ports.json"), "w"), indent=1)
