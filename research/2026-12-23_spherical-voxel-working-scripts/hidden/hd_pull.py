"""How hard do the filled levels pull the pointers of neighboring patches into step, does that lock them, and what does an opposite pull between
neighbors do? Lines Q957 and Q958.

stiff WHERE     what a slow turn of the pointer costs: the filled levels of a row of 12 waves on the four-port net (../node/), its inner end held by
                a pair D, for a spiral of wave number q, against no spiral. Per two-part wave and volume, in hops and port lengths. Also the leftovers'
                speed. WHERE is own or whole.
shape           what random pointers of patches cost with X(r) as in hd_free.py, as a sum over pairs of patches, for a stiffness of one; and the
                length over which X(r) forgets its direction.
layers          an offset of 90 degrees in the grip, exactly: patches as layers, one two-part wave in empty space on which the grip acts with a smooth
                cut at 5 D, pointers alike against pointers at right angles.
edge            the lock's edge from the three above, for one and three families, and the band of opposite pulls in which nothing locks.
Writes out/pull_<task>.json."""
import itertools, json, math, os, sys, time

import numpy as np
import scipy.fft as sf
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "node"), HERE]
from hd_free import draw, patches, pattern                   # noqa: E402

TEN = 10
SIX = 3 * 3 ** .5 / 2
SHELLS = [np.array(list(itertools.product((-.5, .5), repeat=3))), np.concatenate([np.eye(3), -np.eye(3)]),
          np.array([x for x in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, x)) == 2.]), np.array([x for x in itertools.product((-1.5, -.5, .5, 1.5), repeat=3) if sorted(map(abs, x)) == [.5, .5, 1.5]])]


def dump(name, out):
    json.dump(out, open(os.path.join(HERE, "out", f"pull_{name}.json"), "w"), indent=1)


def row(where, N):
    """The row of N waves on the four-port net with its steps, and which part of its last place the rotor holds."""
    from nd_step import STEEP, STEP, TIED, inside, parts
    T = parts(N, gap=False, **{a: b for a, b in inside(STEP, STEEP, TIED, "plain").items() if a != "j"})
    x = np.array([[1, 1], [1, -1]]) / 2 ** .5
    e, U = np.linalg.eigh(T.sum(0))
    last = U[:, np.argsort(abs(e))[:4]][8 * (N - 1):]
    hand = int(np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, 1:].T, np.eye(2))) @ last) > np.linalg.norm(np.kron(np.eye(2), np.kron(x[:, :1].T, np.eye(2))) @ last))
    return T, np.kron(np.diag(np.eye(N)[N - 1]), np.kron(np.eye(2), np.kron(np.eye(2) if where == "whole" else np.outer(x[:, hand], x[:, hand]), np.eye(2))))


def stiff(where, N=12, m=12, long=31):
    """Filled levels of a row of N; the leftovers' weight and speed from a row of `long`, since a short one leaks and makes them too heavy."""
    from nd_step import VOLUME, WAYS, zone
    (T, keep), (T_long, keep_long), k = row(where, N), row(where, long), zone(m)
    lev = lambda T, q: np.einsum("kb,bij->kij", np.exp(1j * np.atleast_2d(q) @ WAYS.T), T)
    h = .02
    speeds = [float(np.sort(abs(np.linalg.eigvalsh(lev(T_long, h * np.array(u) / np.linalg.norm(u))[0])))[:4].mean() / h) for u in ([0, 0, 1.], [1, 1, 1.], [2, -1, .5])]

    def filled(D, q):
        up, down = lev(T, k + q / 2), lev(T, k - q / 2)
        M = np.broadcast_to(D * keep, up.shape)
        return -np.linalg.eigvalsh(np.block([[up, M], [M, -down]]))[:, 8 * N:].sum(1).mean() / 2

    def weight(D):
        """The lowest level that lives in the inner half of the row. It lies at rest."""
        H = lev(T_long, np.array([[0, 0, 0], *[r * np.array(u) / np.linalg.norm(u) for r in (.05, .15, .4) for u in ((1, 0, 0), (1, 1, 1))]]))
        M = np.broadcast_to(D * keep_long, H.shape)
        e, V = np.linalg.eigh(np.block([[H, M], [M, -H]]))
        inner = (abs(V.reshape(len(H), 2, long, 8, -1)[:, :, long // 2:]) ** 2).sum((1, 2, 3))
        return float(np.where(inner > .5, abs(e), 9.).min())

    out = {"speed, hop port lengths": float(np.mean(speeds)), "of three directions": speeds, "cells a side": m, "waves in the row": N, "waves in the row for the weight": long, "found": {}}
    for D in (.4, .6, .8, 1.):
        base, r, w = filled(D, np.zeros(3)), {}, weight(D)
        for q in (.1, .2, .4, .8):
            r[q] = float(np.mean([2 * (filled(D, q * np.array(u) / np.linalg.norm(u)) - base) / q ** 2 / VOLUME for u in ((0, 0, 1.), (1, 1, 1.))]))
        out["found"][D] = {"leftovers' weight, hops": w, "stiffness by q": r, "stiffness times speed over weight squared": r[.2] * out["speed, hop port lengths"] / w ** 2, "filled levels lower than without the grip, hops a cell and two-part wave": float(-(base - filled(0., np.zeros(3))))}
        print(where, N, D, out["found"][D], flush=True)
    print(out["speed, hop port lengths"], speeds, "empty space, cut at 3 and at 10 weights:", [math.log(c * c) / 16 / math.pi ** 2 for c in (3, 10)])
    return out


def shape(N=24, a=8, draws=160):
    """Cost of random pointers for a stiffness of one, in units of K, fitted by pairs."""
    at, _ = patches(N, a)
    K, k, rng = a / 2 ** (1 / 3), 2 * math.pi * sf.fftfreq(N), np.random.default_rng(3)
    k2 = (k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None, : N // 2 + 1] ** 2)
    two = np.full(N // 2 + 1, 2.); two[0] = two[-1] = 1
    d = (at[:, None] - at[None]) / a
    d -= N / a * np.round(d / (N / a))
    r = np.linalg.norm(d, axis=2)
    pairs = [np.argwhere(np.triu(abs(r - x) < 1e-6)) for x in (3 ** .5 / 2, 1., 2 ** .5, 11 ** .5 / 2)]
    rows, cost, C = [], [], np.zeros(N // 2 + 1)
    for _ in range(draws):
        P = draw(len(at), rng, mean_out=False)
        (f,), _ = pattern(N, a, P)
        F = abs(sf.rfftn(f, axes=(1, 2, 3))) ** 2
        cost.append(float((F * k2 * two).sum()) / N ** 3 / 2 / K)
        both = sf.irfftn(F.sum(0), s=(N,) * 3) / N ** 3
        C += both[:N // 2 + 1, 0, 0] / draws
        rows.append([1.] + [sum(P[i] @ P[j] for i, j in p) for p in pairs[:3]])
    rows, cost = np.array(rows), np.array(cost)
    fit, *_ = np.linalg.lstsq(rows, cost, rcond=None)
    rest = cost - rows @ fit
    # one pointer turned by 90 degrees among pointers that are all alike
    P = np.tile(np.eye(TEN)[0], (len(at), 1)); P[0] = np.eye(TEN)[1]
    (f,), _ = pattern(N, a, P)
    one = float((abs(sf.rfftn(f, axes=(1, 2, 3))) ** 2 * k2 * two).sum()) / N ** 3 / 2 / K
    forget = float((C[0] / 2 + C[1:].sum()) / C[0]) / K
    out = {"box": N, "cube": a, "draws": draws, "pulls by pair at spacings 0.866, 1, 1.414 cubes, over stiffness and K": (-fit[1:]).tolist(), "cost of a patch in random surroundings": float(cost.mean() / len(at)),
           "share of the spread that pairs explain": float(1 - rest.var() / cost.var()), "one pointer turned by 90 degrees among like ones": one, "length over which the direction is forgotten, over K": forget, "agreement along an edge": C.tolist()}
    print({k: v for k, v in out.items()}, flush=True)
    return out


def layers():
    """Energy per area and layer, in units of D^3 / v^2, of one family: pointers at right angles less pointers alike."""
    S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    cut, out = 5., {}
    X, W = np.polynomial.legendre.leggauss(40)
    side = (X + 1) / 2 * 16; share = W / 2 * 16 * side / (2 * math.pi)            # wave number along the layers, up to 16 D
    for K in (1.587, 3.175, 4.762, 6.35, 9.524):
        b = K * 3 ** .5 / 2 * 2 ** (1 / 3)                                          # nearest patches lie this far apart
        n = 2 * int(math.ceil(16 * 2 * b / (2 * math.pi)) + 1)
        x, k = np.arange(n) * 2 * b / n, 2 * math.pi / (2 * b) * np.fft.fftfreq(n, 1 / n)
        F = np.exp(1j * np.outer(x, k)) / n ** .5
        w = [sum(np.exp(-2 * (x - c + 2 * b * i) ** 2 / b ** 2) for i in range(-3, 4)) for c in (0, b)]

        def energy(phi, chi):
            total = 0.
            size = np.sqrt(w[0] ** 2 + w[1] ** 2 + 2 * w[0] * w[1] * math.cos(phi) * math.cos(chi))
            for t in (1, -1):
                d = (w[0] + w[1] * np.exp(1j * (phi + t * chi))) / size
                d = F.conj().T @ np.diag(d) @ F
                for bloch in (.25, .75):
                    kx = k + (bloch - .5) * 2 * math.pi / (2 * b)
                    for s, p in zip(share, side):
                        f = np.exp(-(kx ** 2 + p * p) / 2 / cut ** 2)
                        up = np.kron(np.diag(kx), S[0]) + p * np.kron(np.eye(n), S[1])
                        M = np.kron(f[:, None] * d * f[None], np.eye(2))
                        e = np.linalg.eigvalsh(np.block([[up, M], [M.conj().T, -up]]))
                        total -= s * e[2 * n:].sum() / 2 / 2
            return 8 * total / 2                                                   # eight waves of each sort; two layers

        r = {f"{deg} degrees": energy(math.radians(deg), math.pi / 2) - energy(math.radians(deg), 0.) for deg in (0, 90)}
        r["share left with the offset"] = r["90 degrees"] / r["0 degrees"]
        out[K] = r
        print(K, r, flush=True)
    return out


def edge():
    got = {w: json.load(open(os.path.join(HERE, "out", f"pull_stiff_{w}.json")))["found"] for w in ("own", "whole")}
    sh = json.load(open(os.path.join(HERE, "out", "pull_shape.json")))["found"]
    pulls, forget = sh["pulls by pair at spacings 0.866, 1, 1.414 cubes, over stiffness and K"], sh["length over which the direction is forgotten, over K"]
    m = 40
    x = 4 * math.pi * (np.arange(m) + .5) / m                                       # twice the cube's own zone each way, which covers that of the two-sort net
    q = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)
    wave = [np.cos(q @ s.T).sum(1) for s in SHELLS[:3]]
    fine = np.stack(np.meshgrid(*[np.linspace(0, 2 * math.pi, 49)] * 3, indexing="ij"), -1).reshape(-1, 3)
    wave_f = [np.cos(fine @ s.T).sum(1) for s in SHELLS[:3]]

    def first(J):
        """The least first turn that keeps pointers with these pulls from locking."""
        J_q, top = sum(j * w for j, w in zip(J, wave)), max(sum(j * w for j, w in zip(J, wave_f)).max(), sum(j * w for j, w in zip(J, wave)).max())
        return 2 * (TEN - 1) / TEN ** 2 / float(np.mean((top - J_q + 1e-9 * abs(top)) ** -.5)) ** 2

    out = {"first turn over the middle-field pull, plain": first(pulls) / sum(j * len(s) for j, s in zip(pulls, SHELLS))}
    for where in got:
        for D, r in got[where]["found"].items():
            g = r["stiffness times speed over weight squared"]
            for KD in (1.587, 3.175, 4.762, 6.35, 9.524):
                for families in (1, 3):
                    J = [16 * families * g * KD * j for j in pulls]                 # in the leftovers' weight; lengths in v over it
                    delta = 1 / (forget * KD)
                    r0 = first(J) / delta
                    against = lambda y: first([J[0] - y * SIX, J[1] - y, J[2]]) / delta - 1
                    ys = np.linspace(0, 6 * J[0], 241)
                    free = [y for y in ys if against(y) < 0]
                    band = [float(min(free)), float(max(free))] if free else None
                    if band:
                        if band[0] > 0:
                            i = list(ys).index(min(free)); band[0] = float(brentq(against, ys[i - 1], ys[i]))
                        i = list(ys).index(max(free))
                        if i + 1 < len(ys):
                            band[1] = float(brentq(against, ys[i], ys[i + 1]))
                    out[f"{where}, D {D}, KD/v {KD}, families {families}"] = {"pull over the lock's edge": r0, "band of the opposite pull, in the pull of the filled levels itself": [b * SIX / J[0] for b in band] if band else None, "top over bottom": (band[1] / band[0] if band[0] > 0 else None) if band else None}
    for k, v in out.items():
        print(k, v)
    return out


if __name__ == "__main__":
    task, start = sys.argv[1], time.time()
    out = {"stiff": lambda: stiff(sys.argv[2], *map(int, sys.argv[3:])), "shape": shape, "layers": layers, "edge": edge}[task]()
    dump("_".join(sys.argv[1:]), {"found": out, "seconds": round(time.time() - start, 1)})
    print(round(time.time() - start, 1), "s")
