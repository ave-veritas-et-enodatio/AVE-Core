"""Draws the outputs together: how much of an uneven foam's split is left over long ways, how long a spin would last in it, and a
few numbers by hand. Usage: te_numbers.py. Reads out/uneven_*.json and writes out/numbers.json."""
import json
import os
from pathlib import Path

import numpy as np

import te_common as te

H, E, C, G = 6.62607015e-34, 1.602176634e-19, 299792458.0, 6.67430e-11
HBAR = H / (2 * np.pi)
PLANCK = (HBAR * G / C ** 3) ** .5
AT = {"the Planck length": PLANCK, "1e-31 m": 1e-31, "3.5e-29 m": 3.5e-29}      # distance of neighbors
RING = {"3.5e-29 m": 4.886495019391639, "1e-31 m": 5.786025779169679}          # hops, what holds a ring of the strands: looseends/out/numbers.json and finer.json
OURS = 3.7e5                                                                   # m/s, our pace against the sky
THINGS = {"a nucleon": (1e-15, 60 * 3600.), "an electron in an atom": (1e-10, 60.)}     # size in m, and how long its spin is seen to keep its way, s
OUT = Path(os.environ.get("TE_OUT", te.HERE / "out"))


def left_over(kind, label, least=8000, below=.9):
    """Power of the split's pattern for endless waves: a straight line in the wave number squared through the long waves, over all large foams."""
    foams = [json.loads(p.read_text()) for p in sorted(OUT.glob("uneven_*.json"))]
    foams = [f for f in foams if f["voxels"] >= least]

    def fit(fs):
        x, y, w = [], [], []
        for f in fs:
            r = f[kind][label]
            for k, p, n in zip(r["wave number (1/d)"], r["power over that of corners without knowledge of each other"], r["waves in each"]):
                if k < below:
                    x.append(k * k)
                    y.append(p)
                    w.append(n ** .5)
        return np.polyfit(x, y, 1, w=w)[1]

    rng = np.random.default_rng(4)
    many = [fit([foams[i] for i in rng.integers(len(foams), size=len(foams))]) for _ in range(400)]
    rms = np.sqrt(np.mean([f[kind]["split, middle and root of the mean square, in hops"][1] ** 2 for f in foams]))
    dense = np.mean([f["corners in a cube of side d"] for f in foams])
    return {"foams": len(foams), "left over": float(fit(foams)), "give or take": float(np.std(many)), "split, root of the mean square, hops": float(rms), "corners in a cube of side d": float(dense)}


def lasts(part, d, size, pattern):
    """Seconds until a spin that is spread over `size` has lost its way, if the pattern under it is a new one after `pattern` seconds."""
    mean_square = part["split, root of the mean square, hops"] ** 2 * part["left over"] / (part["corners in a cube of side d"] * (size / d) ** 3)
    return 1 / (mean_square * (C / (2 * d)) ** 2 * pattern)


if __name__ == "__main__":
    parts = {k + ", " + w: left_over(k, w) for k in ("crossings alike", "crossings by wall area") for w in ("every corner alike", "corners by the room they have")}
    table = {}
    for thing, (size, seen) in THINGS.items():
        for name, d in AT.items():
            row = {"seen, s": seen}
            for how, pattern in (("a foam that stands still, s", size / OURS), ("a new pattern after 10 beats, s", 10 * d / C)):
                t = [lasts(p, d, size, pattern) for p in parts.values()]
                row[how] = [min(t), max(t)]
            t = [lasts(p, d, size, d / C) / seen for p in parts.values()]
            row["the pattern may last at most, beats"] = [min(t), max(t)]
            row["and in steps of our way through it, a foam that stands still lasts, beats"] = size / OURS * C / d
            table[thing + ", " + name] = row
    price = {}
    for f in sorted(OUT.glob("tie_*.json")):
        r = json.loads(f.read_text())
        price[f.stem[4:]] = [x["cost, in what holds a ring"]["one end alone"] for x in r["corners"]]
    costs = {d: [min(map(min, price.values())) * k, max(map(max, price.values())) * k] for d, k in RING.items()}
    data = {"left over long ways": parts, "spins": table, "one hop, GeV": {k: HBAR * C / (2 * d) / E / 1e9 for k, d in AT.items()}, "one beat, s": {k: d / C for k, d in AT.items()},
            "a partner's end costs, in what holds a ring": price, "with the strands' hold, hops": costs, "a pair of double ends at least, hops": {k: 2 * v[0] for k, v in costs.items()},
            "one-pole motor, volts for a turn each second": H / E, "gyrator of one unit, ohm": H / E ** 2, "times light's 377 ohm": H / E ** 2 / (4e-7 * np.pi * C),
            "dipole of a pair for light's charge, e cm": {k: [100 * d * x for x in (.156, .221)] for k, d in AT.items()}}
    te.save("numbers.json", data)
    for k, v in parts.items():
        print(k, {a: round(b, 4) for a, b in v.items()})
    for k, v in table.items():
        print(k, {a: (["%.2g" % x for x in b] if isinstance(b, list) else "%.3g" % b) for a, b in v.items()})
    print({k: v for k, v in data.items() if k not in ("left over long ways", "spins")})
