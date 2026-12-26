"""A core in each gap that leans toward one of the two steps, while the coils stay put. Lines Q2279 to Q2282.
  1 bulk: of all leans that change along the row or across 8 by 8 by 8 voxels, which gives way first;
  2 one voxel by itself, 14, 15 and 28 places, cores between hard stops and a holder at nine tenths of the bulk's threshold: downhill from random starts. Added after:
    starts from a nearly even row, since a core that begins at a stop stays there; and what a flip in the middle of a row costs;
  3 the same for one piece of 15 places in joined voxels: does every core reach its stop, where are the light halves, what does an electron weigh;
  4 two pieces, each up or down: do they agree by themselves, and what does the coat's joint prefer.
Writes out/core.json."""
import json
from multiprocessing import Pool

import sn_row as sn
from sn_row import np, sb

import sb_steps as st
from scipy.optimize import minimize

GRIDS = {"alone": (np.full(1, 1e-12), np.zeros(1), np.ones(1)), "joined": sb.waves(24)}         # alone: the wave at rest only; the tiny number keeps a level of nought from being divided by


def cost(x, K, grid, c=sn.C):
    a, b = c * np.exp(x), c * np.exp(-x)
    E, Xa, Xb, _ = sb.levels(*grid, a, b)
    return E + K * (x**2).sum() / 2, -2 * Xa * a + 2 * Xb * b + K * x


def rest(job):
    """One start: downhill with every core between its stops. seed None: all up; size: how far the start leans at most, as a share of the stop"""
    where, N, K, stop, seed, size = job
    grid = GRIDS[where]
    if seed is None:
        x0 = np.full(N - 1, stop)
    else:
        x0 = np.random.default_rng(seed).uniform(-stop * size, stop * size, N - 1)
    r = minimize(cost, x0, args=(K, grid), jac=True, method="L-BFGS-B", bounds=[(-stop, stop)] * (N - 1), options=dict(maxiter=4000, maxfun=5000, ftol=1e-15, gtol=1e-9))
    return float(r.fun), r.x.tolist()


def words(x, stop):
    return "".join("+" if v > 0.98 * stop else "-" if v < -0.98 * stop else "p" if v > 0.02 * stop else "m" if v < -0.02 * stop else "0" for v in x)


def halves(x, c=sn.C):
    s, left, right = sb.low(c * np.exp(np.array(x)), c * np.exp(-np.array(x)))
    n = int((s < 1e-2).sum())
    return s[:3].tolist(), [(int(abs(left[:, i]).argmax()) + 1, int(abs(right[:, i]).argmax()) + 1) for i in range(max(n, 1))]


def answer(job):
    return st.answer(job)


def joint_gain(M, signs, stop, n=15):
    """Least energy counts only: two pieces of n places, leaning up (+1) or down (-1), tied at the cut by M both ways; energy for a voxel on the shared waves"""
    x = np.concatenate([np.full(n - 1, signs[0] * stop), [0.0], np.full(n - 1, signs[1] * stop)])
    a, b = sn.C * np.exp(x), sn.C * np.exp(-x)
    a[n - 1] = b[n - 1] = M
    return sb.levels(*sb.waves(32), a, b, traffic=False)


def main():
    out = {}
    st.S0 = 2 * sn.C
    bend = 2 * sn.C * sn.slopes(sb.waves(24), 2 * sn.C, 0.0)[2] / 2
    grid = sorted({tuple(sorted(Q)) for Q in np.ndindex(5, 5, 5)})
    jobs = [(np.array(Q) * 2 * np.pi / 8, P, 16, 24) for Q in grid for P in (0.0, np.pi / 4, np.pi / 2, 2 * np.pi / 3, np.pi)]
    with Pool(4) as p:
        r = p.map(answer, jobs, chunksize=2)
        lines = sorted((dict(Q=x["Q"], P=x["P"], stiffness=2 * sn.C**2 * x["arrow"] + bend) for x in r), key=lambda y: -y["stiffness"])
        out["patterns"] = lines
        print("a core's lean gives way under (energy K x^2 for a gap):", "; ".join(f"Q/pi {y['Q']}, P/pi {y['P']:.2f}: {y['stiffness']:.4f}" for y in lines[:4]))
        print("  one that turns over from gap to gap:", f"{next(y for y in lines if y['Q'] == [0, 0, 0] and y['P'] == 1)['stiffness']:.4f}", "; from voxel to voxel along one axis:",
              f"{next(y for y in lines if y['Q'] == [0, 0, 1] and y['P'] == 0)['stiffness']:.4f}", "; weakest of all:", f"{lines[-1]['stiffness']:.4f} at {lines[-1]['Q']}, {lines[-1]['P']:.2f}")
        K, stop = 0.9 * 2 * lines[0]["stiffness"], sn.LEAN
        out["holder"], out["stop"] = K, stop
        for where, Ns, seeds in (("alone", (14, 15, 28), 24), ("joined", (14, 15), 12)):
            for N in Ns:
                even = cost(np.zeros(N - 1), K, GRIDS[where])[0]
                E, x = p.map(rest, [(where, N, K, stop, None, 1.0)])[0]
                s, at = halves(x)
                rec = out[f"{where} {N}"] = dict(all_up=E, even=even, x=x, levels=s, at=at)
                print(f"{where}, {N} places: all up comes to rest as {words(x, stop)}, {E - even:+.4f} beats against the even row; levels at rest {s[0]:.1e}, {s[1]:.3f}; light left and right wave at places {at}")
                for size in (1.0, 0.05):
                    runs = sorted(p.map(rest, [(where, N, K, stop, q, size) for q in range(seeds)], chunksize=1), key=lambda y: y[0])
                    same = sum(1 for y in runs if abs(y[0] - E) < 1e-6)
                    under = sum(1 for y in runs if y[0] < E - 1e-6)
                    others = [y for y in runs if abs(y[0] - E) >= 1e-6]
                    rec[f"starts {size}"] = dict(same=same, under=under, of=seeds, all=[[y[0] - E, words(y[1], stop)] for y in runs])
                    print(f"    {seeds} starts leaning up to {size:g} of the stop: {same} end all alike, {under} lie lower; " + ("the next " + "; ".join(f"{y[0] - E:+.4f} {words(y[1], stop)}" for y in others[:3]) if others else "no others"))
        up, ev = np.full(29, stop), np.zeros(29)
        flip = up.copy(); flip[14:] *= -1
        half = flip.copy(); half[14] = 0
        Ex = [cost(y, 0.0, GRIDS["joined"])[0] for y in (up, flip, half)]
        out["flip"] = dict(cost=Ex[1] - Ex[0], halfway=Ex[2] - Ex[0], holder=K * stop**2 / 2)
        print(f"a flip in the middle of a joined row of 30 costs {Ex[1] - Ex[0]:+.5f} beats a voxel, {(Ex[1] - Ex[0]) * sn.BEAT:.1f} J; to move it on by a gap one core has to pass upright: {Ex[2] - Ex[1] - K * stop**2 / 2:+.5f} beats above that with the holder")
        # the electron on a row cut in two such pieces
        x = np.array(out["joined 15"]["x"])
        x = x if x.sum() > 0 else -x
        out["weight"] = dict(settled=sn.weight(x), at_stops=sn.weight(np.full(14, stop)), formula=sn.weight(stop), lean=x.tolist())
        print(f"an electron on 15 a side: cores as they came to rest {out['weight']['settled']:.4f} MeV, all at their stops {out['weight']['at_stops']:.4f} (formula {out['weight']['formula']:.4f})")
        # tosses
        up, down = cost(x, K, GRIDS["joined"])[0], cost(-x, K, GRIDS["joined"])[0]
        print(f"one piece up against down, joined voxels: {up - down:+.1e} beats")
        ways = [(M, w) for M in (0.0, 0.01, 0.02, 0.04) for w in ((1, 1), (1, -1), (-1, 1), (-1, -1))]
        E = p.starmap(joint_gain, [(M, w, stop) for M, w in ways], chunksize=1)
    table = {w: {M: e for (M, v), e in zip(ways, E) if v == w} for w in ((1, 1), (1, -1), (-1, 1), (-1, -1))}
    out["toss"] = [dict(ways=list(w), energies=t) for w, t in table.items()]
    M0 = sn.COAT / 1e3 / sn.GEV
    print("two pieces, up or down, without a joint:", ", ".join(f"{w}: {t[0.0] - table[(1, 1)][0.0]:+.1e}" for w, t in table.items()))
    for M in (0.01, 0.02, 0.04):
        g = {w: (t[M] - t[0.0]) / M**2 for w, t in table.items()}
        print(f"  joint {M}: energy over its square " + ", ".join(f"{w}: {v:.4f}" for w, v in g.items()))
    pref = ((table[(1, -1)][0.01] - table[(1, -1)][0.0]) - (table[(1, 1)][0.01] - table[(1, 1)][0.0])) / 1e-4
    out["prefer"] = dict(per_square=pref, coat=M0, beats=pref * M0**2)
    print(f"the coat's joint is {M0:.3e} beats: it prefers the pieces that fit by {pref * M0**2:.2e} beats a voxel, {pref * M0**2 * sn.BEAT:.1e} J")
    json.dump(out, open(sn.os.path.join(sn.HERE, "out", "core.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
