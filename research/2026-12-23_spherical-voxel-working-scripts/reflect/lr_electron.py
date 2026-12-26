"""Q2516, Q2517 and Q2518. An electron and the rule: a trapped wave, a whole charge, and the tie between the two halves."""
from lr_foam_lib import *

G4 = 1 / (4 - 4 ** (1 / 3)); STAGES = (G4, G4, 1 - 4 * G4, G4, G4)


def trap(trim=True, inner=20, wall=5, s0=5., rate=.1, T=3000., dt=.1):
    """Two mirrors of high ohms round 20 even cells, even lines outside. The rule works on the 30 cells between the outside lines."""
    side = int(T) + 100; n = 2 * side + inner + 2 * wall; a, b = side, n - side; s = np.zeros(n); s[a:a + wall] = s0; s[b - wall:b] = s0; x = np.arange(inner)
    p = np.zeros(n); f = np.zeros(n); p[a + wall:b - wall] = np.cos(np.pi * (x + .5) / inner); w = math.pi / inner
    share = {"mirror, share sent back at the trap's rate": abs(scatter(np.exp(-s[a:a + wall]), np.exp(s[a:a + wall]), w)[2]) ** 2}

    def parts():
        e = .5 * p * p * np.exp(s); d = np.diff(f); e[:-1] += .5 * d * d * np.exp(-s[:-1]); return e
    e0 = parts().sum(); work = 0.; track = []; steps = int(T / dt)
    for t in range(steps):
        if trim:                                                                                  # half a tick of the rule, wave held; its work is the change of the energy
            for half in (0,):
                e1 = parts()[a:b].sum(); y = np.concatenate([[0.], s[a:b], [0.]]); g = np.tanh(np.diff(y) / 2); g = g * (1 - g * g); s[a:b] += rate * dt * (g[1:] - g[:-1]); work += parts()[a:b].sum() - e1
        ep, em = np.exp(s), np.exp(-s[:-1])
        for c in STAGES:
            h = c * dt; q = np.diff(f) * em; p[:-1] += h / 2 * q; p[1:] -= h / 2 * q; f += h * p * ep; q = np.diff(f) * em; p[:-1] += h / 2 * q; p[1:] -= h / 2 * q
        if t % (steps // 30) == 0: track.append([round(t * dt, 1), parts()[a:b].sum() / e0, np.abs(s[a:b]).max()])
    e = parts(); share.update({"still between the outside lines, share": e[a:b].sum() / e0, "gone out as waves": (e[:a].sum() + e[b:].sum()) / e0, "work done by the trimmer on the wave": work / e0, "gap": (e.sum() - e0 - work) / e0, "largest ohms error left": np.abs(s[a:b]).max(), "time, share inside, largest ohms error": track})
    return share


def whole_charge(T=60., dt=.05, seed=5):
    f = Foam(2, 2, 2); D = np.real(f.turn()); div = np.zeros((f.nv, f.nw)); i = np.arange(f.nw); np.add.at(div, (f.wall_ends[:, 0], i), 1.); np.add.at(div, (f.wall_ends[:, 1], i), -1.); n = np.zeros(f.nv); n[0], n[9] = 1., -1.
    rng = np.random.default_rng(seed); q = np.linalg.pinv(div) @ n; still = .5 * q @ q; q = q + .3 * D.T @ rng.normal(size=f.ns); f0 = np.zeros(f.nw); a = f0.copy()                       # lines on the walls; angles
    amp, ph, om = .4 * rng.random(f.nw + f.ns), 2 * np.pi * rng.random(f.nw + f.ns), .1 + .4 * rng.random(f.nw + f.ns); val = lambda t: amp * (1 - math.exp(-t / 10)) * np.sin(om * t + ph)
    E = lambda v: .5 * np.sum(q * q * np.exp(-v[:f.nw])) + .5 * np.sum((D @ a) ** 2 * np.exp(-v[f.nw:])); v = val(0.); e0 = E(v); work = 0.; worst = np.abs(div @ q - n).max()
    for t in range(int(T / dt)):
        for c in STAGES:
            h = c * dt; q -= h / 2 * D.T @ ((D @ a) * np.exp(-v[f.nw:])); a += h * q * np.exp(-v[:f.nw]); q -= h / 2 * D.T @ ((D @ a) * np.exp(-v[f.nw:]))
        e1 = E(v); v = val((t + 1) * dt); work += E(v) - e1; worst = max(worst, np.abs(div @ q - n).max())
    return {"largest departure of any voxel's count from +1, -1 or 0": worst, "field energy of the pair at rest, even foam, e^2/C": still, "energy at the start and end": [e0, E(v)], "trimmer's work": work, "gap over the start": (E(v) - e0 - work) / e0, "largest shift of a wall or seam (ln)": float(np.abs(v).max())}


def tie(m=.05, N=400):
    x = np.arange(N); C, L = np.exp(-2 * m * (x - N / 2)), np.exp(2 * m * (x + .5 - N / 2)); t1, t2 = 1 / np.sqrt(C * L), 1 / np.sqrt(L[:-1] * C[1:]); k = np.linspace(0, np.pi, 5); w = lambda q: np.abs(t1.mean() - t2.mean() * np.exp(1j * q)); law = 2 * math.sinh(m / 2)
    out = {"steps along the line are alike, spread": [float(np.ptp(t1)), float(np.ptp(t2))], "lowest rate, found and 2 sinh(m/2), difference": [w(0.), law, w(0.) - law], "rate squared less rest squared less (2 sin k/2)^2, largest": float(np.abs(w(k) ** 2 - law ** 2 - 4 * np.sin(k / 2) ** 2).max())}
    # a packet at rest, with the tie and without it
    n = 2400; y = np.arange(n) - n / 2

    def run(m, T=600., dt=.1):
        a, b = math.exp(-m / 2), math.exp(m / 2); u = np.exp(-y ** 2 / (2 * 60. ** 2)); v = np.zeros(n); e0 = (u * u + v * v).sum()                                                     # u on walls, v on seams: u' = a v- .. of the hopping picture
        for _ in range(int(T / dt)):
            for c in STAGES:
                h = c * dt; v += h / 2 * (a * u - b * np.roll(u, -1)); u -= h * (a * v - b * np.roll(v, 1)); v += h / 2 * (a * u - b * np.roll(u, -1))
        r = u * u + v * v; return {"energy kept": r.sum() / e0, "mean distance from the start, cells": float((abs(y) * r).sum() / r.sum()), "share within 150 cells of the start": float(r[abs(y) < 150].sum() / r.sum())}
    out["packet at rest, 60 cells wide, after 600: with the tie m = 0.05"] = run(m); out["the same with the tie trimmed away"] = run(0.)
    rng = np.random.default_rng(9); rows = []
    for size in (.01, .1, .5):                                                                    # the same table of levels as light's hum and as a filled sea
        M = 80; lc, ll = size * rng.normal(size=M), size * rng.normal(size=M); lc -= lc.mean(); ll -= ll.mean(); H = lambda c, l: np.block([[np.zeros((M, M)), table(c, l).T], [table(c, l), np.zeros((M, M))]]); z = np.zeros(M)
        sea = lambda c, l: np.minimum(np.linalg.eigvalsh(H(c, l)), 0).sum(); dh, ds = hum(lc, ll) - hum(z, z), sea(lc, ll) - sea(z, z); rows.append([size, dh, ds, ds / dh])
    out["unevenness, light's hum pays, a filled sea gains, ratio"] = rows
    return out


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        a, b, c, d = ex.submit(trap), ex.submit(trap, False), ex.submit(whole_charge), ex.submit(tie); save("electron", {"Q2516": {"trimmed": a.result(), "left alone": b.result()}, "Q2517": c.result(), "Q2518": d.result()})
