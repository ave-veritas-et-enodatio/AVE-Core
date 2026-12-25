"""The valley the boundary sits in, what its ripples' half quanta take from it, and the swing of a neck. Lines Q537, Q538, Q540.

Lengths are in voxel radii in every output. The valley is in units of the stiffness for each voxel; half quanta are in Planck's
constant over 2 pi times the root of stiffness over mass per surface, over the square of the voxel radius, for each voxel.

Usage: tm_shake.py valley  <grid>
       tm_shake.py ripples <grid> <m> <share off level> <want> <held> [part of]
       tm_shake.py necks   <grid> <m> <want> <held> [part of]
4 <m>^3 is the number of phases, <want> the number of ripples asked for at each, and <held> is voxels, both or none. Each run writes
<arguments>.json in the current folder."""
import itertools, json, math, os, sys
import numpy as np
from scipy.linalg import eigvalsh
from scipy.sparse.linalg import LinearOperator, eigsh, splu
import scipy.sparse as sp
from tm_film import Ripples, Surface, balanced, carried, settle

HELD = {"voxels": (0,), "both": (0, 1), "none": ()}


def balanced_right(grid):
    """The level film with its outward direction pointing out of the voxels. On some coverings (14 steps to the cell) it comes out
    pointing out of the gaps; half a step of the whole net, which puts gaps where voxels were, sets that right."""
    s = balanced("four", grid); r = Ripples(s, "four")
    point, which, shift, part = r.owner[0]
    away = s.x[point] - (r.voxels[which] + shift @ s.A)
    if (part * s.f.mass[point] * (away * s.f.D[point]).sum(1)).sum() < 0:
        s.move(np.tile(s.A.sum(0) / 2, (s.f.n, 1)))
        s.f = Surface(s.normals(), s.T, s.X(), None, None)
    return s


def film(grid, off, tension=0.):
    """The boundary of least energy with a share of space off by the given amount. The tension is in stiffness over R squared."""
    s = balanced_right(grid); level = s.share
    if not off:
        return settle(s, level, tension / s.R ** 2)
    b, steps = None, max(1, math.ceil(abs(off) / .026))                   # in steps, each from the shape of the one before
    for part in np.linspace(0, off, steps + 1)[1:]:
        b, push = settle(carried(s, level + part) if b is None else b.film, level + part, tension / s.R ** 2)
    assert b.film.left < 1e-7, b.film.left
    return b, push


def valley(grid):
    out, level = {}, {}
    for tension in (0., 3.36):
        for off in (0., .025, .05, .075, .1, -.05, -.1):
            b, push = film(grid, off, tension)
            s = b.film
            e = b.energy(1, tension / s.R ** 2) / 2                       # a repeat holds two voxels
            if not off:
                level[tension] = e
            out["tension %s, off by %+.3f" % (tension, off)] = {
                "energy over that of the level film": e - level[tension], "surface": s.area / 2 / s.R ** 2, "push": push * s.R ** 3,
                "twice the bend, least, average, most": [float(v * s.R) for v in (b.M.min(), b.M @ s.f.mass / s.area, b.M.max())], "last step": s.left}
    return dict(grid=grid, points=int(s.f.n), rows=out)


def places(m):
    """Phases from cell to cell on an even grid along the cube's axes, 4 m^3 of them in one repeat of phases. The boundary looks the
    same along all of a cube's 48 directions, so only one of each set of alike places is worked, and counted as often as it comes."""
    out = []
    for v in itertools.combinations_with_replacement(range(m), 3):
        out.append(((np.array(v) + .5) / m, {1: 1, 2: 3, 3: 6}[len(set(v))]))     # the cube's edge is 2 pi in the formula's units
    return out


def slowest(b, push, k, want, held, tension=0., shapes=False):
    """The squared rates of the slowest ripples with phase k, in order, and their shapes, each with size 1 over the repeat."""
    s = b.film; r = Ripples(s, "four"); q = sp.diags(1 / r.root)
    A = (q @ b.ripple(k, 1., tension / s.R ** 2, push) @ q).tocsc(); A = (A + A.conj().T) / 2
    kind = complex if np.any(k) else float
    if kind is float:
        A = A.real
    C = np.zeros((s.f.n, 0), kind)
    if HELD[held]:                                                        # in the middle some of the holds say the same thing twice
        C = r.holds(k, False, HELD[held])
        C, size, _ = np.linalg.svd(C if kind is complex else C.real, full_matrices=False)
        C = C[:, size > 1e-7 * size[0]]
    if s.f.n < 1500 and not shapes:                                       # small enough for the whole matrix, with the held moves put far up
        A = A.toarray(); AC = A @ C
        A = A - AC @ C.conj().T - C @ AC.conj().T + C @ (C.conj().T @ AC + 1e9 / s.R ** 4 * np.identity(C.shape[1])) @ C.conj().T
        return eigvalsh(A, subset_by_index=[0, want - 1], overwrite_a=True, check_finite=False) * s.R ** 4
    low = -1. / s.R ** 4
    inverse = splu((A - low * sp.identity(s.f.n)).tocsc())
    AC = inverse.solve(C) if C.size else C
    inside = np.linalg.inv(C.conj().T @ AC) if C.size else np.zeros((0, 0))
    def act(v):
        v = inverse.solve(np.asarray(v, kind).ravel())
        return v - AC @ (inside @ (C.conj().T @ v)) if C.size else v
    start = act(np.cos(3 * s.x @ s.B[0] + 1) + np.sin(5 * s.x @ s.B[1]) + .3)
    op = LinearOperator(A.shape, matvec=act, dtype=kind)
    e, v = eigsh(A, want, sigma=low, OPinv=op, v0=start, tol=1e-9)
    o = np.argsort(e)
    return (e[o] * s.R ** 4, v[:, o] / r.root[:, None]) if shapes else e[o] * s.R ** 4


def ripples(grid, m, off, want, held, part=0, of=1):
    b, push = film(grid, off)
    s = b.film
    return dict(grid=grid, points=int(s.f.n), off=off, m=m, held=held, surface=s.area / 2 / s.R ** 2,
                rows=[{"times": times, "squares": slowest(b, push, k, want, held).tolist()} for k, times in places(m)[part::of]])


def rounds(s):
    """For each neck of the repeat: the weights that turn a move of the boundary into the average path of the boundary round it."""
    r = Ripples(s, "four"); out = []
    shifts = np.array(list(itertools.product(range(-2, 3), repeat=3)))
    for n in range(4):
        start = r.voxels[0]
        ends = (r.voxels[1] + shifts @ s.A)
        end = ends[np.argsort(np.linalg.norm(ends - start, axis=1), kind="stable")[n]]
        axis = (end - start) / np.linalg.norm(end - start); middle = (start + end) / 2
        w = np.zeros(s.f.n); phase = np.zeros((s.f.n, 3))
        for shift in shifts @ s.A:
            d = s.x + shift - middle; z = d @ axis; away = np.linalg.norm(d - z[:, None] * axis, axis=1)
            near = (abs(z) < .6 * s.R) & (away < 1.35 * s.R)
            assert not (near & (w > 0)).any()
            w[near] = (s.f.mass * np.exp(-(z / (.2 * s.R)) ** 2))[near]; phase[near] = shift
        out.append((w / w.sum(), phase))
    return out


def necks(grid, m, want, held, part=0, of=1):
    """For each ripple the square of the neck's average path over twice the rate: the swing at rest is the root of the sum, times R
    over the root of the stillness."""
    b, push = film(grid, 0.)
    s = b.film; loops = rounds(s); rows = []
    for k, times in places(m)[part::of]:
        e, u = slowest(b, push, k, want, held, shapes=True)
        path = np.array([np.abs((w * np.exp(1j * shift @ k)) @ u) ** 2 for w, shift in loops]).mean(0) * s.R ** 2
        rows.append({"times": times, "squares": e.tolist(), "path squared over twice the rate": (path / 2 / np.sqrt(e)).tolist()})
    return dict(grid=grid, m=m, held=held, surface=s.area / 2 / s.R ** 2, rows=rows)


if __name__ == "__main__":
    args = sys.argv[1:]
    values = [a if a.isalpha() else float(a) if "." in a else int(a) for a in args[1:]]
    result = {"valley": valley, "ripples": ripples, "necks": necks}[args[0]](*values)
    json.dump(result, open("_".join(args) + ".json", "w"))
    print("_".join(args), json.dumps(result)[:300 if args[0] != "valley" else 6000])
