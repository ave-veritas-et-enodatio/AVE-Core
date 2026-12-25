"""Second, separate ways to the numbers of this lane. Writes check.json here."""
import itertools, json, math, os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np
import th_corner as C, th_knot as K, th_slip as S, th_wall as W

HERE = os.path.dirname(os.path.abspath(__file__)); out = {}


def corners():
    """A small patch with all levels worked at once in a closed box, against the row-by-row way; without any soft weight, that the triangle's whole charge is spread alike under a turn of a third about its middle, so that each corner has a third of it; and the charge for a step along the middle of an edge."""
    r = {}
    for seed in (1, 3):
        h, _ = C.pick(seed, .3); H, fixed, place, c, turn, box, _ = C.patch(h, "triangle", 6, 9); full, gap = C.sea(H, box); e, u = np.linalg.eigh(H.toarray()); d = (abs(u[:, e < 0]) ** 2).sum(1); q = fixed - d; A, B = box; N = A * B; g = (q[:N] + q[N:2 * N]).reshape(A, B); near = range(-6, 7)
        at = lambda i, j: g[(i + 2 + 9) % A, (j + 2 + 9) % B]; uneven = max(abs(at(i, j) - at(-i - j, i)) for i in near for j in near if abs(i + j) < 7)
        r[f"draw {seed}"] = {"places": len(d), "farthest apart in how full a place is": float(abs(full - d).max()), "gap places a third of a turn apart differ by": float(uneven), "total": float(q.sum())}
    for kind in (C.KINDS[0], C.KINDS[2]):
        h, _ = C.pick(1, .3, kind); n = 24; H, fixed, place, c, turn, box, _ = C.patch(h, "triangle", n, 9); full, gap = C.sea(H, box); q = fixed - full; got = []
        for a in range(3):                                                                       # a soft stretch of ten steps in the middle of each edge
            t = (c[(a + 1) % 3] - c[a]) / n; o = np.array([t[1], -t[0]]); d = place - c[a]; s, away = d @ t, d @ o; w = (C.soft_step(s - 7, 1.) - C.soft_step(s - 17, 1.)) * C.soft_step(5.5 - away, .8) * C.soft_step(5.5 + away, .8); got.append(float(q @ w / 10))
        r[f"charge for a step along each edge, {kind}"] = got
    return r


def slips():
    """The slip's charge as the difference between the two parts' own offsets (the turn of the filled waves' phase across all waves, King-Smith and Vanderbilt)."""
    def offset(own, hop, filled):
        p, m = len(own), len(own[0]); n = 400; u = []
        for k in range(n):
            q = 2 * math.pi * k / n; H = np.zeros((p * m, p * m), complex)
            for s in range(p): a, b = slice(s * m, s * m + m), slice((s + 1) % p * m, (s + 1) % p * m + m); z = hop[s] * np.exp(-1j * q / p); H[a, a] += own[s]; H[b, a] += z; H[a, b] += z.conj().T
            u.append(np.linalg.eigh(H)[1][:, :filled])
        end = np.exp(-2j * math.pi * np.repeat(np.arange(p), m) / p)[:, None] * u[0]; z = 1.
        for a, b in zip(u, u[1:] + [end]): z *= np.linalg.det(a.conj().T @ b)
        return -np.angle(z) / 2 / math.pi
    far = []
    for p in range(2, 6):
        for r in range(1, p):
            own = [np.array([[3 * math.cos(2 * math.pi * (r * s - .3) / p)]]) for s in range(p)]; hop = [np.array([[-1.]])] * p; d = offset(own[-1:] + own[:-1], hop, r) - offset(own, hop, r); far.append(min(abs((d - r / p + .5) % 1 - .5), abs((d + r / p + .5) % 1 - .5)))
    return {"farthest from r/p up to whole units, either sense": max(far)}


def knots():
    """The number of ways to give every piece a whole number below k so that x + y = 2 z at each crossing, tried one by one or by elimination for prime k: k times the states that fit."""
    r = {}; view = np.array([.31, -.52, .79])
    for name, lines in K.SHAPES.items():
        x = K.crossings(lines, view); under = [sorted(t for _, _, b, t, _ in x if b == a) for a in range(len(lines))]; first = np.cumsum([0] + [max(1, len(u)) for u in under]); rows = []
        for a, t, b, s, _ in x: k = under[b].index(s); rows.append((int(first[a] + sum(v < t for v in under[a]) % max(1, len(under[a]))), int(first[b] + k), int(first[b] + (k + 1) % len(under[b]))))
        def ways(k):
            n = int(first[-1]); found = 0; order = sorted(range(n), key=lambda i: -sum(i in q for q in rows)); value = [None] * n

            def go(d):
                nonlocal found
                if d == n: found += 1; return
                for v in range(k):
                    value[order[d]] = v
                    if all((2 * value[o] - value[p] - value[q]) % k == 0 for o, p, q in rows if None not in (value[o], value[p], value[q])): go(d + 1)
                value[order[d]] = None
            go(0); return found // k
        r[name] = {k: ways(k) for k in (2, 3, 4, 5)}
    return r


def twist():
    """The wall's sideways conduction just below and just above the dial at which its wave weighs nothing, at the strength where the step is a third of a turn there."""
    lo, hi = .1, .2
    for _ in range(12):
        m = (lo + hi) / 2; M, _ = W.weightless(m); lo, hi = (m, hi) if W.step(M, m) % 1 > 1 / 3 else (lo, m)
    r = {"strength": m, "dial": M, "step, up to whole turns": W.step(M, m) % 1}
    strong = .5; M = W.weightless(strong)[0]; r["strength one half: conduction at 0.3 below and above that dial, and the step there"] = [[W.sideways(M + d, strong, 28, 32), W.step(M + d, strong)] for d in (-.3, .3)]; return r


if __name__ == "__main__":
    for f in (corners, slips, knots, twist): out[f.__name__] = f(); print(f.__name__, json.dumps(out[f.__name__]), flush=True)
    json.dump(out, open(os.path.join(HERE, "check.json"), "w"), indent=1)
