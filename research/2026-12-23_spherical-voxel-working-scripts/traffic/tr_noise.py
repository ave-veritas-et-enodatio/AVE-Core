"""The line's own noise as the drive. Lines Q1317 and Q1318, on the four-port net.

shape        how light's own noise on a line of loads only is spread over patterns, for each wave number of a block of 3 by 3 by 3 cells: all beats, with a
             store of the line's own of 3 per cent of what the waves bring (the rule of `fast` in tr_net.py).
frozen X     Q1317: the angles of the block's 108 contacts are drawn at random with that shape, with X square radians through a ring on average, and held.
             The stiffness and the store that the block then has for light of the longest wave it holds, over those without noise. Exact to second order in
             the light, by the levels of the block. With `mend` (Q1323) every step through a port is made stronger so that its average is as before.
steps        the load of a wave of the row whose steps through a port are weakened by a factor u, its store set to 4 u so that the light wave stays.
count        Q1318: with u for each half of each known kind from its own share of the noise of the three forces.
Writes out/noise_<task>.json."""
import json, math, os, sys, time

os.environ.setdefault("OMP_NUM_THREADS", "1")
from multiprocessing import Pool                             # noqa: E402

import numpy as np                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import tr_net as net                                         # noqa: E402
import tr_settle as ts                                       # noqa: E402

TIED = {"tied part 1": {}, "tied part 1.39": dict(tied=1.39)}
OWN = .03
L, N = ts.L, ts.N
PLACES = np.array(list(np.ndindex(L, L, L)))
WHERE = (PLACES @ net.CELL)[ts.A] + net.E[ts.PORT] / 2       # the middle of each contact
WAVES = np.array([m for m in np.ndindex(L, L, L)][1:])       # the wave numbers of the block but nought, in thirds of G
WAVES = np.where(WAVES > L // 2, WAVES - L, WAVES)


def _spread(job):
    """<theta theta*> of light's own noise at one wave number, for one wave of the row, with the idle patterns taken out."""
    q, how = job
    k, share = net.grid(9)
    t = (net.BEATS[0] + 1) / 2
    beat, weight = 4 * np.tan(math.pi * t / 2), net.BEATS[1] / np.cos(math.pi * t / 2) ** 2
    P, C = np.zeros((len(beat), 4, 4), complex), 0.
    for wave, part in net.row(8, **how):
        w = part * share
        (e0, V0), (e1, V1) = wave.levels(k - q / 2), wave.levels(k + q / 2)
        J, _ = wave.push(k)
        for V, kq in ((V0, k - q / 2), (V1, k + q / 2)):
            F = V[..., :4]
            P -= np.diag(np.einsum("k,kia,kbij,kja->b", w, F.conj(), wave.push(kq)[1], F).real) / 2
        for eF, F, eC, D, turn in ((e0, V0, e1, V1, False), (e1, V1, e0, V0, True)):
            m = np.einsum("kic,kbij,kjv->kbcv", D[..., 4:].conj(), J, F[..., :4], optimize=True)
            gap = eC[..., 4:][:, :, None] - eF[..., :4][:, None, :]
            m = (m.conj() if turn else m).transpose(1, 0, 2, 3).reshape(4, -1)
            g, each = gap.ravel(), np.repeat(w, 16)
            C += float(np.einsum("bi,i,bi->", m.conj(), each / g ** 3, m).real) / 4
            for i, o in enumerate(beat):
                P[i] -= (m.conj() * (each * g / (g * g + o * o))) @ m.T
    S = sum(u * np.linalg.inv(P[i] + OWN * C * o * o * np.eye(4)) for i, (u, o) in enumerate(zip(weight, beat)))
    Q = np.linalg.svd(net.idle(q).conj())[2][2:].conj().T
    S = Q @ (Q.conj().T @ S @ Q) @ Q.conj().T
    W = net.rings(q)
    return S, float(np.mean(np.einsum("ri,ij,rj->r", W, S, W.conj()).real))


def shape():
    qs = WAVES @ net.G / L
    out = {}
    for name, how in TIED.items():
        with Pool(4) as pool:
            got = pool.map(_spread, [(q, how) for q in qs], chunksize=1)
        out[name] = {"wave numbers in thirds": WAVES.tolist(), "real": [x[0].real.tolist() for x in got], "imaginary": [x[0].imag.tolist() for x in got],
                     "jitter of a ring, one wave, sum over the block": sum(x[1] for x in got) / N}
    out["the same over the whole zone (tr_net.py fast)"] = {n: json.load(open(os.path.join(HERE, "out", "fast.json")))[n]["jitter of one wave, all beats"][4] for n in TIED}
    save("shape", out)
    print({k: (v["jitter of a ring, one wave, sum over the block"] if "real" in v else v) for k, v in out.items()})


def draw(rng, S, X, have):
    """Frozen angles for the 108 contacts with the shape S and X square radians through a ring."""
    theta = np.zeros(4 * N)
    for m, s in zip(WAVES, S):
        if tuple(m) < tuple(-m):
            continue                                         # its partner -m carries the conjugate
        e, V = np.linalg.eigh(s)
        a = V @ (np.sqrt(np.maximum(e, 0)) * (rng.normal(size=4) + 1j * rng.normal(size=4)) / 2 ** .5)
        theta += 2 * (a[ts.PORT] * np.exp(1j * WHERE @ (m @ net.G / L))).real / math.sqrt(N)
    return theta * math.sqrt(X / have)


def probes():
    """Light of the longest wave in the block: four directions, two patterns each, two phases."""
    out = []
    for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)):
        q = np.array(m) @ net.G / L
        Q = np.linalg.svd(net.idle(q).conj())[2][2:].conj().T
        for a in Q.T:
            x = a[ts.PORT] * np.exp(1j * WHERE @ q)
            out += [x.real * 2 ** .5, x.imag * 2 ** .5]
    return np.array(out)


def answers(theta, waves, look, scale=1.):
    """Stiffness and store of the whole block against each pattern of `look`, on top of the frozen angles. `scale` strengthens every step through a port."""
    out = np.zeros((2, len(look)))
    for wave, share in waves:
        for spot in ts.SPOTS:
            turn = np.exp(1j * (theta + ts.OVER @ spot)) * scale
            U = turn[:, None, None] * wave.step[ts.PORT]
            up = np.zeros((N, N, 4, 4), complex)
            np.add.at(up, (ts.A, ts.B), U)
            u = up.transpose(0, 2, 1, 3).reshape(4 * N, 4 * N)
            own = np.kron(np.eye(N), wave.own)
            lev, V = np.linalg.eigh(np.block([[own, u], [u.conj().T, own]]))
            F, D = V[:, :4 * N], V[:, 4 * N:]
            FA, FB, DA, DB = (X.reshape(N, 4, -1) for X in (F[:4 * N], F[4 * N:], D[:4 * N], D[4 * N:]))
            still = 2 * np.einsum("cav,cab,cbv->c", FA[ts.A].conj(), U, FB[ts.B], optimize=True).real                        # filled: the sum over U and its conjugate
            gap = lev[4 * N:][:, None] - lev[:4 * N][None, :]
            for i, p in enumerate(look):
                M = 1j * p[:, None, None] * U
                x = np.zeros((N, 4, 4 * N), complex)
                np.add.at(x, ts.A, np.einsum("cab,cbv->cav", M, FB[ts.B]))
                y = np.zeros((N, 4, 4 * N), complex)
                np.add.at(y, ts.B, np.einsum("cab,cav->cbv", M.conj(), FA[ts.A]))
                m = DA.reshape(4 * N, -1).conj().T @ x.reshape(4 * N, -1) + DB.reshape(4 * N, -1).conj().T @ y.reshape(4 * N, -1)
                m2 = abs(m) ** 2
                out[:, i] += share / len(ts.SPOTS) * np.array([-(p * p * still).sum() - 2 * (m2 / gap).sum(), 2 * (m2 / gap ** 3).sum()])
    return out


def _held(job):
    seed, how, X, S, have, scale = job
    theta = draw(np.random.default_rng(1317 + seed), S, X, have)
    return answers(theta, net.row(4, **how), probes(), scale).mean(1), float(np.mean(ts.fluxes(theta) ** 2))


def frozen(*args):
    """Noise of X square radians through a ring. With `mend` the steps are made stronger so that their average is as before."""
    X, mend = float(args[0]), len(args) > 1
    got = json.load(open(os.path.join(HERE, "out", "noise_shape.json")))
    out = {}
    for name, how in TIED.items():
        g = got[name]
        S = np.array(g["real"]) + 1j * np.array(g["imaginary"])
        have = g["jitter of a ring, one wave, sum over the block"]
        scale = math.exp(X / 12) if mend else 1.
        with Pool(4) as pool:
            r = pool.map(_held, [(s, how, X, S, have, scale) for s in range(16)], chunksize=1)
        quiet = answers(np.zeros(4 * N), net.row(4, **how), probes()).mean(1)
        k = np.array([x[0] for x in r]) / quiet
        k = np.column_stack([k, np.sqrt(k[:, 0] * k[:, 1])])
        # the same waves, no noise, every step weaker by the average, the sixth root of a ring's mean cosine
        weak = answers(np.zeros(4 * N), net.row(4, **how), probes(), math.exp(-X / 12) * scale).mean(1) / quiet
        names = ("stiffness", "store", "root of the two")
        out[name] = {"jitter drawn, mean of 16": float(np.mean([x[1] for x in r])), "over the quiet line": dict(zip(names, k.mean(0).tolist())), "uncertainty": dict(zip(names, (k.std(0, ddof=1) / 4).tolist())),
                     "a single ring's rule for the stiffness": math.exp(-X / 2), "all steps weaker by the average, no noise": dict(zip(names, [*weak.tolist(), float(np.sqrt(weak.prod()))])), "quiet stiffness and store of the probes": quiet.tolist()}
    save("frozen_%g%s" % (X, "_mended" if mend else ""), {"square radians through a ring": X, "steps mended": mend, **out})
    print(json.dumps(out, indent=1))


def save(name, out):
    json.dump(out, open(os.path.join(HERE, "out", "noise_%s.json" % name), "w"), indent=1)


if __name__ == "__main__":
    clock = time.time()
    task = sys.argv[1]
    {"shape": shape, "frozen": frozen}[task](*sys.argv[2:])
    print("%.0f s" % (time.time() - clock))
