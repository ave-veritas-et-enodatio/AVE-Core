"""What could hold a core and stop it? Lines Q2283 to Q2285. An endless row in joined voxels, one lean x for all gaps, own ties untouched.
A push along the steps: each step's length costs F/beta exp(-beta y), y how far it has grown; F balances the levels' pull in the even row. It falls beta times as fast as the tie.
  1 for each beta: does the even row give way, where does it come to rest, how strong are the steps, does the reach pass the mark at which a second light electron comes;
  2 which beta gives the trial's steps, and how the electron's weight hangs on beta, on the push's strength, on a hard stop's place, and on the even step;
  3 the same with more or less push than balances.
Writes out/stop.json."""
import json

import sn_row as sn
from sn_row import np, sb

from scipy.optimize import brentq

GRID = sb.waves(24)
F0 = 2 * sn.C * sn.slopes(GRID, 2 * sn.C, 0.0)[2] / 2                         # pull on one step in the even row, for each unit of ln(step)


def slope(x, beta, p=1.0, c=sn.C, F=F0):
    """What drives the lean on: levels' push less what holds"""
    return sn.lean(GRID, c, x)[1] - 2 * p * F * np.sinh(beta * x)


def rests(beta, p=1.0, c=sn.C, F=F0, top=5.0):
    """All places where the slope is nought and falling, from x = 0 up"""
    xs = np.concatenate([np.linspace(1e-3, 1.5, 151), np.linspace(1.52, top, 88)])
    s = np.array([slope(x, beta, p, c, F) for x in xs])
    found = [0.0] if s[0] < 0 else []
    for i in range(len(xs) - 1):
        if s[i] > 0 >= s[i + 1]:
            found.append(float(brentq(slope, xs[i], xs[i + 1], args=(beta, p, c, F), xtol=1e-12)))
    return found


def energy(x, beta, p=1.0, c=sn.C, F=F0):
    return sn.lean(GRID, c, x)[0] - sn.lean(GRID, c, 0.0)[0] + 2 * p * F / beta * (np.cosh(beta * x) - 1)


def main():
    out = dict(balance=F0)
    A = sn.answers(GRID, sn.C)
    gives_way = 1 + 2 * sn.C**2 * A / F0
    mark = float(np.arccosh(sn.NEXT / (2 * sn.C)))                            # lean at which the reach a + b passes the next resting points
    print(f"pull on one step in the even row {F0:.4f} beats for each unit of ln(step); the even row gives way for beta under {gives_way:.4f}")
    print(f"reach a + b over {sn.NEXT:.4f} from a lean of {mark:.4f} on: steps {sn.C * np.exp(mark):.4f} and {sn.C * np.exp(-mark):.4f}, {np.exp(2 * mark):.1f} to one")
    fit = brentq(lambda b: slope(sn.LEAN, b), 1.5, 4)
    copies = brentq(lambda b: slope(mark, b), 1.5, 4)
    out.update(gives_way=gives_way, mark=mark, fit=fit, copies=copies)
    print(f"the trial's steps come to rest at beta {fit:.4f}; a second light electron from beta {copies:.4f} down")
    out["rests"] = []
    for b in (4.0, 3.6, 3.5, 3.4, 3.2, fit, 2.9, 2.8, 2.6, copies, 2.2, 2.0, 1.8, 1.5):
        r = rests(b)
        row = dict(beta=b, rests=[dict(lean=x, strong=sn.C * np.exp(x), weak=sn.C * np.exp(-x), ratio=float(np.exp(2 * x)), energy=energy(x, b)) for x in r])
        out["rests"].append(row)
        print(f"  beta {b:.3f}: " + ("; ".join(f"lean {x['lean']:.4f}, steps {x['strong']:.3f} and {x['weak']:.4f}, {x['ratio']:.1f} to one, {x['energy']:+.4f} beats" for x in row["rests"]) or "none up to 5"))
    # how fine
    w0 = sn.weight(sn.LEAN)
    at = lambda b=fit, p=1.0, c=sn.C: rests(b, p, c, top=2.0)[-1]             # noqa: E731
    fine = {}
    for name, hi, lo in (("push's rate", at(b=fit * 1.01), at(b=fit * 0.99)), ("push's strength", at(p=1.01), at(p=0.99)), ("even step, push kept", at(c=sn.C * 1.01), at(c=sn.C * 0.99))):
        fine[name] = [sn.weight(hi) / w0, sn.weight(lo) / w0, hi, lo]
        print(f"one per cent more {name}: lean {hi:.4f}, an electron on 15 a side {sn.weight(hi) / w0:.3f} of its weight; one per cent less: {lo:.4f}, {sn.weight(lo) / w0:.3f}")
    fine["hard stop"] = [sn.weight(1.01 * sn.LEAN) / w0, sn.weight(0.99 * sn.LEAN) / w0]
    print(f"one per cent on a hard stop's place: {fine['hard stop'][0]:.3f} and {fine['hard stop'][1]:.3f}")
    out["fine"] = fine
    # strength against rate: where the trial's steps come out, and how sharp it is there
    out["strength"] = []
    for b in (2.0, 2.5, 3.0, 4.0, 6.0, 10.0, 20.0):
        p = brentq(lambda y: slope(sn.LEAN, b, y), 1e-6, 5)
        edge = gives_way / b                                                  # the even row gives way for less push than this
        h = 1e-3
        try:
            up, dn = brentq(lambda x: slope(x, b, p * (1 + h)), 0.2, 0.8), brentq(lambda x: slope(x, b, p * (1 - h)), 0.2, 0.8)
            sharp = float(np.log(sn.weight(up) / sn.weight(dn)) / (2 * h))
        except ValueError:
            sharp = float("nan")
        stable = slope(sn.LEAN + 1e-4, b, p) < 0
        out["strength"].append(dict(beta=b, strength=p, gives_way=edge, sharp=sharp, stable=bool(stable)))
        print(f"  push falling {b:4.1f} times as fast: the trial's steps need {p:.4f} of the balance (the even row gives way under {edge:.4f}); {'a rest' if stable else 'NO rest, it runs on'}; one per cent more push makes the electron {np.exp(sharp / 100):.3f} times as heavy")
    json.dump(out, open(sn.os.path.join(sn.HERE, "out", "stop.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
