"""What a ripple does to the electron and to light. Lines Q541 and Q542.

The ripples are the ones that repeat from cell to cell, laid on the level film. Lengths are in voxel radii, the electron's level in
its speed on the boundary over the voxel radius. A ripple's size at rest is one over the root of twice its rate and of the
stillness, for a ripple of size 1 over the repeat.

Usage: tm_shapes.py modes <grid> <want> <held> [size] [part of]    each ripple up and down: surface, average bend, electron, light
       tm_shapes.py draws <grid> <want> <held> <stillness> <how many> <seed> [part of]     shapes drawn from the shaking
<held> is voxels, both or none, <size> the largest move in voxel radii. Writes <arguments>.json in the current folder."""
import copy, json, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from tm_shake import film, slowest
from tm_film import Surface


def moved(s, u):
    """The film with each point moved outward by u."""
    t = copy.copy(s)
    t.move(u[:, None] * s.f.D)
    t.f = Surface(t.normals(), t.T, t.X(), None, None)
    t.area = t.f.A.sum()
    return t


def level(s, want=6):
    """The electron's level with its sign, for the wave whose spin points most nearly the same way everywhere, and the average bend."""
    _, U, _, W, M = s.waves(np.zeros(3), want)
    zero = np.zeros_like(M)
    E, Y = np.linalg.eigh(np.block([[zero, M.conj().T], [M, zero]]))
    even = np.einsum("t,taw->aw", s.f.mass, np.concatenate([U, W], 2) @ Y) / np.sqrt(s.area)      # overlap with the even wave
    part = (abs(even) ** 2).sum(0)
    two = np.argsort(-part)[:2]
    return float(E[two].mean() * s.R), float(part[two].sum() / 2), float(s.f.H.sum() / s.area * s.R)


def speed(s, size=.1):
    """The electron's top speed squared on the film, averaged over three directions at right angles, over its speed on the boundary."""
    rest = np.sort(s.f.levels(np.zeros(3), 2)).mean()
    return float(np.mean([np.sort(s.f.levels(size / s.R * d, 2)).mean() - rest for d in np.eye(3)]) * (s.R / size) ** 2)


def carries(s):
    """How well the boundary carries an even electric field, averaged over directions, times R: light's top speed squared is one over
    it when its electric part lives on the boundary and its magnetic part in all of space. Charge is not allowed to pile up."""
    f = s.f
    b = np.zeros((f.n, 3))
    for a in range(3):
        np.add.at(b, f.T[:, a], f.A[:, None] * f.g[a])
    inner = splu(s.flat(np.zeros(3)).real.tocsc()[1:, 1:]).solve(b[1:])
    return float((f.A @ (1 - f.nt ** 2).sum(1) - (b[1:] * inner).sum()) / 3 / s.V * s.R)


def everything(s):
    e, part, bend = level(s)
    return [s.area / 2 / s.R ** 2, bend, e, part, speed(s), carries(s), s.share]


def modes(grid, want, held, size=.03, part=0, of=1):
    b, push = film(grid, 0.)
    s = b.film
    e, u = slowest(b, push, np.zeros(3), want, held, shapes=True)
    rows = []
    for n in range(part, want, of):
        if e[n] < 1e-3:                                                   # the whole film moved aside
            continue
        a = size * s.R / abs(u[:, n]).max()
        rows.append({"ripple": n, "square": float(e[n]), "size": float(a / s.R ** 2), "up": everything(moved(s, a * u[:, n])),
                     "down": everything(moved(s, -a * u[:, n]))})
    return dict(grid=grid, held=held, largest_move=size, level=everything(s), rows=rows)


def draws(grid, want, held, stillness, number, seed, part=0, of=1):
    b, push = film(grid, 0.)
    s = b.film
    e, u = slowest(b, push, np.zeros(3), want, held, shapes=True)
    keep = e > 1e-3
    size = s.R ** 2 / np.sqrt(2 * stillness * np.sqrt(e[keep]))
    dice = np.random.default_rng(seed).standard_normal((number, int(keep.sum())))
    rows = []
    for n in range(part, number, of):
        move = u[:, keep] @ (dice[n] * size)
        out = {"draw": n, "root mean square move": float(np.sqrt(s.f.mass @ move ** 2 / s.area) / s.R)}
        for name, sign in (("up", 1), ("down", -1)):
            t = moved(s, sign * move)
            out[name] = [t.area / 2 / s.R ** 2, *(level(t)[i] for i in (2, 0, 1)), t.share]
        rows.append(out)
    return dict(grid=grid, held=held, stillness=stillness, rows=rows)


if __name__ == "__main__":
    args = sys.argv[1:]
    values = [a if a.isalpha() else float(a) if "." in a else int(a) for a in args[1:]]
    result = {"modes": modes, "draws": draws}[args[0]](*values)
    json.dump(result, open("shapes_" + "_".join(args) + ".json", "w"))
    print("shapes", *args, json.dumps(result)[:200])
