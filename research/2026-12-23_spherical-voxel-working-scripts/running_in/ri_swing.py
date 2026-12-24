"""Q639: how fast must a net drift in at a black hole's edge for a wave not to come back?

Close to the edge the voxels' clock rate rises in step with y, the distance in spacings from the
place where it is nought, and all voxels drift inward together. A wave of one fixed rate is
F(y) exp(-i mu t), t in units of the edge's own time, with D = -i mu - y_e d/dy the change that a
drifting voxel sees. With a(y) the clock rate at a voxel and b(y) that of the bond above it,

    D P(y) = b(y) R(y) - b(y-1) R(y-1),      D R(y) = a(y+1) P(y+1) - a(y) P(y),

where P is the voxel's rate of change over its clock rate and R(y) = F(y+1) - F(y).
Nothing is stepped in time: both are solved at once on a grid in y as one sparse linear system.
The wave that comes in is given in closed form, (y + y_e)^(-i mu); what is solved for is the rest,
which leaves through an even, matched loss far out.

Three rules for the last voxel:
  stopped  the clock rate is never under nought: voxels past the end stand still, a bond ends when its middle gets there
  gone     a voxel leaves with its bond when its clock stops
  signed   the slope goes on for ever to the other side (no hole at all; there the answer is known in closed form)
Usage: python ri_swing.py   (about half a minute on four cores; needs numpy, scipy)
"""
import json
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

from ri_common import C_FULL, D, HERE, c, val

UP = np.array([-3, -10, 18, -6, 1]) / 12.0                           # d/dy from points -1..3, fourth order, leaning upstream
END = np.array([-25, 48, -36, 16, -3]) / 12.0                        # the same at the last point, from points 0..4


def step(x, x0, x1):
    """A smooth step from 0 at x0 to 1 at x1, and its slope."""
    u = np.clip((x - x0) / (x1 - x0), 0, 1)
    return u**5 * (126 - 420 * u + 540 * u**2 - 315 * u**3 + 70 * u**4), 630 * u**4 * (1 - u) ** 4 / (x1 - x0)


def solve(mu, ye, rule="stopped", per=32, near=None, loss=16.0):
    """The fields P and R of the whole wave on the grid y; per = grid points in one spacing."""
    near = near or max(60, 7 * mu)
    far = 2.6 * near
    lo = {"stopped": -0.5, "gone": 0.0, "signed": -far}[rule]
    n = int(round((far - lo) * per))
    y = lo + (np.arange(n) + 0.5) / per
    if rule == "stopped":
        a, b = (lambda x: np.maximum(x, 0)), (lambda x: np.maximum(x + 0.5, 0))
    elif rule == "gone":
        a, b = (lambda x: np.maximum(x, 0)), (lambda x: np.where(x > 0, x + 0.5, 0))
    else:
        a, b = (lambda x: x), (lambda x: x + 0.5)
    rim = lambda x: np.clip((np.abs(x) - near) / (far - near), 0, 1) ** 3
    grid = np.linspace(near, far, 4001)
    g0 = loss / np.trapezoid(rim(grid) / grid, grid)
    # d/dy on the grid
    rows, cols, vals = [np.zeros(5, int)], [np.arange(5)], [END * per]
    j = np.arange(1, n)
    for off, w in zip(range(-1, 4), UP):
        ok = j + off < n
        rows.append(j[ok]); cols.append(j[ok] + off); vals.append(np.full(ok.sum(), w * per))
    dy = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    one = sp.identity(n, format="csr")
    up = sp.diags([np.ones(n - per)], [per], shape=(n, n), format="csr")       # the value one spacing further out
    dn = sp.diags([np.ones(n - per)], [-per], shape=(n, n), format="csr")
    dP = -1j * mu * one - ye * dy + sp.diags(g0 * rim(y))
    dR = -1j * mu * one - ye * dy + sp.diags(g0 * rim(y + 0.5))
    A = sp.bmat([[dP, -sp.diags(b(y)) + dn @ sp.diags(b(y))],
                 [sp.diags(a(y)) - up @ sp.diags(a(y)), dR]], format="csc")

    # the wave that comes in, switched on smoothly where the net can carry it: F, P = D F / a, and D P by differences
    y0, y1 = max(1.0, 0.5 * mu), max(7.0, 1.5 * mu)

    def Fi(x):
        w = step(x, y0, y1)[0]
        return w * np.exp(-1j * mu * np.log(np.where(w > 0, x + ye, 1.0)))

    def Pi(x):
        w, dw = step(x, y0, y1)
        z = np.where(w + dw > 0, x + ye, 1.0)
        return np.where(w + dw > 0, (-1j * mu * w * (1 - ye / z) - ye * dw) * np.exp(-1j * mu * np.log(z)) / np.where(x > 0.5, x, 1.0), 0)
    h = 1e-3
    DPi = -1j * mu * Pi(y) - ye * (Pi(y - 2 * h) - 8 * Pi(y - h) + 8 * Pi(y + h) - Pi(y + 2 * h)) / (12 * h)
    Ri = lambda x: Fi(x + 1) - Fi(x)
    below = np.where(y - 1 > lo, b(y - 1) * Ri(y - 1), 0)
    src = np.concatenate([b(y) * Ri(y) - below - DPi, np.zeros(n)])           # the second line is met exactly
    sol = sl.spsolve(A, src)
    return y, sol[:n] + Pi(y), sol[n:] + Ri(y), dict(near=near, per=per, lo=lo)


def height(mu, ye, y, P, R, info, base=6.0):
    """F itself: from D F = a P in one spacing at y = base, then inward by F(y) = F(y+1) - R(y)."""
    per = info["per"]
    j0 = int(np.argmin(np.abs(y - base)))
    A = np.zeros((per, per), complex)
    rhs = y[j0:j0 + per] * P[j0:j0 + per]
    for i in range(per):
        A[i, i] += -1j * mu
        for off, w in zip(range(-1, 4), UP):
            q = i + off
            if q >= per:
                A[i, q - per] += -ye * w * per; rhs[i] += ye * w * per * R[j0 + q - per]
            elif q < 0:
                A[i, q + per] += -ye * w * per; rhs[i] -= ye * w * per * R[j0 + q]
            else:
                A[i, q] += -ye * w * per
    F = np.zeros(len(y), complex)
    F[j0:j0 + per] = np.linalg.solve(A, rhs)
    for i in range(j0 - 1, -1, -1):
        F[i] = F[i + per] - R[i]
    return F, j0 + per


def local(nu, ye, y, way):
    """Wave number, felt rate and speed of the lattice wave of far rate nu at y > 0; way = +1 out, -1 in."""
    k = way * nu / (y - way * ye)
    for _ in range(50):
        k = k - (way * 2 * y * np.sin(k / 2) - nu - ye * k) / (way * y * np.cos(k / 2) - ye)
    return k, nu + ye * k, way * y * np.cos(k / 2) - ye


def sort_out(mu, ye, y, P, R, info, turns, span=6, at=None):
    """Splits the field near y = at into waves of far rates mu + 2 pi m y_e, out and in. Gives the power each carries."""
    at = at or 0.8 * info["near"]
    sel = np.where((y > at - span / 2) & (y <= at + span / 2))[0]
    yy = y[sel]
    fine = np.linspace(yy[0], yy[-1] + 1, 4000)
    cols, tags = [], []
    for m in range(-turns, turns + 1):
        nu = mu + 2 * math.pi * m * ye
        for way in (1, -1):
            k, om, vg = local(nu, ye, fine, way)
            phase = np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2 * np.diff(fine))])
            # P is taken with unit far power: power = |nu| x count, count = 2 y |P|^2 / |felt rate| x speed
            size = np.sqrt(np.abs(om) / (2 * fine * np.abs(vg)) / max(abs(nu), 1e-12))
            f_over_p = 1j * fine / np.where(np.abs(om) > 1e-14, om, 1e-14)
            wP = np.exp(1j * phase) * size
            wF = f_over_p * wP
            at_y = lambda w, x: np.interp(x, fine, w.real) + 1j * np.interp(x, fine, w.imag)
            turn = np.exp(2j * math.pi * m * yy)
            cols.append(np.concatenate([turn * at_y(wP, yy), turn * (at_y(wF, yy + 1) - at_y(wF, yy))]))
            tags.append((m, way, nu))
    A = np.array(cols).T
    rhs = np.concatenate([P[sel], R[sel]])
    x, *_ = np.linalg.lstsq(A, rhs, rcond=None)
    miss = np.linalg.norm(A @ x - rhs) / np.linalg.norm(rhs)
    return {(m, way): (nu, abs(v) ** 2) for (m, way, nu), v in zip(tags, x)}, miss


def returned(mu, ye, rule="stopped", per=32, turns=None, **kw):
    """Share of the power that comes back, by far rate, and two checks: what the sorting misses, and the count that is kept."""
    y, P, R, info = solve(mu, ye, rule, per, **kw)
    turns = turns if turns is not None else int(min(per // 3, max(3, math.ceil(3 / max(ye, 0.05)))))
    parts, miss = sort_out(mu, ye, y, P, R, info, turns)
    came = parts[(0, -1)][1]
    out = {m: (nu, p / came) for (m, way), (nu, p) in parts.items() if way == 1}
    res = dict(power=sum(p for _, p in out.values()), by_rate=out, miss=miss, came_over_expected=came / (2 * mu * mu))
    if rule != "signed":
        F, _ = height(mu, ye, y, P, R, info, base=max(6.0, mu))
        inn = ye * (1j * (np.conj(F[0]) * P[0] - F[0] * np.conj(P[0]))).real / (2 * mu)
        back = sum(p * mu / nu for nu, p in out.values() if abs(nu) > 1e-9)   # counted in quanta, those of rates under nought against
        res.update(count_back=back, count_gone_in=inn, count_in_all=back + inn)
    return res


def closed(mu, ye):
    """The power that comes back when the slope goes on for ever: one wave, of rate mu - 2 pi y_e. Exact on such a net."""
    nu = mu - 2 * math.pi * ye
    into = 1 - math.exp(-2 * math.pi * mu)
    if abs(nu) < 1e-12:
        return 1 / (2 * math.pi * mu) / into
    if nu < 0:
        return -nu / mu * math.exp(2 * math.pi * nu) / (1 - math.exp(2 * math.pi * nu)) / into
    return nu / mu / (1 - math.exp(-2 * math.pi * nu)) / into


def least_drift(mu, limit, rule="stopped", **kw):
    """The y_e past which less than the limit comes back, by halving."""
    lo, hi = 0.5 * mu / (2 * math.pi), mu / (2 * math.pi) + 1.0
    for _ in range(14):
        mid = (lo + hi) / 2
        if returned(mu, mid, rule, **kw)["power"] > limit:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


LIMIT = val("return_limit") ** 2
SPEEDS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.96, 0.99, 1.01, 1.04, 1.1, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0, 5.0)  # voxels a swing; at 1 the wave that comes back has rate nought


def piece(job):
    kind, *q = job
    if kind == "closed":
        mu, ye = q
        r = returned(mu, ye, rule="signed")
        return dict(mu=mu, ye=ye, net=r["by_rate"][-1][1], closed=closed(mu, ye), other_rates=r["power"] - r["by_rate"][-1][1])
    if kind == "table":
        mu, v = q
        ye = v * mu / (2 * math.pi)
        r = returned(mu, ye, per=64 if mu < 1 else 32)
        rate = max(r["by_rate"].items(), key=lambda t: t[1][1])
        return dict(mu=mu, voxels_a_swing=v, ye=ye, power=r["power"], closed=closed(mu, ye), main_rate_over_own=rate[1][0] / mu,
                    main_share_of_it=rate[1][1] / r["power"], miss=r["miss"], count=r["count_in_all"])
    if kind == "least":
        mu, rule = q
        ye = least_drift(mu, LIMIT, rule)
        past = [returned(mu, ye * k, rule)["power"] for k in (1.05, 1.2, 1.5, 2, 3, 5)]
        return dict(mu=mu, rule=rule, ye=ye, voxels_a_swing=2 * math.pi * ye / mu, power_past_it=past)
    mu, ye = q
    return dict(mu=mu, ye=ye, power=returned(mu, ye)["power"], finer=returned(mu, ye, per=64)["power"], further_out=returned(mu, ye, near=1.5 * max(60, 7 * mu))["power"])


def main():
    from multiprocessing import Pool
    jobs = [("least", mu, "stopped") for mu in (30.0, 10.0, 3.0, 1.0, 0.632, 0.3)] + [("least", mu, "gone") for mu in (30.0, 3.0, 0.632)]
    jobs += [("finer", mu, ye) for mu, ye in ((30.0, 4.7), (30.0, 4.8), (0.632, 0.09), (0.632, 0.25))]
    jobs += [("closed", mu, ye) for mu, ye in ((30.0, 3.0), (30.0, 4.7), (30.0, 4.9), (3.0, 0.4), (0.632, 0.05), (0.632, 0.12))]
    jobs += [("table", mu, v) for mu in (30.0, 3.0, 0.632) for v in SPEEDS]
    with Pool(4) as pool:
        got = pool.map(piece, jobs, chunksize=1)
    out = {"limit_power": LIMIT}
    for name, kind in (("against_the_closed_answer", "closed"), ("table", "table"), ("least_drift", "least"), ("finer", "finer")):
        out[name] = [g for j, g in zip(jobs, got) if j[0] == kind]
    of = {(q["mu"], q["rule"]): q for q in out["least_drift"]}
    f, pev = val("pictures_hz"), val("light_PeV") * 1e15 * 1.602176634e-19 / 6.62607015e-34
    drift = {"pictures": f * D / c, "merger_250_hz": [of[(0.632, r)]["voxels_a_swing"] * 250 * D / c for r in ("stopped", "gone")], "light_2.48_PeV": pev * D / c, "light_2.48_PeV_hz": pev}
    out["least_drift_in_c"] = drift
    out["shortest_wave_at_full_drain_in_spacings"] = 1 / C_FULL
    fast, slow = of[(30.0, "stopped")], [of[(0.632, r)] for r in ("stopped", "gone")]
    stays = all(max(q["power_past_it"]) < LIMIT for q in out["least_drift"])
    ok = 4 <= fast["ye"] <= 6 and all(0.1 <= q["ye"] <= 2 for q in slow) and stays and 3e-25 <= drift["pictures"] <= 5e-25 and max(drift["merger_250_hz"]) < 1e-32 \
        and 5e-7 < drift["light_2.48_PeV"] < 2e-6 and 1 / C_FULL < 4
    out["Q639"] = dict(holds=bool(ok), text=f"measure 30: y_e {fast['ye']:.3f}, {fast['voxels_a_swing']:.3f} voxels a swing; measure 0.632: {slow[0]['ye']:.3f} or {slow[1]['ye']:.3f}, "
                       f"{slow[0]['voxels_a_swing']:.2f} or {slow[1]['voxels_a_swing']:.2f} a swing; pictures {drift['pictures']:.2e} c, a merger {drift['merger_250_hz'][0]:.1e} to {drift['merger_250_hz'][1]:.1e} c, "
                       f"2.48 PeV {drift['light_2.48_PeV']:.2e} c; full drain takes waves over {1/C_FULL:.2f} spacings")
    (HERE / "swing.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print("Q639", "HOLDS" if ok else "FAILS", out["Q639"]["text"])


if __name__ == "__main__":
    main()
