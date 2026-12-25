"""Does the trembling itself sort the ends of a wall's pieces, all heavy ends to one side? Line Q556.

A flat wall of 16 by 16 places, closed on itself both ways, places 0.62 R apart (20 to a voxel). At every place the wall can move outward (u)
and in its own plane (w, two parts). The weight of the piece there sits a distance z off the middle, on the side that s = +1 or -1 names, so
that it is dragged sideways when the wall tilts:

    motion      sigma / 2 { u'^2 + |w' - z s grad u'|^2 }          (a dash is a rate of change)
    springs     sigma / 2 { X^2 R^2 (lap u)^2 + cL^2 (div w)^2 + cT^2 (curl w)^2 }

z^2 |grad u'|^2 is the same for every arrangement; what tells them apart is the mixing of the two kinds of waves. Half a quantum for each wave
that costs something. "smooth" takes slopes from the waves themselves (a slope of nought where a wave turns over from one place to the
next), "steps" from differences between places.

Usage: fc_sort.py <cL over X, in per cent> <smooth or steps> | together
Writes sort_<arguments>.json in the current folder. Half quanta in hbar X / R, for each place."""
import glob, json, math, sys

import numpy as np
import scipy.linalg as la

N, GAP = 16, .62
SHEARS, SHIFTS = (0., .5, .7), (.04, .16)


def arrangements():
    x, y = np.meshgrid(np.arange(N), np.arange(N), indexing="ij"); out = {"all on one side": np.ones((N, N)), "by turns": (-1.) ** (x + y)}
    for wide in (1, 2, 4, 8):
        out["stripes %d wide" % wide] = (-1.) ** (x // wide)
    out["stripes on the slant"] = (-1.) ** ((x + y) // 2)
    for seed in range(4):
        v = np.repeat([1., -1.], N * N // 2); np.random.default_rng(seed).shuffle(v); out["at random %d" % seed] = v.reshape(N, N)
    return {k: v.ravel() for k, v in out.items()}


def moves(way):
    """Slopes along x and y, and the stiffness of each kind of wave, between places."""
    q = 2 * math.pi * np.fft.fftfreq(N) / GAP; qx, qy = np.meshgrid(q, q, indexing="ij")
    wave = np.fft.fft2(np.eye(N * N).reshape(N * N, N, N), axes=(1, 2)).reshape(N * N, -1).T / N          # from places to waves
    back = lambda v: wave.conj().T @ (v.ravel()[:, None] * wave)
    if way == "smooth":
        edge = lambda k: np.where(np.isclose(abs(k), math.pi / GAP), 0, k); sx, sy, size = edge(qx), edge(qy), qx ** 2 + qy ** 2
        tx, ty = qx, qy
    else:
        sx, sy = np.sin(qx * GAP) / GAP, np.sin(qy * GAP) / GAP; tx, ty = 2 * np.sin(qx * GAP / 2) / GAP, 2 * np.sin(qy * GAP / 2) / GAP
        size = tx ** 2 + ty ** 2
    # in the plane: along and across the wave; the crossed part changes sign between the two edges of the range, so slopes that vanish there are used in it
    squeeze = {(0, 0): tx ** 2, (1, 1): ty ** 2, (0, 1): sx * sy}; shear = {(0, 0): ty ** 2, (1, 1): tx ** 2, (0, 1): -sx * sy}
    return back(1j * sx).real, back(1j * sy).real, back(size ** 2).real, {k: back(v).real for k, v in squeeze.items()}, {k: back(v).real for k, v in shear.items()}


def half(s, z, cL, cT, parts):
    n = N * N; dx, dy, ripple, squeeze, shear = parts; I, O = np.eye(n), np.zeros((n, n))
    plane = [[cL ** 2 * squeeze[min(a, b), max(a, b)] + cT ** 2 * shear[min(a, b), max(a, b)] for b in (0, 1)] for a in (0, 1)]
    K = np.block([[ripple, O, O], [O, plane[0][0], plane[0][1]], [O, plane[1][0], plane[1][1]]])
    gx, gy = (-z * s[:, None] * d for d in (dx, dy))                          # what the tilt adds to the sideways rate of the weight
    M = np.block([[I + gx.T @ gx + gy.T @ gy, gx.T, gy.T], [gx, I, O], [gy, O, I]])
    e = la.eigvalsh(K, M); assert e[0] > -1e-7, e[0]
    return float(np.sqrt(np.clip(e, 0, None)).sum() / 2 / n)


def run(cL, way):
    parts, out = moves(way), {"cL over X": cL / 100, "slopes": way, "rows": []}
    for share in SHEARS:
        for z in SHIFTS:
            e = {k: half(s, z, cL / 100, share * cL / 100, parts) for k, s in arrangements().items()}
            out["rows"].append({"cT over cL": share, "z over R": z, "half quanta": e, "weight in the middle": half(np.zeros(N * N), z, cL / 100, share * cL / 100, parts)})
    return out


def together():
    worst = 1e9; out = []
    for name in sorted(glob.glob("sort_[0-9]*.json")):
        r = json.load(open(name))
        for x in r["rows"]:
            e = x["half quanta"]; top = e["all on one side"]; rest = {k: v for k, v in e.items() if k != "all on one side"}
            near = max(rest, key=rest.get); gap = top - rest[near]; least = min(rest, key=rest.get); worst = min(worst, gap)
            out.append({"cL over X": r["cL over X"], "slopes": r["slopes"], "cT over cL": x["cT over cL"], "z over R": x["z over R"], "all on one side": top, "over z^2, lead on the next": gap / x["z over R"] ** 2,
                        "next": near, "least": least, "over z^2, lead on the least": (top - rest[least]) / x["z over R"] ** 2, "lead on the least, share of all": (top - rest[least]) / top, "by turns, over z^2": (top - e["by turns"]) / x["z over R"] ** 2,
                        "at random, over z^2": (top - np.mean([v for k, v in e.items() if "random" in k])) / x["z over R"] ** 2})
    json.dump({"all on one side costs most in every case": worst > 0, "smallest lead": worst, "rows": out}, open("sort_together.json", "w"), indent=1)
    print("all on one side costs most in every case:", worst > 0, "smallest lead", worst)
    for r in out:
        print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "together":
        together()
    else:
        json.dump(run(int(a[0]), a[1]), open("sort_%s_%s.json" % tuple(a), "w"), indent=1)
