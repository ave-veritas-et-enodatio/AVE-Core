"""Does the published medium hold a net by itself? Added after the lines were fixed.

The state at rest of la_ripple.py is changed a little by q. To second order the energy changes by the mean of
(lap q)^2 + g (grad q)^2 + U q^2 / 2, with g = g2 f^2 - g0 and U = W'' - 2 g2 (grad f)^2 - 4 g2 f lap f. A net holds if no q lowers it. The changes
may differ from cube to cube: they are waves with a wave number k times something that repeats, and k runs over all it can be. For the net D the cube
is the one with a voxel and a gap, whose change of sign drops out of g and U; for P and G it is the published repeat.

zone <net> <repeat> <steps from 0 to 1/2 along each axis> <waves each way> [g0] [f0]     the lowest numbers for every k, in the medium's own unit.
shape <g0> <g0> ...                                         what a uniform stretch or shear of the net costs.
others <net> <repeat> <points a side>                       the same for the nets with six and three ports, at g0 = 3.
flatter <edges in R> <points a side> <amount>               the same for the plain medium.
sides                                                       can a turn bring the voxels' side onto the gaps' side, or only a mirror?
dial <g0> <g0> ...                                          the softest pair of changes as g0 is turned, at f0 = 0.
Writes zone_<...>.json and dial_<...>.json into out/."""
import itertools, json, os, sys, time

import numpy as np
from scipy.linalg import eigh

HERE = os.path.dirname(os.path.abspath(__file__))
from la_ripple import best                                   # noqa: E402


def fields(M, f, L):
    q = 2 * np.pi / L
    F = M.there(f)
    lap = M.back(-q * q * M.mm * F)
    g2 = sum(M.back(1j * q * m * F) ** 2 for m in M.m)
    v, w = f * f - 1, f * f + M.f0
    W2 = 4 * v * w + 8 * f * f * w + 16 * f * f * v + 2 * v * v
    return M.g2 * f * f - M.g0, W2 - 2 * M.g2 * g2 - 4 * M.g2 * f * lap


def lowest(M, f, L, ks, cut, m=6):
    """ks in steps of the box's own wave number."""
    g, U = [np.fft.fftn(x) / x.size for x in fields(M, f, L)]
    r = range(-cut, cut + 1)
    B = np.array([b for b in itertools.product(r, repeat=3) if b[0] ** 2 + b[1] ** 2 + b[2] ** 2 <= cut * cut + 1])
    d = (B[:, None] - B[None]) % M.n
    gm, Um = g[d[..., 0], d[..., 1], d[..., 2]], U[d[..., 0], d[..., 1], d[..., 2]]
    out = []
    for k in ks:
        p = (B + k) * 2 * np.pi / L
        H = 2 * gm * (p @ p.T) + Um + np.diag(2 * (p * p).sum(1) ** 2)
        out.append(eigh(H, eigvals_only=True, subset_by_index=[0, m - 1]).tolist())
    return out, len(B)


def zone(net, L, steps, cut, g0=3., f0=0.):
    t = time.time()
    steps, cut = int(steps), int(cut)
    M, f, L, e, left = best(net, float(g0), float(f0), float(L), max(24, 4 * cut))
    ks = [k for k in itertools.combinations_with_replacement(np.arange(steps + 1) / (2 * steps), 3)]
    if net == "D":                                          # near the corner, where the net as a whole slides, stretches and shears
        ks += [tuple(.5 - d * np.array(v)) for d in (.03, .08) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, -1, 0))]
    if net == "G":                                          # its signs matter: the net is alike under turns, not under every change of sign of k
        ks = sorted({(a, b, s * c) for a, b, c in ks for s in (1, -1)})
    low, waves = lowest(M, f, L, np.array(ks), cut)
    worst = int(np.argmin([x[0] for x in low]))
    out = {"net": net, "g0": float(g0), "f0": float(f0), "side": L, "energy per volume": e, "waves": waves, "lowest of all": low[worst][0], "at k": list(map(float, ks[worst])), "by k": {" ".join("%g" % x for x in k): [round(x, 5) for x in v] for k, v in zip(ks, low)}, "seconds": round(time.time() - t, 1)}
    json.dump(out, open(os.path.join(HERE, "out", "zone_%s_%s_%s_%d_%d.json" % (net, g0, f0, steps, cut)), "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "by k"}))
    for k, v in out["by k"].items():
        print("  ", k, v)


def stretch(g0, f0=0., g2=None, n=24, net="D", L=6.28):
    """The net pulled out along one direction and pressed in along the other two (volume kept), or sheared, and brought to rest again. The energy it
    costs, over the square of the stretch: positive if the net keeps its shape by itself."""
    g0, f0, g2 = float(g0), float(f0), float(g2) if g2 else None
    M, f, L, e, left = best(net, g0, f0, L, n, g2)
    k = [m.copy() for m in M.m]
    out = {"net": net, "g0": g0, "f0": f0, "g2": float(M.g2), "side": L, "energy per volume": e}

    def at(s):
        """s: symmetric matrix by which every place is moved, volume kept to all orders by exp."""
        w, V = np.linalg.eigh(s)
        back = V @ np.diag(np.exp(-w)) @ V.T                # wave numbers go the other way
        M.m = [back[i, 0] * k[0] + back[i, 1] * k[1] + back[i, 2] * k[2] for i in range(3)]
        M.mm = sum(q ** 2 for q in M.m)
        r = M.settle(f, L, 2e-10)
        assert r[2] < 1e-7
        return r[1]
    for name, s in (("stretch along an axis", np.diag([2., -1, -1]) / np.sqrt(6)), ("shear along the diagonals", np.array([[0, 1., 1], [1, 0, 1], [1, 1, 0]]) / np.sqrt(6))):
        out[name] = {"%g" % x: (at(x * s) - e) / x ** 2 for x in (-.06, -.03, .03, .06)}
    print(json.dumps(out), flush=True)
    return out


def shape(*g0):
    json.dump([stretch(x) for x in g0], open(os.path.join(HERE, "out", "shape_%s_%s.json" % (g0[0], g0[-1])), "w"), indent=1)


def flatter(R, n, thick):
    """The same for the plain medium, at one amount of between state for each volume, and what it gains by growing."""
    from la_net import AREA, Net
    net = Net(float(R), int(n))
    amount = float(thick) * AREA / net.a
    f, cost, left, _ = net.settle(net.start(float(thick)), amount, 1e-10)
    K = [net.k[:, None, None], net.k[None, :, None], net.k[None, None, :]]
    e0 = net.energy(f)[0]
    out = {"edges in R": float(R), "cost": cost, "energy per volume, without the cost's part": e0}
    for name, s in (("stretch along an axis", np.diag([2., -1, -1]) / np.sqrt(6)), ("shear along the diagonals", np.array([[0, 1., 1], [1, 0, 1], [1, 1, 0]]) / np.sqrt(6)), ("larger all round, slope", np.eye(3))):
        for x in (-.03, .03):
            w, V = np.linalg.eigh(x * s)
            b = V @ np.diag(np.exp(-w)) @ V.T
            net.kk = sum((b[i, 0] * K[0] + b[i, 1] * K[1] + b[i, 2] * K[2]) ** 2 for i in range(3))
            e = net.energy(net.settle(f, amount, 1e-9)[0])[0]
            out.setdefault(name, {})["%g" % x] = (e - e0) / (x if "slope" in name else x * x)
    json.dump(out, open(os.path.join(HERE, "out", "shape_plain_%s.json" % R), "w"), indent=1)
    print(json.dumps(out))


def others(net, L, n):
    json.dump(stretch(3., net=net, L=float(L), n=int(n)), open(os.path.join(HERE, "out", "shape_%s.json" % net), "w"), indent=1)


def sides(n=32):
    """Is there a turn, or a turn and a shift, that brings the voxels' side onto the gaps' side? Or only a mirror image? For each net: how well the state
    fits on minus itself, one for a perfect fit, over the 24 turns of a cube and the 24 turns with a mirror, best shift on the grid."""
    out = {}
    for net, L in (("2D", 12.558), ("G", 10.0824), ("P", 7.8854)):
        M, f, L, e, left = best(net, 3., 0., L, n)
        F = np.fft.fftn(f)
        fit = {1: 0., -1: 0.}
        for perm in itertools.permutations(range(3)):
            for signs in itertools.product((1, -1), repeat=3):
                q = f.transpose(perm)
                for ax, s in enumerate(signs):
                    if s < 0:
                        q = np.roll(np.flip(q, ax), 1, ax)
                det = round(np.linalg.det(np.eye(3)[list(perm)])) * signs[0] * signs[1] * signs[2]
                c = np.fft.ifftn(F * np.fft.fftn(-q).conj()).real.max() / (f * f).sum()
                fit[det] = max(fit[det], float(c))
        out[{"2D": "four ports", "G": "three ports", "P": "six ports"}[net]] = {"turns": fit[1], "turns with a mirror": fit[-1]}
        print(net, fit, flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "sides.json"), "w"), indent=1)


def dial(*g0):
    """The softest pair of changes, alike in every cube, over the wish to ripple."""
    out = {}
    for x in map(float, g0):
        M, f, L, e, left = best("D", x, 0., 6.28, 24)
        low, _ = lowest(M, f, L, np.zeros((1, 3)), 6, 3)
        out["%g" % x] = {"repeat": 2 * L, "energy per volume": e, "softest pair and the next": low[0]}
        print(x, out["%g" % x], flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "dial_%s_%s.json" % (g0[0], g0[-1])), "w"), indent=1)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
