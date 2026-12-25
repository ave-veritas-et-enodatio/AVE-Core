"""The points of the independent check of section 9KA (Q1100 to Q1113, 2026-12-25), each tested with my own code. Writes out/audit.json.
1. Which side the noise takes on four ports, against the ratio of the net's two hops (crossing between the part alike at all ports and the part that carries the port's direction, over the straight one).
2. The sea's first-order term on that net, left out in Q1100: how large at 174 GeV against the square term?
3. A long W from a top quark's decay if long W's run at 0.577 of light's speed: what would it seem to weigh?
4. What a push of a hundredth of a hop does to a weight that is there: the push times what the sea leaves for each unit of weight.
5. The two trims together.
6. The growth law with two kinds of load: second-step coefficient 49/6 for each kind and not 49/3.
7. The short formula for lines, with the half that was missing, against the full sum at three hops.
8. Two balance points that merge: trim 2 pi^2/L^3."""
from bi_lib import *
from scipy.optimize import brentq
import st_pairs as sp
import st_growth as sg
import bi_pull as bp

SIZES = {**SPACINGS, "Planck length": 1.616255e-35}
E2, NS, O = np.eye(2), np.einsum("ja,abc->jbc", sp.PORTS, sp.S), np.kron(np.eye(2), np.kron(sp.S[2], np.eye(2)))


def net(k, cross, x=0.):
    ph = np.exp(1j * k @ sp.PORTS.T); T = np.zeros((4, 4, 4), complex); T[:, :2, :2] = E2; T[:, 2:, 2:] = -E2; T[:, :2, 2:] = T[:, 2:, :2] = -1j * cross * NS
    H = np.zeros((len(k), 8, 8), complex); B = np.einsum("kj,jab->kab", ph, T); H[:, :4, 4:] = B; H[:, 4:, :4] = np.conj(np.swapaxes(B, 1, 2)); return H + (4 + x) * O


def sea(cross, n):
    """Second and first slope of the sea's energy per voxel against the store, 1/hop and pure number."""
    w, U = np.linalg.eigh(net(sp.grid(n, "four-port"), cross)); A = np.einsum("kia,ij,kjb->kab", U.conj(), O, U)
    return np.array([(2 * np.abs(A[:, 4:, :4]) ** 2 / (w[:, 4:, None] - w[:, None, :4])).sum((1, 2)).mean() / 2, np.real(np.einsum("kaa->ka", A)[:, :4]).sum(1).mean() / 2])


def long_net(cross, ns=(16, 24)):
    a, b = (sea(cross, n) for n in ns); return b + (b - a) / ((ns[1] / ns[0]) ** 2 - 1)


if __name__ == "__main__":
    out = {}; I = endless(lambda n: float((1 / np.sqrt(plain("four ports", n))).mean()), (48, 72, 96))[0]
    ratio = lambda c: float(long_net(c)[0] / 2 * (4 / 3 * c) / I)                                    # light's speed is 4/3 of the crossing hop times the contact length
    need, G2 = {}, {}
    for w, d in SIZES.items():
        a, b, c, y, lam = sg.up(HC / d); G, Gp = 9 / 4 * b + 3 / 4 * .6 * a + 6 * lam, 6 * y; need[w] = G / Gp; G2[w] = (G, Gp, y)
    out["sea's answer over a plain wave's, by the ratio of the hops"] = {str(c): ratio(c) for c in (.5, 1., 2., 4.)}
    out["needed to push the bias on"] = need; out["ratio of the hops at which noise changes sides"] = {w: brentq(lambda c: ratio(c) - need[w], 1., 6., xtol=1e-3) for w in need}
    X, first = long_net(1.); out["first slope per voxel at equal hops"] = float(first)
    out["first-order term over the square one at 174 GeV"] = {}
    for w, d in SIZES.items():                                                                       # weight m = y phi/sqrt 2 in units of hbar c/a; a hop is 3/4 of that; three colors
        G, Gp, y2 = G2[w]; phi = V * d / HC; m = math.sqrt(y2 / 2) * phi; out["first-order term over the square one at 174 GeV"][w] = 3 * first * m / (abs(G * I - Gp * ratio(1.) * I) / 4 * phi ** 2)
    P = (MT ** 2 - MW ** 2) / (2 * MT); E0 = math.hypot(P, MW)
    out["long W from a top quark's decay at 0.577 of light's speed, GeV"] = {"its momentum": P, "seems to weigh, momentum kept": math.sqrt(MW ** 2 - (1 - .577 ** 2) * P * P)}
    p2 = brentq(lambda p: math.sqrt(MW ** 2 + (.577 * p) ** 2) + p - MT, 1, 170); out["long W from a top quark's decay at 0.577 of light's speed, GeV"]["momentum if the decay keeps energy at that speed, and what it seems to weigh"] = [p2, math.sqrt(MW ** 2 - (1 - .577 ** 2) * p2 * p2)]
    s2 = sum(np.sin(x) ** 2 for x in phases(96)); ans = {m: float((2 / np.sqrt(s2 + m * m)).mean()) for m in (1e-2, 1e-3, 1e-4)}      # the net of Q1112: what the sea leaves for each unit of weight
    out["what the sea leaves on a voxel for each unit of weight, and by what a push of 0.01 hop multiplies a weight"] = {str(m): [x, 1 + .01 * x] for m, x in ans.items()}
    f = 1067.; out["1 in, from the push's level to the bias"] = (f / V) ** 2
    pull = json.load(open(os.path.join(OUT, "pull.json")))
    out["1 in, both together"] = {w: (f / V) ** 2 * pull["a push that feeds itself, " + w]["for a coat of its own at 1,067 GeV"]["trim, 1 in"] for w in SIZES}

    def at(mu, lam, nf, each):
        b0 = (22 / 3 - 2 / 3 * nf) / (16 * math.pi ** 2); b1 = (136 / 3 - each * nf) / (16 * math.pi ** 2) ** 2; L = 2 * math.log(mu / lam)
        return brentq(lambda g2: 1 / (b0 * g2) + b1 / b0 ** 2 * math.log(b0 * g2) - L, 1e-4, .9 * b0 / b1) / 4 / math.pi
    out["strength g^2/4pi at the voxel, usual counting, two kinds of load, 1,067 GeV"] = {w: at(HC / d, 332 / 92.3 * f, 2, 49 / 6) for w, d in SIZES.items()}
    out["the same at 246.2 GeV"] = {w: at(HC / d, 332 / 92.3 * V, 2, 49 / 6) for w, d in SIZES.items()}
    out["as it was, with 49/3"] = {w: at(HC / d, 332 / 92.3 * f, 2, 49 / 3) for w, d in SIZES.items()}
    p0, C, K = bp.small_gap(); line = lambda t, g, half: math.log(4 / t) / (g / t) ** 2 / (math.log(K * t / g) - half) / (2 * C * p0 * math.pi / 2)
    out["lines joined by 1,000 GeV: trim 1 in, with the half and without"] = {w: [line(1e3 * d / HC, 174.1 * d / HC, .5), line(1e3 * d / HC, 174.1 * d / HC, 0.)] for w, d in SIZES.items()}
    eps = .01; x = .1741; full = 1 / bp.trim(lambda g: bp.P_empty(g, eps, 3000), x * eps); out["the same with hops of 1 and 1/100: full sum, with the half, without"] = [full, line(eps, x * eps, .5), line(eps, x * eps, 0.)]
    out["two balance points that merge, bias at 246.2 GeV: trim 1 in"] = {w: math.log(HC / d / V) ** 3 / (2 * math.pi ** 2) for w, d in SIZES.items()}
    save("audit", out)
