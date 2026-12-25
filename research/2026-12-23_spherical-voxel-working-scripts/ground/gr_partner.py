"""Added after: a sea of ends with one neutral partner. Which of the sixteen kinds does the partner hold? Usage: gr_partner.py <starts>
The partner is a two-part wave without strand, label or charge. It pulls every kind of end alike. What it holds is a vector f of sixteen numbers (strand, hand, label), and the mean field knows only its size (first part).
So the next thing decides: the trembling of the carriers, which f makes heavy (second part). Weights squared: M_ab = 2 g_a g_b Re f* T_a T_b f. A carrier's trembling costs sqrt(k^2 + M), summed over the waves of a cubic net.
Strengths: one over 38.6 for the strands and 43.2 for the labels of each hand, where they meet (../cable/strengths.json); other ratios are tried as well."""
import itertools, json, math, sys
import numpy as np
from scipy.optimize import minimize

T4 = []
for i, j in itertools.combinations(range(4), 2): A = np.zeros((4, 4), complex); A[i, j] = A[j, i] = .5; B = np.zeros((4, 4), complex); B[i, j], B[j, i] = -.5j, .5j; T4 += [A, B]
T4 += [np.diag([1.] * q + [-q] + [0] * (3 - q)) / math.sqrt(2 * q * (q + 1)) for q in (1, 2, 3)]; T2 = [np.array([[0, .5], [.5, 0]]), np.array([[0, -.5j], [.5j, 0]]), np.diag([.5, -.5])]
GEN = np.array([np.kron(t, np.eye(4)) for t in T4] + [np.kron(np.eye(4), np.kron(np.diag(h), t)) for h in ([1., 0], [0, 1.]) for t in T2])                    # strand x hand x label
k = 2 * math.pi * (np.arange(16) + .5) / 16; W2 = np.unique((4 * sum(np.meshgrid(*[np.sin(k / 2) ** 2] * 3))).ravel().round(12), return_counts=True); OM, WT = W2[0], W2[1] / 4096


def trembling(v, g, size, slope=True):
    """Three ways to tremble for each heavy carrier, over what they would cost without weight; f has the given size in units of the grain."""
    f = v[:16] + 1j * v[16:]; n = (f.conj() @ f).real; T = GEN * g[:, None, None]; w = T @ f; M = 2 * size ** 2 * (w.conj() @ w.T).real / n; e, u = np.linalg.eigh(M); e = np.maximum(e, 0); root = np.sqrt(OM[None] + e[:, None]); E = 1.5 * ((root - np.sqrt(OM)) @ WT).sum()
    d = 1.5 * ((.5 / root) @ WT); D = (u * d) @ u.T; y = 2 * size ** 2 / n * np.einsum("ab,aij,bj->i", D, T, w); grad = 2 * (y - f * (f.conj() @ y).real / n); return E, np.concatenate([grad.real, grad.imag]), e


def look(v, e):
    f = (v[:16] + 1j * v[16:]).reshape(4, 2, 2); f = f / np.linalg.norm(f); return {"on each strand": (np.linalg.svd(f.reshape(4, 4), compute_uv=False) ** 2).round(5).tolist(), "on each hand": np.sort((abs(f) ** 2).sum((0, 2)))[::-1].round(5).tolist(), "carriers with weight": int((e > 1e-6 * e.max()).sum())}


if __name__ == "__main__":
    starts = int(sys.argv[1]); rng = np.random.default_rng(746); out = {}
    # ---- what a partner can hold: the order is a table with one row for the partner and one column for each of sixteen kinds; its singular values say how strongly each wave is held ----
    out["waves held by one partner"] = sorted({int((np.linalg.svd(np.block([[np.zeros((1, 1)), m[None]], [m[:, None], np.zeros((16, 16))]]), compute_uv=False) > 1e-9).sum()) for m in rng.normal(size=(200, 16)) + 1j * rng.normal(size=(200, 16))}); r = [np.linalg.svd(np.block([[np.zeros((1, 1)), m[None]], [m[:, None], np.zeros((16, 16))]]), compute_uv=False)[:2] / np.linalg.norm(m) for m in rng.normal(size=(200, 16)) + 1j * rng.normal(size=(200, 16))]; out["and both alike, whatever the direction, to"] = float(abs(np.array(r) - 1).max())
    # ---- which kind: the carriers' trembling ----
    a4, a2 = (json.load(open("../cable/strengths.json"))["Q725"]["and at the second"][i] for i in (2, 1)); strong = lambda r: np.array([math.sqrt(4 * math.pi / a4)] * 15 + [math.sqrt(4 * math.pi / a4 * r)] * 6); ratio = a4 / a2; g = strong(ratio); v = rng.normal(size=32); s = trembling(v, g, 1.); test = max(abs((trembling(v + 1e-6 * d, g, 1.)[0] - trembling(v - 1e-6 * d, g, 1.)[0]) / 2e-6 - s[1][i]) for i, d in enumerate(np.eye(32))); assert test < 1e-7, test; rows = {}
    for r in (.1, .3, ratio, .97, 1.03, 3., 10.):                                                 # strength of the labels over that of the strands
        for size in (.1, 1., 5.):
            found = [minimize(lambda v: trembling(v, strong(r), size)[:2], rng.normal(size=32), jac=True, method="L-BFGS-B", options={"ftol": 1e-15, "gtol": 1e-11, "maxiter": 3000}) for _ in range(starts)]; q = min(found, key=lambda q: q.fun); w = look(q.x, trembling(q.x, strong(r), size)[2]); w.update({"labels over strands": float(r), "size": size, "least cost, hbar c over a": float(q.fun)}); chance = [trembling(rng.normal(size=32), strong(r), size)[0] for _ in range(200)]; w["a chance direction costs more by, part of it"] = float(np.mean(chance) / q.fun - 1); rows["%.3g, size %g" % (r, size)] = w
    f = lambda *p: (lambda z: np.concatenate([z.ravel(), 0 * z.ravel()]))(sum(np.kron(np.kron(np.eye(4)[a], np.eye(2)[h]), np.eye(2)[l]) for a, h, l in p)); named = {"one strand, one label, one hand": f((3, 1, 0)), "one hand, two strands with unlike labels": f((3, 1, 0), (2, 1, 1)), "one strand, both hands": f((3, 1, 0), (3, 0, 0)), "two strands, both hands": f((3, 1, 0), (2, 0, 0))}
    fourth = lambda v, r: float((trembling(v, strong(r), 1.)[2] ** 2).sum()) / (4 * math.pi / a4) ** 2; one, two = list(named.values())[:2]
    out["lowest"] = rows; out["fixed directions, size 1, as measured"] = {n: {"cost": trembling(v, g, 1.)[0], "carriers with weight": int((trembling(v, g, 1.)[2] > 1e-9).sum())} for n, v in named.items()}
    out["sum of the weights' fourth powers, one strand less two strands, in units of the strands' strength squared"] = {"%.3g" % r: fourth(one, r) - fourth(two, r) for r in (.3, ratio, 1., 3.)}; out["by head, 3/4 (1 - r)"] = {"%.3g" % r: .75 * (1 - r) for r in (.3, ratio, 1., 3.)}; single = lambda w: w["on each strand"][0] > .9999 and w["on each hand"][0] > .9999 and w["carriers with weight"] == 9
    out["one strand, one label, one hand whenever the strands push harder than the labels"] = all(single(w) for w in rows.values() if w["labels over strands"] < 1); out["two strands with unlike labels, on one hand, where the labels push three times as hard or more"] = all(abs(w["on each strand"][0] - .5) < 1e-3 and w["on each hand"][0] > .9999 for w in rows.values() if w["labels over strands"] > 2.9); out["one hand in all of them"] = all(w["on each hand"][0] > .9999 for w in rows.values()); t = (a2 - a4) / ((32 / 3 - 10 / 3) / (2 * math.pi)); out["the two push alike at, m (whole families only, first order)"] = json.load(open("../cable/strengths.json"))["Q725"]["the lepton as a fourth strand, both hands alike: spacing, m, and GeV"][0] * math.exp(-t)
    json.dump(out, open("partner.json", "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "lowest"}, indent=1))
