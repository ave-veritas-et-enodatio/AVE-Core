"""Q2508 and Q2515. The hum of an uneven foam, and one voxel that is out of line as light finds it."""
from lr_foam_lib import *
from scipy.optimize import minimize


def uneven(tries=200):
    f = Foam(2, 2, 2); T = [f.turn(k) for k in f.grid(2)]; o = np.zeros; e0, pc, pl = f.hum(o(f.nw), o(f.ns), T, True); rng = np.random.default_rng(4); neg = 0; rows = {}
    for t in range(tries):
        size = (.01, .1, .5, 1.)[t % 4]; lc, ll = size * rng.normal(size=f.nw), size * rng.normal(size=f.ns)
        x = (f.hum(lc, ll, T) + pc @ lc + pl @ ll - e0) / f.nv; neg += x < 0; rows.setdefault(size, []).append(x / size ** 2)
    start = .2 * np.random.default_rng(6).normal(size=f.nw + f.ns); pull = np.concatenate([pc, pl])

    def g(v):
        e, a, b = f.hum(v[:f.nw], v[f.nw:], T, True); return e + pull @ v, pull - np.concatenate([a, b])
    r = minimize(g, start, jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxcor=60, ftol=1e-17, gtol=1e-11)); lc, ll = r.x[:f.nw], r.x[f.nw:]
    kinds = [lc[f.kind == 0], lc[f.kind == 1], ll]; before = [start[:f.nw][f.kind == 0], start[:f.nw][f.kind == 1], start[f.nw:]]
    return {"hum per voxel of the even foam": e0 / f.nv, "pushes on a six-sided wall, a four-sided wall, a seam": [pc[0], pc[4], pl[0]], "push of all walls against all seams": pc.sum() / pl.sum(),
            "uneven sets with less than the even one, of %d" % tries: int(neg), "cost per voxel over the square of the unevenness, least and mean": {k: [min(v), float(np.mean(v))] for k, v in rows.items()},
            "search downhill from 20 per cent": {"steps": r.nit, "energy above the even state per voxel, start and end": [(g(start)[0] - e0) / f.nv, (r.fun - e0) / f.nv], "unevenness of six-sided walls, four-sided walls, seams, before": [v.std() for v in before], "after": [v.std() for v in kinds],
                                                   "means after": [v.mean() for v in kinds], "ohms value left over (ln L + ln C would be the delay)": [.5 * (ll.mean() - lc.mean()), .5 * (ll.mean() + lc.mean())]}}


def ripple(direction="edge"):
    out = {}; s1 = .02
    for M, n in ((3, (8, 8, 4)), (4, (8, 8, 3)), (6, (8, 8, 2)), (8, (8, 8, 2)), (12, (8, 8, 1))):
        f = Foam(1, 1, M); T = [f.turn(k) for k in f.grid(n)]; q = 2 * np.pi / f.box[2]; e0, pc, pl = f.hum(np.zeros(f.nw), np.zeros(f.ns), T, True); row = []
        for sign in (-1, 1):                                                                      # ohms: ln C = -s, ln L = s. Delay: both up
            lc, ll = sign * s1 * np.cos(q * f.wall_at[:, 2]), s1 * np.cos(q * f.seam_at[:, 2]); e = f.hum(lc, ll, T) + pc @ lc + pl @ ll - e0; row.append(e / f.nv / (s1 ** 2 / 2))
        out["%d voxel layers to a ripple" % (2 * M)] = {"q times a voxel's width": q * WIDTH, "cost per voxel over the mean square of s, ohms and delay": row, "kappa": 2 * row[0] / (q * WIDTH) ** 2}
    return out


def one_voxel():
    """Walls of one voxel up by x C, seams up by x L; a wall takes the mean of its two voxels, a seam the mean of its three. First order. Power summed over both polarizations."""
    f = Foam(3, 3, 3); mid = f.index[(3, 3, 3)]; Ww = .5 * (f.wall_ends == mid).sum(1); Ws = (f.seam_vox == mid).sum(1) / 3.; kk = 2 * np.pi / 40 / WIDTH; one = Foam(1, 1, 1)

    def wave(d):                                                                                 # light's two waves along d on the big box, from the small one
        d = np.array(d, float) / np.linalg.norm(d); k = kk * d; w, X, _ = one.modes(k); X = X[:, 2:4]; big = np.zeros((f.nw, 2), complex)
        for i, v in enumerate(f.vox):
            j = one.index[tuple(v % 2)]; big[7 * i:7 * i + 7] = X[7 * j:7 * j + 7] * np.exp(1j * (v - v % 2) @ k)
        # sums round the seams, written out so that no wrap round the box enters
        turn = np.zeros((f.ns, 2), complex); np.add.at(turn, f.rows, (f.sign * np.exp(1j * (f.wrap * f.box) @ k))[:, None] * big[f.cols]); return w[2:4], big, turn

    def power(xc, xl, d1, d2):
        w1, a, ta = wave(d1); w2, b, tb = wave(d2); w = w1.mean(); return float((abs(xl * tb.conj().T @ (Ws[:, None] * ta) + xc * w * w * b.conj().T @ (Ww[:, None] * a)) ** 2).sum())
    out = {"walls and seams the voxel has a share in": [int((Ww > 0).sum()), int((Ws > 0).sum())]}; z = (0, 0, 1)
    for name, d in (("straight back", (0, 0, -1)), ("sideways", (1, 0, 0)), ("sideways, 45 degrees round", (1, 1, 0)), ("60 degrees off straight on", (math.sqrt(3), 0, 1)), ("120 degrees", (math.sqrt(3), 0, -1)), ("straight on", (0, 0, 1))):
        both, walls, seams = power(1, 1, z, d), power(1, 0, z, d), power(0, 1, z, d); t = np.dot(d, z) / np.linalg.norm(d); out[name] = {"both over walls alone": both / walls, "by the law (1+cos)^2/((1+cos^2)/2)": (1 + t) ** 2 / ((1 + t * t) / 2), "seams alone over walls alone": seams / walls}
    return out


if __name__ == "__main__":
    r = {"light's speed, two waves, in half edges times 1/sqrt(LC)": light_speed(), "a voxel's width in half edges": WIDTH}; c = r["light's speed, two waves, in half edges times 1/sqrt(LC)"]["along an edge"][0]
    r["Q2508"] = {"uneven": uneven(), "ripple": ripple()}; r["hbar c over a voxel's width, in the unit of the hum"] = c / WIDTH
    r["kappa in hbar c over the width squared"] = {k: v["kappa"] / (c / WIDTH) for k, v in r["Q2508"]["ripple"].items()}
    r["Q2515"] = one_voxel(); save("foam", r)
