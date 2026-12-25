"""Second ways for the figures that had only one. Nothing here feeds the other scripts; every entry is a pair or a list of values that should agree.
 1. Q1100: mean of 1/rate of plain waves on four ports from the way heat spreads; the sea's second slope on four ports from its energy at levels moved off the balance.
 2. Q1100: on the cubic net a load's energies are half a plain wave's rates at twice the wave number, so its answers are 1/4 and 2 times the plain wave's without any sum.
 3. Q1102: the crowd's and the lines' sums done wave by wave at gaps that a plain grid still sees; the trim found by moving the pull and solving for the gap again.
 4. Q1103: speed of the slides of a crowd on the net, from the loads' own speeds at the mark.
 5. Q1105: the loads' bowl by plain sums over all waves of the ring.
 6. Q1108: the self-push stepped with another rule and fixed steps.
 7. Q1109: all states of eight voxels one by one, up to 2 counts.
 8. Q1112: what the sea leaves on a voxel, from its energy at levels moved off the balance."""
from bi_lib import *
from scipy.integrate import quad
from scipy.optimize import brentq
import st_pairs as sp
import st_growth as sg
import bi_cavity as cv, bi_edge as ed, bi_grid as gr, bi_pull as pu


def sea(level, n):
    """Energy of the filled levels per voxel of the four-port net, hops."""
    return float(np.linalg.eigvalsh(sp.free(sp.grid(n, "four-port"), "four-port", level))[:, :4].sum(1).mean() / 2)


def loads_by_sum(N, n):
    s2 = sum(np.sin(x) ** 2 for x in phases(n)); e = lambda th: -2 * sum(np.sqrt(s2 + math.sin((2 * math.pi * j + th) / N) ** 2).mean() for j in range(N))
    return float(e(math.pi) - e(0.))


def fixed_steps(steps):
    """Classical fourth-order steps in ln(scale) from the start to 1e21 GeV; least self-push by a parabola through the three lowest."""
    g = sg.go(sg.start(), MT, 1e21, dense=True); t0, t1 = g.t[0], g.t[-1]; f = lambda t, y: np.asarray(sg.slope(t, y)); h = (t1 - t0) / steps; y = np.array(g.sol(t0), float); t = t0; T, L = [t], [y[4]]
    for _ in range(steps):
        a = f(t, y); b = f(t + h / 2, y + h / 2 * a); c = f(t + h / 2, y + h / 2 * b); d = f(t + h, y + h * c); y = y + h / 6 * (a + 2 * b + 2 * c + d); t += h; T.append(t); L.append(y[4])
    i = int(np.argmin(L)); c = np.polyfit(np.array(T[i - 1:i + 2]) - T[i], L[i - 1:i + 2], 2); x = -c[1] / 2 / c[0]
    return [(T[i] + x) / math.log(10), float(np.polyval(c, x))]


if __name__ == "__main__":
    out = {}; more = json.load(open(os.path.join(OUT, "more.json"))); edge = json.load(open(os.path.join(OUT, "edge.json")))
    far = lambda net: quad(lambda s: cv.W(net, s * s), 0, 5, epsabs=1e-11, limit=300)[0] + quad(lambda s: cv.W(net, s * s), 5, np.inf, epsabs=1e-11, limit=300)[0]
    out["1. mean of 1/rate, four ports: sum over waves, heat"] = [edge["mean of 1/rate, plain waves, four ports"]["endless net"], 2 / math.sqrt(math.pi) * far("four ports")]
    X4 = edge["loads"]["four ports, second slope per voxel in 1/hop, by grid"]["36"]; h = .02; e = {j: sea(4 + j * h, 36) for j in (-2, -1, 0, 1, 2)}
    out["1. second slope of the sea on four ports, 1/hop: sum over pairs of levels, energies"] = [X4, -(-e[2] + 16 * e[1] - 30 * e[0] + 16 * e[-1] - e[-2]) / 12 / h ** 2]
    out["8. what the sea leaves on one voxel, four ports: sum, energies"] = [edge["what the sea leaves on one voxel, four ports"]["by grid"]["36"], (e[-2] - 8 * e[-1] + 8 * e[1] - e[2]) / 12 / h]
    out["2. six ports, one copy and all, over a plain wave: worked, by likeness"] = [edge["balance at 5e-28 m"]["six ports, one copy of eight"]["I'/I"], .25, edge["balance at 5e-28 m"]["six ports, all eight copies"]["I'/I"], 2.]
    # 3
    q = [np.sin(x) ** 2 for x in phases(240)]; E = np.sqrt(sum(q)); cr = pu.Crowd(); g = .05
    out["3. crowd up to 1 hop, gap 0.05: in bins, wave by wave"] = [cr.P(g, 1.), float((1 / np.sqrt((E - 1) ** 2 + g * g) + 1 / np.sqrt((E + 1) ** 2 + g * g)).mean() / 2)]
    out["3. empty net, gap 0.05: closed form in one direction, wave by wave"] = [pu.P_empty(g), float((1 / np.sqrt(E ** 2 + g * g)).mean())]
    e2 = np.sqrt(q[0] + .3 ** 2 * (q[1] + q[2])); out["3. lines joined by 0.3 hop, gap 0.05: closed form, wave by wave"] = [pu.P_empty(g, .3), float((1 / np.sqrt(e2 ** 2 + g * g)).mean())]
    g0 = 174.1 * 5e-28 / HC; p0 = cr.P(g0, 1.); less = brentq(lambda x: cr.P(g0 * math.exp(x), 1.) - p0 / (1 - 1 / 21.24), -3, 0, xtol=1e-12)
    out["3. crowd: pull weaker by 1 in 21.24, gap falls by a factor of (2.718 to first order)"] = math.exp(-less)
    out["3. crowd, by head: trim is 1 in P/N, N the levels at the mark"] = [p0 / float(cr.at(1.)), pu.trim(lambda x: cr.P(x, 1.), g0) ** -1]
    # 4
    c2 = [np.cos(x) ** 2 for x in phases(240)]; v2 = sum(a * b for a, b in zip(q, c2)) / E ** 2; sp3 = {}
    for mark in (.1, .3, 1.):
        w = np.abs(E - mark) < .02; sp3["%g hop" % mark] = math.sqrt(float(v2[w].mean()) / 3)
    out["4. speed of a crowd's slides over that of a light load, by the mark (0.577 at most)"] = sp3
    # 5
    cav = json.load(open(os.path.join(OUT, "cavity.json")))["six ports"]
    out["5. loads' bowl, six ports, N = 2 and 4: heat, plain sums"] = [[cav["loads: height of the bowl"][str(N)], endless(lambda n: loads_by_sum(N, n), (72, 96))[0]] for N in (2, 4)]
    # 6
    hi = json.load(open(os.path.join(OUT, "higgs.json")))["self-push at its lowest point"]["as measured"]
    out["6. lowest self-push, power of ten and value: as used, fixed steps"] = [list(hi.values()), fixed_steps(4000)]
    # 7
    B = gr.Block(2); out["7. eight voxels, up to 2 counts: energy and bits, by likeness and one by one"] = {f: [[a[0], gr.bits(a[1])], [b[0], gr.bits(b[1])]] for f in (1., 8.) for a, b in [(B.lowest(f / 8, 0), gr.by_brute_force(f / 8, 2))]}
    save("check", out)
