"""Half a unit of turning made of one thing that the four voxels round a corner share (leads at the end of section 9CY, question 157i; no line was fixed for them).

Usage: co_gear.py share               one thing that hops between the four voxels, with the same phase round each of the four seams. Four like seams add up to whole
                                      cycles, so that is 0, 90, 180 or 270 degrees. An electron that passes along a seam hands it on by one voxel round that seam
       co_gear.py table               four amounts, one for each voxel. An electron that runs by along the rim of a wall gears them: a quarter turn between the two
                                      voxels on the two sides of that wall, a quarter turn between the other two. The three ways to pair four voxels, both hands,
                                      and plain walls that only let the two voxels trade what they hold
       co_gear.py level price ...     the smallest whole foam with such four amounts at each corner in place of half a unit, a corner has room for one end only:
                                      the lowest level of the vacuum and with two electrons more, beside those of ends that exclude (co_loose.py alike ... room)
"""
import itertools
import sys

import numpy as np

from co_angle import Turning
from co_common import load, save
from co_loose import NETS, classes, even
from co_settle import FOUR


def gear(a, b, c, d):
    """What voxel a holds goes to b and what b holds to a with a minus, and the same from c to d."""
    m = np.zeros((4, 4))
    m[b, a], m[a, b], m[d, c], m[c, d] = 1, -1, 1, -1
    return m


ONE_HAND = np.array([gear(0, 1, 2, 3), gear(0, 2, 3, 1), gear(0, 3, 1, 2)])
OTHER = np.array([gear(0, 1, 3, 2), gear(0, 2, 1, 3), gear(0, 3, 2, 1)])


def click(tip, x, hand=ONE_HAND):
    """A crossing of a seam: half way between two passes the four amounts are mixed evenly, if x is a third of a turn."""
    return np.cos(x / 2) * np.eye(4) + np.sin(x / 2) * np.tensordot(tip, hand, 1)


def share():
    seams = np.array(FOUR, float)                       # voxel k lies opposite to seam k, the other three stand round that seam
    voxels = -seams

    def round_seam(k):
        """The three voxels round seam k, in the order of a right-hand screw as seen from the corner along the seam."""
        a, b, c = (v for v in range(4) if v != k)
        return (a, b, c) if np.dot(np.cross(voxels[b] - voxels[a], voxels[c] - voxels[a]), seams[k]) > 0 else (a, c, b)
    for part in range(4):
        # the phases of the six hops: whole quarters, all four seams alike
        for x in itertools.product(range(4), repeat=6):
            q = np.zeros((4, 4), int)
            for (a, b), y in zip(itertools.combinations(range(4), 2), x):
                q[b, a], q[a, b] = y, -y
            if all((q[b, a] + q[c, b] + q[a, c] - part) % 4 == 0 for a, b, c in map(round_seam, range(4))):
                break
        hops = -(1j ** q) * (1 - np.eye(4))
        level, state = np.linalg.eigh(hops)
        many = int(np.sum(level < level[0] + 1e-9))
        low, U = state[:, :many], []
        for k in range(4):
            on = np.eye(4)
            a, b, c = round_seam(k)
            on[:, [a, b, c]] = on[:, [b, c, a]]         # what voxel a holds goes to b, from b to c, from c to a
            fit = [m for m in (np.diag([1j ** y for y in z]) @ on for z in itertools.product(range(4), repeat=4)) if abs(m @ hops - hops @ m).max() < 1e-9]
            U.append(low.conj().T @ fit[0] @ low)       # nothing leaves the lowest states, since it goes with the hops
        assert all(np.allclose(u @ u.conj().T, np.eye(many)) for u in U)
        both = [U[j].conj().T @ U[k] @ U[i].conj().T @ U[j] @ U[k].conj().T @ U[i] for i, j, k in itertools.permutations(range(4), 3)]
        turn = sorted({round(float(np.degrees(np.ptp(np.unwrap(np.angle(np.linalg.eigvals(u)))))), 3) for u in U}) if many == 2 else "-"
        print(f"{90 * part} degrees round each seam: levels {np.round(level, 4) + 0.} hops, the lowest {many}-fold; one voxel on turns the lowest two by {turn} degrees;",
              f"two that trade by way of the corner, all {len(both)} ways: {min((m.trace() / many).real for m in both):.6f} to {max((m.trace() / many).real for m in both):.6f}")
        if part == 1:
            sieve(hops, low, [round_seam(k) for k in range(4)])


def sieve(hops, low, round_seams):
    """90 degrees: a mirror through a seam swaps two of the three voxels round it. Together with time run backward it leaves the hops as they are, and makes one voxel
    back of one voxel on. So if nothing but the hops has a hand, a passing electron can't tell on from back. Then all that it can do to the lowest two states is
    a + b (the seam's own axis), a and b real: it passes more easily when the thing points one way. What does a trade count then?"""
    same, back, lean = [], [], []
    for k, (a, b, c) in enumerate(round_seams):
        swap = np.eye(4)[:, [{a: b, b: a}.get(v, v) for v in range(4)]]
        fit = [m for m in (np.diag([1j ** y for y in z]) @ swap for z in itertools.product(range(4), repeat=4)) if abs(m @ hops.conj() - hops @ m).max() < 1e-9]
        on = np.eye(4)
        on[:, [a, b, c]] = on[:, [b, c, a]]
        turn = next(m for m in (np.diag([1j ** y for y in z]) @ on for z in itertools.product(range(4), repeat=4)) if abs(m @ hops - hops @ m).max() < 1e-9)
        m = fit[0] @ turn.conj() @ fit[0].conj().T @ turn                           # one on, and what the mirror makes of one on: a phase only, if that is one back
        same.append(bool(fit)), back.append(abs(m - m[0, 0] * np.eye(4)).max() < 1e-9)
        axis = low.conj().T @ np.diag(np.eye(4)[k]) @ low
        axis = axis - axis.trace() / 2 * np.eye(2)
        lean.append(axis / np.sqrt((axis @ axis).trace().real / 2))
    print("   a mirror and time run backward together leave these hops as they are:", all(same), "; one voxel on becomes one voxel back:", all(back))
    best = []
    for x in np.radians(np.arange(0, 181, 1)):
        T = [np.cos(x / 2) * np.eye(2) + np.sin(x / 2) * m for m in lean]
        best.append(np.mean([(T[j] @ T[k] @ T[i] @ T[j] @ T[k] @ T[i]).trace().real / 2 for i, j, k in itertools.permutations(range(4), 3)]))
    print(f"   so if nothing else has a hand, an electron only sifts, and two that trade by way of the corner count {min(best):.2f} at the lowest, never -1")


def table():
    for name, hand in (("one hand", ONE_HAND), ("the other", OTHER)):
        twice = all((m @ m == -np.eye(4)).all() for m in hand)
        order = all((m @ k == -k @ m).all() for m, k in itertools.combinations(hand, 2))
        U = [click(np.array(t), 2 * np.pi / 3, hand) for t in FOUR]
        both = [U[j].T @ U[k] @ U[i].T @ U[j] @ U[k].T @ U[i] for i, j, k in itertools.permutations(range(4), 3)]
        passes = {(i, j): U[j].T @ U[i] for i, j in itertools.permutations(range(4), 2)}
        geared = all(min(abs(m - s * k).max() for k in hand for s in (1, -1)) < 1e-12 for m in passes.values())
        print(f"{name}: the same pass twice is a minus: {twice}; two passes in the other order differ by a minus: {order}; in by one seam and out by another is one of the three: {geared};",
              f"two that trade by way of the corner, all {len(both)} ways: {min(m.trace() / 4 for m in both):.12f} to {max(m.trace() / 4 for m in both):.12f}")
    swap = [abs(m) for m in ONE_HAND]
    print("plain walls, two voxels only trade what they hold: order matters:", any(abs(m @ k - k @ m).max() > 0 for m, k in itertools.combinations(swap, 2)), "; twice is a minus:", any(m[0] @ m[:, 0] < 0 for m in swap))


class Geared(Turning):
    def go(self, psi, U):
        """As Turning.times, with four amounts at each corner in place of the two of half a unit."""
        out = self.still[:, 0].reshape(-1, *[1] * self.net.n) * psi
        for e, (a, b) in enumerate(self.net.seams):
            now = psi
            for c, (m, side) in ((a, (U[e][0], 0)), (b, (U[e][1], 1))):
                forth = (self.at[c] % 2 == side)[:, None, None]                          # turned one way round if the corner was even, back if it was odd
                now = np.moveaxis(np.einsum("rij,rj...->ri...", np.where(forth, m, m.T).astype(self.kind), np.moveaxis(now, 1 + c, 1)), 1, 1 + c)
            out += (self.over[e] @ now.reshape(len(psi), -1)).reshape(psi.shape)
        return out

    def low(self, U, most=400, close=2e-6):
        rng = np.random.default_rng(1571)
        shape = (len(self.states),) + (4,) * self.net.n
        v = (rng.normal(size=shape) + 1j * rng.normal(size=shape)).astype(self.kind)
        v /= np.linalg.norm(v)
        old, a, b, seen = np.zeros_like(v), [], [], []
        for k in range(most):
            u = self.go(v, U)
            a.append(float(np.vdot(v, u).real))
            u -= self.kind(a[-1]) * v
            if b:
                u -= self.kind(b[-1]) * old
            b.append(float(np.linalg.norm(u)))
            if k > 15 and k % 4 == 0:
                seen.append(float(np.linalg.eigvalsh(np.diag(a) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1))[0]) / self.net.n)
                if len(seen) > 3 and seen[-4] - seen[-1] < close:
                    return seen[-1]
            old, v = v, u / self.kind(b[-1])
        raise RuntimeError("no level found")


if __name__ == "__main__":
    if sys.argv[1] in ("share", "table"):
        dict(share=share, table=table)[sys.argv[1]]()
    else:
        net, rows = NETS["whole"](), []
        step, pair, _ = even(net, .75)
        U = [[click(np.array(t), 2 * np.pi / 3) for t in tips] for tips in net.tips]
        for x in sys.argv[2:]:
            known = load("loose_alike_room.json")[x]["1"]
            for more, k in ((0, 0), (2, 1)):
                t = Geared(net, 0, more=more)
                t.ready(classes(net)[1][0], step, pair, np.full(net.n, float(x)))
                rows.append(dict(price=float(x), more=more, level=t.low(U), exclude=known[k][0][0]))
                print(f"price {x}, {more} more: four amounts at each corner {rows[-1]['level']:.4f}, ends that exclude {rows[-1]['exclude']:.4f}", flush=True)
        save(f"gear_level_{'_'.join(sys.argv[2:])}.json", rows)
