"""New corners, their ground and the signs of their seams (question 157j after its blind check): the simple numbers worked again.
Own script, beside kelvin_corner.py (the net of corners of Kelvin's foam, mine as well). Needs numpy.  python3 ground_numbers.py   (about a minute)
Unit: one pair on a seam, 1,769 J at a voxel distance of 3.5e-29 m. One kind of particle, step 0.75, price 3."""
import itertools, math, os, sys, time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kelvin_corner import corners, nb, prim, s0, sig, sx, sz

t0, PAIR, HBAR, EV = time.time(), 1769., 1.054571817e-34, 1.602176634e-19


def told(what, here, there=""):
    print(f"   {what}: {here}" + (f"   (thread: {there})" if there else ""), flush=True)


print("1. The swap at one corner, by turns alone (a third of a turn about each seam, in by one and out by another)")
qm = lambda a, b: np.array([a[0] * b[0] - a[1:] @ b[1:], *(a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:]))])
inv = lambda a: a * np.array([1, -1, -1, -1])
seam = [np.array([1, *v]) / 2 for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]        # a third of a turn, as a half unit counts it
assert all(np.allclose(np.linalg.norm(q), 1) for q in seam)
same = []
for order in itertools.permutations(range(4)):                                                     # a, b lit against c, d lit
    a, b, c, d = order
    one, two = qm(inv(seam[b]), seam[a]), qm(inv(seam[d]), seam[c])
    axis = lambda q: np.abs(q[1:]).round(9)
    same.append((abs(one[0]) < 1e-12, np.allclose(axis(one), axis(two)), np.allclose(abs(one @ two), 1)))
told("one pair of seams crossed turns the body by half a turn, the other pair about the same axis, the same place up to a full turn", f"{all(x[0] for x in same)}, {all(x[1] for x in same)}, {all(x[2] for x in same)} for all {len(same)} orders", "yes")
told("lit seams at a corner that has no end: with four seams, all changed over stays even; with three it turns odd", f"{sorted({(4 - k) % 2 for k in (0, 2, 4)})}, {sorted({(3 - k) % 2 for k in (0, 2)})}", "0 and 1")
told("so a new corner with its seams dark is an even mix of the two values (dark and all lit are two states, the swap trades them)", "1/2 and 1/2", "every other one")


def box(n):
    """Kelvin's foam, n^3 voxels, and a sign that turns over once on each way round the box."""
    cells = list(itertools.product(range(n), repeat=3))
    ix, out = {c: k for k, c in enumerate(cells)}, []
    for c in cells:
        for i in range(6):
            for j, d in nb[i]:
                t = np.array(c) + np.round(np.linalg.solve(prim.T, corners[i] + d - corners[j])).astype(int)
                a, b = 6 * ix[c] + i, 6 * ix[tuple(t % n)] + j
                if a < b:
                    out.append((a, b, d, (-1) ** int(((t < 0) | (t >= n)).sum())))
    assert len(out) == 12 * n ** 3
    return 6 * n ** 3, out


def level(N, seams, sign, other, r=.75, M=3.):
    """The flicker's level a net, against no flicker at all. other: +1 a positron steps as the electron does, -1 the other way."""
    H = np.zeros((4 * N, 4 * N), complex)
    H[np.arange(4 * N), np.arange(4 * N)] = M * np.tile([1, 1, -1, -1], N)
    step = np.kron(sz if other > 0 else s0, s0)
    for (a, b, d, w), s in zip(seams, sign):
        t = s * w * (-r * step + 1j * np.kron(sx, sig(d)))
        H[4 * b:4 * b + 4, 4 * a:4 * a + 4] += t
        H[4 * a:4 * a + 4, 4 * b:4 * b + 4] += t.conj().T
    return 2 * M * N - np.abs(np.linalg.eigvalsh(H)).sum() / 2


print("2. One seam of the wrong sign in Kelvin's foam")
rng = np.random.default_rng(3)
for n in (3, 4, 5):
    N, seams = box(n)
    right = np.ones(len(seams))
    wrong = right.copy()
    wrong[7] = -1
    a, b = level(N, seams, right, 1), level(N, seams, wrong, 1)
    told(f"{N} corners: flicker a corner, one wrong seam in pairs, J", f"{a / N:.4f}, {b - a:.4f}, {PAIR * (b - a):.0f}", "-1.3305, 0.398, 704")
    if n == 3:
        lots = [level(N, seams, rng.choice([-1, 1], len(seams)), 1) for _ in range(4)]
        gain = (np.mean(lots) - a) / N
        told("what the rings are worth a corner: right signs under signs by lot, pairs, J (two seams a corner, each lit half of the time, so that's the most a lit seam may cost)", f"{gain:.3f} +- {np.std(lots) / N / 2:.3f}, {PAIR * gain:.0f}", "0.080, 140")
        c, d = level(N, seams, right, -1), level(N, seams, wrong, -1)
        told("the same if a positron steps the other way: flicker a corner, one wrong seam in pairs", f"{c / N:.4f}, {d - c:+.4f}", "-1.1916, -0.060; by the check 0.04 above the lowest there")
print("3. How slow, how weak")
need = 98 * math.log(10) / math.pi
told("one wrong in 1e98 asks for tie times time, in hbar", f"{need:.1f}", "72")
told("tie for a corner that takes a second, eV; for the age of the universe, eV", f"{need * HBAR / EV:.1e}, {need * HBAR / EV / 4.35e17:.1e}", "5e-14, 1e-31")
m, d = 10200 / 2.99792458e8 ** 2, 3.5e-29
told("a loose voxel of 10,200 J, a full ball as wide as a voxel, pays for the odd full turn, J", f"{3 / 8 * HBAR ** 2 / (.4 * m * (d / 2) ** 2):.0f}", "300")
print("4. Turned into joules")
for name, x, there in (("0.40 of a pair", .398, "704"), ("0.04", .041, "70"), ("0.080", .08, "140"), ("0.036, net of four ports", .036, "60"), ("0.02, the tie and the price of the run", .02, "35"), ("1.6 to 2.0", 1.6, "2,900"), ("", 2., "3,500")):
    told(name or "and", f"{PAIR * x:.0f} J", there)
sky = 3e-95
told("a wrong seam of 704 J against the sky's 3e-95 J a voxel: at most one voxel in", f"{704 / sky:.0e}", "1e97 for 0.40 of a pair")
print(f"   ({time.time() - t0:.0f} s)")
