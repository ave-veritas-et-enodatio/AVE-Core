"""Q1105. A turn that a wave collects on its way over N contacts in a row, closed to a ring: what is the noise's energy as a function of that turn?

N copies of the net are joined in a ring by contacts like those of the net. A wave gains the turn theta on the way round. Only the part of the noise that goes round counts:
    E_N(theta) = N [F(0) + 2 sum over w of F(w N) cos(w theta)],   F(n) = part n of f(q) = 1/2 mean over k of sqrt(k-part + 4 sin^2(q/2)) over the ring's wave number q.
With sqrt(X) = (1/2 sqrt(pi)) int ds s^-3/2 (1 - exp(-s X)) this is one integral, exact on the net:  F(n) = -(1/4 sqrt(pi)) int ds s^-3/2 W(s) exp(-2s) I_n(2s),  W(s) = mean over k of exp(-s k-part).
Loads: the filled sea, minus the energy of each filled level; six ports with sin(k) for each direction, four ports with the section 9HA voxel in hop form.
Units: hbar c/a per voxel. Second way: the plain sum over all waves of the ring, for small N."""
from bi_lib import *
from scipy.integrate import quad
from scipy.special import ive, zeta
import st_pairs as sp

X4 = plain("four ports", 48).ravel()
K4 = sp.grid(24, "four-port"); E4 = (np.linalg.eigvalsh(sp.free(K4, "four-port"))[:, 4:].ravel() / sp.SLOPE["four-port"]) ** 2


def W(net, s):
    if net == "six ports": return ive(0, 2 * s) ** 3
    if s < 30: return float(np.exp(-s * X4).mean())
    return ROOM["four ports"] / (4 * math.pi * s) ** 1.5 * (1 + W.c / s)                              # long times: only long waves are left
W.c = (float(np.exp(-20 * X4).mean()) / (ROOM["four ports"] / (4 * math.pi * 20) ** 1.5) - 1) * 20


def WL(net, s):
    """The same for loads, per filled level's squared energy, times filled levels per voxel."""
    if net == "six ports": return 2 * ive(0, s / 2) ** 3
    if s < 12: return 2 * float(np.exp(-s * E4).mean())
    return ROOM["four ports"] / (4 * math.pi * s) ** 1.5 * WL.c                                      # one light wave with two half units of spin
WL.c = 2 * float(np.exp(-12 * E4).mean()) / (ROOM["four ports"] / (4 * math.pi * 12) ** 1.5)


def part(net, n, loads=False):
    g = (lambda s: WL(net, s) * (ive(n // 2, s / 2) if n % 2 == 0 else 0.)) if loads else (lambda s: W(net, s) * ive(n, 2 * s))
    f = lambda x: (lambda s: g(s) / math.sqrt(s))(math.exp(x))                                       # s = exp(x), s^-3/2 ds = s^-1/2 dx
    I = quad(f, -45, 16, epsabs=1e-18, epsrel=1e-10, limit=600, points=[math.log(max(n, 1) ** 2 / 6), math.log(12), math.log(30)])[0] / math.sqrt(math.pi)
    return I / 2 if loads else -I / 4


def bowl(net, N, loads=False):
    """Energy with a turn of half a round less that with none."""
    return -4 * N * sum(part(net, w * N, loads) for w in (1, 3, 5))


def by_sum(net, N, n):
    X = plain(net, n)
    e = lambda th: sum(.5 * np.sqrt(X + 4 * np.sin((2 * np.pi * j + th) / 2 / N) ** 2).mean() for j in range(N))
    return float(e(np.pi) - e(0.))


if __name__ == "__main__":
    out = {}; Ns = (1, 2, 3, 4, 6, 8, 12, 16, 32)
    for net in ("six ports", "four ports"):
        room = ROOM[net]; b = {N: bowl(net, N) for N in Ns}; far = 3 / (4 * math.pi ** 2) * 2 * (1 + 3 ** -5 + 5 ** -5) * room
        l = {N: bowl(net, N, True) for N in Ns if N % 2 == 0}
        out[net] = {"plain wave: height of the bowl": b, "times N^4, over the value for a smooth ring": {N: b[N] * N ** 4 / far for N in Ns}, "power of N between 8 and 16": math.log(b[16] / b[8]) / math.log(2), "between 16 and 32": math.log(b[32] / b[16]) / math.log(2),
                    "second way, plain sums, N = 1, 2, 3, 4": [endless(lambda n: by_sum(net, N, n), (48, 72), 2)[0] for N in (1, 2, 3, 4)],
                    "loads: height of the bowl": l, "loads, power between 8 and 16": math.log(l[16] / l[8]) / math.log(2), "loads over plain waves at N = 16": l[16] / b[16]}
    # how long a way round for a ripple of 125 GeV with nothing trimmed: twelve kinds of load as in the top quark, that turn by half the label's turn; level of the turn f = 2 hbar c/(g L); curvature 12 (3/4 pi^2) zeta(3) c/L^4, c = 1 at no turn and 3/4 at half a round
    curv = 12 * 3 / (4 * math.pi ** 2) * float(zeta(3)); rows = {}
    for g in (.55, .65):
        for c in (1., .75):
            L = math.sqrt(curv * c) * g / 2 * HC / MH; rows["g = %g, curvature %g" % (g, c)] = {"way round, m": L, **{"contacts at " + w: L / d for w, d in {**SPACINGS, "Planck length": 1.616255e-35}.items()}}
    out["way round for 125.13 GeV"] = rows
    out["ripple, GeV, if the way round is 15 contacts"] = {w: math.sqrt(curv) * .6 / 2 * HC / (15 * d) for w, d in {**SPACINGS, "Planck length": 1.616255e-35}.items()}
    save("cavity", out)
