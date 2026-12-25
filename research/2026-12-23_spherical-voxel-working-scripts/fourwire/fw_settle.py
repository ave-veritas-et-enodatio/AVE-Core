"""Where does a supply of pairs settle when nothing marks a strand? (Q729, Q730) A pair has two alike strands' indices, in even combination, and a label of three values. Two pairs add up in five ways, so to fourth order the energy has five numbers.
Usage: fw_settle.py draw <seed> <media> <starts> | own <strands' cost over labels' cost> | pairs"""
import json, math, os, sys
import numpy as np
from scipy.optimize import minimize

WAYS = ["both strands' marks alike, labels alike", "both strands' marks alike, labels opposed", "strands spread, labels alike", "strands spread, labels opposed", "strands and labels crosswise"]
modes = [(a, b, i) for i in range(3) for a in range(4) for b in range(a, 4)]; BASIS = np.zeros((30, 4, 4, 3))
for n, (a, b, i) in enumerate(modes): BASIS[n, a, b, i] = BASIS[n, b, a, i] = 1 if a == b else 2 ** -.5


def projectors():
    """The five ways two pairs add up, as projections on the 465 even states of two pairs."""
    two = np.einsum("mabi,ncdj->mnabicdj", BASIS, BASIS).reshape(900, -1).reshape(900, 4, 4, 3, 4, 4, 3); swap = sum(two.transpose(0, *p) for p in ((4, 2, 3, 1, 5, 6), (5, 2, 3, 4, 1, 6), (1, 4, 3, 2, 5, 6), (1, 5, 3, 4, 2, 6))) / 2 - two / 2          # the product of the strands' charges
    label = two.transpose(0, 1, 2, 6, 4, 5, 3) - np.einsum("nabkcdk,ij->nabicdj", two, np.eye(3)); flat = two.reshape(900, -1); X, Y = flat @ swap.reshape(900, -1).T, flat @ label.reshape(900, -1).T; I = np.eye(900)
    P35, P45, P20 = (X + I / 2) @ (X + 1.5 * I) / 6, (X - 1.5 * I) @ (X + 1.5 * I) / -2, (X - 1.5 * I) @ (X + I / 2) / 3; S2, S1, S0 = (Y + I) @ (Y + 2 * I) / 6, (Y - I) @ (Y + 2 * I) / -2, (Y - I) @ (Y + I) / 3
    even = np.zeros((900, 465)); n = 0
    for p in range(30):
        for q in range(p, 30): even[30 * p + q, n] = even[30 * q + p, n] = 1 if p == q else 2 ** -.5; n += 1
    out = np.array([even.T @ a @ b @ even for a, b in ((P35, S2), (P35, S0), (P20, S2), (P20, S0), (P45, S1))]); assert np.abs(out.sum(0) - np.eye(465)).max() < 1e-10 and [round(np.trace(p)) for p in out] == [175, 35, 100, 20, 135]; return out


IU = np.triu_indices(30); ROOT = np.where(IU[0] == IU[1], 1., 2 ** .5)


def lowest(O, starts, rng):
    """The least energy over all supplies of one size, from many chance starts, and the supply that has it."""
    def f(v):
        c = v[:30] + 1j * v[30:]; s = (c.conj() @ c).real; psi = c[IU[0]] * c[IU[1]] * ROOT; h = O @ psi; e = (psi.conj() @ h).real; m = np.zeros((30, 30), complex); np.add.at(m, IU, h * ROOT); g = (m + m.T) @ c.conj() / 1; g = 2 * g / s ** 2 - 4 * e * c / s ** 3; return e / s ** 2, np.concatenate([g.real, g.imag])
    best = min((minimize(f, rng.normal(size=60), jac=True, method="L-BFGS-B", options={"maxiter": 3000, "ftol": 1e-14, "gtol": 1e-9}) for _ in range(starts)), key=lambda r: r.fun); c = best.x[:30] + 1j * best.x[30:]; return best.fun, c / np.linalg.norm(c)


def look(c):
    """How the supply lies: its share on each strand, how far its labels point one way, and the share on the best strand with the best label."""
    D = np.einsum("n,nabi->abi", c, BASIS); rho = np.einsum("abi,cbi->ac", D, D.conj()); e, u = np.linalg.eigh(rho); R = np.einsum("abi,abj->ij", D, D.conj()); point = np.linalg.norm([2 * R[1, 2].imag, 2 * R[2, 0].imag, 2 * R[0, 1].imag]); d = np.einsum("a,abi,b->i", u[:, -1].conj(), D, u[:, -1].conj()); n = (d.conj() @ d).real; return {"on each strand": e[::-1].round(6).tolist(), "labels point one way": float(point), "one strand, one label": float((n + np.linalg.norm(np.cross(d, d.conj()))) / 2)}


if __name__ == "__main__":
    P = projectors(); what = sys.argv[1]
    if what == "draw":
        seed, media, starts = map(int, sys.argv[2:5]); rng = np.random.default_rng(seed); rows = []
        for _ in range(media): lam = rng.normal(size=5); e, c = lowest(np.tensordot(lam, P, 1), starts, rng); r = look(c); r.update({"the five numbers": lam.tolist(), "least energy": float(e), "energy on one strand with one label": float(lam[0])}); rows.append(r)
        settled = [r["one strand, one label"] > .999 for r in rows]; out = {"media": media, "settled on one strand with one label": sum(settled), "one strand, labels opposed": sum(r["on each strand"][0] > .999 and not s for r, s in zip(rows, settled)), "even over the four strands": sum(r["on each strand"][0] < .251 for r in rows), "rows": rows}; json.dump(out, open("settle_%d.json" % seed, "w")); out.pop("rows"); print(out)
    if what == "own":
        out = {}
        for ratio in (43.2 / 38.55, .3, 3., 0., 1e9):                                            # the strands' cost for each unit of charge squared, over the labels'
            lam = np.array([12 * ratio + 6, 12 * ratio, 6 * ratio + 6, 6 * ratio, 8 * ratio + 2]) / (1 + ratio); e, c = lowest(np.tensordot(lam, P, 1), 30, np.random.default_rng(730)); out["%.3g" % ratio] = {"least energy": float(e), "with no net load on strands and labels": (9 * ratio + 4) / (1 + ratio), "on one strand with one label": float(lam[0]), **look(c)}
        out["two ends, in units of the push between two charges squared"] = {"strands, even": (9 / 2 - 15 / 4) / 2, "strands, odd": (5 / 2 - 15 / 4) / 2, "labels, even": (2 - 3 / 2) / 2, "labels, odd": -3 / 4}; json.dump(out, open("settle_own.json", "w"), indent=1); print(json.dumps(out, indent=1))
