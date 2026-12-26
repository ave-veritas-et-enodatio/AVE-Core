"""Q2503. Does a rough line without loss, whose ohms can give, settle to less reflection under least action alone?"""
from lr_lib import *
import ctypes, subprocess, tempfile

lib = os.path.join(tempfile.mkdtemp(), "g.so"); subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", lib, os.path.join(HERE, "lr_give.c"), "-lm"], check=True); run = ctypes.CDLL(lib).run
D = ctypes.POINTER(ctypes.c_double); ptr = lambda a: a.ctypes.data_as(D)


def energy(f, p, s, P, r, K, m, a, b):
    e = .5 * p * p * np.exp(s); d = np.append(np.diff(f), 0.); e = e + .5 * d * d * np.exp(-s); med = np.zeros(len(f))
    if K > 0: med[a:b] = .5 * P[a:b] ** 2 / m + .5 * K * (s[a:b] - r[a:b]) ** 2
    return e, med


def shot(ratio, seed=1, rough=.01, k=.3, long_=4000, rate=.02, cells=200, dt=.2, still=False, amp=1.):
    """ratio = energy density of the pulse over the ohms' spring K."""
    left, right = long_ + 900, long_ + 700; n = left + cells + right; a, b = left, left + cells; x = np.arange(n); edge = 60.
    env = .5 * (np.tanh((x - 300) / edge) - np.tanh((x - 300 - long_) / edge)); F = np.fft.fft(env * np.exp(1j * k * x)); kk = 2 * np.pi * np.fft.fftfreq(n); F[kk <= 0] = 0.; w = 2 * np.sin(kk / 2); w[kk <= 0] = 1.
    p = np.real(np.fft.ifft(F)).copy() * amp; f = np.real(np.fft.ifft(F / (-1j * w * np.exp(0j)))).copy() * amp                        # V = phi', waves exp(ikx - iwt)
    dens = .5 * amp ** 2; K = dens / ratio; m = K / rate ** 2; r = np.zeros(n); r[a:b] = rough * np.random.default_rng(seed).normal(size=cells); s = r.copy(); P = np.zeros(n); ec, el = np.exp(s), np.exp(-s)
    KK = 0. if still else K; e0, m0 = energy(f, p, s, P, r, KK, m, a, b); T = long_ + 1300; steps = int(T / dt); every = 50; rec = np.zeros(steps // every + 1)
    run(ctypes.c_long(n), ctypes.c_long(a), ctypes.c_long(b), ctypes.c_long(steps), ctypes.c_double(dt), ctypes.c_double(KK), ctypes.c_double(m), ptr(f), ptr(p), ptr(s), ptr(P), ptr(r), ptr(ec), ptr(el), ctypes.c_long(every), ctypes.c_long(a - 60), ptr(rec))
    e1, m1 = energy(f, p, s, P, r, KK, m, a, b); Ein = e0.sum()
    return {"in": Ein, "back": e1[:a].sum() / Ein, "through": e1[b:].sum() / Ein, "left in the block's waves": e1[a:b].sum() / Ein, "left in the ohms' springs and motion": m1.sum() / Ein, "gap, share of what went in": (e1.sum() + m1.sum() - e0.sum() - m0.sum()) / Ein,
            "ohms uneven, start and end": [r[a:b].std(), s[a:b].std()]}, rec / dens, every * dt


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    jobs = {"held still": dict(ratio=1e-2, still=True), "1 per cent of the spring": dict(ratio=1e-2), "0.1 per cent": dict(ratio=1e-3), "1e-5 of it": dict(ratio=1e-5)}; jobs = {(n, s): dict(v, seed=s) for n, v in jobs.items() for s in (1, 2, 3)}
    with ThreadPoolExecutor(4) as ex: res = dict(zip(jobs, ex.map(lambda v: shot(**v), jobs.values())))
    out = {"%s, line %d" % k: v[0] for k, v in res.items()}
    out["back, over the same line held still"] = {"%s, line %d" % k: v[0]["back"] / res[("held still", k[1])][0]["back"] for k, v in res.items() if k[0] != "held still"}
    out["power back in time, line 1, every %g" % res[("held still", 1)][2]] = {n: [round(float(x), 6) for x in res[(n, 1)][1]] for n in ("held still", "1 per cent of the spring", "1e-5 of it")}
    save("give", out)
