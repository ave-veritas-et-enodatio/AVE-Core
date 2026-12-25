"""Three alike round loops, each threaded once by the two others: what does the linking do to their field energy, and how do they beat?
The loops lie on one ring surface (Villarceau's circles). Radius 1, and all inductances are in units of mu0 times the radius.
Kind: closed lines of current. Where: one set of three. How fast: at rest; and the beat. No net.  Prints and writes loops.json"""
import json
import numpy as np
from scipy.optimize import brentq


def loop(tilt, turn, points, away=None):
    """A round loop of radius 1 whose plane is tilted against the flat set, turned about the axis. Points and steps along it.
    away: how far its center lies from the axis. For loops on one ring surface that is the sine of the tilt."""
    t = 2 * np.pi * np.arange(points) / points
    s, c = np.sin(tilt), np.cos(tilt)
    place = np.array([(s if away is None else away) + np.cos(t), np.sin(t) * c, np.sin(t) * s])
    step = np.array([-np.sin(t), np.cos(t) * c, np.cos(t) * s]) * 2 * np.pi / points
    z = np.array([[np.cos(turn), -np.sin(turn), 0], [np.sin(turn), np.cos(turn), 0], [0, 0, 1]])
    return z @ place, z @ step


def distances(one, two):
    return np.sqrt(((one[:, :, None] - two[:, None, :]) ** 2).sum(axis=0))


def mutual(one, two):
    """Neumann's double integral, over 4 pi."""
    return float(((one[1].T @ two[1]) / distances(one[0], two[0])).sum() / (4 * np.pi))


def linking(one, two):
    """Gauss's integral: how often one loop goes through the other."""
    d = one[0][:, :, None] - two[0][:, None, :]
    cross = np.cross(one[1].T[:, None, :], two[1].T[None, :, :])
    return float(((cross.transpose(2, 0, 1) * d).sum(axis=0) / (d ** 2).sum(axis=0) ** 1.5).sum() / (4 * np.pi))


def closest(tilt, away=None):
    """The smallest distance between two of the loops, from a fine list of points on both."""
    a, b = loop(tilt, 0, 720, away), loop(tilt, 2 * np.pi / 3, 720, away)
    return float(distances(a[0], b[0]).min())


def own(thick):
    """A thin round line with its current on the surface (textbook)."""
    return np.log(8 / thick) - 2


def pair(tilt, points=1500, away=None):
    return mutual(loop(tilt, 0, points, away), loop(tilt, 2 * np.pi / 3, points, away))


if __name__ == "__main__":
    out = {"tilts": []}
    print("tilt   closest  thick   own L   coupling M  M/L     energy against three loops alone: same current / same flux   lowest beat")
    for degrees in [3, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 87]:
        tilt = np.radians(degrees)
        near = closest(tilt)
        thick = near / 2
        l, m = own(thick), pair(tilt, 3000 if degrees < 10 or degrees > 80 else 1500)
        row = dict(tilt=degrees, closest=near, thick=thick, own=l, coupling=m, share=m / l, current=1 + 2 * m / l, flux=1 / (1 + 2 * m / l))
        out["tilts"].append(row)
        print("%4d  %7.4f %7.4f %7.4f  %9.5f %8.4f     %7.4f / %7.4f      %s" % (degrees, near, thick, l, m, m / l, row["current"], row["flux"], "in step" if m > 0 else "120 degrees apart"))
    out["linking"] = [linking(loop(np.radians(x), 0, 800), loop(np.radians(x), 2 * np.pi / 3, 800)) for x in (30, 60)]
    print("times that one loop goes through another, at 30 and 60 degrees:", out["linking"])
    fine = np.linspace(3.0, 87.0, 337)
    values = np.array([pair(np.radians(x), 700) for x in fine])
    out["changes of sign"] = int((np.sign(values[1:]) != np.sign(values[:-1])).sum())
    out["least coupling"] = [float(fine[values.argmin()]), float(values.min())]
    print("changes of sign in a list a quarter of a degree fine:", out["changes of sign"], "; the coupling is least at %.1f degrees, with %.4f" % tuple(out["least coupling"]))

    # Added after: loops that do not lie on one ring surface. Their centers may be anywhere between the axis and the length of the radius
    out["wider"] = []
    print("\nadded after: centers nearer to the axis or farther out. Tilt at which the coupling changes sign, times one goes through another, least M/L with lines as thick as there is room")
    for away in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.97):
        tilts = np.arange(4.0, 87.0, 2.0)
        m = np.array([pair(np.radians(x), 900, away) for x in tilts])
        share = np.array([value / own(closest(np.radians(x), away) / 2) for x, value in zip(tilts, m)])
        change = np.flatnonzero(np.sign(m[1:]) != np.sign(m[:-1]))
        zero = [float(np.degrees(brentq(lambda x: pair(x, 900, away), np.radians(tilts[i]), np.radians(tilts[i + 1]), xtol=1e-6))) for i in change]
        turns = sorted({int(round(linking(loop(np.radians(x), 0, 500, away), loop(np.radians(x), 2 * np.pi / 3, 500, away)))) for x in (10, 30, 50, 70)})
        out["wider"].append(dict(away=away, zero=zero, linking=turns, least=float(share.min()), at=float(tilts[share.argmin()]), most=float(share.max())))
        print("center %.2f from the axis: %-22s linked %s   M/L from %.3f (at %d degrees) to %.3f" % (away, ["%.1f" % z for z in zero], turns, share.min(), tilts[share.argmin()], share.max()))
    out["far away it would be"] = float(np.degrees(np.arctan(np.sqrt(2))))
    print("for loops about one center it is %.2f degrees" % out["far away it would be"])


    def spread(which):
        return max(max(r[which], 1 / r[which]) for r in out["tilts"])


    out["largest factor, same current"], out["largest factor, same flux"] = spread("current"), spread("flux")
    print("largest factor either way: %.3f at the same current, %.3f at the same flux" % (out["largest factor, same current"], out["largest factor, same flux"]))

    # How much would a different thickness change? Lines ten and a hundred times thinner
    out["thinner"] = {}
    for thin in (10, 100):
        shares = [r["coupling"] / own(r["thick"] / thin) for r in out["tilts"]]
        out["thinner"][str(thin)] = [min(shares), max(shares)]
        print("lines %3d times thinner: M/L from %.4f to %.4f" % (thin, min(shares), max(shares)))

    # AVE-Core's arrangement: three loops at right angles about one center. Round ones cannot be Borromean, so long ones
    t = 2 * np.pi * np.arange(1200) / 1200
    long_one, long_step = np.array([np.cos(t), 0.45 * np.sin(t), 0 * t]), np.array([-np.sin(t), 0.45 * np.cos(t), 0 * t]) * 2 * np.pi / 1200
    turned = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    first, second = (long_one, long_step), (turned @ long_one, turned @ long_step)
    out["right angles"] = dict(coupling=mutual(first, second), linking=linking(first, second), closest=float(distances(first[0], second[0]).min()))
    print("three long loops at right angles about one center: coupling %.1e, linked %.1e times, closest %.3f" % tuple(out["right angles"][k] for k in ("coupling", "linking", "closest")))

    # One line folded in three against the same line in one loop. Three loops of a third of the radius, lines touching
    out["fold"] = {}
    for thick in (0.05, 0.01, 1e-3, 1e-6, 1e-12):
        single = np.log(8 / thick) - 2
        small, side = np.log(8 / (3 * thick)) - 2, np.log(8 / (6 * thick)) - 2
        out["fold"][str(thick)] = (3 * small / 3 + 6 * side / 3) / single
        print("a line of thickness %g of the radius, folded in three: field energy at the same current x %.3f" % (thick, out["fold"][str(thick)]))

    # What a proton asks for
    ratio, reduced, radius = 1836.15267, 386.15927, 0.8409
    out["asked"] = dict(each=ratio / 3, size=reduced / (ratio / 3), radius=radius, pull=(ratio / 3) ** 2, pull_electron_kev_per_fm=510.99895 / reduced)
    print("asked of each loop: %.1f times an electron's energy. A loop that much smaller has a radius of %.3f fm (a proton's charge: %.3f); it is pulled together %.2e times as hard" % (ratio / 3, out["asked"]["size"], radius, (ratio / 3) ** 2))
    json.dump(out, open("loops.json", "w"), indent=1)
