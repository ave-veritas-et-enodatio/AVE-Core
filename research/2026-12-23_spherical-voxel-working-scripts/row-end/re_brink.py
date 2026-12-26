"""Added after the fixed lines. Rows without exclusion, walls that treat their two sides alike, so that every wall points one way or the other and
each step counts a quarter turn: at which price does the vacuum break up into pairs at the latest, whatever the pattern over a box of 16 voxels,
and what gets light there? Usage: python3 re_brink.py <kelvin|seed> <alike|area> [climbs]
A climb: start from a pattern (all walls to one side, or by chance), take the wave at which it breaks up first out of 24, turn single walls round
as long as the price goes up, follow the wave, and so on. A thousandth of a step above the price that a climb ends at: how far an electron's second
state lies above its first. Then, for the highest price found, the levels at that wave and all other waves at which a level comes low."""
import sys
import time

import numpy as np
from scipy.optimize import minimize

import re_common as re
import re_rule as rr
import te_common as te


def main(which, strengths, climbs=40):
    clock = time.time()
    f = te.Foam(*te.kelvin(2)) if which == "kelvin" else re.foam(which)
    ends = rr.Ends(f, strengths == "area")
    light = rr.light_price(ends)
    rng = np.random.default_rng([91, 0 if which == "kelvin" else int(which) + 1, strengths == "area"])
    phase = lambda k: np.exp(-1j * f.way @ k)
    breaks = lambda s, k: -float(np.linalg.eigvalsh(ends.nones(0., s, phase(k)))[0])
    some_wave = lambda n: rng.uniform(-np.pi / f.side, np.pi / f.side, (n, 3))
    ends_of = np.repeat([1., -1.], 2 * f.n)                                            # electrons, and missing positrons

    def levels(s, price, q):
        low = np.linalg.cholesky(ends.nones(price, s, phase(q)))
        w = np.linalg.eigvalsh(low.conj().T @ (ends_of[:, None] * low))
        return np.sort(w[w > 0]), np.sort(-w[w < 0])

    found, second, best = [], [], (0., None, None)
    for c in range(climbs):
        s = rng.choice((-1., 1.), f.nw) if c % 2 else np.sign(f.way @ re.straight(rng.normal(size=3)))
        waves = some_wave(24)
        k = waves[int(np.argmax([breaks(s, k) for k in waves]))]
        now = breaks(s, k)
        for _ in range(12):
            before = now
            for a in rng.permutation(f.nw):
                s[a] *= -1
                new = breaks(s, k)
                if new > now + 1e-9:
                    now = new
                else:
                    s[a] *= -1
            r = minimize(lambda q: -breaks(s, q), k, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-10, maxiter=300))
            if -r.fun > now:
                now, k = -r.fun, r.x
            if now - before < 1e-6:
                break
        found.append(now)
        second.append(float(levels(s, now + 1e-3, k)[0][1]))
        if now > best[0]:
            best = (now, s.copy(), k.copy())
    price, s, k = best
    electrons, positrons = levels(s, price + 1e-3, k)
    null = np.linalg.eigh(ends.nones(price, s, phase(k)))[1][:, 0]
    lowest = lambda q: min(x[0] for x in levels(s, price + 1e-3, q))
    dips = []
    for q in some_wave(16):
        r = minimize(lowest, q, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-6, maxiter=200))
        q = np.mod(r.x * f.side / (2 * np.pi) + .5, 1.) - .5                             # the same wave, inside the box's zone
        if not any(np.abs(np.mod(q - p + .5, 1.) - .5).max() < .02 for p, _ in dips):
            dips.append((q, float(r.fun)))
    dips.sort(key=lambda d: d[1])
    a = 1. / f.side
    speeds = [float(np.sqrt(max(lowest(k + a * .2 * u) ** 2 - lowest(k) ** 2, 0.)) / (a * .2)) for u in np.eye(3)]
    out = dict(foam=which, strengths=strengths, voxels=f.n, light_price_with_exclusion=light, breaks_up_at=found, second_state_at=second, under_the_light_price=light - price,
               wave=k * f.side / np.pi, electrons=electrons[:4], positrons=positrons[:4], share_of_missing_opposite_ends=float((np.abs(null[2 * f.n:]) ** 2).sum()),
               rest_at=[(d, levels(s, price + d, k)[0][0]) for d in (1e-4, 1e-3, 1e-2, 1e-1)], speeds=speeds, low_waves=[dict(wave=2 * q, level=v) for q, v in dips if v < 1.])
    print(which, strengths, "| light with exclusion at %.3f, without it the vacuum breaks up at %.3f at most (found %d of %d times), %.3f lower" % (
        light, price, int((np.array(found) > price - 1e-3).sum()), climbs, light - price), "| there, 0.001 above: electrons at", np.round(electrons[:3], 3), "positrons at", np.round(positrons[:3], 3),
        "| second state of all %d, lowest and median: %.3f %.3f" % (climbs, min(second), np.median(second)), "| waves with a level under 1:", [(np.round(2 * q, 2).tolist(), round(v, 3)) for q, v in dips if v < 1.], "| speeds", np.round(speeds, 2), "%.0f s" % (time.time() - clock), flush=True)
    re.save("brink_%s_%s.json" % (which, strengths), out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], *(int(a) for a in sys.argv[3:4]))
