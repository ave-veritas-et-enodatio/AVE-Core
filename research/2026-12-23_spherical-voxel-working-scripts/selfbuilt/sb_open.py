"""Rows with two ends whose steps answer to their traffic. Lines Q2263, Q2265, Q2266, Q2268 (python3 sb_open.py fit | one | least | bare | curve), and, not fixed in
advance, how firmly voxels must be joined (joined) and steps that may carry a phase (phase, and leaning: the same with every place's own tie at -0.7 beats).
Downhill from random starts; what is at rest is then looked at again on a finer grid.
Writes out/open_<part>.json."""
import json
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
from multiprocessing import Pool                                                                              # noqa: E402

import numpy as np                                                                                            # noqa: E402

import sb_row as sb                                                                                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def fit(m=0.0):
    """The pull that fits the trial's steps, the given step, the bare port's threshold, the arrow's; for another value of a place's own tie, the same afresh"""
    if m:
        import sb_rivals as rv
        U, a0, arrow, phase, _ = rv.fitted(m)
        return U, a0, None, arrow
    g = json.load(open(os.path.join(HERE, "out", "steps.json")))["grids"]["16"]
    return g["fit"], g["given"], g["bare"], g["arrow"]


def look(x, N, phases=False, m=0.0):
    """The arrow of every step, the lowest levels of the voxel at rest, where the two lowest waves sit"""
    z = x.reshape(-1, N - 1)
    a, b = (z[0] + 1j * z[2], z[1] + 1j * z[3]) if phases else (z[0], z[1])
    W = np.zeros((N, N), complex)
    i = np.arange(N - 1)
    W[i, i + 1], W[i + 1, i] = -a, -b
    W += m * np.eye(N)
    u, s, vh = np.linalg.svd(W)
    left, right = abs(u[:, -1])**2, abs(vh[-1])**2
    return dict(arrow=[float(v) for v in (abs(a) - abs(b))], least=float(s[-1]), second=float(s[-2]), left_at=[float(v) for v in left], right_at=[float(v) for v in right])


def go(job):
    N, U, given, L, seed, phases, kind, *m = job
    m = m[0] if m else 0.0
    grid = (np.array([1e-14]), np.zeros(1), np.ones(1)) if L == 0 else sb.waves(L)
    rng = np.random.default_rng(10000 * N + seed)
    if kind == "random":
        x = rng.uniform(-1.2, 1.2, (4 if phases else 2) * (N - 1))
    elif kind == "near":                                                      # the plain row, shaken a little
        x = np.concatenate([np.full(2 * (N - 1), 0.44), np.zeros(2 * (N - 1) if phases else 0)]) + rng.normal(0, 0.05, (4 if phases else 2) * (N - 1))
    elif kind in ("pairs", "pairs late"):                                     # strong and weak in turn, from the first step on or from the second
        z = np.where(np.arange(N - 1) % 2 == (kind == "pairs late"), 2.4, 0.1)
        x = np.concatenate([z, z]) + rng.normal(0, 0.02, 2 * (N - 1))
    else:                                                                     # the trial's row
        x = np.concatenate([np.full(N - 1, sb.A), np.full(N - 1, sb.B), np.zeros(2 * (N - 1) if phases else 0)])
    E, x, g = sb.downhill(N, U, given, grid, x, phases, m)
    return dict(N=N, pull=U, own=m, seed=seed, kind=kind, phases=phases, energy=E, slope=g, steps=[float(v) for v in x], **look(x, N, phases, m))


def tell(r, N, top=4):
    r = sorted(r, key=lambda x: x["energy"])
    kinds = []
    for x in r:
        if not kinds or abs(kinds[-1][0]["energy"] - x["energy"]) > 2e-7:
            kinds.append([x, 1])
        else:
            kinds[-1][1] += 1
    for x, c in kinds[:top]:
        ar = np.array(x["arrow"])
        way = "".join("+" if v > 1e-3 else "-" if v < -1e-3 else "0" for v in ar)
        lf, rt = np.array(x["left_at"]), np.array(x["right_at"])
        print(f"  {x['energy'] - r[0]['energy']:.7f} beats up, {c:2d} of {len(r)} starts, slope {x['slope']:.0e}: arrow {way}, least levels at rest {x['least']:.2e} {x['second']:.3f}; "
              f"lowest left wave: share in first/last quarter {lf[:max(1, N // 4)].sum():.2f}/{lf[-max(1, N // 4):].sum():.2f}, right {rt[:max(1, N // 4)].sum():.2f}/{rt[-max(1, N // 4):].sum():.2f}")
    return kinds


def grip(job):
    """An open row with the trial's pull and given step, the walls' grip weakened to a share: the arrow row at rest against the row of pairs with strong ends"""
    N, share, U, a0 = job
    S, T, w = sb.waves(16)
    grid, k = (S * share**2 + 1e-14, T * share, w), np.arange(N - 1)
    big, small = 2.4 - 1.7 * share**4, 0.45 - 0.2 * share**4
    arrow = sb.downhill(N, U, a0, grid, np.concatenate([np.full(N - 1, big), np.full(N - 1, small)]))
    z = np.where(k % 2 == 0, big, small)
    pairs = sb.downhill(N, U, a0, grid, np.concatenate([z, z]))
    looks = [look(x[1], N) for x in (arrow, pairs)]
    return dict(N=N, share=share, arrow=arrow[0], pairs=pairs[0], arrow_least=looks[0]["least"], pairs_least=looks[1]["least"], arrow_way=looks[0]["arrow"], pairs_way=looks[1]["arrow"])


def joined(U0, a0, bare):
    """How firmly must voxels be joined for a row with ends to make its arrow?"""
    with Pool(4) as p:
        r = p.map(grip, [(N, round(float(v), 3), U0, a0) for N in (14, 28) for v in np.arange(0, 0.601, 0.05)], chunksize=1)
    for x in r:
        still = all(abs(v) > 1e-3 for v in x["arrow_way"]) and len({v > 0 for v in x["arrow_way"]}) == 1
        print(f"{x['N']} places, walls' grip {x['share']:.2f} of the net's own: the arrow row {'' if still else '(did not stay) '}lies {x['arrow'] - x['pairs']:+.4f} beats against pairs with strong ends; "
              f"least levels {x['arrow_least']:.1e}, {x['pairs_least']:.2f}")
    json.dump(r, open(os.path.join(HERE, "out", "open_joined.json"), "w"), indent=1)


def curve(U0, a0, bare):
    """The isolation of a row of 28 against the pull, each time with the steps at rest"""
    fs = [round(float(v), 4) for v in np.concatenate([np.arange(0.970, 0.9799, 0.002), np.arange(0.980, 0.9899, 0.0005), np.arange(0.990, 1.0401, 0.002)])]
    with Pool(4) as p:
        r = p.map(go, [(28, U0 * f, a0, 16, 0, False, "trial") for f in fs], chunksize=1)
    out = [dict(pull=f, dB=-sb.dB(x["least"]), arrow=float(abs(np.array(x["arrow"])[13]))) for f, x in zip(fs, r)]
    print("\n".join(f"pull x{x['pull']:.4f}: {x['dB']:.1f} dB, arrow {x['arrow']:.4f}" for x in out))
    json.dump(out, open(os.path.join(HERE, "out", "open_curve.json"), "w"), indent=1)


def least(U0, a0, bare):
    """From how many places on does an open row make an arrow? And the row of 28 again on a finer grid"""
    out = {}
    with Pool(4) as p:
        r = p.map(go, [(N, U0, a0, 16, s, False, k) for N in range(20, 1, -1) for k, m in (("random", 20), ("trial", 1)) for s in range(m)], chunksize=1)
        fine = p.map(go, [(28, U0 * f, a0, L, 0, False, "trial") for f, L in ((1.0, 24), (1.0, 16), (0.99, 16), (1.01, 16))])
    for N in range(2, 21):
        x = min([x for x in r if x["N"] == N], key=lambda x: x["energy"])
        ar = np.array(x["arrow"])
        same = bool((ar > 1e-3).all() or (ar < -1e-3).all())
        out[N] = dict(arrow_all_along=same, middle=float(abs(ar[(N - 1) // 2])), first=float(abs(ar[0])), least=x["least"], second=x["second"], steps=x["steps"])
        print(f"{N:3d} places: arrow {'all along' if same else 'none'}, {abs(ar[(N - 1) // 2]):.4f} in the middle, {abs(ar[0]):.4f} at the end; least levels at rest {x['least']:.2e}, {x['second']:.3f}")
    print()
    for x, (f, L) in zip(fine, ((1.0, 24), (1.0, 16), (0.99, 16), (1.01, 16))):
        print(f"28 places, pull x{f}, grid {L}: least level at rest {x['least']:.3e} beats = {-sb.dB(x['least']):.1f} dB; steps in the middle {abs(x['steps'][13]):.4f}, {abs(x['steps'][27 + 13]):.4f}; "
              f"at the end {abs(x['steps'][0]):.4f}, {abs(x['steps'][27]):.4f}")
    out["28 places"] = [dict(pull=f, grid=L, least=x["least"], steps=x["steps"], energy=x["energy"]) for x, (f, L) in zip(fine, ((1.0, 24), (1.0, 16), (0.99, 16), (1.01, 16)))]
    json.dump(out, open(os.path.join(HERE, "out", "open_least.json"), "w"), indent=1)


def best_arrow(job):
    """The least energy of an open row that has the trial's arrow, whatever its size: every weak step 1/2.45 of its strong one, either sign"""
    from scipy.optimize import minimize
    N, U, given, L = job
    grid = sb.waves(L)
    best = None
    for sign in (1, -1):
        def f(y):
            E, g = sb.cost(np.concatenate([y, sign * y / 2.45]), N, U, given, grid)
            return E, g[:N - 1] + sign * g[N - 1:] / 2.45
        for start in (0.3, 1.0, 2.0):
            r = minimize(f, np.full(N - 1, start), jac=True, method="L-BFGS-B", options=dict(ftol=1e-15, gtol=1e-9))
            if best is None or r.fun < best[0]:
                best = float(r.fun), [float(v) for v in r.x], sign
    return N, U, best


def given_only_places(U0, a0, bare):
    """Line Q2263: nothing given but the places"""
    pulls = (0.95, 1.05, 1.2, 1.5, 2.0, 3.0)
    out = []
    with Pool(4) as p:
        r = p.map(go, [(N, f * bare, 0.0, 16, s, False, "random") for N in (12, 8) for f in pulls for s in range(20)], chunksize=1)
        ev = p.map(best_arrow, [(N, f * bare, 0.0, 16) for N in (8, 12) for f in pulls])
    for N, U, lit in ev:
        sel = sorted([x for x in r if x["N"] == N and abs(x["pull"] - U) < 1e-9], key=lambda x: x["energy"])
        x = sel[0]
        z = np.array(x["steps"]).reshape(2, -1)
        out.append(dict(N=N, pull=U, over_threshold=U / bare, energy=x["energy"], strong=list(z[0]), weak=list(z[1]), least=x["least"], arrow_row=lit))
        gap = (lit[0] - x["energy"]) / N
        print(f"{N:2d} places, nothing given, pull {U:.3f} = x{U / bare:.2f}: least level at rest {x['least']:.3f}; steps a " + " ".join(f"{v:+.2f}" for v in z[0])
              + " | b " + " ".join(f"{v:+.2f}" for v in z[1]) + f"; the best row with the trial's arrow lies {gap:.4f} beat a place higher")
    json.dump(out, open(os.path.join(HERE, "out", "open_bare.json"), "w"), indent=1)


def main(part):
    U0, a0, bare, arrow = fit()
    if part in ("least", "bare", "joined", "curve"):
        return {"least": least, "bare": given_only_places, "joined": joined, "curve": curve}[part](U0, a0, bare)
    jobs = {"fit": [(N, U0, a0, 16, s, False, k) for N in (28, 14) for k, m in (("random", 24), ("near", 4), ("trial", 1)) for s in range(m)],
            "one": [(N, U0, a0, 0, s, False, k) for N in (14, 28) for k, m in (("random", 40), ("pairs", 3), ("pairs late", 3), ("trial", 1)) for s in range(m)],
            "phase": [(N, U0, a0, 16, s, True, k) for N in (28, 14) for k, m in (("random", 10), ("near", 2)) for s in range(m)],
            "leaning": [(N, *fit(-0.7)[:2], 16, s, True, k, -0.7) for N in (28, 14) for k, m in (("random", 20), ("near", 4)) for s in range(m)]}[part]
    with Pool(4) as p:
        r = list(p.imap_unordered(go, jobs))
    json.dump(r, open(os.path.join(HERE, "out", f"open_{part}.json"), "w"))
    for N in sorted({x["N"] for x in r}):
        sel = [x for x in r if x["N"] == N]
        print(f"{part}: {N} places, pull {sel[0]['pull']:.4f}, own tie {sel[0]['own']:+.1f}, steps {'may carry a phase' if sel[0]['phases'] else 'are plain numbers'}")
        tell(sel, N)
        if part == "one":
            for k in ("pairs", "pairs late", "trial"):
                x = min([y for y in sel if y["kind"] == k], key=lambda y: y["energy"])
                z = np.array(x["steps"]).reshape(2, -1)
                print(f"    started from {k}: {x['energy'] - min(y['energy'] for y in sel):.4f} beats up, least levels {x['least']:.2e} {x['second']:.3f}, first steps {z[0][:3].round(2)} {z[1][:3].round(2)}, last {z[0][-2:].round(2)} {z[1][-2:].round(2)}")


if __name__ == "__main__":
    main(sys.argv[1])
