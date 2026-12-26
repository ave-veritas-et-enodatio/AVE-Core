"""Does a positron match the electron, and which way does the wall's arrow have to point for it (Q2087 to Q2089)?

Usage: re_match.py <ring|count|over>
  ring   pairs made at one wall of a ring of three voxels round a seam. The ring is closed through the third voxel, by the electron's step or
         by the positron's. How much of the ring's lowest state is in what each way leaves behind, with its sign (Q2087)
  count  levels at rest on ten foams if the wall's arrow is the same for electron and positron (Q2088)
  over   rows with and without a third voxel at a seam with two equal sides, turned over by half a turn about the line through it (Q2089)
Arrows: a wall that makes a pair hands its two voxels arrows that point away from each other. A step hands the new voxel an arrow straight
across: into it for both ends (same for both), or into it for the electron and out of it for the positron (turned round with the charge).
"""
import sys

import numpy as np
import scipy.linalg as sla

import re_common as re
import re_light as rl
import re_seam as rs
from re_common import L, SIGMA

ARROW = rs.NOWHERE                                      # one unit along x, y and z in the basis of L


def ring():
    out = []
    for number in range(100):
        f = re.foam(number % 10)
        rng = np.random.default_rng(9000 + number)
        c, trio = int(rng.integers(f.nc)), rng.permutation(4)[:3]
        pv, pw, px = f.around[c, trio]
        vw, vx, xw = pw - pv, px - pv, pw - px
        one = np.eye(3)
        row = dict(seam=number, angle_at_v=float(np.degrees(np.arccos(re.straight(vw) @ re.straight(vx)))),
                   angle_at_w=float(np.degrees(np.arccos(re.straight(vw) @ re.straight(xw)))))
        for name, power in (("alike", 0.), ("stronger the shorter", 2.)):
            H = np.zeros((27, 27), complex)             # order v, x, w
            size = [np.linalg.norm(a) ** -power for a in (vx, xw, vw)]
            H += size[0] * np.kron(rs.coupling(re.straight(vx), True), one) + size[1] * np.kron(one, rs.coupling(re.straight(xw), True))
            T = 2 * np.outer(re.straight(vw), re.straight(vw)) - one
            H += size[2] * sum(T[a, b] * np.kron(np.kron(L[a], one), L[b]) for a in range(3) for b in range(3))
            e, u = np.linalg.eigh(H)
            state = lambda x: np.kron(np.kron(-re.straight(vw) @ ARROW, x @ ARROW), re.straight(vw) @ ARROW)
            electron = np.vdot(u[:, 0], state(re.straight(vx)))
            positron = np.vdot(u[:, 0], state(-re.straight(xw)))        # into x, from w
            ratio = positron / electron
            row[name] = dict(electron=float(abs(electron)), positron=float(abs(positron)), same_arrow=float(ratio.real), turned_round=float(-ratio.real),
                             not_real=float(abs(ratio.imag)), gap=float(e[1] - e[0]), by_hand=float(-np.cos(np.radians(row["angle_at_v"])) / np.cos(np.radians(row["angle_at_w"]))))
        out.append(row)
    ok = [o for o in out if max(o["angle_at_v"], o["angle_at_w"]) < 80]
    print("seams", len(out), "with both angles under 80 degrees", len(ok))
    for name in ("alike", "stronger the shorter"):
        r = np.array([o[name]["same_arrow"] for o in ok])
        h = np.array([o[name]["by_hand"] for o in ok])
        print(name, "same arrow: positron's way over electron's way, least %.3f most %.3f; opposite signs at %d of %d" % (r.min(), r.max(), (r < 0).sum(), len(r)),
              "| over the value by hand: %.3f to %.3f" % ((r / h).min(), (r / h).max()), "| gap at least %.3f" % min(o[name]["gap"] for o in out),
              "| not real at most %.1e" % max(o[name]["not_real"] for o in ok))
    bad = [(o["seam"], round(o["angle_at_v"], 1), round(o["angle_at_w"], 1), round(o["alike"]["same_arrow"], 3)) for o in out if o["alike"]["same_arrow"] > 0]
    print("seams at which the two ways have one sign with the same arrow:", bad)
    re.save("match_ring.json", out)


def count():
    out = []
    for which in ["kelvin"] + list(range(10)):
        f = re.foam(which)
        for by_area in (False, True):
            step, pair = rl.parts(rl.tables(f, by_area), "step plain, pair half-turned", 1.)
            n = len(step)
            top = np.linalg.eigvalsh(step)[-1]
            one = np.eye(n)
            u = np.kron(np.eye(2), np.kron(np.ones((n // 2, 1)) / np.sqrt(n // 2), np.eye(2)))
            row = dict(foam=which, by_area=by_area)
            for name, opposite in (("turned round with the charge", 1.), ("same for both", -1.)):
                table = lambda E: np.block([[E * one - step, pair], [pair.conj().T, -(E * one - opposite * step)]])
                grid = np.linspace(top - 1, top + 1, 2001)
                low = [np.sort(np.abs(np.linalg.eigvalsh(table(E))))[0] for E in grid[::20]]
                around = grid[::20][int(np.argmin(low))]
                fine = np.linspace(around - .02, around + .02, 41)
                E = fine[int(np.argmin([np.sort(np.abs(np.linalg.eigvalsh(table(E))))[0] for E in fine]))]
                e, v = np.linalg.eigh(table(E))
                order = np.argsort(np.abs(e))
                e, v = np.abs(e[order]), v[:, order]
                share = (np.abs(u.conj().T @ v) ** 2).sum(0)
                rest = e[share > 0.5]
                row[name] = dict(price=float(E), levels=e[:8], in_step_share=share[:8], under_0p05=int((e < 0.05).sum()), at_rest=rest[:8])
            out.append(row)
            print(which, "by area" if by_area else "alike", {k: (round(v["price"], 2), v["under_0p05"], np.round(v["at_rest"], 3).tolist()) for k, v in row.items() if isinstance(v, dict)}, flush=True)
    re.save("match_count.json", out)


def over():
    turn = np.diag([-1., 1., -1.])                      # half a turn about y, the line through x
    U3, U2 = sla.expm(-1j * np.pi * L[1]), sla.expm(-1j * np.pi * SIGMA[1] / 2)
    out = []
    for shape in range(10):
        rng = np.random.default_rng(400 + shape)
        half = np.radians(rng.uniform(25, 45))          # half the angle at x
        v, w, x = np.array([-np.sin(half), 0, 0]), np.array([np.sin(half), 0, 0]), np.array([0, np.cos(half), 0])
        arm = [re.straight(rng.normal(size=3)) for _ in range(2)]                       # from v outward
        before, after = [-a for a in arm[::-1]], [turn @ a for a in arm]
        for rolls in (True, False):
            for even in (1., 0.9):
                signs = []
                for middle in ([re.straight(w - v)], [x - v, w - x]):
                    state, gap = rs.lowest(before + [re.straight(m) for m in middle] + after, rolls, even)
                    voxels = state.ndim - 2
                    turned = state
                    for axis in range(state.ndim):
                        turned = np.moveaxis(np.tensordot(U2 if axis in (0, voxels + 1) else U3, turned, (1, axis)), 0, axis)
                    turned = turned.transpose(range(state.ndim)[::-1])
                    signs.append(float(np.vdot(state, turned).real))
                out.append(dict(shape=shape, rolls=rolls, evenness=even, without=signs[0], with_third=signs[1], gap=gap))
    p = np.array([o["without"] * o["with_third"] for o in out])
    print("cases", len(out), "product of the two signs from %.6f to %.6f" % (p.min(), p.max()))
    print("sign of the row without the third voxel:", {(r, e): sorted({round(o["without"], 6) for o in out if o["rolls"] == r and o["evenness"] == e}) for r in (True, False) for e in (1., .9)})
    re.save("match_over.json", out)


if __name__ == "__main__":
    {"ring": ring, "count": count, "over": over}[sys.argv[1]]()
