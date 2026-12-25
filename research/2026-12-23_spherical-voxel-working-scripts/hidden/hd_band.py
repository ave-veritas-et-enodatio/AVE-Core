"""Added after the lines were worked: at the patch size where a leftover half has half its weight, how far over the lock's edge is the pull, for every
shape of patch tried, and how wide is the strip of cancelled pulls in which nothing locks?

The strip: an opposite pull that copies the filled levels' own in all shells of neighbors, y times as strong, locks nothing while
1 - 1 / r < y < 1 + 1 / r', r the pull over the edge as it is, r' the same with its sign turned. Three stiffnesses: the row's inner end with the
leftovers' own part held, and empty space cut at 3 and 10 weights. Three speeds of the pointer, by its first turn: v / xi; what a pair of leftover
halves costs, two times half the full weight; and twice the full weight, past which nothing can follow. One family, and three on one pointer.
Writes out/band.json."""
import glob, itertools, json, math, os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: json.load(open(os.path.join(HERE, "out", n)))
SHELLS = [np.array(list(itertools.product((-.5, .5), repeat=3))), np.concatenate([np.eye(3), -np.eye(3)]), np.array([x for x in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, x)) == 2.])]
m = 40
q = np.stack(np.meshgrid(*[4 * math.pi * (np.arange(m) + .5) / m] * 3, indexing="ij"), -1).reshape(-1, 3)
f = np.stack(np.meshgrid(*[np.linspace(0, 2 * math.pi, 49)] * 3, indexing="ij"), -1).reshape(-1, 3)
W, F = [np.cos(q @ s.T).sum(1) for s in SHELLS], [np.cos(f @ s.T).sum(1) for s in SHELLS]


def first(J, n=10):
    Jq = sum(j * w for j, w in zip(J, W)); top = max(sum(j * w for j, w in zip(J, F)).max(), Jq.max())
    return 2 * (n - 1) / n ** 2 / float(np.mean((top - Jq + 1e-9 * abs(top)) ** -.5)) ** 2


stiff = {"row, own part, D = 0.8": read("pull_stiff_own.json")["found"]["found"]["0.8"]["stiffness times speed over weight squared"], "empty space, cut at 10": math.log(100) / 16 / math.pi ** 2, "empty space, cut at 3": math.log(9) / 16 / math.pi ** 2}

if __name__ == "__main__":
    shapes = {"smooth, 2 (the lines)": ({float(k): v for k, v in ((read(f"free_{n}.json")["KD/v"], read(f"free_{n}.json")["lowest level over D"]) for n in ("16_2", "16_4", "24_6", "24_8", "24_12"))}, read("pull_shape.json")["found"])}
    for p in sorted(glob.glob(os.path.join(HERE, "out", "shapes_*.json"))):
        d = json.load(open(p))
        shapes[("grip weaker between patches, " if d["plain"] else "smooth, " if d["sharp"] <= 2 else "thin walls, ") + f"{d['sharp']:g}"] = ({float(k): v for k, v in d["lowest level over D"].items()}, d.get("shape"))
    out = {"stiffness times speed over weight squared": stiff}
    for name, (low, sh) in shapes.items():
        x, y = np.array(sorted(low)), np.array([np.mean(low[k]) for k in sorted(low)])
        half = float(np.interp(.5, y, x)) if y.max() >= .5 else None
        if not sh:
            out[name] = {"lowest level by KD/v": dict(zip(x.tolist(), y.tolist()))}
            print(name, "| by size", np.round(y, 2))
            continue
        J, xi = sh["pulls by pair at spacings 0.866, 1, 1.414 cubes, over stiffness and K"], sh["length over which the direction is forgotten, over K"]
        a, b = first(J), first([-j for j in J])
        r = {"lowest level by KD/v": dict(zip(x.tolist(), y.tolist())), "half the weight at KD/v": half, "pulls": J, "forgets over, K": xi}
        if half:
            for g, s in stiff.items():
                for (speed, delta), many in itertools.product((("slow pointer", 1 / xi / half), ("a pair of leftovers", 1.), ("twice the full weight", 2.)), (1, 3)):
                    over = 16 * many * s * half * a / delta
                    under = 16 * many * s * half * b / delta
                    r[f"{g}, {speed}, families {many}"] = {"pull over the lock's edge": over, "strip, per cent of the pull": [100 * (1 - 1 / over), 100 * (1 + 1 / under)], "width": 100 * (1 / over + 1 / under)}
        out[name] = r
        print(name, "| half at", half, "| pulls", np.round(J, 2), "| xi", round(xi, 2), "| by size", np.round(y, 2))
        for k, v in r.items():
            if isinstance(v, dict) and "width" in v:
                print("    ", k, {a: np.round(b, 2).tolist() for a, b in v.items()})
    json.dump(out, open(os.path.join(HERE, "out", "band.json"), "w"), indent=1)
