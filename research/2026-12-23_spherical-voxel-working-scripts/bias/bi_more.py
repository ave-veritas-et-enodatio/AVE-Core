"""Added after the fixed lines were worked.
1. The noise's energy for a plain wave with a weight m is E(m) = E(0) + (I/4) m^2 + room m^4 (ln m^2 + c)/(64 pi^2). Is the part with the logarithm the same on every net?
2. How uncertain is one voxel of the four-port net of section 9HA about the charges on it, with no weight and with some? Free loads: with n_i the filling of each of its places (eigenvalues of <psi psi+>) the uncertainty is the sum of -n log n - (1-n) log(1-n).
3. The balance of Q1100 at the Planck length, and with 3.6 hbar c/a in place of hbar c/a as the voxel's level.
4. A push that feeds itself and also carries loads: two kinds of half-turn, two kinds of load, strengths in the usual way of counting.
5. Cost of one more charge over the voxel's level."""
from bi_lib import *
from scipy.integrate import quad
from scipy.special import ive
import st_pairs as sp
import st_growth as sg
from bi_edge import noise_of_plain_waves


def log_part(net):
    """(E(m) - E(0) - I m^2/4)/(room m^4), and its slope against ln m^2, times 64 pi^2. By a fine sum over a grid crowded at the long waves."""
    n = 160; u = (np.arange(n) + .5) / n; q = np.pi * u ** 3; w = 3 * u ** 2                              # crowded at q = 0; q runs over 0..pi, the other half by likeness
    ms = np.array([.05, .1]); I = np.zeros(2)
    if net == "six ports":
        X1 = 2 - 2 * np.cos(q); X = X1[:, None, None] + X1[None, :, None] + X1[None, None, :]; W = w[:, None, None] * w[None, :, None] * w[None, None, :]
        for i, m in enumerate(ms):
            I[i] = float((W * (np.sqrt(X + m * m) - np.sqrt(X) - m * m / 2 / np.sqrt(X))).sum() / W.sum() / 2)
    else:                                                                                              # all sign choices of the three phases that differ
        W = w[:, None, None] * w[None, :, None] * w[None, None, :]; tot = np.zeros(2); A = [np.exp(1j * s * q) for s in (1, -1)]
        for sb in (0, 1):
            for sc in (0, 1):
                g = 1 + A[0][:, None, None] + A[sb][None, :, None] + A[sc][None, None, :]; g = np.abs(g); 
                for X in (1.5 * (4 - g), 1.5 * (4 + g)):
                    X = np.maximum(X, 1e-300)
                    for i, m in enumerate(ms):
                        tot[i] += float((W * (np.sqrt(X + m * m) - np.sqrt(X) - m * m / 2 / np.sqrt(X))).sum() / W.sum() / 2) / 8
        I = tot
    f = I / ROOM[net] / ms ** 4 * 64 * math.pi ** 2
    return {"weights": ms.tolist(), "values": f.tolist(), "slope against ln m^2 (1 for a smooth vacuum)": float((f[1] - f[0]) / (2 * math.log(ms[1] / ms[0])))}


def one_voxel(level, n=24):
    k = sp.grid(n, "four-port"); w, U = np.linalg.eigh(sp.free(k, "four-port", level)); D = np.einsum("kia,kja->ij", U[:, :, :4], U[:, :, :4].conj()) / len(k)
    f = np.linalg.eigvalsh(D[:4, :4]); f = np.clip(f, 1e-15, 1 - 1e-15); return float(-(f * np.log2(f) + (1 - f) * np.log2(1 - f)).sum()), f.tolist(), float(np.trace(D[:4, :4]).real)


if __name__ == "__main__":
    out = {"part with the logarithm": {net: log_part(net) for net in ("six ports", "four ports")}}
    out["one voxel of the four-port net: uncertainty in bits (of 4 at the most), filling of its places, charges"] = {str(x): one_voxel(4 + x) for x in (0., 1e-3, -1e-3, .1, 1.)}
    s0, s1 = one_voxel(4.)[0], one_voxel(4.001)[0]; hop = HC / 5e-28 / sp.SLOPE["four-port"]; out["change of that by the electron's weight at 5e-28 m, bits"] = (s1 - s0) / 1e-3 * ME / hop
    I4, I6 = (noise_of_plain_waves(net)[0] for net in ("four ports", "six ports")); sea = json.load(open(os.path.join(OUT, "edge.json")))["loads"]["answers I'"]
    sizes = {**SPACINGS, "Planck length": 1.616255e-35}; bal = {}
    for w, d in sizes.items():
        for fac in (1., 3.6):
            a, b, c, y, lam = sg.up(fac * HC / d); G, Gp = 9 / 4 * b + 3 / 4 * .6 * a + 6 * lam, 6 * y
            four, six = G * I4 - Gp * sea["four ports, one electron wave"], G * I6 - Gp * sea["six ports, all eight copies"]; own = lambda net: (HC / d / MH) ** 2 / ROOM[net]
            bal["%s, level %g hbar c/a" % (w, fac)] = {"G, G'": [G, Gp], "ratio above which noise pushes the bias on": G / Gp, "four ports, one electron wave: G I - G' I'": four, "six ports, one copy": G * I6 - Gp * sea["six ports, one copy of eight"], "six ports, all copies": six, "size over the bias's own stiffness: four ports, six ports with all copies": [abs(four) * own("four ports"), abs(six) * own("six ports")], "strengths g^2/4pi there: weak, strong": [b / 4 / math.pi, c / 4 / math.pi]}
    out["balance of the known kinds"] = bal
    # 4: from the two-step law, in the usual (minimal subtraction) way of counting; tied to the pure push by the published string pull over the usual scale, 1.62(14), and to the strong force's own: scale of 332 MeV with three kinds of load over a level of 92.3 MeV
    def at(mu, lam, nf):
        b0 = (22 / 3 - 2 / 3 * nf) / (16 * math.pi ** 2); b1 = (136 / 3 - 49 / 3 * nf) / (16 * math.pi ** 2) ** 2; L = 2 * math.log(mu / lam)
        from scipy.optimize import brentq
        f = lambda g2: 1 / (b0 * g2) + b1 / b0 ** 2 * math.log(b0 * g2) - L
        return brentq(f, 1e-4, .9 * b0 / b1 if b1 > 0 else 50)                                          # g^2
    pure = {}
    for w, d in sizes.items():
        pure[w] = {name: {"level %g GeV" % f: at(HC / d, r * f, nf) / 4 / math.pi for f in (V, 1067.)} for name, r, nf in (("no loads", 440 / 92.3 / 1.62, 0), ("two kinds of load", 332 / 92.3, 2))}
    out["strength g^2/4pi at hbar c/d in the usual way of counting, for a coat of its own at that level"] = pure
    out["one more charge over the voxel's level"] = {w: ME * d / HC for w, d in sizes.items()}
    out["the strong force's own coat gives the W, MeV"] = .6484 * 92.3 / 2
    save("more", out)
