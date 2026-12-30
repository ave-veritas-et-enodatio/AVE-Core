"""Nodes, bonds and walls: what waves does each set of parts carry?

Foam frames are built as periodic Voronoi cells (Kelvin's 14-walled cell from bcc,
Weaire-Phelan's topology from A15, and uneven ones from random seeds).
Naming: bubble = Voronoi cell, wall = face between two bubbles, seam = edge where
three walls meet, corner = point where four seams meet.

Volume 9's two nets (srs, three bonds a node; diamond, four) are built as graphs with
their shortest rings as the closed loops.

Three sets of parts are put on each:
  A  one number per node (store to ground), one per bond (coil):  a plain LC net
  B  an arrow per node, springs on the bonds:                     a solid
  C  one number per bond, and a store on every closed loop:       light's own parts
and the waves whose rate goes to nought with the wave number are counted.
Everything is linear algebra at given wave numbers. No time stepping.
"""
import itertools
import sys

import numpy as np
from scipy.spatial import Delaunay

rng = np.random.default_rng(20261225)


# ---------------------------------------------------------------- periodic foam
def periodic_simplices(points, box):
    """Unique Delaunay tetrahedra of a periodic set, vertices as (index, shift)."""
    n = len(points)
    shifts = np.array(list(itertools.product((-1, 0, 1), repeat=3)))
    allp = np.concatenate([points + s * box for s in shifts])
    lab = np.array([(i, si) for si in range(27) for i in range(n)])
    # keep images near the box only
    keep = np.all((allp > -0.62 * box) & (allp < 1.62 * box), axis=1)
    allp, lab = allp[keep], lab[keep]
    tri = Delaunay(allp, qhull_options="Qbb Qc Qz Q12")
    tets = {}
    for t in tri.simplices:
        verts = sorted((int(lab[v][0]), tuple(int(x) for x in shifts[lab[v][1]])) for v in t)
        p = allp[t]
        # circumcentre decides which image is the kept one
        a = 2 * (p[1:] - p[0])
        if abs(np.linalg.det(a)) < 1e-12:
            continue
        c = np.linalg.solve(a, (p[1:] ** 2).sum(1) - (p[0] ** 2).sum())
        if np.any(c < -1e-9) or np.any(c >= box - 1e-9):
            continue
        base = np.array(verts[0][1])
        key = tuple((i, tuple(int(x) for x in np.array(s) - base)) for i, s in verts)
        tets[key] = c - base * box
    return tets


class Foam:
    """Chain complex bubble -> wall -> seam -> corner with lattice shifts."""

    def __init__(self, points, box):
        self.box = np.asarray(box, float)
        self.p = np.asarray(points, float)
        self.nb = len(points)
        tets = periodic_simplices(self.p, self.box)
        self.tets = list(tets)
        self.corner_pos = np.array([tets[t] for t in self.tets])
        edges, tris = {}, {}

        def canon(vs):
            vs = sorted(vs)
            base = np.array(vs[0][1])
            return tuple((i, tuple(int(x) for x in np.array(s) - base)) for i, s in vs), base

        self.tet_tri = []  # (tet, tri, sign, shift)
        self.tri_edge = []
        self.edge_vert = []
        for ti, t in enumerate(self.tets):
            for k in range(4):
                face = [t[m] for m in range(4) if m != k]
                key, base = canon(face)
                idx = tris.setdefault(key, len(tris))
                self.tet_tri.append((ti, idx, (-1) ** k, tuple(base)))
        self.tris = list(tris)
        for fi, f in enumerate(self.tris):
            for k in range(3):
                e = [f[m] for m in range(3) if m != k]
                key, base = canon(e)
                idx = edges.setdefault(key, len(edges))
                self.tri_edge.append((fi, idx, (-1) ** k, tuple(base)))
        self.edges = list(edges)
        for ei, e in enumerate(self.edges):
            for k in range(2):
                self.edge_vert.append((ei, e[1 - k][0], (-1) ** k, e[1 - k][1]))
        self.nw, self.ns, self.nc = len(self.edges), len(self.tris), len(self.tets)

    def mat(self, rows, nrow, ncol, q):
        m = np.zeros((nrow, ncol), complex)
        for r, c, s, sh in rows:
            m[r, c] += s * np.exp(1j * np.dot(q, np.array(sh) * self.box))
        return m

    def d(self, q):
        return (self.mat(self.edge_vert, self.nw, self.nb, q),
                self.mat(self.tri_edge, self.ns, self.nw, q),
                self.mat(self.tet_tri, self.nc, self.ns, q))

    # ---- geometry for area-over-gap parts
    def geometry(self):
        """wall area, bubble distance; seam length, triangle area."""
        seam_cor = [[] for _ in range(self.ns)]
        for ti, fi, s, sh in self.tet_tri:
            seam_cor[fi].append(self.corner_pos[ti] - np.array(sh) * self.box)
        seam_len = np.array([np.linalg.norm(a[0] - a[1]) for a in seam_cor])
        tri_area = []
        for f in self.tris:
            v = [self.p[i] + np.array(s) * self.box for i, s in f]
            tri_area.append(0.5 * np.linalg.norm(np.cross(v[1] - v[0], v[2] - v[0])))
        wall_pts = [[] for _ in range(self.nw)]
        for fi, ei, s, sh in self.tri_edge:
            a, b = [x - np.array(sh) * self.box for x in seam_cor[fi]]
            wall_pts[ei].append((a, b))
        area, dist, dvec = [], [], []
        for e, segs in zip(self.edges, wall_pts):
            x = [self.p[i] + np.array(s) * self.box for i, s in e]
            d = x[1] - x[0]
            # a wall is flat and convex, so the mean of its corners lies inside it;
            # the point half way between the two bubbles need not
            mid = np.mean([a for a, _ in segs] + [b for _, b in segs], axis=0)
            area.append(sum(0.5 * np.linalg.norm(np.cross(a - mid, b - mid)) for a, b in segs))
            dist.append(np.linalg.norm(d))
            dvec.append(d)
        return dict(seam_len=seam_len, tri_area=np.array(tri_area), wall_area=np.array(area),
                    dist=np.array(dist), dvec=np.array(dvec), wall_sides=np.array([len(s) for s in wall_pts]))


# ---------------------------------------------------------------- Volume 9's nets
def net(kind):
    """positions (cubic cell edge 1), bonds (i, j, shift)."""
    if kind == "diamond":
        fcc = np.array([[0, 0, 0], [0, .5, .5], [.5, 0, .5], [.5, .5, 0]])
        pos = np.concatenate([fcc, fcc + .25])
        z, dist = 4, np.sqrt(3) / 4
    else:  # srs, space group I4_1 32, site 8a at (1/8,1/8,1/8)
        b = np.array([[1, 1, 1], [3, 7, 5], [7, 5, 3], [5, 3, 7]]) / 8
        pos = np.concatenate([b, (b + .5) % 1])
        z, dist = 3, np.sqrt(2) / 4
    bonds = []
    n = len(pos)
    for i in range(n):
        for j in range(n):
            for s in itertools.product((-1, 0, 1), repeat=3):
                d = pos[j] + s - pos[i]
                if abs(np.linalg.norm(d) - dist) < 1e-9 and (i, j) == (min(i, j), max(i, j)) and i != j:
                    bonds.append((i, j, s))
    deg = np.bincount(np.array([(b[0], b[1]) for b in bonds]).ravel(), minlength=n)
    assert np.all(deg == z), (kind, deg)
    return pos, bonds, dist


def rings(pos, bonds, size):
    """All closed ways of the given length without a repeated node, up to translation."""
    n = len(pos)
    nb = [[] for _ in range(n)]
    for k, (i, j, s) in enumerate(bonds):
        nb[i].append((j, np.array(s), k, 1))
        nb[j].append((i, -np.array(s), k, -1))
    found = {}
    for start in range(n):
        stack = [([(start, (0, 0, 0))], [])]
        while stack:
            path, used = stack.pop()
            i, sh = path[-1]
            for j, s, k, sg in nb[i]:
                sj = tuple(int(x) for x in np.array(sh) + s)
                if len(path) == size:
                    if (j, sj) == path[0]:
                        us = used + [(k, sg, sh if sg == 1 else sj)]
                        # canonical form: set of bonds with shifts, translated
                        items = sorted((kk, shh) for kk, _, shh in us)
                        best = None
                        for kk, shh in items:
                            tr = tuple(sorted((a, tuple(int(x) for x in np.array(b) - np.array(shh))) for a, b in items))
                            best = tr if best is None or tr < best else best
                        if best not in found:
                            found[best] = us
                    continue
                if (j, sj) in path:
                    continue
                # prune: cannot get back in time
                left = size - len(path)
                if np.linalg.norm(pos[j] + np.array(sj) - pos[start]) > left * STEP + 1e-9:
                    continue
                stack.append((path + [(j, sj)], used + [(k, sg, sh if sg == 1 else sj)]))
    return list(found.values())


def count_gapless(op, qdirs, qs=(0.02, 0.01), label=""):
    """How many rates go to nought like q (and are not nought), with their speeds."""
    out = []
    for n in qdirs:
        n = n / np.linalg.norm(n)
        w1 = np.linalg.eigvalsh(op(qs[0] * n))
        w2 = np.linalg.eigvalsh(op(qs[1] * n))
        top = w1[-1]
        zero = w2 < 1e-11 * top
        r = w1[~zero][:12] / np.maximum(w2[~zero][:12], 1e-300)
        soft = np.abs(r - 4) < 0.05
        speeds = np.sqrt(w2[~zero][:12][soft]) / qs[1]
        out.append((int(soft.sum()), speeds))
    return out


if __name__ == "__main__":
    dirs = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [.3, .5, .81]], float)

    print("== 1. counts per bubble, and walls round each seam")
    foams = {}
    bcc = np.array([[0, 0, 0], [.5, .5, .5]])
    sup = np.array(list(itertools.product((0, 1), repeat=3)))
    foams["Kelvin (bcc)"] = Foam(np.concatenate([bcc + s for s in sup]) + 0.013, [2, 2, 2])
    a15 = np.array([[0, 0, 0], [.5, .5, .5], [.25, 0, .5], [.75, 0, .5], [.5, .25, 0], [.5, .75, 0],
                    [0, .5, .25], [0, .5, .75]])
    foams["Weaire-Phelan (A15)"] = Foam(np.concatenate([a15 + s for s in sup]) + 0.013, [2, 2, 2])
    foams["uneven, 60 random seeds"] = Foam(rng.random((60, 3)), [1, 1, 1])
    for name, f in foams.items():
        g = f.geometry()
        per = np.bincount([r[1] for r in f.tri_edge], minlength=f.nw)
        w_s = np.bincount([r[0] for r in f.tri_edge], minlength=f.ns)
        s_c = np.bincount([r[0] for r in f.tet_tri], minlength=f.nc)
        cs = np.bincount([r[1] for r in f.tet_tri], minlength=f.ns)
        print(f"{name:26s} walls/bubble seen {2*f.nw/f.nb:6.3f} | own share: walls {f.nw/f.nb:6.3f} "
              f"seams {f.ns/f.nb:6.3f} corners {f.nc/f.nb:6.3f} | walls round a seam {set(w_s)} "
              f"seams at a corner {set(s_c)} ends of a seam {set(cs)} | mean sides {per.mean():.4f} "
              f"(6-12/F = {6-12/(2*f.nw/f.nb):.4f}), fewest {per.min()} | Euler {f.nc-f.ns+f.nw-f.nb}")

    print("\n== 2. chain rule d2 d1 = d1 d0 = 0 at a random wave number")
    for name, f in foams.items():
        q = np.array([.31, -.22, .47])
        d0, d1, d2 = f.d(q)
        print(f"{name:26s} {abs(d1@d0).max():.1e} {abs(d2@d1).max():.1e}")

    print("\n== 3. waves on the foam frame, all parts alike")
    for name, f in foams.items():
        def lc_corner(q, f=f):
            d2 = f.d(q)[2]
            return d2 @ d2.conj().T

        def lc_bubble(q, f=f):
            d0 = f.d(q)[0]
            return d0.conj().T @ d0

        def light_seam(q, f=f):  # number on each seam, store on each wall
            d1 = f.d(q)[1]
            return d1 @ d1.conj().T

        def light_wall(q, f=f):  # number through each wall, store round each seam
            d1 = f.d(q)[1]
            return d1.conj().T @ d1

        for lab, op in (("A node=corner, bond=seam ", lc_corner), ("A node=bubble, bond=wall ", lc_bubble),
                        ("C seam number, wall store", light_seam), ("C wall number, seam store", light_wall)):
            res = count_gapless(op, dirs)
            print(f"{name:26s} {lab}: long waves {[r[0] for r in res]}  speeds "
                  + "; ".join(" ".join(f"{x:.4f}" for x in r[1]) for r in res))

    print("\n== 4. waves on Volume 9's own nets, all parts alike")
    for kind, size in (("diamond", 6), ("srs", 10)):
        pos, bonds, STEP = net(kind)
        for shorter in range(3, size):
            assert len(rings(pos, bonds, shorter)) == 0, (kind, shorter)
        rg = rings(pos, bonds, size)
        per_bond = np.bincount([k for r in rg for k, _, _ in r], minlength=len(bonds))
        nn, ne = len(pos), len(bonds)

        def d0(q):
            m = np.zeros((ne, nn), complex)
            for k, (i, j, s) in enumerate(bonds):
                m[k, j] += np.exp(1j * np.dot(q, s))
                m[k, i] -= 1
            return m

        def d1(q):
            m = np.zeros((len(rg), ne), complex)
            for r, us in enumerate(rg):
                for k, sg, sh in us:
                    m[r, k] += sg * np.exp(1j * np.dot(q, sh))
            return m

        q = np.array([.31, -.22, .47])
        print(f"{kind}: nodes {nn}, bonds {ne}, shortest ring {size} (none shorter), rings {len(rg)}, "
              f"rings round each bond {set(per_bond)}, chain rule {abs(d1(q)@d0(q)).max():.1e}")

        def lc(q):
            m = d0(q)
            return m.conj().T @ m

        def solid(q):  # an arrow per node, springs stiff along the bond (1) and across it (0.5)
            m = d0(q)
            out = np.zeros((3 * nn, 3 * nn), complex)
            for k, (i, j, s) in enumerate(bonds):
                u = pos[j] + np.array(s) - pos[i]
                u = u / np.linalg.norm(u)
                kk = 0.5 * np.eye(3) + 0.5 * np.outer(u, u)
                out += np.kron(np.outer(m[k].conj(), m[k]), kk)
            return out

        def light(q):
            m = d1(q)
            return m.conj().T @ m

        for lab, op in (("A number per node, coil per bond", lc), ("B arrow per node, spring per bond", solid),
                        ("C number per bond, store per ring", light)):
            res = count_gapless(op, dirs)
            print(f"   {lab}: long waves {[r[0] for r in res]}  speeds "
                  + "; ".join(" ".join(f"{x:.4f}" for x in r[1]) for r in res))
