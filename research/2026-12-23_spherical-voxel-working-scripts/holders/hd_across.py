"""A mark that is read across neighboring voxels: does it hold one light electron at any price, and what does it ask for instead?

The case was found by "Find what holds voxels in place"; this is a second look with a script of its own, on the table H of section 9PG (joint/jo_common.py).
Take H at a price below its balance and keep only the sign of its levels, S. With s = +1 for ends and -1 for missing opposite ends the new table is
h = s + S. (Standard: Neuberger 1998; Creutz, Horvath and Neuberger 2001.) Since s and S both square to one, h h = s h + h s holds for every H (*identity*).

1 price    levels at rest, the least level of all other waves, and the speed four ways, at prices on both sides of the balance
2 unlike   what a small difference in strength between the two parts does
3 reach    the strongest step by distance between voxels
4 uneven   the same on foams without order
Levels in units of one part, prices in steps, lengths in mean distances of neighbors.
hd_across.py      writes out/across.json, half a minute"""
import itertools
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("AVE_SCRIPTS", HERE.parent))
OUT = Path(os.environ.get("HD_OUT", HERE / "out"))
sys.path.insert(0, str(ROOT / "joint"))
import jo_common as jo          # noqa: E402
import numpy as np              # noqa: E402

te = jo.te
PRICES = (6.6, 6.45, 6.0, 5.4, 4.8, 4.4, 4.2)
MIDDLE = 5.4
WAYS = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 3.0]])
WAYS /= np.linalg.norm(WAYS, axis=1)[:, None]


def signs(H):
    """the table with every level put to plus or minus one, and the least level of H"""
    w, v = np.linalg.eigh(H)
    return (v * np.sign(w)) @ v.conj().T, float(np.abs(w).min())


class Wide:
    """h = (1 + unlike) s + S for a foam's table"""

    def __init__(self, at, n):
        self.at, self.s = at, np.r_[np.ones(2 * n), -np.ones(2 * n)]

    def table(self, k, price, unlike=0.0):
        S, least = signs(self.at(k) + price * np.diag(self.s))
        return S + (1 + unlike) * np.diag(self.s), least

    def levels(self, k, price, unlike=0.0):
        return np.sort(np.abs(np.linalg.eigvalsh(self.table(k, price, unlike)[0])))


def kelvin():
    """Kelvin's foam folded to one voxel, with the three ways that span its net"""
    foam = te.Foam(*te.kelvin(3))
    pl = jo.Places(foam)
    _, name = jo.one_voxel(foam, pl)
    one = jo.fold(pl.table(price=0.0), name, 24, foam.n)
    ways = np.unique(np.round(one.D, 6), axis=0)
    ways = ways[np.linalg.norm(ways, axis=1) > 1e-6]
    net = min((np.array(t) for t in itertools.combinations(ways, 3) if abs(np.linalg.det(np.array(t))) > 1e-6), key=lambda t: (round(abs(np.linalg.det(t)), 6), np.linalg.norm(t)))
    return Wide(one.at, 24), net


def by_price(f, waves):
    rows = []
    for p in PRICES:
        rest = f.levels(np.zeros(3), p)
        low = np.array([f.levels(k, p)[0] for k in waves])
        rows.append(dict(price=p, at_rest=rest[:6].round(6).tolist(), least_elsewhere=float(low.min()), least_of_H=min(f.table(k, p)[1] for k in waves),
                         speed=[float(f.levels(1e-3 * u, p)[0] / 1e-3) for u in WAYS]))
        q = rows[-1]
        print(f"price {p:4.2f}: at rest {q['at_rest'][:5]}, least of {len(waves)} other waves {q['least_elsewhere']:.3f}, speed four ways {np.round(q['speed'], 3)}")
    return rows


def reach(f, net, N=10):
    """the steps by distance: the table over a grid of waves, turned back into steps from voxel to voxel"""
    grid = np.array(list(itertools.product(range(N), repeat=3)))
    waves = grid / N @ (2 * np.pi * np.linalg.inv(net).T)
    T = np.fft.ifftn(np.array([f.table(k, MIDDLE)[0] for k in waves]).reshape(N, N, N, *2 * (len(f.s),)), axes=(0, 1, 2))
    far = np.linalg.norm(((grid + N // 2) % N - N // 2) @ net, axis=1).round(2)
    size = np.array([np.linalg.norm(T[tuple(g)], 2) for g in grid])
    out = {float(d): float(size[far == d].max()) for d in np.unique(far)[:9]}
    print("strongest step by distance:", {d: float(f"{v:.2g}") for d, v in out.items()})
    return waves[1:], out


def uneven(seed, voxels=12):
    foam = te.Foam(*te.evened(voxels, seed))
    pl = jo.Places(foam)
    f = Wide(pl.table(price=0.0).at, pl.n)
    rest = f.levels(np.zeros(3), MIDDLE)
    line = [float(f.levels(x * WAYS[3], MIDDLE)[0]) for x in np.linspace(-0.06, 0.06, 7)]
    print(f"foam without order {seed}: at rest {rest[:6].round(4)}, least along one way within 0.06 of rest {min(line):.4f}")
    return dict(at_rest=rest[:6].tolist(), along=line)


if __name__ == "__main__":
    f, net = kelvin()
    waves, steps = reach(f, net)
    out = dict(reach=steps, by_price=by_price(f, waves), unlike={})
    for d in (0.0, 1e-8, 1e-4, 1e-2, -1e-2, 0.1):
        out["unlike"][d] = float(f.levels(np.zeros(3), MIDDLE, d)[0])
    print("lowest at rest if the two parts are unlike by so much:", {d: float(f"{v:.6g}") for d, v in out["unlike"].items()})
    out["uneven"] = {seed: uneven(seed) for seed in (3, 4)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "across.json").write_text(json.dumps(out, indent=1) + "\n")
