"""Band map: frequency against wavelength for the electron's wave and for light on a voxel surface.

Nothing is stepped in time. The surface is a film of constant bend made by
../film/fm_tests.py on one of three nets; its waves are found directly at each
wavelength. The electron's levels come in pairs, plus and minus; the plus half is given.

Light's rates are scaled so that its speed at long waves equals the electron's top speed.
Nothing in the model ties the two; the scaling is put in by hand, as measurement has it.

Command line:
  band_map.py <four|three|eight> <share of space inside, 0 for no bend> [--grid 12]
              [--steps 8] [--zone 4] [--part I --of N] [--out NAME]
Rates are in surface speed over voxel radius, distances from the middle in one over
voxel radius. --part and --of split the search of the whole repeat over several
processes; `band_map.py --join NAME` then puts the parts together and draws the figure.
"""
import argparse
import glob
import itertools
import json
import math
import os
import sys

import numpy as np
import scipy.linalg as la

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "film"))

DIRECTIONS = {"along (1,1,1)": (1, 1, 1), "along (1,0,0)": (1, 0, 0)}


def electron(film, k, bands=6):
    """The lowest rates at one place, from the rate itself (free of the covering's roughness)."""
    from fm_tests import cut

    want = 2 * bands + 6
    e, _, g, _, m = film.waves(k, want)
    c = min(cut(e, want), cut(g, want))
    return np.sort(la.svdvals(m[:c, :c]))[: 2 * bands] * film.R


def light(film, k, bands=6, near=27, reach=8):
    """The lowest rates of light at one place: electric part on the surface, magnetic part on both sides."""
    from fm_tests import currents

    j, xc = currents(film, k, near)
    q = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3))) @ film.B + k
    size = np.linalg.norm(q, axis=1)
    rim = reach * 2 * math.pi / np.linalg.norm(film.A, axis=1).max()
    store, half = 0, None
    for cap, below in ((rim / 2, 0), (rim, rim / 2)):
        z = q[(size < cap) & (size >= below)]
        h = np.einsum("gt,tiw->giw", np.exp(-1j * z @ xc.T) * film.f.A, j)
        store = store + np.einsum("giw,gix,g->wx", h.conj(), h, 1 / (z**2).sum(1)) / film.V
        half = store.copy() if half is None else half
    rates = np.sort(1 / np.sqrt(np.clip(la.eigvalsh(2 * store - half), 1e-12, None)))[:bands] * math.sqrt(film.R)
    return rates * (2 / 3) / math.sqrt(1.5 * film.V / film.area / film.R)


def rim_along(film, d):
    """How far the repeat's own cell reaches from the middle in one direction."""
    b = np.array([v for v in itertools.product((-2, -1, 0, 1, 2), repeat=3) if any(v)]) @ film.B
    t = (b**2).sum(1) / 2 / np.maximum(b @ d, 1e-12)
    return float(t[b @ d > 1e-9].min())


def lines(film, steps, bands):
    out = {}
    for name, d in DIRECTIONS.items():
        d = np.array(d) / np.linalg.norm(d)
        t = rim_along(film, d) * np.r_[0.02, np.arange(1, steps + 1) / steps]
        out[name] = {
            "distance": (t * film.R).tolist(),
            "electron": [electron(film, x * d, bands).tolist() for x in t],
            "light": [light(film, x * d, bands).tolist() for x in t],
        }
    return out


def places(film, m):
    """Places over half of the repeat (the other half mirrors it), set off from the middle."""
    u = (np.arange(m) + 0.5) / m - 0.5
    return [np.array(v) @ film.B for v in itertools.product(u, repeat=3) if v[2] > 0]


def gaps(rows, least=0.02):
    """Ranges of rate that no wave has at any place looked at. rows: places by bands."""
    r = np.sort(np.array(rows), 1)
    lo, hi = r.min(0), r.max(0)
    out = [] if lo[0] < least else [[0.0, float(lo[0])]]
    top = hi[0]
    for i in range(1, r.shape[1]):
        if lo[i] > top + least:
            out.append([float(top), float(lo[i])])
        top = max(top, hi[i])
    return out


def join(name):
    parts = [json.load(open(f)) for f in sorted(glob.glob(name + "_part*.json"))]
    assert parts and len(parts) == parts[0]["of"], "parts missing"
    res = {k: v for k, v in parts[0].items() if k not in ("part", "of", "zone")}
    along = {w: [r for q in res["lines"].values() for r in q[w]] for w in ("electron", "light")}
    zone = {w: sum((p["zone"][w] for p in parts), []) for w in ("electron", "light")}
    # the middle itself is not on the grid; the lines pass close to it
    res["places searched"] = len(zone["electron"])
    res["gaps"] = {w: gaps(zone[w] + along[w]) for w in along}
    res["looked up to"] = {w: float(min(max(r) for r in zone[w] + along[w])) for w in along}
    json.dump(res, open(name + ".json", "w"), indent=1)
    for f in glob.glob(name + "_part*.json"):
        os.remove(f)
    print(json.dumps({k: res[k] for k in ("net", "share inside", "bend", "places searched", "gaps", "looked up to")}, indent=1))
    from figures import band_figure

    band_figure(name + ".png", res)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("net", nargs="?")
    ap.add_argument("share", nargs="?", type=float)
    ap.add_argument("--grid", type=int, default=12)
    ap.add_argument("--steps", type=int, default=8)
    ap.add_argument("--zone", type=int, default=4)
    ap.add_argument("--bands", type=int, default=4)
    ap.add_argument("--part", type=int, default=0)
    ap.add_argument("--of", type=int, default=1)
    ap.add_argument("--out", default=None)
    ap.add_argument("--join", default=None)
    a = ap.parse_args()
    if a.join:
        return join(a.join)
    from fm_tests import Film

    film = Film(a.net, a.share, a.grid)
    name = a.out or f"bands_{a.net}_{a.share:g}"
    ks = places(film, a.zone)[a.part :: a.of]
    res = {"net": a.net, "share inside": film.share, "bend": film.H0 * film.R, "grid": a.grid, "points": len(film.x), "part": a.part, "of": a.of}
    res["lines"] = lines(film, a.steps, a.bands) if a.part == 0 else {}
    res["zone"] = {"electron": [electron(film, k, a.bands).tolist() for k in ks], "light": [light(film, k, a.bands).tolist() for k in ks]}
    json.dump(res, open(f"{name}_part{a.part}.json", "w"))
    if a.of == 1:
        join(name)


if __name__ == "__main__":
    main()
