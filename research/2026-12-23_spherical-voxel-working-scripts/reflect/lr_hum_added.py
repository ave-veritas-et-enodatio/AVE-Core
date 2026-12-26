"""Added after the lines were run. Why Q2505 and Q2506 miss in places, and what goes on in the first half of Q2507, which fails.

1. The law of Q2505 is for an endless chain; a ring of 240 cells is short for one or two ripples. Here the ring is repeated 16 times (Bloch phases).
2. The row of Q2506 was run at Gamma = 0.1, where the step's own cost already has a next term. Here at 0.01 and 0.03 as well.
3. Q2507 held each wall together with the seam to its right. Here the delay is shifted by a push instead, the same on walls and seams.
"""
from lr_hum import *


def hum_endless(lnC, lnL, P=16):
    """Hum per ring of an endless chain that repeats the ring: mean over Bloch phases."""
    n = len(lnC); B0 = table(lnC, lnL).astype(complex); e = 0.
    for p in range(P):
        B = B0.copy(); B[n - 1, 0] *= np.exp(2j * np.pi * (p + .5) / P); e += .5 * np.linalg.svd(B, compute_uv=False).sum() / P
    return e


def ripples_endless(N=240, s1=.02):
    j = np.arange(N); e0 = hum_endless(np.zeros(N), np.zeros(N)); out = {}
    for m in (1, 2, 3, 5, 40, 80):
        q = 2 * np.pi * m / N; got = (hum_endless(-s1 * np.cos(q * j), s1 * np.cos(q * (j + .5))) - e0) / (N * s1 ** 2 / 2); law = f_ohms(q) / np.pi
        out["%d ripples in 240 cells" % m] = [got, law, got / law - 1]
    return out


def rows():
    out = {}
    for G in (.01, .03, .1):
        s0 = 2 * math.atanh(G); r = []
        for M in (1, 2, 4, 8, 16):
            N = 2 * M * (240 // M); s = np.where((np.arange(N) // M) % 2 == 0, -s0 / 2, s0 / 2); e = (hum(-s, s) - hum(np.zeros(N), np.zeros(N))) / (N / (2 * M))
            r.append([M, e / G ** 2 * M, M / 2 - math.log(2) / (2 * math.pi)])
        out["Gamma = %g: M, found, law" % G] = r + ["largest miss %.4f" % max(abs(a - b) for _, a, b in r)]
    return out


def pushed_alike(N=200, top=.2, seed=2):
    """Steady counter-pull, less near the middle: E = hum + sum over walls and seams of (w0 - F(x)) ln(value). F is smooth and the same function for walls and seams."""
    w0 = hum(np.zeros(N), np.zeros(N)) / (2 * N); x = np.arange(N); F = lambda y: w0 * (1 - math.exp(-top)) * np.exp(-((y - N / 2) ** 2) / (2 * 20. ** 2))
    pull = np.concatenate([w0 - F(x), w0 - F(x + .5)]); rng = np.random.default_rng(seed); z = .1 * rng.normal(size=N); start = np.concatenate([-z, z])

    def f(v):
        e, pc, pl = hum(v[:N], v[N:], True); return e + pull @ v, pull - np.concatenate([pc, pl])
    r = minimize(f, start, jac=True, method="L-BFGS-B", options=dict(maxiter=6000, maxcor=60, ftol=1e-17, gtol=1e-12)); lc, ll = r.x[:N], r.x[N:]
    mid = lambda a: .5 * (a + np.roll(a, -1)); s = .5 * (ll - mid(lc)); free = s.mean()                      # ohms at a seam against the mean of its two walls; the overall value is free
    return {"steps downhill": r.nit, "rise at the top: wall, seam (overall value of the ohms taken off)": [lc[N // 2] + free, ll[N // 2] - free], "rise far away": [lc[0] + free, ll[0] - free],
            "ohms uneven: start, end": [z.std(), (s - free).std()], "start over end": z.std() / (s - free).std(), "overall value of the ohms, start and end (nothing holds it)": [z.mean(), free], "largest slope left": float(np.abs(f(r.x)[1]).max())}


if __name__ == "__main__":
    save("hum_added", {"ripples on an endless chain: found, law, miss": ripples_endless(), "row of pieces": rows(), "walls and seams pushed alike": pushed_alike()})
