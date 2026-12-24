"""What the charge's own steady field does to the electron's weight, to first order, for a half-full sea: the push of the sea's own density and the exchange. The energy between two different places is alpha/r in units of v/a, with r in grain steps.
Grain of two waves: its sides are made unlike by a weight m, in v/a; what comes out is the change of the weight over the weight. Grain of one wave: no likeness; what comes out is the weight that the field makes by itself.
Sums over the zone are done by Gauss points in cubes that shrink by halves toward the middle.
Usage: pa_field.py          Writes field.json here."""
import itertools, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ALPHA = 1 / 137.035999; D = 5e-28; HBARC = 1.973269804e-7; ME = 510998.95          # eV m, eV
R = np.array([r for r in itertools.product(range(-3, 4), repeat=3) if any(r)], float); RL = np.linalg.norm(R, axis=1)
G = 2 * math.pi * np.array(list(itertools.product(range(-3, 4), repeat=3)), float); ETA = 1.8


def lattice(p):
    """The sum of cos(p.r)/r over all places of a cubic net but one, on an even ground. Ewald's way."""
    out = np.empty(len(p))
    for i in range(0, len(p), 4000):
        q = p[i:i + 4000]; k2 = ((q[:, None] + G) ** 2).sum(2); erfc = np.array([math.erfc(ETA * x) for x in RL]) / RL
        out[i:i + 4000] = np.cos(q @ R.T) @ erfc + (4 * math.pi * np.exp(-k2 / 4 / ETA ** 2) / k2).sum(1) - 2 * ETA / math.sqrt(math.pi)
    return out


def shells(depth, order=8):
    """Points and weights for a mean over the zone, by one eighth of it."""
    x, w = np.polynomial.legendre.leggauss(order); x, w = (x + 1) / 2, w / 2; P, W = [], []
    X = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3); V = (w[:, None, None] * w[None, :, None] * w[None, None, :]).ravel(); h = math.pi
    for _ in range(depth):
        h /= 2
        for c in itertools.product((0, 1), repeat=3):
            if any(c): P.append((X + np.array(c)) * h); W.append(V * (h / math.pi) ** 3)
    return np.concatenate(P), np.concatenate(W)


def two(m, P, W, L):
    """Change of the weight over the weight, in units of alpha: exchange, density."""
    E = np.sqrt((np.sin(P / 2) ** 2).sum(1) + m * m); black_white = -1.7475645946331822                                                 # the sum of (+-1)/r on a cubic net, as in rock salt
    return float((W * L / E).sum() / 4), float(-black_white / 2 * (W / E).sum())


def one(P, W, L):
    """The weight that the field makes by itself in the grain of one wave, in units of alpha v/a."""
    w = (1 - np.cos(P)).sum(1); return float((W * L * w / np.sqrt((np.sin(P) ** 2).sum(1) + w * w)).sum() / 2)


if __name__ == "__main__":
    P, W = shells(70, 8); L = lattice(P); assert abs(W.sum() - 1) < 1e-12; me = ME * D / HBARC; f = math.pi; out = {"electron's weight at 5e-28 m, v/a": me, "sum over the net less 4 pi/p^2 at p = 0.01": float(lattice(np.array([[.01, 0, 0]]))[0] - 4 * math.pi / 1e-4)}
    rows = {m: two(m, P, W, L) for m in (1e-1, 1e-2, 1e-3, 1e-4, 1e-6, me)}; out["grain of two waves"] = {"%.4g" % m: {"exchange, over alpha": a, "density, over alpha": b, "change of the weight": ALPHA * (a + b), "constant beside ln(1/m)": f * (a + b) - math.log(1 / m)} for m, (a, b) in rows.items()}
    s = lambda a, b: (sum(rows[b]) - sum(rows[a])) / math.log(a / b) * f; out["for each factor of e, over alpha/pi"] = {"1e-2 to 1e-3": s(1e-2, 1e-3), "1e-3 to 1e-4": s(1e-3, 1e-4), "1e-2 to 1e-4": s(1e-2, 1e-4)}
    x = one(P, W, L); out["grain of one wave"] = {"weight of its own, v/a": ALPHA * x, "over alpha": x, "in electrons": abs(ALPHA * x) / me}
    P6, W6 = shells(70, 6); L6 = lattice(P6); out["the same with fewer points"] = {"two waves, at the electron's weight": ALPHA * sum(two(me, P6, W6, L6)), "one wave, over alpha": one(P6, W6, L6)}
    out["with the moving part, standard, 3 alpha/2 pi for each factor of e"] = 1.5 * ALPHA / math.pi * math.log(1 / me)
    json.dump(out, open(os.path.join(HERE, "field.json"), "w"), indent=1); print(json.dumps(out, indent=1))
