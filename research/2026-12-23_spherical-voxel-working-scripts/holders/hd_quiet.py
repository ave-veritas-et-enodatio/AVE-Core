"""How firmly do the waves of an electron's two wires hold a voxel in its place, against light's? A quick look, asked for by "Document the key vacuum framings".

A wire is a line with a partner line and rings of its own, like light's but with another push a (light's is 1/137, the strands' 1/40). Its waves run as fast as
light's. Two reckonings, on foams of section 9UE (holdtime/ht_lib.py):

waves    noise of the waves as springs, with every wall's level put right for whole lines, as section 9UE does for light. With a weight m of its own the wave has a spring
         m^2 C / (4 pi a) on each wall besides, so that the weight is the same on every wall. Good as long as lines come and go easily (a up to some 0.07)
no line  a wire so loose that hardly ever a line shows on a wall. Its level is at most the sum over all rings of (length / area) / (4 pi a): an exact upper bound, taken as the level

The hold is the spring on one voxel while all others lie still, averaged over a sway of 0.2 and over all voxels and directions, as in holdtime/ht_holds.py.
Lengths in s, levels in beats. Errors come from leaving out one tenth of the draws at a time.
hd_quiet.py [processes]      writes out/quiet.json, one minute on four cores"""
import json
import os
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
OUT = Path(os.environ.get("HD_OUT", HERE / "out"))
sys.path.insert(0, str(ROOT / "holdtime"))
import ht_lib as ht             # noqa: E402
import numpy as np              # noqa: E402
import scipy.linalg as sla      # noqa: E402
from ht_gravity import order    # noqa: E402

LIGHT = 1 / 137.036
WAVY = {"light 1/137": LIGHT, "strands 1/40": 1 / 40, "0.030": 0.030, "0.042": 0.042}
LOOSE = {"0.14": 0.14, "0.8": 0.8, "1.0": 1.0}
WEIGHTS = (0, 2, 6, 10, 20, 50)
SWAY, NARROW = 0.2, 0.02


def waves(foam):
    """level and slope by every middle, for each push and weight. A wall narrower than NARROW follows the others and has its own level alone, as in ht_lib.light"""
    C, K, around = foam.C, foam.K, foam.around(foam.K)
    out = np.sqrt(foam.A * 4 / np.sqrt(3)) < NARROW
    i, o = np.nonzero(~out)[0], np.nonzero(out)[0]
    B = foam.table(K)
    follow = -np.linalg.solve(B[np.ix_(o, o)] + 1e-12 * np.eye(len(o)), B[np.ix_(o, i)])
    B = B[np.ix_(i, i)] + B[np.ix_(i, o)] @ follow
    S = 1 / np.sqrt(C[i])
    M = B * S[:, None] * S[None, :]
    lam, u = sla.eigh(0.5 * (M + M.T), driver="evd", check_finite=False)
    lam = np.maximum(lam, 0)
    field = np.zeros((len(C), len(lam)))
    field[i] = u * S[:, None]
    field[o] = follow @ field[i]
    turn2, res = foam.turn(field) ** 2, {}
    for name, push in WAVY.items():
        E2 = 4 * np.pi * push
        for m in WEIGHTS:
            on = lam > 1e-6 if m == 0 else np.ones(len(lam), bool)           # with a weight the lengthwise waves join in, all at m
            w = np.sqrt(lam[on] + m * m)
            EJ = around / E2 + m * m * C / E2
            level, eJ, eC = np.zeros(len(C)), np.zeros(len(C)), np.zeros(len(C))
            for part, alone in ((out, True), (~out, False)):
                level[part], eJ[part], eC[part] = ht.whole(EJ[part], E2 / C[part], alone)
            rings = around / E2 / EJ                                         # the rings' share of the spring, the weight has the rest
            gC = -eC + eJ * (1 - rings)
            gC[i] -= 0.25 * (u[:, on] ** 2 * (lam[on] / w)).sum(1)
            gK = 0.25 * (turn2[:, on] / w).sum(1) + (eJ * rings / around)[foam.ring].sum(1)
            res[f"{name}, weight {m}"] = (0.5 * w.sum() + level.sum(), ht.by_place(foam, gA=gC / foam.A, gL=-gC / foam.L, gl=gK / foam.f, gf=-gK * foam.K / foam.f))
    return np.sqrt(lam[lam > 1e-6]), res


def no_line(foam):
    one = np.ones(len(foam.K))
    return foam.K.sum(), ht.by_place(foam, gl=one / foam.f, gf=-foam.K / foam.f)


def look(a):
    what, x, side, seed, draws = a
    x, rng = np.array(x), np.random.default_rng(seed)
    n, hold, level, rates = len(x), [], [], []
    for _ in range(draws):
        xi, h, e = ht.even(rng.standard_normal(x.shape)), {}, {}
        for s in (1, -1):
            foam = ht.Foam(x + s * SWAY * xi, side)
            w, res = waves(foam)
            rates.append(w)
            res["rings"], res["as in ht_lib"] = no_line(foam), ht.light(foam)
            for q, (E, g) in res.items():
                h[q] = h.get(q, 0.0) + 0.5 * s * float((g * xi).sum()) / (3 * n * SWAY)
                e[q] = e.get(q, 0.0) + 0.5 * E / n
        hold.append(h)
        level.append(e)
    return what, hold, level, np.concatenate(rates)


def jobs():
    for kind, m in (("C15", 1), ("bcc", 2)):
        p, side = order(kind, m)
        for s in range(4):
            yield kind, p.tolist(), side, 10 + s, 100
    for k in (1, 2, 3):
        d = json.loads((ROOT / "holdtime" / "out" / f"swaps_light_{k}.json").read_text())
        for s in range(4):
            yield f"uneven {k}", d["x"], d["side"], 100 * k + s, 60


def share(a, b, parts=10):
    """mean of a over mean of b, with its error"""
    a, b = np.array(a), np.array(b)
    keep = [np.arange(len(a)) % parts != q for q in range(parts)]
    left = np.array([a[k].mean() / b[k].mean() for k in keep])
    return float(a.mean() / b.mean()), float(np.sqrt((parts - 1) * ((left - left.mean()) ** 2).mean()))


if __name__ == "__main__":
    got = {}
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for what, *rest in pool.imap(look, list(jobs()), chunksize=1):
            for q, v in zip(got.setdefault(what, ([], [], [])), rest):
                q.extend(v)
    out = {}
    for what, (hold, level, rates) in got.items():
        col = lambda q, t=hold: np.array([r[q] for r in t])                  # noqa: E731
        light = col("light 1/137, weight 0")
        assert np.allclose(light, col("as in ht_lib")), "light does not come out as in section 9UE"
        r = dict(light=[float(light.mean()), float(light.std() / np.sqrt(len(light)))], lights_rates=[float(np.percentile(rates, q)) for q in (5, 25, 50, 75, 95)], hold={}, level={})
        for name in WAVY:
            for m in WEIGHTS:
                q = f"{name}, weight {m}"
                r["hold"][q], r["level"][q] = share(col(q), light), float(col(q, level).mean())
        for name, push in LOOSE.items():
            q, E2 = f"{name}, no line", 4 * np.pi * push
            r["hold"][q], r["level"][q] = share(col("rings") / E2, light), float(col("rings", level).mean() / E2)
        out[what] = r
        print(f"{what}: light holds a voxel with {r['light'][0]:.0f} +- {r['light'][1]:.0f} beats/s^2; its waves at 5, 25, 50, 75, 95 in 100: {np.round(r['lights_rates'], 1)} beats")
        for q, (v, d) in r["hold"].items():
            print(f"    {q:26s} hold over light's {v:5.2f} +- {d:.2f}, level {r['level'][q]:6.1f} beats a voxel")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "quiet.json").write_text(json.dumps(out, indent=1) + "\n")
