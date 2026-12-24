"""Nets of touching spheres built from their coordinates alone, their smallest rings, and light's waves on them.

Lengths are in the spacing d between the centers of touching spheres. Light is one number on every contact: its rate stores
energy with an inertia rho on the contact, and its sum round a smallest ring stores energy with a stiffness kappa on the ring.
Frequencies squared are eigenvalues of rho^-1 C^+ K C, C(k) being the table of rings against contacts at wave vector k.
Nothing here is stepped in time and no code of the repository is used."""
import itertools
import numpy as np


class Net:
    """One repeating block: `cell` rows are the repeats, `basis` the sphere centers, `ring` the length of a smallest ring."""

    def __init__(self, name, cell, basis, ring):
        self.name, self.ring_len = name, ring
        self.cell, self.basis = np.array(cell, float), np.array(basis, float)
        self.n = len(self.basis)
        self.volume = abs(np.linalg.det(self.cell))
        self.recip = 2 * np.pi * np.linalg.inv(self.cell).T
        self._find_contacts()
        self._find_rings()

    def _find_contacts(self):
        self.contacts, self.steps = [], [[] for _ in range(self.n)]
        for i in range(self.n):
            for j in range(self.n):
                for shift in itertools.product(range(-2, 3), repeat=3):
                    v = self.basis[j] + np.array(shift) @ self.cell - self.basis[i]
                    if abs(np.linalg.norm(v) - 1) > 1e-9:
                        continue
                    if (i, shift) > (j, tuple(-s for s in shift)):      # the same contact seen from its other end
                        continue
                    e = len(self.contacts)
                    self.contacts.append((i, j, shift, v))
                    self.steps[i].append((e, +1, j, np.array(shift)))
                    self.steps[j].append((e, -1, i, -np.array(shift)))
        self.m = len(self.contacts)
        self.unit = np.array([c[3] for c in self.contacts])
        self.first = np.array([self.basis[c[0]] for c in self.contacts])

    def _find_rings(self):
        """Every closed walk of `ring_len` contacts that visits no sphere twice, once per repeat and once per sense."""
        found = {}

        def walk(start, at, shift, path, seen):
            for e, sign, to, move in self.steps[at]:
                here = tuple(shift + move)
                base = tuple(shift) if sign > 0 else here              # block that holds the contact's first end
                if len(path) == self.ring_len - 1:
                    if to == start and here == (0, 0, 0) and path[-1][0:3:2] != (e, base):
                        self._keep(found, path + [(e, sign, base)])
                elif (to, here) not in seen:
                    walk(start, to, np.array(here), path + [(e, sign, base)], seen | {(to, here)})

        for s in range(self.n):
            walk(s, s, np.zeros(3, int), [], {(s, (0, 0, 0))})
        self.rings = list(found.values())

    @staticmethod
    def _keep(found, path):
        low = min(e for e, _, _ in path)
        forms = []
        for e, _, base in path:
            if e == low:
                forms.append(tuple(sorted((f, tuple(np.subtract(b, base))) for f, _, b in path)))
        key = min(forms)
        if key in found:
            return
        shift = next(base for e, _, base in path if e == low and
                     tuple(sorted((f, tuple(np.subtract(b, base))) for f, _, b in path)) == key)
        found[key] = [(e, s, tuple(int(x) for x in np.subtract(b, shift))) for e, s, b in path]

    def ring_geometry(self):
        """Center and unit axis of every ring, from the centers of its spheres in order."""
        centers, axes = [], []
        for ring in self.rings:
            pts = []
            for e, s, b in ring:
                i, j, shift, _ = self.contacts[e]
                p = self.basis[i] if s > 0 else self.basis[j] + np.array(shift) @ self.cell
                pts.append(p + np.array(b) @ self.cell)
            pts = np.array(pts)
            area = 0.5 * np.cross(pts - pts.mean(0), np.roll(pts, -1, 0) - pts.mean(0)).sum(0)
            centers.append(pts.mean(0))
            axes.append(area / np.linalg.norm(area))
        return np.array(centers), np.array(axes)

    def curl(self, k):
        """C(k): the sum round each ring of the numbers on its contacts, for a wave of wave vector k."""
        c = np.zeros((len(self.rings), self.m), complex)
        for r, ring in enumerate(self.rings):
            for e, s, b in ring:
                c[r, e] += s * np.exp(1j * (np.array(b) @ self.cell) @ k)
        return c

    def light(self, k, stiffness=None, inertia=None, vectors=False):
        """Frequencies squared of light's waves, in kappa/rho, least first. `stiffness` and `inertia` default to one each."""
        c = self.curl(k)
        m = c.conj().T @ (c if stiffness is None else stiffness @ c)
        if inertia is not None:                                       # one inertia per contact, already summed at this k
            root = 1 / np.sqrt(inertia)
            m = root[:, None] * m * root[None, :]
        m = (m + m.conj().T) / 2
        return np.linalg.eigh(m) if vectors else np.linalg.eigvalsh(m)


def srs():
    a = 2 * np.sqrt(2)
    cell = a / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
    basis = a / 8 * np.array([[1, 1, 1], [5, 7, 3], [7, 3, 5], [3, 5, 7]])
    return Net("srs", cell, basis, 10)


def diamond():
    a = 4 / np.sqrt(3)
    cell = a / 2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
    return Net("diamond", cell, a / 4 * np.array([[0, 0, 0], [1, 1, 1]]), 6)


def cubic():
    return Net("simple cubic", np.eye(3), [[0, 0, 0]], 4)


def directions(extra=12, seed=20261224):
    """The 3 edges, 6 face diagonals and 4 body diagonals of the cube, and `extra` directions drawn at random."""
    fixed = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
             (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1)]
    draw = np.random.default_rng(seed).normal(size=(extra, 3))
    n = np.vstack([np.array(fixed, float), draw])
    return n / np.linalg.norm(n, axis=1)[:, None]


def quartic(n):
    return float((np.asarray(n) ** 4).sum())
