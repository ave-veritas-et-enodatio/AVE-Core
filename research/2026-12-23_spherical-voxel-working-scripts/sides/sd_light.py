"""Light on films of the four- and three-port nets, off balance and on: how far left- and right-turning light part (the hand) and how far two straight directions part (the parting).
Electric part on the surface, magnetic part through voxels and gaps alike, as in the film folder, whose films and currents are used.
Usage: sd_light.py <net> <share> <grid> <direction: 0 cube axis, 1 face diagonal, 2 body diagonal> <wave number times R> [more wave numbers]
Rates in light's own units; writes light_<arguments>.json here."""
import itertools, json, math, os, sys
import numpy as np, scipy.linalg as la

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "film")); sys.path.insert(0, os.path.join(HERE, "..", "pressure"))
from fm_tests import Film, currents
from pr_tests import carried

WAYS = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1.]])


def two_waves(s, k, near=27, reach=12):
    """The rates of the two free waves, and the same two by two in terms of the average current along two directions square to the wave."""
    f = s.f; J, xc = currents(s, k, near); q = np.array(list(itertools.product(range(-reach, reach + 1), repeat=3))) @ s.B + k; l = np.linalg.norm(q, axis=1); rim = reach * 2 * math.pi / np.linalg.norm(s.A, axis=1).max(); sums, E, prev = [], 0, 0
    for cap in (rim / 2, rim):
        Q = q[(l < cap) & (l >= prev)]
        for z in np.array_split(Q, max(1, len(Q) // 400)):
            h = np.einsum("gt,tiw->giw", np.exp(-1j * z @ xc.T) * f.A, J); h = (h / np.linalg.norm(z, axis=1)[:, None, None]).reshape(-1, J.shape[2]); E = E + h.conj().T @ h / s.V
        prev = cap; sums.append(E.copy())
    E = 2 * sums[1] - sums[0]                                                                    # the tail falls as one over the cap
    e, u = la.eigh(E, subset_by_index=[len(E) - 2, len(E) - 1]); w = math.sqrt(s.R) / np.sqrt(e)
    d = k / np.linalg.norm(k); a = np.array([0, 0, 1.]) if abs(d[2]) < .5 else np.array([1, -1, 0]) / math.sqrt(2); a = a - (a @ d) * d; a /= np.linalg.norm(a); b = np.cross(d, a)
    P = np.exp(-1j * xc @ k) * f.A; mean = np.einsum("t,tiw->iw", P, J @ u); C = np.array([a, b]) @ mean; x, _, y = la.svd(C); U = x @ y; O = U @ np.diag(w) @ U.conj().T; m = float(w.mean())
    return {"rates": w.tolist(), "hand": float(-2 * O[0, 1].imag / m), "parting": float(math.hypot((O[0, 0] - O[1, 1]).real, 2 * O[0, 1].real) / m), "parting along the two directions": float((O[0, 0] - O[1, 1]).real / m), "currents": J.shape[2]}


def run(net, share, grid, way, *kr):
    s = Film(net, 0 if share == .5 else share, grid) if net == "four" else Film(net, 0, grid)
    if net == "three" and share != .5: s = carried(s, share)
    d = WAYS[int(way)] / np.linalg.norm(WAYS[int(way)]); out = {"net": net, "grid": grid, "points": len(s.x), "share": s.share, "bend": s.H0 * s.R, "direction": WAYS[int(way)].tolist(), "waves": {}}
    for q in kr: out["waves"][str(q)] = two_waves(s, q / s.R * d)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = run(a[0], float(a[1]), int(a[2]), int(a[3]), *[float(x) for x in a[4:]]); json.dump(r, open(os.path.join(HERE, "light_" + "_".join(a) + ".json"), "w"), indent=1); print(json.dumps(r))
