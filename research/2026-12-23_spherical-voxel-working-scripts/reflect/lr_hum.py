"""Q2505, Q2506 and Q2507. The vacuum's own hum on a closed chain: what an uneven chain costs, what one sharp step costs, and how the hum shares out a delay."""
from lr_lib import *
from scipy.optimize import minimize


def f_ohms(q):                                                                                 # what a ripple of the ohms costs, in units of hbar omega_0/pi per cell and mean square of s
    return np.sin(q / 4) ** 2 / np.cos(q / 4) * np.log(1 / np.tan(q / 8))


def f_delay(q):                                                                                # the same for a ripple of the delay, with the steady counter-pull
    return np.cos(q / 4) ** 2 / np.sin(q / 4) * np.log(np.tan(np.pi / 4 + q / 8))


def ripple_cost(N=240, s1=.02):
    j = np.arange(N); e0 = hum(np.zeros(N), np.zeros(N)); w0 = e0 / (2 * N); out = {}; worst = [0., 0.]
    for m in (1, 2, 3, 5, 8, 12, 20, 30, 40, 60, 80, 100, 119):
        q = 2 * np.pi * m / N; a, b = s1 * np.cos(q * j), s1 * np.cos(q * (j + .5)); row = []
        for i, (lc, ll, f) in enumerate(((-a, b, f_ohms), (a, b, f_delay))):
            got = (hum(lc, ll) + w0 * (lc.sum() + ll.sum()) - e0) / (N * s1 ** 2 / 2); law = f(q) / np.pi; row += [got, law]; worst[i] = max(worst[i], abs(got / law - 1))
        out["%d ripples round the ring" % m] = row
    return {"cost per cell over the mean square: ohms found, law, delay found, law": out, "largest miss, ohms and delay": worst}


def any_uneven(tries=300):
    rng = np.random.default_rng(3); least = 1e9; neg = 0; rows = {}
    for t in range(tries):
        N = int(rng.integers(3, 121)); size = (.01, .1, .5, 1.5)[t % 4]; lc, ll = size * rng.normal(size=N), size * rng.normal(size=N)
        e0 = hum(np.zeros(N), np.zeros(N)); w0 = e0 / (2 * N); x = (hum(lc, ll) + w0 * (lc.sum() + ll.sum()) - e0) / N; neg += x < 0
        rows.setdefault(size, []).append(x / size ** 2)
    return {"uneven chains with less than the even one, of %d" % tries: int(neg), "cost per cell over the square of the unevenness, least and mean": {k: [min(v), float(np.mean(v))] for k, v in rows.items()}}


def steps():
    out = {}
    for G in (.01, .03, .1):
        s0 = 2 * math.atanh(G); r = []
        for N in (200, 400, 800):
            s = np.where(np.arange(N) < N // 2, 0., s0); e0 = hum(np.zeros(N), np.zeros(N)); w0 = e0 / (2 * N)
            r.append((hum(-s, s) - e0) / 2 / G ** 2)                                             # the sums of ln C and ln L cancel
        out["one step, Gamma = %g: cost over Gamma^2, rings of 200, 400, 800 and endless" % G] = r + [2 * r[2] - r[1]]
    G = .1; s0 = 2 * math.atanh(G); row = {}
    for M in (1, 2, 4, 8, 16):
        N = 2 * M * (240 // M); s = np.where((np.arange(N) // M) % 2 == 0, -s0 / 2, s0 / 2); e = (hum(-s, s) - hum(np.zeros(N), np.zeros(N))) / (N / (2 * M))
        row["M = %d" % M] = [e / G ** 2 * M, M / 2 - math.log(2) / (2 * math.pi)]                 # hbar over the time a piece takes = hbar omega_0/M
    out["row of pieces: cost per pair of pieces over Gamma^2, in hbar over the time a piece takes: found, M/2 - 0.110"] = row
    out["largest miss"] = max(abs(a - b) for a, b in row.values())
    return out


def share_out(N=200, seed=2):
    """Each cell keeps ln C + ln L = 2 g; the hum chooses s."""
    x = np.arange(N); g = .2 * np.exp(-((x - N / 2) ** 2) / (2 * 20. ** 2)); s0 = .1 * np.random.default_rng(seed).normal(size=N)

    def f(s):
        e, pc, pl = hum(g - s, g + s, True); return e, pc - pl                                     # slope in s: +push on ln C - push on ln L
    r = minimize(f, s0, jac=True, method="L-BFGS-B", options=dict(maxiter=4000, maxcor=40, ftol=1e-16, gtol=1e-11))
    lc, ll = g - r.x, g + r.x; e0 = f(s0)[0]
    return {"hum at the start, at the end, and at the even state of the same delays, hbar omega_0": [e0, r.fun, f(np.zeros(N))[0]], "steps downhill": r.nit,
            "largest difference between the rise of a wall and of its seam, over the hump": np.abs(ll - lc).max() / .2, "ohms uneven at the start and at the end (root mean square of s)": [s0.std(), r.x.std()], "start over end": s0.std() / r.x.std(),
            "rise at the top: wall, seam": [lc[N // 2], ll[N // 2]]}


def load_on_walls(N=240):
    out = {}; w0 = hum(np.zeros(N), np.zeros(N)) / (2 * N); j = np.arange(N)
    for length in (120, 40, 20, 8, 4, 2):
        q = 2 * np.pi / length; c = .01 * np.cos(q * j)

        def f(l):
            e, pc, pl = hum(c, l, True); return (e + w0 * l.sum()) * 1e6, (w0 - pl) * 1e6
        r = minimize(f, np.zeros(N), jac=True, method="L-BFGS-B", options=dict(maxiter=2000, maxcor=40, ftol=1e-18, gtol=1e-12))
        b = np.cos(q * (j + .5)); amp = (r.x @ b) / (b @ b) / .01 if length > 2 else np.abs(r.x).max() / .01
        fs, fd = f_ohms(q), f_delay(q); out["load %d cells long" % length] = [amp, (fs - fd) / (fs + fd)]
    return {"seams' shift over the walls' load: found, law": out}


if __name__ == "__main__":
    save("hum", {"Q2505": {"ripples": ripple_cost(), "any": any_uneven()}, "Q2506": steps(), "Q2507": {"delay held": share_out(), "load on the walls alone, delay free": load_on_walls()}})
