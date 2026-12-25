"""Added after: if the plain ends' own pushes know nothing of strand, label and hand, which filling costs the least trembling? With the carriers alone, and with the top quark's go-betweens. Usage: ga_blind.py
All sixteen kinds are let in, from random starts, at a fixed strength of the coat. Then the free waves and lights of the lowest filling are counted. After that like ends get on better than unlike ones: a table F of
four strands and two labels for each hand brings an energy a grain of -p Tr (F+F)^2, which is -p v^4 if all are of one kind and half of that if they are shared by two kinds that differ in strand and label, or in hand."""
import json, math
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize

from ga_count import free, lights
from ga_hand import G2, G4, GEN, KIND, grow
from ga_top import STRENGTHS, TOP

T = np.linspace(0, 2.2, 221)
LIFT = CubicSpline(T, [grow(t * t) for t in T])                                                            # what a wave of weight t costs, on the endless net
LESS = np.eye(16) - np.outer(np.eye(4).ravel(), np.eye(4).ravel()) / 4


def cost(x, v, y, p):
    f = x[:16] + 1j * x[16:]; f = v * f / np.linalg.norm(f)
    e = np.maximum(np.linalg.eigvalsh(2 * ((STRENGTHS[:, None] * (GEN @ f)).conj() @ (STRENGTHS[:, None] * (GEN @ f)).T).real), 0)
    E = 1.5 * LIFT(np.sqrt(e)).sum(); F = f.reshape(4, 2, 2)
    for hand in (0, 1):
        A = F[:, hand, :]
        if y:
            M = np.einsum("ac,bl->alcb", np.eye(4), A.conj()).reshape(8, 16) @ LESS
            E -= 2 * LIFT(y * np.sqrt(np.maximum(np.linalg.eigvalsh(M @ M.conj().T), 0))).sum()
        w = A.conj().T @ A; E -= p * np.trace(w @ w).real
    return float(E)


def look(x, v):
    f = x[:16] + 1j * x[16:]; f /= np.linalg.norm(f); F = f.reshape(4, 2, 2)
    stay = free(list(GEN), [f], 1e-3)
    return {"on each hand": sorted([round(float((abs(F[:, h]) ** 2).sum()), 4) for h in (0, 1)])[::-1], "on the two best strands of the right hand, and of the left": [np.round(np.linalg.svd(F[:, h], compute_uv=False) ** 2, 4).tolist() for h in (1, 0)], "free waves": len(stay), "lights": len(lights(list(GEN), stay, 1e-3))}


def settle(v, y, p, starts, rng):
    best = min((minimize(cost, rng.normal(size=32), args=(v, y, p), method="L-BFGS-B", options={"maxiter": 600, "ftol": 1e-15, "gtol": 1e-9}) for _ in range(starts)), key=lambda q: q.fun)
    return best.fun, best.x


if __name__ == "__main__":
    rng = np.random.default_rng(753); out = {}
    v = json.load(open("top.json"))["strength of the coat in the medium of section 9CE"]["cheap side"]["v"]
    one = np.concatenate([KIND(3, 1, 0).real, np.zeros(16)])
    for name, y in (("carriers alone", 0.), ("with the top quark", TOP)):
        e, x = settle(v, y, 0., 6, rng)
        out[name] = {"lowest filling": look(x, v), "energy a grain, lowest less one strand, one label, one hand": e - cost(one, v, y, 0.)}
    own = json.load(open("top.json"))["strength of the coat in the medium of section 9CE"]["cheap side"]["push of plain ends on each other, energy a grain"] / v ** 4
    limit = -2 * out["with the top quark"]["energy a grain, lowest less one strand, one label, one hand"] / v ** 4
    out["preference for like ends at which one kind comes first"] = {"p": limit, "over the ends' own push in the medium of section 9CE": limit / own}
    out["with the top quark and a preference, in units of that one"] = {}
    for part in (.5, .9, 1.1, 3.):
        e, x = settle(v, TOP, part * limit, 6, rng)
        out["with the top quark and a preference, in units of that one"][part] = look(x, v)
    other = {}
    for w in (.3, 1., 1.6):
        e, x = settle(w, TOP, 0., 4, rng)
        other[w] = {"lowest filling": look(x, w), "p needed": -2 * (e - cost(one, w, TOP, 0.)) / w ** 4}
    out["other strengths of the coat, with the top quark"] = other
    json.dump(out, open("blind.json", "w"), indent=1); print(json.dumps(out, indent=1))
