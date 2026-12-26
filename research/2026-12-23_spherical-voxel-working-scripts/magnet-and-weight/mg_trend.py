"""Collects the runs: what falls with the number of voxels, and what it means for a real electron.

Usage: mg_trend.py. Reads the outputs of the other mg_ scripts, writes trend.json"""
import numpy as np

import mg_common as mg

SETS = {30: range(16), 60: range(12), 120: range(8), 240: range(4)}
HBARC, REST, LIGHT, CMB = 3.16152677e-26, 8.1871058e-14, 299792458., 369820.    # J m, J, m/s; the Sun's speed against the sky's glow, m/s
EV = 1.602176634e-19
FAST = 2.3e15 * EV                                                              # the Crab nebula's fastest electrons, as in section 9UB
SIZES = {"3.5e-29 m": 3.5e-29, "Planck length": 1.616255e-35}
MONTH = 86400 * 30


def power(x, y, relative):
    """Slope of log y against log x, weighted by the relative errors, with its error."""
    x, y, w = np.log(x), np.log(y), 1 / np.asarray(relative) ** 2
    x0 = (w * x).sum() / w.sum()
    s = (w * (x - x0) ** 2).sum()
    return float((w * (x - x0) * (y - (w * y).sum() / w.sum())).sum() / s), float(s ** -.5)


def main():
    foams = {n: [mg.load("foam_uneven_%d_%d.json" % (n, s)) for s in seeds] for n, seeds in SETS.items()}
    out, rows = {}, []
    for n, fs in foams.items():
        o = np.array([f["offset, counted along the hand"] for f in fs])
        b = np.array([f["balance"] for f in fs])
        slope = np.mean([f["rest energy for each step of price"] for f in fs])
        v = np.array([f["own top speeds"] for f in fs])
        m = len(fs)
        rows.append({"voxels": n, "foams": m, "offset, root mean square": float(np.sqrt((o ** 2).mean())), "offset, mean": float(o.mean()), "offset, least and largest size": [float(abs(o).min()), float(abs(o).max())],
                     "balance, mean": float(b.mean()), "balance, spread": float(b.std(ddof=1)), "rest energy for each step of price": float(slope),
                     "spread of the rest energy times the root of the voxels": float(b.std(ddof=1) * slope * n ** .5), "own top speed": float(np.sqrt((v ** 2).mean())),
                     "largest less least of a foam's three speeds, over the mean": float(((v.max(1) - v.min(1)) / v.mean(1)).mean()),
                     "speeds that only a hand allows, over the own, root mean square": float(np.sqrt(np.mean([f["speeds that only a hand allows, over the own"] ** 2 for f in fs]))),
                     "half of g less one, for each step of rest energy: mean, least, largest": [float(q(np.array([f["half of g less one, for each step of rest energy, from the far levels"] for f in fs]))) for q in (np.mean, np.min, np.max)],
                     "room of a voxel": float(np.mean([f["room of a voxel"] for f in fs]))})
    out["by the number of voxels"] = rows
    col = lambda k: np.array([r[k] for r in rows])
    n, m = col("voxels"), col("foams")
    err = 1 / np.sqrt(2 * m)
    out["power of the offset"] = power(n, col("offset, root mean square"), err)
    out["power of the balance's spread"] = power(n, col("balance, spread"), 1 / np.sqrt(2 * (m - 1)))
    out["power of the unlike speeds"] = power(n, col("largest less least of a foam's three speeds, over the mean"), 1 / np.sqrt(4 * m))
    out["power of the speeds that only a hand allows"] = power(n, col("speeds that only a hand allows, over the own, root mean square"), err)
    z = np.concatenate([np.array([f["offset, counted along the hand"] for f in fs]) * k ** .5 for k, fs in foams.items()])
    out["offset times the root of the voxels: mean, its error, root mean square"] = [float(z.mean()), float(z.std(ddof=1) / len(z) ** .5), float(np.sqrt((z ** 2).mean()))]
    s = np.concatenate([(np.array([f["balance"] for f in fs]) - np.mean([f["balance"] for f in fs])) * np.mean([f["rest energy for each step of price"] for f in fs]) * (k * len(fs) / (len(fs) - 1)) ** .5 for k, fs in foams.items()])
    spread = float(np.sqrt((s ** 2).mean()))
    a = col("spread of the rest energy times the root of the voxels")
    out["rest energy's spread times the root of the voxels: all, largest over least of the four sizes"] = [spread, float(a.max() / a.min())]
    v, room = rows[-1]["own top speed"], rows[-1]["room of a voxel"]
    left = np.mean([f["half of g less one, for each step of rest energy, from the far levels"] for fs in (foams[120], foams[240]) for f in fs])

    # a mirror image, a hand in good order, foams that are their own image
    pairs = [(mg.load("foam_uneven_30_%d.json" % s), mg.load("foam_image_30_%d.json" % s)) for s in range(4)]
    out["an uneven foam and its image: offsets added, largest"] = float(max(abs(a["offset, counted along the hand"] + b["offset, counted along the hand"]) for a, b in pairs))
    screw = {f: [mg.load("foam_%s_2_%d.json" % (k, f))["offset, counted along the hand"] for k in ("screw", "screw-m")] for f in (25, 50, 100)}
    out["moved along a screw by thousandths, left and right: offsets"] = {str(k): x for k, x in screw.items()}
    f = np.array([25, 50, 100.])
    o = np.array([abs(np.array(screw[k])).mean() for k in (25, 50, 100)])
    out["power of the offset with the shift: all three, each pair"] = [float(np.polyfit(np.log(f), np.log(o), 1)[0])] + [float(np.log(o[i + 1] / o[i]) / np.log(2)) for i in (0, 1)]
    own = [mg.load("foam_own_30_%d.json" % s) for s in range(1, 7)] + [mg.load("foam_own_60_%d.json" % s) for s in (1, 2)]
    out["foams that are their own image: least level, offset, speeds only a hand allows, largest"] = [float(max(f[k] for f in own)) if k != "offset, counted along the hand" else float(max(abs(f[k]) for f in own))
                                                                                       for k in ("least level", "offset, counted along the hand", "speeds that only a hand allows, over the own")]
    # a real electron
    wires = -np.mean([mg.load("wires_uneven_120_%d.json" % s)["steps across walls and seams alike"] for s in range(4)])
    out["weight that unlike wires leave, for each part of difference in their steps"] = float(wires)
    real = {}
    for tag, d in SIZES.items():
        hop = HBARC / 2 / d
        step = 2 / v * hop                                                      # what a step is worth if the end runs as fast as light
        E = REST / step
        small = (REST * d / HBARC) ** 2 * (spread / v) ** 2 * room
        slow, fast = np.pi * d / small, clear_way(d, spread / v, room)
        patches = (HBARC / REST / d) ** 3 / room
        real[tag] = {"hop, J": hop, "step over hop": 2 / v, "rest energy in steps": E, "half of g less one, left over": float(left * E),
                     "free path of a slow electron, m": slow, "seconds between hits at the Sun's speed against the sky's glow": slow / CMB, "hits a month": MONTH / (slow / CMB),
                     "free path of the Crab's fastest, m": fast, "offset by chance over an electron's own length, eV": float(out["offset times the root of the voxels: mean, its error, root mean square"][2] * step / patches ** .5 / EV),
                     "wires alike in their steps to": float(E / wires), "offset of 30 voxels that repeat, eV": float(rows[0]["offset, root mean square"] * step / EV)}
    out["a real electron"] = real
    out["size at which the magnet's left over reaches 1e-12, m"] = 3.5e-29 * 1e-12 / real["3.5e-29 m"]["half of g less one, left over"]
    mg.save("trend.json", out)
    return out


def clear_way(d, s, room):
    """Free path of the Crab's fastest electrons."""
    return float(2 * np.pi * d / ((FAST * d / HBARC) ** 2 * s ** 2 * room))


if __name__ == "__main__":
    for k, v in main().items():
        print(k, "|", v if not isinstance(v, (list, dict)) or not isinstance(v[0] if isinstance(v, list) else v, dict) else "")
        if isinstance(v, dict):
            for a, b in v.items():
                print("     ", a, ":", b)
        elif isinstance(v, list) and isinstance(v[0], dict):
            for r in v:
                print("     ", r)
