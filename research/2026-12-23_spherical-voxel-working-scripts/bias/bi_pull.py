"""Q1102 to Q1104. Where does a tiny gap come from by itself? A pull at one voxel pairs loads: 1/pull = P(gap), the mean over all levels of 1/(2 sqrt(e^2 + gap^2)) counted from the mark up to which levels are filled.
Trim: how far the pull may be off, as a share of itself, before the gap changes by a factor of 2.7. It is |d ln P / d ln gap| turned over: trim = |dP/d ln gap| / P.

Empty net and lines: one direction is done in closed form, mean over x of 1/sqrt(sin^2 x + Y) = (2/pi) K(1/(1+Y))/sqrt(1+Y).
Crowd: levels counted in narrow bins, the pull's sum done exactly inside each bin.
Q1104: a contact hands on turns of the kind that do not commute, two kinds of half-turn, no loads. Length at which the push takes hold from the two-step growth law, tied to a published length at a contact stiffness of 2.85."""
from bi_lib import *
from scipy.special import ellipkm1
from scipy.optimize import brentq

HOP = HC                                                                                        # six ports: hop times contact length = hbar c


def plane(eps, n):
    q = (np.arange(n) + .5) / n * math.pi / 2; s = np.sin(q) ** 2
    return eps * eps * (s[:, None] + s[None, :]).ravel()


def P_empty(gap, eps=1., n=1500, grid={}):
    """Empty net, or lines whose hops to their neighbors are eps. P counts both hands of energy, so it is the mean of 1/sqrt(E^2 + gap^2)."""
    if (eps, n) not in grid: grid[eps, n] = plane(eps, n)
    Y = grid[eps, n] + gap * gap
    return float((2 / math.pi * ellipkm1(Y / (1 + Y)) / np.sqrt(1 + Y)).mean())


def small_gap():
    """1 - P(g)/P(0) = C g^2 ln(K/g): fitted where the grid still sees the gap, then used far below it."""
    p0 = endless(lambda n: P_empty(0., 1., n), (500, 1000), 2)[0]
    g = np.array([.1, .15, .2]); y = np.array([1 - P_empty(x, 1., 1500) / p0 for x in g]) / g ** 2
    A = np.stack([np.ones(3), -np.log(g)], 1); c = np.linalg.lstsq(A, y, rcond=None)[0]
    return p0, float(c[1]), float(math.exp(c[0] / c[1]))


class Crowd:
    def __init__(self, n=260, width=.002):
        q = (np.arange(n) + .5) / n * math.pi / 2; s = np.sin(q) ** 2; h = np.zeros(int(1.74 / width) + 1); two = (s[:, None] + s[None, :]).ravel()
        for x in s:
            h += np.bincount((np.sqrt(two + x) / width).astype(int), minlength=len(h))
        self.e = np.arange(len(h) + 1) * width; self.g = h / h.sum() / width

    def P(self, gap, mark):
        f = lambda x: np.arcsinh((self.e - x) / gap)
        return float(((np.diff(f(mark)) + np.diff(f(-mark))) * self.g).sum() / 2)

    def at(self, mark): return float(np.interp(mark, (self.e[1:] + self.e[:-1]) / 2, self.g))


def trim(P, gap, step=.05):
    a, b = P(gap * math.exp(-step)), P(gap * math.exp(step))
    return (a - b) / (2 * step) / P(gap)


# ---- a push that feeds itself
B0, B1 = 11 * 2 / 3 / (16 * math.pi ** 2), 34 / 3 * 4 / (16 * math.pi ** 2) ** 2                   # two kinds of half-turn, no loads
def grows(beta): g2 = 4 / beta; return -B1 / (2 * B0 ** 2) * math.log(B0 * g2) - 1 / (2 * B0 * g2)     # ln(contact length over the length at which the push takes hold), up to a constant
ROOT = math.sqrt(.00401); TIE = math.log(ROOT) - grows(2.85)                                      # published: string pull times a^2 is 0.00401(8)(38) at 2.85
RATIO = 440 / 92.3                                                                                 # the strong force's own: root of its string pull over the level of its own coat, MeV over MeV


def stiffness(level, d):
    """Contact stiffness for which the push takes hold so that its own coat has this level, GeV."""
    return brentq(lambda b: grows(b) + TIE - math.log(RATIO * level * d / HC), 1.5, 60)


if __name__ == "__main__":
    out = {}; p0, C, K = small_gap(); cr, cr2 = Crowd(), Crowd(200, .004)
    out["empty net, six ports"] = {"P at no gap": p0, "1 - P(g)/P(0) = C g^2 ln(K/g): C, K": [C, K]}
    sizes = {**SPACINGS, "Planck length": 1.616255e-35}
    for w, d in sizes.items():
        g = 174.1 * d / HOP; row = {"gap over the hop": g, "empty net: trim": 2 * C * g * g * (math.log(K / g) - .5)}
        for mark in (.1, .3, 1.):
            row["crowd up to %g hop: trim, 1 in" % mark] = 1 / trim(lambda x: cr.P(x, mark), g)
        row["crowd up to 1 hop, coarser count: trim, 1 in"] = 1 / trim(lambda x: cr2.P(x, 1.), g)
        row["crowd up to 1 hop: the pull it takes, in hops, and the empty net's threshold"] = [1 / cr.P(g, 1.), 1 / p0]
        out[w] = row
    eps = .01
    out["lines, hops between them 1/100: gap over that hop, trim 1 in"] = {str(x): 1 / trim(lambda g: P_empty(g, eps, 3000), x * eps) for x in (100, 30, 10, 3, 1, .3, .1, .03, .01)}
    out["the same on a coarser grid, 0.01"] = 1 / trim(lambda g: P_empty(g, eps, 1500), .01 * eps)
    for w, d in sizes.items():                                                                        # lines at the voxel, joined strongly enough that loads are seen to run in all directions up to 1 or 10 TeV
        out["lines at " + w + ": trim 1 in, if they are joined by"] = {"%g GeV" % j: (lambda t, g: (math.log(4 / t)) / (g / t) ** 2 / max(math.log(K * t / g), 1) / (2 * C * p0 * math.pi / 2))(j * d / HOP, 174.1 * d / HOP) for j in (1e3, 1e4)}
    # picture: gap against pull
    pulls = {"empty": [], "crowd": [], "lines": []}
    for g in np.logspace(-12, 0, 73):
        pulls["empty"].append([1 / (p0 * (1 - C * g * g * math.log(K / g))) if g < .1 else 1 / P_empty(g, 1., 1500), g]); pulls["crowd"].append([1 / cr.P(g, 1.), g]); pulls["lines"].append([1 / P_empty(g, 0., 2), g])
    out["for the picture: pull in hops, gap in hops"] = pulls

    out["growth law against published lengths"] = {"a(2.7)/a(2.85): law, published 1.60(6)": math.exp(grows(2.7) - grows(2.85)), "a(2.4)/a(2.85): law, published 4.12(2)": math.exp(grows(2.4) - grows(2.85))}
    grown = json.load(open(os.path.join(HERE, "..", "stuff", "out", "growth.json")))
    for w, d in sizes.items():
        row = {}
        y, g1, g2, g3 = grown[w]["strengths there: y, g1, g2, g3"]
        for name, lev in (("246.2 GeV", V), ("1,067 GeV", 1067.)):
            b = stiffness(lev, d); row["for a coat of its own at " + name] = {"contact stiffness": b, "strength g^2/4pi": 1 / (math.pi * b), "trim, 1 in": 1 / (2 * B0 * 4 / b) - B1 / (2 * B0 ** 2), "contacts to the length at which it takes hold": HC / (RATIO * lev) / d}
        row["strength there of the weak push, and of the strong one"] = [g2 ** 2 / 4 / math.pi, g3 ** 2 / 4 / math.pi]
        out["a push that feeds itself, " + w] = row
    out["if the length of 2.85 is off by its published error of 5 per cent, or the law by 30 per cent, the stiffness moves by"] = [math.log(1.05) / (1 / (8 * B0)), math.log(1.3) / (1 / (8 * B0))]
    save("pull", out)
