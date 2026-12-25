"""Q1100, Q1101 and Q1112. What the noise of all waves does to a bias at one voxel's edges.

Q1100. The noise's energy per voxel is V = (v^2/4)(G I - G' I'), with G = (9/4) g^2 + (3/4) g'^2 + 6 lambda for the plain waves, G' = 6 y^2 for the top quark's sea, I = mean of (hbar c/a)/(rate) over a net's plain waves, and I' the same sum for one kind of load, taken as minus half the second slope of its sea's energy in its weight.
Q1101. A step between voxel and gap. All that is used is what the ports do: a junction of a voxel's ports, lines of delay t, and an edge that returns a share r of the voltage wave and passes sqrt(1 - r^2). E = (hbar/2 pi) int d(xi) ln det(1 - S exp(-xi t)), and as closed trips E = -(hbar/2 pi t) sum over n of Tr S^n / n^2.
Q1112. What the filled sea leaves on one voxel of the thing that a weight pushes on."""
from bi_lib import *
from scipy.integrate import quad
from scipy.special import ive
import st_pairs as sp


# ---- Q1100
def noise_of_plain_waves(net):
    f = lambda n: float((1 / np.sqrt(plain(net, n))).mean())
    return endless(f, (48, 72, 96) if net != "three ports" else (24, 36, 48))


def second_way():
    """Six ports: mean of 1/rate from the way heat spreads, one integral."""
    f = lambda s: (ive(0, 2 * s * s)) ** 3
    return 2 / math.sqrt(math.pi) * (quad(f, 0, 1, epsabs=1e-13)[0] + quad(f, 1, 40, epsabs=1e-13, limit=400)[0] + quad(lambda s: (4 * math.pi) ** -1.5 / s ** 3 * (1 + 3 / (16 * s * s)), 40, np.inf)[0])


def sea_on_four_ports(n):
    """Second slope of the sea's energy per voxel when the store's level moves off 4, in 1/hop; and what the sea leaves of O on one voxel at 4."""
    k = sp.grid(n, "four-port"); H, O = sp.with_pairs(k, "four-port", "hands")
    w, U = np.linalg.eigh(H); A = np.abs(np.einsum("kia,ij,kjb->kab", U.conj(), O, U)) ** 2; m = 4
    up = w[:, m:, None] - w[:, None, :m]
    lean = np.real(np.einsum("kia,ij,kja->ka", U.conj(), O, U))[:, :m].sum(1).mean()
    return float((2 * A[:, m:, :m] / up).sum((1, 2)).mean() / 2), float(lean / 2)


# ---- Q1101
def row(r):
    """Voxel and gap in turn on a line, each a piece of delay 1. Energy per pair of pieces, hbar/delay; less that without a step."""
    t2 = 1 - r * r
    f = lambda x: math.log((math.sinh(x) + math.sqrt(math.sinh(x) ** 2 + t2)) / math.exp(x))
    return quad(f, 0, 30, epsabs=1e-14, epsrel=1e-13, limit=400)[0] / math.pi


def net_of_lines(r, a, b, c, gap=1):
    """One-step matrix of the four-port net of lines. Contact: voxel piece, `gap` pieces of gap, voxel piece. Rows: waves on directed pieces after an edge, columns before it."""
    p = gap + 2; N = 4 * p * 2; t = math.sqrt(1 - r * r); ph = np.stack([np.ones_like(a), np.exp(1j * a), np.exp(1j * b), np.exp(1j * c)], 1)
    S = np.zeros((len(a), N, N), complex); at = lambda j, piece, back: 2 * (j * p + piece) + back
    for j in range(4):                                                                          # contact j runs from the first voxel to the second; the phase sits on its first piece
        for q in range(p - 1):                                                                   # edge between piece q and q+1
            ret = r if q == 0 else (-r if q == p - 2 else 0.)                                      # as seen from the left: voxel to gap returns r, gap to voxel -r
            tr = t if ret else 1.
            S[:, at(j, q + 1, 0), at(j, q, 0)] = tr; S[:, at(j, q, 1), at(j, q, 0)] = ret
            S[:, at(j, q, 1), at(j, q + 1, 1)] = tr; S[:, at(j, q + 1, 0), at(j, q + 1, 1)] = -ret
        for i in range(4):                                                                       # junctions: -1 + 1/2 on all ports
            s = .5 - (i == j)
            S[:, at(i, 0, 0), at(j, 0, 1)] = s * ph[:, i] * np.conj(ph[:, j]); S[:, at(i, p - 1, 1), at(j, p - 1, 0)] = s
    return S


def energy_by_trips(S):
    """-(1/2 pi) sum over n of Tr S^n / n^2, in closed form from the phases of S. Per voxel, hbar/delay."""
    f = np.mod(np.angle(np.linalg.eigvals(S)), 2 * np.pi)
    return float(-(math.pi ** 2 / 6 - math.pi * f / 2 + f * f / 4).sum(1).mean() / (2 * math.pi) / 2)


def energy_by_rates(S, n=60):
    """The same from the integral over imaginary rates."""
    x, w = np.polynomial.legendre.leggauss(n); y = (x + 1) / 2; w = w / 2                            # y = exp(-xi), d(xi) = dy/y
    I = np.eye(S.shape[1]); tot = 0.
    for yy, ww in zip(y, w):
        tot += ww * np.linalg.slogdet(I - yy * S)[1].mean() / yy
    return float(tot / (2 * math.pi) / 2)


def step_on_net(gap, n=10):
    a, b, c = phases(n); E = {r: energy_by_trips(net_of_lines(r, a, b, c, gap)) for r in (-.9, -.6, -.3, -.1, -.02, -.01, 0., .01, .02, .1, .3, .6, .9)}
    d = lambda h: ((E[h] - E[-h]) / (2 * h), (E[h] + E[-h] - 2 * E[0.]) / (h * h))
    one = (4 * d(.01)[0] - d(.02)[0]) / 3; two = (4 * d(.01)[1] - d(.02)[1]) / 3
    return {"energy less that without a step, hbar/delay per voxel": {str(r): E[r] - E[0.] for r in E}, "first slope in r": one, "second slope in r": two, "check, r = 0.3: closed trips and imaginary rates": [E[.3], energy_by_rates(net_of_lines(.3, *phases(6), gap)), energy_by_trips(net_of_lines(.3, *phases(6), gap))]}


if __name__ == "__main__":
    grown = json.load(open(os.path.join(HERE, "..", "stuff", "out", "growth.json"))); out = {}
    I = {}
    for net in ROOM:
        I[net], g = noise_of_plain_waves(net); out["mean of 1/rate, plain waves, " + net] = {"endless net": I[net], "grids": g}
    out["the same for six ports, second way"] = second_way()
    ns = (16, 24, 36); s = [sea_on_four_ports(n) for n in ns]
    X = s[-1][0] + (s[-1][0] - s[-2][0]) / ((ns[-1] / ns[-2]) ** 2 - 1); If4 = X / 2 / sp.SLOPE["four-port"] ** -1
    ns6 = (60, 90, 120); inv, g6 = endless(lambda n: float((1 / np.sqrt(sum(np.sin(x) ** 2 for x in phases(n)))).mean()), ns6)
    sea = {"six ports, one copy of eight": inv / 8, "six ports, all eight copies": inv, "four ports, one electron wave": If4}
    out["loads"] = {"four ports, second slope per voxel in 1/hop, by grid": dict(zip(ns, [x[0] for x in s])), "endless": X, "six ports, mean of 1/energy": inv, "answers I'": sea}
    for w in SPACINGS:
        y, g1, g2, g3 = grown[w]["strengths there: y, g1, g2, g3"]; lam = grown[w]["self-push there"]["as measured"]; G, Gp = 9 / 4 * g2 ** 2 + 3 / 4 * .6 * g1 ** 2 + 6 * lam, 6 * y * y
        d = {"G, plain waves": G, "G', top quark's sea": Gp, "ratio I'/I above which noise pushes the bias on": G / Gp}
        for name, i2 in sea.items():
            net = name.split(",")[0]; tot = G * I[net] - Gp * i2
            d[name] = {"I'/I": i2 / I[net], "G I - G' I'": tot, "noise": "holds the bias off" if tot > 0 else "pushes the bias on", "size over the bias's own stiffness": abs(tot) * (HC / SPACINGS[w]) ** 2 / (MH ** 2 * ROOM[net])}
        out["balance at " + w] = d
    out["a row: energy of a step, hbar/delay per pair of pieces"] = {str(r): row(r) - row(0.) for r in (.01, .1, .3, .6, .9, 1.)}
    out["a row: that over r squared, r = 0.01, and ln 2/(2 pi)"] = [(row(.01) - row(0.)) / 1e-4, -math.log(2) / 2 / math.pi]
    out["a row with a full step, and -pi/12"] = [row(1.), -math.pi / 12]
    for gap in (1, 2):
        out["four-port net of lines, gap of %d piece%s" % (gap, "s" * (gap > 1))] = step_on_net(gap)
    out["four-port net of lines, gap of 1 piece, finer grid: first slope"] = step_on_net(1, 14)["first slope in r"]
    e1 = abs(out["four-port net of lines, gap of 1 piece"]["first slope in r"]); out["stiffness, in hbar/delay, that keeps the step at 1e-9"] = e1 / 1e-9
    lean = s[-1][1]; hop = {w: HC / d / sp.SLOPE["four-port"] for w, d in SPACINGS.items()}
    out["what the sea leaves on one voxel, four ports"] = {"by grid": dict(zip(ns, [x[1] for x in s])), "shift of the weight for a push of 0.01 hop, hops": .01 * lean, "over the electron's weight": {w: abs(.01 * lean) * h / ME for w, h in hop.items()}}
    m6 = {}
    for m in (1e-2, 1e-3, 1e-4):
        m6[m] = endless(lambda n: float((2 / np.sqrt(sum(np.sin(x) ** 2 for x in phases(n)) + m * m)).mean()), ns6)[0]
    out["what the sea leaves on one voxel, six ports, over the weight"] = {str(k): v for k, v in m6.items()}
    save("edge", out)
