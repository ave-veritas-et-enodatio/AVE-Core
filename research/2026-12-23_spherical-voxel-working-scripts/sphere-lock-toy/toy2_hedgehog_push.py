"""
Toy 2: does a hedgehog that sits on four touching nodes survive being pushed
across a lattice, cell to cell?

Standalone. numpy only. Uses nothing from the AVE engines.

MODEL
-----
* Lattice: touching equal spheres in the close (fcc) packing, the one packing
  in which four spheres all touch each other. Sphere centres are the integer
  points (i, j, k) with i + j + k even; every sphere touches 12 others at
  distance sqrt(2). The gaps between spheres are of two kinds:
    - tetrahedral gaps, each walled by 4 mutually touching spheres;
    - octahedral gaps, each walled by 6 spheres.
  Every triangular wall is shared by one tetrahedral and one octahedral gap,
  so two tetrahedral gaps never share a wall.
* Each node carries an ARROW only (a unit 3-vector: the direction part of the
  frame; the twist part is left out).
* Energy = J * sum over touching pairs of g(angle between the two arrows),
  with J = 1. Arrows on touching spheres want to agree. Two laws:
    'cos' : g = 1 - cos(angle)   (main runs; restoring pull fades past 90 deg)
    'geo' : g = angle^2 / 2      (check; a spring that stays linear in angle)
* The winding of a gap ("how many hedgehogs sit in it") = the number of times
  the arrows on its walls wrap the sphere of directions: the signed areas of
  the spherical triangles on its walls, added up and divided by 4*pi.
* Relaxation: each free arrow is repeatedly turned toward the (weighted) mean
  direction of its neighbours until nothing moves. For the 'cos' law the
  arrow is moved a little past the mean (factor 1.7), which is faster and
  still lowers the energy at every move.
* "Pushing": the arrows on the outer skin of a ball-shaped block are held in
  a hedgehog pattern pointing away from a point c. c is then moved in small
  steps and the inside is relaxed after every step.
"""
import json
import sys
import time

import numpy as np

rng = np.random.default_rng(20261221)
NB = np.array([(1, 1, 0), (1, -1, 0), (-1, 1, 0), (-1, -1, 0),
               (1, 0, 1), (1, 0, -1), (-1, 0, 1), (-1, 0, -1),
               (0, 1, 1), (0, 1, -1), (0, -1, 1), (0, -1, -1)])


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


class Block:
    """Ball-shaped piece of the fcc packing, radius R about `centre`."""

    def __init__(self, R, centre=(0.5, 0.5, 0.5)):
        centre = np.asarray(centre, float)
        m = int(np.ceil(R)) + 2
        g = np.arange(-m, m + 2)
        I, J, K = np.meshgrid(g, g, g, indexing='ij')
        pts = np.stack([I.ravel(), J.ravel(), K.ravel()], 1)
        pts = pts[(pts.sum(1) % 2) == 0]
        pts = pts[np.linalg.norm(pts - centre, axis=1) <= R]
        self.pos = pts.astype(float)
        self.ipos = pts
        self.n = len(pts)
        self.R = R
        self.centre = centre
        idx = {tuple(p): i for i, p in enumerate(pts)}
        self.idx = idx
        nb = np.full((self.n, 12), self.n, dtype=int)      # n = dummy zero row
        for i, p in enumerate(pts):
            for a, d in enumerate(NB):
                j = idx.get(tuple(p + d))
                if j is not None:
                    nb[i, a] = j
        self.nb = nb
        self.deg = (nb < self.n).sum(1)
        self.skin = self.deg < 12                          # outer skin
        self.free = ~self.skin
        col = (pts[:, 0] % 2) * 2 + (pts[:, 1] % 2)        # 4 colours
        self.colour_sets = [np.where((col == c) & self.free)[0] for c in range(4)]
        self.colour_sets_all = [np.where(col == c)[0] for c in range(4)]
        ii, aa = np.where(nb < self.n)
        keep = ii < nb[ii, aa]
        self.bonds = np.stack([ii[keep], nb[ii, aa][keep]], 1)
        self._build_cells()

    def _build_cells(self):
        idx, pts = self.idx, self.ipos
        lo = pts.min(0) - 1
        hi = pts.max(0) + 1
        tets, tet_c, octs, oct_c = [], [], [], []
        corners = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
        for i in range(lo[0], hi[0]):
            for j in range(lo[1], hi[1]):
                for k in range(lo[2], hi[2]):
                    # tetrahedral gap in the unit cube with low corner (i,j,k)
                    vs = [(i + a, j + b, k + c) for a, b, c in corners
                          if (i + a + j + b + k + c) % 2 == 0]
                    if all(v in idx for v in vs):
                        tets.append([idx[v] for v in vs])
                        tet_c.append((i + .5, j + .5, k + .5))
                    # octahedral gap centred on an odd integer point
                    if (i + j + k) % 2 == 1:
                        vs = [(i + 1, j, k), (i - 1, j, k), (i, j + 1, k),
                              (i, j - 1, k), (i, j, k + 1), (i, j, k - 1)]
                        if all(v in idx for v in vs):
                            octs.append([idx[v] for v in vs])
                            oct_c.append((i, j, k))
        self.tets = np.array(tets)
        self.tet_c = np.array(tet_c, float)
        self.octs = np.array(octs)
        self.oct_c = np.array(oct_c, float)
        # walls, ordered so that the wall's normal points out of the gap
        tf = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
        self.tet_faces = self._orient(self.tets, self.tet_c, tf)
        of = [(a, b, c) for a in (0, 1) for b in (2, 3) for c in (4, 5)]
        self.oct_faces = self._orient(self.octs, self.oct_c, of)

    def _orient(self, cells, centres, local_faces):
        F = np.zeros((len(cells), len(local_faces), 3), dtype=int)
        for f, (a, b, c) in enumerate(local_faces):
            A, B, C = cells[:, a], cells[:, b], cells[:, c]
            xa, xb, xc = self.pos[A], self.pos[B], self.pos[C]
            nrm = np.cross(xb - xa, xc - xa)
            out = np.einsum('ij,ij->i', nrm, xa - centres) > 0
            F[:, f, 0] = A
            F[:, f, 1] = np.where(out, B, C)
            F[:, f, 2] = np.where(out, C, B)
        return F

    # ---------------------------------------------------------- physics
    def hedgehog(self, c):
        v = self.pos - np.asarray(c, float)
        r = np.linalg.norm(v, axis=1, keepdims=True)
        out = v / np.maximum(r, 1e-12)
        out[r[:, 0] < 1e-12] = (0.0, 0.0, 1.0)     # a node exactly at c
        return out

    def energy(self, n, law='cos'):
        b = self.bonds
        d = np.clip(np.einsum('ij,ij->i', n[b[:, 0]], n[b[:, 1]]), -1, 1)
        if law == 'cos':
            return float((1 - d).sum())
        return float((0.5 * np.arccos(d) ** 2).sum())

    def max_angle(self, n):
        b = self.bonds
        d = np.einsum('ij,ij->i', n[b[:, 0]], n[b[:, 1]])
        return float(np.degrees(np.arccos(np.clip(d.min(), -1, 1))))

    def relax(self, n, clamp=True, tol=1e-9, max_sweeps=6000, law='cos', omega=None):
        """Turn each free arrow toward the weighted mean direction of its
        neighbours, colour by colour, until the largest change in a sweep is
        below tol. Returns (arrows, sweeps used)."""
        if omega is None:
            omega = 1.7 if law == 'cos' else 1.0
        sets = self.colour_sets if clamp else self.colour_sets_all
        ext = np.vstack([n, np.zeros((1, 3))])
        present = self.nb < self.n
        for sweep in range(1, max_sweeps + 1):
            change = 0.0
            for s in sets:
                nbv = ext[self.nb[s]]
                if law == 'cos':
                    h = nbv.sum(1)
                else:
                    d = np.clip(np.einsum('mi,mki->mk', ext[s], nbv),
                                -1 + 1e-12, 1 - 1e-12)
                    th = np.arccos(d)
                    w = np.where(th > 1e-8, th / np.sin(th), 1.0) * present[s]
                    h = (w[:, :, None] * nbv).sum(1)
                nh = np.linalg.norm(h, axis=1, keepdims=True)
                hh = np.where(nh > 1e-14, h / np.maximum(nh, 1e-300), ext[s])
                new = ext[s] + omega * (hh - ext[s])
                new /= np.linalg.norm(new, axis=1, keepdims=True)
                change = max(change, float(np.abs(new - ext[s]).max()))
                ext[s] = new
            if change < tol:
                break
        return ext[:-1].copy(), sweep

    @staticmethod
    def _solid(n, F):
        a, b, c = n[F[..., 0]], n[F[..., 1]], n[F[..., 2]]
        num = np.einsum('...i,...i->...', a, np.cross(b, c))
        den = (1 + np.einsum('...i,...i->...', a, b)
               + np.einsum('...i,...i->...', b, c)
               + np.einsum('...i,...i->...', c, a))
        return 2 * np.arctan2(num, den)

    def windings(self, n):
        wt = self._solid(n, self.tet_faces).sum(1) / (4 * np.pi)
        wo = self._solid(n, self.oct_faces).sum(1) / (4 * np.pi)
        return np.rint(wt).astype(int), np.rint(wo).astype(int)

    def where(self, n):
        """List of (kind, centre, winding) for every gap with winding != 0."""
        wt, wo = self.windings(n)
        out = [('tet', tuple(float(v) for v in self.tet_c[i]), int(wt[i])) for i in np.nonzero(wt)[0]]
        out += [('oct', tuple(float(v) for v in self.oct_c[i]), int(wo[i])) for i in np.nonzero(wo)[0]]
        return out


# ------------------------------------------------------------------ runs
def run_bare_tetrahedron():
    print("=" * 72)
    print("2a. Four nodes alone (one tetrahedron, 6 contacts), arrows outward")
    print("=" * 72)
    x = np.array([(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)], float)
    n = unit(x - x.mean(0))
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    E = lambda m: sum(1 - m[i] @ m[j] for i, j in pairs)
    ang = np.degrees(np.arccos(n[0] @ n[1]))
    e0 = E(n)
    # is the hedgehog a hill top? energy change for small random nudges
    worst = -np.inf
    for _ in range(2000):
        m = unit(n + 1e-3 * rng.normal(size=n.shape))
        worst = max(worst, E(m) - e0)
    m = unit(n + 1e-3 * rng.normal(size=n.shape))
    for it in range(100000):
        new = m.copy()
        for i in range(4):
            h = sum(new[j] for j in range(4) if j != i)
            new[i] = h / np.linalg.norm(h)
        if np.abs(new - m).max() < 1e-13:
            break
        m = new
    print(f"neighbour angle {ang:.2f} deg; energy at the hedgehog {e0:.4f} J")
    print(f"largest energy change over 2000 small random nudges: {worst:+.2e} J"
          f"  (never positive = top of the hill)")
    print(f"after relaxing from hedgehog + tiny noise: energy {E(m):.2e} J,"
          f" all arrows parallel: {bool(np.allclose(m, m[0], atol=1e-6))}")
    return dict(neighbour_angle_deg=float(ang), energy_hedgehog=float(e0),
                largest_energy_change_for_nudges=float(worst),
                energy_after_relax=float(E(m)))


def run_size_scaling(radii=(4, 6, 8, 10, 12)):
    print("\n" + "=" * 72)
    print("2b. Hedgehog held by the skin of the block: energy against block size")
    print("=" * 72)
    print("   R | nodes | energy (J) | gaps with winding | where")
    rows = []
    for R in radii:
        B = Block(R)
        c = B.centre
        n = B.hedgehog(c)
        n, sw = B.relax(n)
        E = B.energy(n)
        w = B.where(n)
        print(f" {R:3d} | {B.n:5d} | {E:10.3f} | {len(w):2d}                | {w}")
        rows.append(dict(R=R, nodes=int(B.n), energy=E, where=[list(map(str, x)) for x in w]))
    Rs = np.array([r['R'] for r in rows], float)
    Es = np.array([r['energy'] for r in rows])
    slope, icpt = np.polyfit(Rs, Es, 1)
    print(f"straight-line fit: energy = {slope:.3f} * R + ({icpt:.3f});"
          f" smooth-medium value of the slope is 8*pi = {8 * np.pi:.3f}")
    return dict(rows=rows, slope=float(slope), intercept=float(icpt))


def run_unwind(R=8, noise=1e-3):
    print("\n" + "=" * 72)
    print("2c. What keeps it: release the skin, or give it a uniform far field")
    print("=" * 72)
    out = {}
    B = Block(R)
    # (i) skin released: nothing held
    n = unit(B.hedgehog(B.centre) + noise * rng.normal(size=(B.n, 3)))
    w0 = B.where(n)
    E0 = B.energy(n)
    ext = n.copy()
    gone_at = None
    for block_sweeps in range(1, 4001):
        ext, _ = B.relax(ext, clamp=False, tol=0.0, max_sweeps=25, omega=1.0)
        if gone_at is None and len(B.where(ext)) == 0:
            gone_at = block_sweeps * 25
        if B.energy(ext) < 1e-10:
            break
    print(f"(i) skin released. Start: {w0}, energy {E0:.2f} J.")
    print(f"    winding gone from every gap after about {gone_at} sweeps;"
          f" final energy {B.energy(ext):.2e} J (all arrows parallel)")
    out['released'] = dict(start=[list(map(str, x)) for x in w0], start_energy=E0,
                           sweeps_until_gone=gone_at, final_energy=B.energy(ext))
    # (ii) four outward arrows set into an otherwise uniform block
    n = np.tile(np.array([0, 0, 1.0]), (B.n, 1))
    t0 = int(np.argmin(np.linalg.norm(B.tet_c - B.centre, axis=1)))
    four = B.tets[t0]
    n[four] = unit(B.pos[four] - B.tet_c[t0])
    n = unit(n + noise * rng.normal(size=n.shape))
    w0 = B.where(n)
    E0 = B.energy(n)
    total0 = sum(x[2] for x in w0)
    ext = n.copy()
    gone_at = None
    for sw in range(1, 2001):
        ext, _ = B.relax(ext, clamp=True, tol=0.0, max_sweeps=1, omega=1.0)
        if len(B.where(ext)) == 0:
            gone_at = sw
            break
    ext, _ = B.relax(ext, clamp=True)
    print(f"(ii) four outward arrows in a uniform block. Start: {w0}"
          f" (total {total0}), energy {E0:.2f} J.")
    print(f"    winding gone after {gone_at} sweep(s); final energy {B.energy(ext):.2e} J")
    out['uniform_far_field'] = dict(start=[list(map(str, x)) for x in w0],
                                    start_total=total0, start_energy=E0,
                                    sweeps_until_gone=gone_at,
                                    final_energy=B.energy(ext))
    return out


def run_site_energies(radii=(8, 10, 12, 14), law='cos'):
    """Energy with the core in an octahedral gap minus energy with the core
    in a tetrahedral gap. The smooth effect of the skin is cancelled by using
    two blocks, one centred on each gap, and moving the hedgehog centre of the
    skin from the block's own centre to the other gap in each:
        D1 = E_blockT(skin about O) - E_blockT(skin about T)
        D2 = E_blockO(skin about T) - E_blockO(skin about O)
        E(core in O) - E(core in T) = (D1 - D2) / 2
    """
    T0 = np.array([0.5, 0.5, 0.5])
    O0 = np.array([1.0, 1.0, 1.0])
    print("\n" + "=" * 72)
    print(f"2d. Which gap the core prefers (law '{law}')")
    print("=" * 72)
    print("   R | E(core in 6-node gap) - E(core in 4-node gap) | where the core"
          " sat in the four runs")
    rows = []
    for R in radii:
        BT, BO = Block(R, centre=T0), Block(R, centre=O0)

        def e(B, c):
            n = unit(B.hedgehog(c) + 1e-6 * rng.normal(size=(B.n, 3)))
            n[B.skin] = B.hedgehog(c)[B.skin]
            n, _ = B.relax(n, law=law)
            w = B.where(n)
            return B.energy(n, law), (w[0][0] if len(w) == 1 else str(w))
        eTT, wTT = e(BT, T0)
        eTO, wTO = e(BT, O0)
        eOO, wOO = e(BO, O0)
        eOT, wOT = e(BO, T0)
        diff = 0.5 * ((eTO - eTT) - (eOT - eOO))
        print(f" {R:3d} | {diff:+10.4f} J                                   |"
              f" {wTT}, {wTO}, {wOO}, {wOT}")
        rows.append(dict(R=R, E_oct_minus_E_tet=float(diff),
                         core_sat_in=[wTT, wTO, wOO, wOT]))
    return rows


def push(B, start, direction, length, ds, law='cos', noise=1e-6):
    """Move the hedgehog centre of the skin from `start` along `direction`
    by `length`, forward then back. Record energy, where the winding sits,
    and the largest neighbour angle."""
    d = np.asarray(direction, float)
    d /= np.linalg.norm(d)
    start = np.asarray(start, float)
    S = np.arange(0, length + 1e-9, ds)
    n = unit(B.hedgehog(start) + noise * rng.normal(size=(B.n, 3)))
    rec = {'forward': [], 'back': []}
    capped = 0
    for leg, svals in (('forward', S), ('back', S[::-1])):
        for s in svals:
            c = start + s * d
            n = unit(n + 1e-7 * rng.normal(size=n.shape))   # lets a balanced state tip
            n[B.skin] = B.hedgehog(c)[B.skin]
            n, sw = B.relax(n, tol=1e-9, max_sweeps=6000, law=law)
            capped += int(sw >= 6000)
            rec[leg].append(dict(s=float(s), E=B.energy(n, law), where=B.where(n),
                                 max_angle=B.max_angle(n), sweeps=sw))
    rec['capped'] = capped
    return rec


def summarise_push(B, rec, start, direction, label):
    d = np.asarray(direction, float)
    d /= np.linalg.norm(d)
    start = np.asarray(start, float)
    f = rec['forward']
    b = rec['back'][::-1]
    s = np.array([r['s'] for r in f])
    Ef = np.array([r['E'] for r in f])
    Eb = np.array([r['E'] for r in b])
    ds = s[1] - s[0]
    # smooth trend from the skin (even in distance from the block centre)
    cdist = np.linalg.norm(start + s[:, None] * d - B.centre, axis=1)
    A = np.stack([np.ones_like(s), cdist ** 2, cdist ** 4], 1)
    Emin = np.minimum(Ef, Eb)
    coef, *_ = np.linalg.lstsq(A, Emin, rcond=None)
    resid = Emin - A @ coef
    tot = [sum(x[2] for x in r['where']) for r in f + b]
    ncell = [len(r['where']) for r in f + b]

    def seq_of(leg):
        seq = []
        for r in leg:
            key = tuple((x[0], x[1]) for x in r['where'])
            if not seq or seq[-1][0] != key:
                seq.append((key, r['s']))
        return seq
    seq = seq_of(f)
    differ = np.array([[(x[0], x[1]) for x in rf['where']] != [(x[0], x[1]) for x in rb['where']]
                       for rf, rb in zip(f, b)])
    kinds = [r['where'][0][0] if r['where'] else '?' for r in f]
    frac_tet = float(np.mean([k == 'tet' for k in kinds]))
    hops = len(seq) - 1
    stuck = float(differ.mean())
    lag = float(differ.sum() * ds / max(hops, 1))
    max_ang = max(r['max_angle'] for r in f + b)
    print(f"\n--- push {label}")
    print(f"    {len(s)} steps of {ds:.4f} out and the same back;"
          f" steps that hit the relaxation limit: {rec['capped']}")
    print(f"    total winding in the block: min {min(tot)}, max {max(tot)};"
          f" gaps holding it at any one step: min {min(ncell)}, max {max(ncell)}")
    print(f"    hops on the way out: {hops};"
          f" share of the way spent in a tetrahedral gap: {100 * frac_tet:.0f}%")
    print("    gaps visited on the way out (kind, centre, entered at s):")
    for key, s0 in seq:
        print("       ", [(k, c) for k, c in key], f"s = {s0:.3f}")
    print(f"    out and back legs disagree about the gap on {100 * stuck:.0f}% of the"
          f" steps (mean lag per hop {lag:.3f}); largest energy gap between the"
          f" legs {np.abs(Ef - Eb).max():.4f} J")
    print(f"    energy {Emin.min():.3f} to {Emin.max():.3f} J; ripple left after removing"
          f" the smooth effect of the skin: about {resid.max() - resid.min():.3f} J"
          f" peak to peak")
    print(f"    largest angle between two touching arrows at any step: {max_ang:.1f} deg")
    return dict(label=label, steps=int(len(s)), ds=float(ds),
                steps_at_relaxation_limit=int(rec['capped']),
                total_winding_min=int(min(tot)), total_winding_max=int(max(tot)),
                gaps_holding_min=int(min(ncell)), gaps_holding_max=int(max(ncell)),
                hops=int(hops), share_in_tetrahedral_gap=frac_tet,
                sequence=[dict(gaps=[[k, list(c)] for k, c in key], entered_at_s=float(s0))
                          for key, s0 in seq],
                legs_disagree_share=stuck, mean_lag_per_hop=lag,
                max_leg_energy_gap=float(np.abs(Ef - Eb).max()),
                ripple_peak_to_peak=float(resid.max() - resid.min()),
                max_neighbour_angle_deg=float(max_ang),
                s=[float(x) for x in s], E_forward=[float(x) for x in Ef],
                E_back=[float(x) for x in Eb], ripple=[float(x) for x in resid],
                gap_kind_forward=kinds,
                gap_kind_back=[r['where'][0][0] if r['where'] else '?' for r in b])


GENERIC = np.array([1.0, 0.37, 0.19]) / np.linalg.norm([1.0, 0.37, 0.19])


def run_pushes(R=10):
    print("\n" + "=" * 72)
    print(f"2e. Pushing (law 'cos'): block of radius {R}, skin held as a hedgehog")
    print("    about a moving point; inside relaxed after every step")
    print("=" * 72)
    B = Block(R)
    print(f"block: {B.n} nodes, {int(B.skin.sum())} on the held skin,"
          f" {len(B.bonds)} contacts, {len(B.tets)} tetrahedral and"
          f" {len(B.octs)} octahedral gaps")
    out = {}
    L = 2 * np.sqrt(3)       # one full repeat along the body diagonal
    # (1) body diagonal: tet centre - NODE - tet centre - wall - oct centre - wall - ...
    s0 = np.array([0.5, 0.5, 0.5]) - (L / 2) * np.ones(3) / np.sqrt(3)
    rec = push(B, s0, (1, 1, 1), 2 * L, L / 120)
    out['diagonal'] = summarise_push(
        B, rec, s0, (1, 1, 1), "along the body diagonal (line runs through nodes)")
    # (2) cube axis: tet centre - CONTACT POINT - tet centre - ...
    s0 = np.array([0.5 - 2.0, 0.5, 0.5])
    rec = push(B, s0, (1, 0, 0), 4.0, 1 / 60)
    out['axis'] = summarise_push(
        B, rec, s0, (1, 0, 0), "along a cube axis (line runs through contact points)")
    # (3) a direction with nothing special about it
    s0 = np.array([0.5, 0.5, 0.5]) - 2.5 * GENERIC
    rec = push(B, s0, GENERIC, 5.0, 1 / 60)
    out['generic'] = summarise_push(B, rec, s0, GENERIC,
                                    "along a direction with nothing special")
    return out


def run_push_checks():
    print("\n" + "=" * 72)
    print("2f. Checks on the push: other block sizes, and the other energy law")
    print("=" * 72)
    out = {}
    for R in (7, 13):
        B = Block(R)
        s0 = np.array([0.5, 0.5, 0.5]) - 1.5 * GENERIC
        rec = push(B, s0, GENERIC, 3.0, 1 / 60)
        out[f'generic_R{R}'] = summarise_push(
            B, rec, s0, GENERIC, f"generic direction, law 'cos', block radius {R}")
    B = Block(8)
    s0 = np.array([0.5, 0.5, 0.5]) - 1.5 * GENERIC
    rec = push(B, s0, GENERIC, 3.0, 1 / 60, law='geo')
    out['generic_geo_R8'] = summarise_push(
        B, rec, s0, GENERIC, "generic direction, law 'geo', block radius 8")
    return out


if __name__ == '__main__':
    t0 = time.time()
    res = {}
    res['bare_tetrahedron'] = run_bare_tetrahedron()
    res['size_scaling'] = run_size_scaling()
    res['unwind'] = run_unwind()
    res['site_energies_cos'] = run_site_energies(law='cos')
    res['site_energies_geo'] = run_site_energies(radii=(8, 10), law='geo')
    print(f"[{time.time() - t0:.1f} s so far]")
    res['pushes'] = run_pushes()
    print(f"[{time.time() - t0:.1f} s so far]")
    res['push_checks'] = run_push_checks()
    res['runtime_s'] = time.time() - t0
    print(f"\nTotal run time: {res['runtime_s']:.1f} s")
    out = sys.argv[1] if len(sys.argv) > 1 else 'toy2_results.json'
    with open(out, 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print("saved", out)
