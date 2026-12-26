"""A core that trembles, line Q2286. One core between hard stops at +-lean, all others taken by their mean: steps a = c <exp x>, b = c <exp -x>, and the levels of an endless row in joined
voxels answer to them at once. How much inertia does a core need before leaning to one side pays? Inertia in hbar^2 over a beat, for a lean counted as in sn_row.py.
  1 the even state's own limit: the core's answer to a push, from the exact states of the box, times what the levels push back for each unit of mean lean;
  2 the whole way: least energy over states of the box at given inertia, to see whether the lean comes gently or in a jump;
  3 the same with a holder; 4 what that inertia means as a weight.
Writes out/tremble.json."""
import json

import sn_row as sn
from sn_row import np, sb

GRID, STATES = sb.waves(24), 40


def box(stop):
    """States of a box from -stop to stop: energies for inertia one, and the tables of exp(x), exp(-x), x^2"""
    n = np.arange(1, STATES + 1)
    x, w = np.polynomial.legendre.leggauss(400)
    x, w = x * stop, w * stop
    f = np.array([np.sin(m * np.pi * (x + stop) / (2 * stop)) for m in n]) / np.sqrt(stop)
    t = lambda g: (f * (w * g(x))) @ f.T                                      # noqa: E731
    return (n * np.pi / (2 * stop))**2 / 2, t(np.exp), t(lambda y: np.exp(-y)), t(np.square)


def settle(I, stop, K=0.0, start=0.2, even=False):
    """The mean of all others and one core's lowest state, until they agree; even: held astride the middle. Returns the mean steps, energy for a gap"""
    kin, up, dn, sq = box(stop)
    lo = np.linalg.eigh(np.diag(kin / I) + K / 2 * sq - start * (up - dn))[1][:, 0]
    for turn in range(4000):
        a, b = sn.C * lo @ up @ lo, sn.C * lo @ dn @ lo
        if even:
            a = b = (a + b) / 2
        E, _, gs, gd = sn.slopes(GRID, a + b, a - b)
        ga, gb = gs + gd, gs - gd                                             # gain for each unit of a, of b
        H = np.diag(kin / I) + K / 2 * sq - ga * sn.C * up - gb * sn.C * dn
        new = np.linalg.eigh(H)[1][:, 0]
        new *= np.sign(new[0]) * np.sign(lo[0])
        step = np.abs(new - lo).max()
        lo = 0.5 * lo + 0.5 * new
        lo /= np.linalg.norm(lo)
        if step < 1e-10:
            break
    a, b = sn.C * lo @ up @ lo, sn.C * lo @ dn @ lo
    return float(a), float(b), float(lo**2 @ kin / I + K / 2 * (lo @ sq @ lo) + sn.slopes(GRID, a + b, a - b)[0])


def limit(stop, K=0.0):
    """Inertia at which the even state first gives way: 1 = (levels' answer) x (core's answer)"""
    kin, up, dn, sq = box(stop)

    def loop(I):
        # the even state itself: one core in the even mean of all others
        e, V = np.linalg.eigh(np.diag(kin / I) + K / 2 * sq)
        for turn in range(200):
            lo = V[:, 0]
            c = sn.C * lo @ up @ lo
            gs = sn.slopes(GRID, 2 * c, 0.0)[2]
            e, V = np.linalg.eigh(np.diag(kin / I) + K / 2 * sq - gs * sn.C * (up + dn))
        lo = V[:, 0]
        m = V.T @ ((up - dn) / 2) @ lo                                        # sinh x between the states
        ans = 2 * float((m[1:]**2 / (e[1:] - e[0])).sum())
        return 4 * sn.answers(GRID, c) * sn.C**2 * ans                        # energy -2 A y^2 for y = c <sinh x>, so a push of 4 A c^2 <sinh x> on sinh x

    lo, hi = 1.0, 1e6
    for _ in range(60):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if loop(mid) < 1 else (lo, mid)
    return hi


def main():
    out = {}
    for stop in (sn.LEAN, 0.8, 1.15):
        out[f"limit {stop:.3f}"] = I = limit(stop)
        print(f"stops at {stop:.3f}, no holder: a core takes a side from an inertia of {I:.0f} hbar^2 per beat on; its first swing then has {3 * np.pi**2 / (8 * I * stop**2):.4f} beats")
    I0 = out[f"limit {sn.LEAN:.3f}"]
    K = 0.5 * 2 * 0.2078
    out["with holder"] = limit(sn.LEAN, K)
    print(f"stops at {sn.LEAN:.3f} and a holder at half the threshold: from {out['with holder']:.0f} on")
    out["way"] = []
    for f in (0.9, 1.0, 1.05, 1.2, 1.5, 2, 4, 10, 100, 1000):
        a, b, E = settle(f * I0, sn.LEAN)
        a0, b0, E0 = settle(f * I0, sn.LEAN, start=0.0, even=True)
        x = 0.5 * np.log(a / b)
        out["way"].append(dict(times=f, inertia=f * I0, strong=a, weak=b, lean=x, gain=E0 - E))
        print(f"  {f:6.2f} times that: mean steps {a:.4f} and {b:.4f}, as a lean of {x:.4f}; {E0 - E:.5f} beats under the even state; an electron on 15 a side {sn.weight(max(x, 1e-9)):.3g} MeV")
    # as a weight: inertia for a lean of one = M (1/e length of the tie)^2
    out["weight"] = []
    kg = sn.BEAT / 299792458**2
    for name, share in (("a whole voxel's spacing", 1.0), ("a tenth of it", 0.1), ("a 56th, 28 places along one side and two lengths apart", 1 / 56)):
        M = I0 / share**2
        out["weight"].append(dict(length=share, beats=M, kg=M * kg))
        print(f"if a tie falls to 1/e on {name}: a core weighs at least {M:.3g} beats, {M * kg:.2g} kg")
    json.dump(out, open(sn.os.path.join(sn.HERE, "out", "tremble.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
