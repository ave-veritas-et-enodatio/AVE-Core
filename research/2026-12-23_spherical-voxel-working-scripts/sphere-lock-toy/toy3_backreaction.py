"""
Toy 3: the same two tests with BACKREACTION, i.e. a coupling that depends on
the local strain instead of one fixed law.

Standalone (numpy only; reuses the ring helpers of toy1 and the lattice block
of toy2, which sit in the same folder). Uses nothing from the AVE engines.

WHAT WAS FIXED BEFORE
---------------------
In toy1 and toy2 every contact had the same law, energy = J * g(own mismatch
angle), with J = 1 everywhere and nothing else entering.

WHAT IS ADDED HERE
------------------
Strain of a contact:  x = |a - b|^2 = 2 * (1 - cos(angle))   (about angle^2).
A stiffness factor S multiplies the plain coupling, and falls with strain:
    'linear' : S = 1 - x / x_yield          clipped at 0
    'sqrt'   : S = sqrt(1 - x / x_yield)    clipped at 0
    'sharp'  : S = 1 below yield, 0 above   (the bond holds, then snaps)
x_yield is quoted as a yield angle: x_yield = 2 * (1 - cos(yield angle)).
Past yield S = 0: the coupling is gone and no torque crosses ("bond
breakdown"; in a static model that is all a fully reflecting wall can mean).
Two ways of applying it:
    BOND level : each contact is weakened by its OWN strain.
                 Energy = sum over contacts of F(x) / 2,  with dF/dx = S.
    NODE level : each node measures the mean strain X of all its contacts
                 and weakens all of them; a contact's coupling is the average
                 of the factors of its two nodes, (S_i + S_j) / 2.
                 Energy = sum over nodes of (contacts of node / 4) * F(X).
Both reduce to the old plain cosine law when the yield angle is large.
Both are proper energies, so "relaxation" still means sliding downhill.

RUN
---
    python3 toy3_backreaction.py ring      (test 1, about 3 minutes)
    python3 toy3_backreaction.py lattice   (test 2, about 4 minutes)
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toy1_winding_23 as T1          # noqa: E402
import toy2_hedgehog_push as T2       # noqa: E402

rng = np.random.default_rng(20261221)
unit = T2.unit


def x_yield(theta_deg):
    return 2 * (1 - np.cos(np.radians(theta_deg)))


def S_and_F(form, x, xy):
    r = np.clip(x / xy, 0, None)
    if form == 'linear':
        S = np.clip(1 - r, 0, None)
        F = np.where(r < 1, x - x * x / (2 * xy), xy / 2)
    elif form == 'sqrt':
        S = np.sqrt(np.clip(1 - r, 0, None))
        F = (2 * xy / 3) * (1 - np.clip(1 - r, 0, None) ** 1.5)
    elif form == 'sharp':
        S = (r < 1).astype(float)
        F = np.minimum(x, xy)
    else:
        raise ValueError(form)
    return S, F


LAWS = [('bond', 'linear'), ('bond', 'sqrt'), ('bond', 'sharp'),
        ('node', 'linear'), ('node', 'sqrt')]
YIELDS = [30, 60, 90, 120, 150]


# ======================================================================
# TEST 1: ring of frames (unit quaternions), free, starting on the (2,3)
# ======================================================================
def ring_state(Q, level, form, xy):
    """Returns per-bond strain, per-bond coupling, energy."""
    Qn = np.roll(Q, -1, axis=0)
    x = 2 * (1 - np.einsum('ij,ij->i', Q, Qn))           # bond k joins k, k+1
    if level == 'bond':
        S, F = S_and_F(form, x, xy)
        return x, S, 0.5 * F.sum()
    X = 0.5 * (x + np.roll(x, 1))                        # node k: bonds k-1, k
    S, F = S_and_F(form, X, xy)
    c = 0.5 * (S + np.roll(S, -1))
    return x, c, 0.5 * F.sum()                           # 2 contacts / 4


def ring_relax(Q0, level, form, xy, dt=0.1, max_steps=200000, tol=1e-10):
    Q = Q0.copy()
    for step in range(max_steps + 1):
        x, c, E = ring_state(Q, level, form, xy)
        G = -(c[:, None] * np.roll(Q, -1, axis=0)
              + np.roll(c, 1)[:, None] * np.roll(Q, 1, axis=0))
        G -= np.einsum('ij,ij->i', G, Q)[:, None] * Q
        if np.abs(G).max() < tol:
            break
        Q = Q - dt * G
        Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    return Q, step


def kick(Q, rms_deg):
    """Turn every frame (or arrow) by a random angle of the given r.m.s."""
    dim = Q.shape[1]
    sig = np.radians(rms_deg) / np.sqrt(dim - 1)
    out = Q + sig * rng.normal(size=Q.shape)
    return out / np.linalg.norm(out, axis=1, keepdims=True)


def test1(sizes=(7, 9, 11, 13, 16, 20, 24, 32, 40), seeds=5, noise=1e-3):
    print("=" * 76)
    print("TEST 1 with backreaction. Free frames on a ring, start on the (2,3)")
    print("plus small noise, relax. Entry: runs out of %d that still count (2,3)," % seeds)
    print("then [contacts past yield at the START / at the END, of N] for one run.")
    print("'*' = nothing moved at all: every contact was already past yield.")
    print("=" * 76)
    rows = []
    for level, form in LAWS:
        print(f"\n{level}-level, '{form}' factor")
        print("  yield |" + "".join(f"  N={n:<10d}" for n in sizes))
        for th in YIELDS:
            xy = x_yield(th)
            line = f"  {th:4d}  |"
            for n in sizes:
                cyc = np.arange(n)
                kept = frozen = 0
                dead0 = dead1 = None
                for s in range(seeds):
                    Q0 = T1.make_pq(n)
                    Q0 = Q0 + noise * rng.normal(size=Q0.shape)
                    Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
                    x0, c0, E0 = ring_state(Q0, level, form, xy)
                    Q, steps = ring_relax(Q0, level, form, xy)
                    x1, c1, E1 = ring_state(Q, level, form, xy)
                    w = T1.windings(Q, cyc)
                    k = (round(w[0]), round(w[1])) == (2, 3)
                    kept += int(k)
                    frozen += int(np.abs(Q - Q0).max() < 1e-9)
                    if s == 0:
                        dead0, dead1 = int((c0 <= 0).sum()), int((c1 <= 0).sum())
                rows.append(dict(level=level, form=form, yield_deg=th, N=n, runs=seeds,
                                 kept=kept, frozen_from_start=frozen,
                                 dead_contacts_start=dead0, dead_contacts_end=dead1))
                star = '*' if frozen == seeds else ' '
                line += f"  {kept}/{seeds}{star}[{dead0:2d}/{dead1:2d}]"
            print(line)
    return rows


def bond_dots(Q):
    return np.einsum('ij,ij->i', Q, np.roll(Q, -1, axis=0))


def test1_kicks(rows, seeds=5):
    """For every case that kept the (2,3) in every run: kick each frame and
    relax again. A state that is HELD pulls back after a kick; a state that
    is only frozen stays wherever the kick put it."""
    print("\n" + "=" * 76)
    print("TEST 1 kick test. Cases above that kept the (2,3) in every run: each")
    print("frame is turned by a random angle (r.m.s. 15 or 30 deg), then relaxed.")
    print("'undone' = share of the kick's change in the contact angles that the")
    print("relaxation took back (100% = pulled back, 0% = stayed where kicked).")
    print("=" * 76)
    print("  law            yield   N | still (2,3) after 15 deg | after 30 deg |"
          " undone, 15 deg | energy change, 15 deg")
    out = []
    for r in rows:
        if r['kept'] != r['runs']:
            continue
        level, form, th, n = r['level'], r['form'], r['yield_deg'], r['N']
        xy = x_yield(th)
        cyc = np.arange(n)
        Q0 = T1.make_pq(n)
        Q0 = Q0 + 1e-3 * rng.normal(size=Q0.shape)
        Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
        Qr, _ = ring_relax(Q0, level, form, xy)
        E0 = ring_state(Qr, level, form, xy)[2]
        d0 = bond_dots(Qr)
        res, undone, dE = {}, [], []
        for amp in (15, 30):
            ok = 0
            for s in range(seeds):
                Qk0 = kick(Qr, amp)
                Qk, _ = ring_relax(Qk0, level, form, xy)
                w = T1.windings(Qk, cyc)
                ok += int((round(w[0]), round(w[1])) == (2, 3))
                if amp == 15:
                    dk, d1 = bond_dots(Qk0), bond_dots(Qk)
                    undone.append(1 - np.linalg.norm(d1 - d0) / np.linalg.norm(dk - d0))
                    dE.append(ring_state(Qk, level, form, xy)[2] - E0)
            res[amp] = ok
        print(f"  {level:4s} {form:7s}  {th:4d}  {n:3d} | {res[15]}/{seeds}"
              f"                      | {res[30]}/{seeds}          |"
              f" {100 * np.mean(undone):+6.0f}%        | {np.mean(dE):+7.3f}")
        out.append(dict(level=level, form=form, yield_deg=th, N=n, runs=seeds,
                        frozen_from_start=(r['frozen_from_start'] == r['runs']),
                        kept_after_15=res[15], kept_after_30=res[30],
                        mean_share_undone_15=float(np.mean(undone)),
                        mean_energy_change_15=float(np.mean(dE)), energy_before=float(E0)))
    tot = len(out) * seeds
    k15 = sum(o['kept_after_15'] for o in out)
    k30 = sum(o['kept_after_30'] for o in out)
    fz = [o for o in out if o['frozen_from_start']]
    print(f"\n  All {len(out)} kept cases together: still (2,3) after a 15 deg kick in"
          f" {k15} of {tot} runs, after a 30 deg kick in {k30} of {tot} runs.")
    print(f"  The {len(fz)} cases frozen from the start: mean share of a 15 deg kick"
          f" undone = {100 * np.mean([o['mean_share_undone_15'] for o in fz]):.1f}%,"
          f" mean energy change = {np.mean([o['mean_energy_change_15'] for o in fz]):+.3f} J.")
    return out


def test1_control(seeds=10):
    """Control: frames pointing at RANDOM, no winding laid in. If these freeze
    just as well, the freezing has nothing to do with the (2,3)."""
    print("\n" + "=" * 76)
    print("TEST 1 control. Rings of RANDOM frames (no winding laid in), relaxed.")
    print("Bond-level 'linear'. Entries are means over %d runs." % seeds)
    print("=" * 76)
    print("  yield   N | contacts dead at start | dead at end | frames that never moved"
          " | end energy | phase counts found at the end (first 5 runs)")
    out = []
    for th in (30, 60, 90, 120):
        xy = x_yield(th)
        for n in (16, 40):
            d0s, d1s, still, Es, ws = [], [], [], [], []
            for s in range(seeds):
                Q0 = rng.normal(size=(n, 4))
                Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
                c0 = ring_state(Q0, 'bond', 'linear', xy)[1]
                Q, _ = ring_relax(Q0, 'bond', 'linear', xy)
                x1, c1, E1 = ring_state(Q, 'bond', 'linear', xy)
                d0s.append((c0 <= 0).sum())
                d1s.append((c1 <= 0).sum())
                still.append((np.abs(Q - Q0).max(1) < 1e-9).sum())
                Es.append(E1)
                w = T1.windings(Q, np.arange(n))
                ws.append((int(round(w[0])), int(round(w[1]))))
            print(f"  {th:4d}  {n:3d} | {np.mean(d0s):5.1f} of {n:<3d}           |"
                  f" {np.mean(d1s):5.1f}       | {np.mean(still):5.1f} of {n:<3d}            |"
                  f" {np.mean(Es):8.3f}   | {ws[:5]}")
            out.append(dict(yield_deg=th, N=n, dead_start=float(np.mean(d0s)),
                            dead_end=float(np.mean(d1s)), never_moved=float(np.mean(still)),
                            end_energy=float(np.mean(Es)), counts=ws))
    return out


# ======================================================================
# TEST 2: arrows on the close packing
# ======================================================================
class SoftBlock(T2.Block):
    """The lattice block of toy 2 with a strain-dependent coupling."""

    def strains(self, n):
        ext = np.vstack([n, np.zeros((1, 3))])
        d = np.einsum('ni,nki->nk', n, ext[self.nb])
        present = self.nb < self.n
        x = 2 * (1 - d) * present                       # (n, 12), 0 where no contact
        X = x.sum(1) / self.deg
        return x, X, present

    def weights(self, n, level, form, xy):
        """Coupling of every (node, contact slot)."""
        x, X, present = self.strains(n)
        if level == 'bond':
            S, _ = S_and_F(form, x, xy)
            return S * present
        S, _ = S_and_F(form, X, xy)
        Sx = np.concatenate([S, [0.0]])
        return 0.5 * (S[:, None] + Sx[self.nb]) * present

    def soft_energy(self, n, level, form, xy):
        x, X, present = self.strains(n)
        if level == 'bond':
            _, F = S_and_F(form, x, xy)
            return float(0.25 * (F * present).sum())    # each contact seen twice
        _, F = S_and_F(form, X, xy)
        return float((self.deg / 4 * F).sum())

    def dead_contacts(self, n, level, form, xy):
        w = self.weights(n, level, form, xy)
        return int(((w <= 0) & (self.nb < self.n)).sum() // 2)

    def soft_relax(self, n, level, form, xy, clamp=True, tol=1e-9, max_sweeps=4000):
        """Each free arrow is turned to the coupling-weighted mean direction of
        its neighbours, with the couplings recomputed from the current strain.
        Because F is concave this never raises the energy."""
        sets = self.colour_sets if clamp else self.colour_sets_all
        cur = n.copy()
        for sweep in range(1, max_sweeps + 1):
            change = 0.0
            for s in sets:
                w = self.weights(cur, level, form, xy)[s]
                ext = np.vstack([cur, np.zeros((1, 3))])
                h = (w[:, :, None] * ext[self.nb[s]]).sum(1)
                nh = np.linalg.norm(h, axis=1, keepdims=True)
                new = np.where(nh > 1e-12, h / np.maximum(nh, 1e-300), cur[s])
                change = max(change, float(np.abs(new - cur[s]).max()))
                cur[s] = new
            if change < tol:
                break
        return cur, sweep


def four_alone():
    print("\n" + "=" * 76)
    print("TEST 2a with backreaction. Four nodes alone (tetrahedron), arrows outward")
    print("(every contact at 109.5 deg). Then a kick test on whatever is left.")
    print("=" * 76)
    x = np.array([(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)], float)
    n0 = unit(x - x.mean(0))
    pairs = np.array([(i, j) for i in range(4) for j in range(i + 1, 4)])

    def state(n, level, form, xy):
        xb = 2 * (1 - np.einsum('ij,ij->i', n[pairs[:, 0]], n[pairs[:, 1]]))
        if level == 'bond':
            S, F = S_and_F(form, xb, xy)
            return S, 0.5 * F.sum()
        X = np.array([xb[(pairs == i).any(1)].mean() for i in range(4)])
        S, F = S_and_F(form, X, xy)
        return 0.5 * (S[pairs[:, 0]] + S[pairs[:, 1]]), (3 / 4 * F).sum()

    def relax(n, level, form, xy):
        n = n.copy()
        for it in range(200000):
            c, _ = state(n, level, form, xy)
            G = np.zeros_like(n)
            np.add.at(G, pairs[:, 0], -c[:, None] * n[pairs[:, 1]])
            np.add.at(G, pairs[:, 1], -c[:, None] * n[pairs[:, 0]])
            G -= np.einsum('ij,ij->i', G, n)[:, None] * n
            if np.abs(G).max() < 1e-11:
                break
            n = unit(n - 0.1 * G)
        return n

    def is_hedgehog(n):
        d = np.einsum('ij,ij->i', n[pairs[:, 0]], n[pairs[:, 1]])
        return bool(np.abs(d + 1 / 3).max() < 0.05)

    print("  law            yield | after relaxing from hedgehog + tiny noise    |"
          " after a 15 deg kick (10 runs): still a hedgehog shape")
    rows = []
    for level, form in LAWS:
        for th in YIELDS:
            xy = x_yield(th)
            n = relax(unit(n0 + 1e-3 * rng.normal(size=n0.shape)), level, form, xy)
            c, E = state(n, level, form, xy)
            hh = is_hedgehog(n)
            desc = ("still outward, all 6 contacts dead" if hh and (c <= 0).all()
                    else "still outward" if hh
                    else "collapsed to parallel" if np.allclose(n, n[0], atol=1e-5)
                    else "other")
            ok = 0
            if hh:
                for s in range(10):
                    ok += int(is_hedgehog(relax(kick(n, 15), level, form, xy)))
            print(f"  {level:4s} {form:7s}  {th:4d} | {desc:42s}  E={E:6.3f} |"
                  f" {str(ok) + '/10' if hh else '-'}")
            rows.append(dict(level=level, form=form, yield_deg=th, result=desc,
                             energy=float(E), hedgehog_shape_after_kick=(ok if hh else None)))
    return rows


def four_in_uniform(R=6):
    print("\n" + "=" * 76)
    print(f"TEST 2b with backreaction. Four outward arrows set into a block (radius {R})")
    print("whose other arrows all point one way. Skin held pointing that way.")
    print("=" * 76)
    B = SoftBlock(R)
    t0 = int(np.argmin(np.linalg.norm(B.tet_c - B.centre, axis=1)))
    four = B.tets[t0]
    base = np.tile(np.array([0, 0, 1.0]), (B.n, 1))
    base[four] = unit(B.pos[four] - B.tet_c[t0])
    print("  law            yield | gaps with winding after relaxing | dead contacts |"
          " energy | arrows still off the common direction | same after a 15 deg kick (5 runs)")
    rows = []
    for level, form in LAWS:
        for th in YIELDS:
            xy = x_yield(th)
            n = unit(base + 1e-3 * rng.normal(size=base.shape))
            n[B.skin] = (0, 0, 1.0)
            n, sw = B.soft_relax(n, level, form, xy)
            w = B.where(n)
            dead = B.dead_contacts(n, level, form, xy)
            E = B.soft_energy(n, level, form, xy)
            off = int((n[:, 2] < 0.99).sum())
            same = None
            if off:
                same = 0
                for s in range(5):
                    k = kick(n, 15)
                    k[B.skin] = (0, 0, 1.0)
                    k, _ = B.soft_relax(k, level, form, xy)
                    same += int(sorted(B.where(k)) == sorted(w)
                                and int((k[:, 2] < 0.99).sum()) == off)
            wtxt = ", ".join(f"{a} {c:+d}" for a, _, c in w) if w else "none"
            print(f"  {level:4s} {form:7s}  {th:4d} | {wtxt:32s} | {dead:13d} | {E:6.2f} |"
                  f" {off:3d} | {str(same) + '/5' if same is not None else '-'}")
            rows.append(dict(level=level, form=form, yield_deg=th,
                             windings_left=[[a, c] for a, _, c in w], dead_contacts=dead,
                             energy=E, arrows_off=off, same_after_kick=same))
    print("\n  Does the leftover's energy depend on the size of the block?")
    for R2 in (6, 8, 10):
        B2 = SoftBlock(R2)
        t2 = int(np.argmin(np.linalg.norm(B2.tet_c - B2.centre, axis=1)))
        f2 = B2.tets[t2]
        txt = []
        for th in (30, 60):
            n = np.tile(np.array([0, 0, 1.0]), (B2.n, 1))
            n[f2] = unit(B2.pos[f2] - B2.tet_c[t2])
            n, _ = B2.soft_relax(n, 'bond', 'linear', x_yield(th))
            e = B2.soft_energy(n, 'bond', 'linear', x_yield(th))
            txt.append(f"yield {th}: {e:.3f} J")
            rows.append(dict(size_check=True, R=R2, yield_deg=th, energy=e))
        print(f"    block radius {R2:2d} ({B2.n} nodes): " + ", ".join(txt))
    return rows


def hedgehog_block(R=6):
    print("\n" + "=" * 76)
    print(f"TEST 2c with backreaction. Whole block (radius {R}) starts as a hedgehog.")
    print("Skin FREE: does the winding still leave?  Skin HELD: what is the core?")
    print("=" * 76)
    B = SoftBlock(R)
    print("  law            yield | skin free: gaps with winding at the end, dead"
          " contacts, energy | skin held: energy, dead contacts, where")
    rows = []
    for level, form in LAWS:
        for th in (60, 90, 120):
            xy = x_yield(th)
            n = unit(B.hedgehog(B.centre) + 1e-3 * rng.normal(size=(B.n, 3)))
            nf, sw = B.soft_relax(n, level, form, xy, clamp=False, max_sweeps=6000)
            wf = B.where(nf)
            deadf = B.dead_contacts(nf, level, form, xy)
            Ef = B.soft_energy(nf, level, form, xy)
            nh = n.copy()
            nh[B.skin] = B.hedgehog(B.centre)[B.skin]
            nh, _ = B.soft_relax(nh, level, form, xy)
            wh = B.where(nh)
            deadh = B.dead_contacts(nh, level, form, xy)
            Eh = B.soft_energy(nh, level, form, xy)
            ftxt = ", ".join(f"{a} {c:+d}" for a, _, c in wf) if wf else "none"
            htxt = ", ".join(f"{a} {c:+d}" for a, _, c in wh) if wh else "none"
            print(f"  {level:4s} {form:7s}  {th:4d} | {ftxt:14s} dead {deadf:4d}  E={Ef:8.3f}"
                  f" (sweeps {sw:4d}) | E={Eh:8.3f} dead {deadh:3d}  {htxt}")
            rows.append(dict(level=level, form=form, yield_deg=th,
                             free_windings=[[a, c] for a, _, c in wf],
                             free_dead=deadf, free_energy=Ef, free_sweeps=sw,
                             held_energy=Eh, held_dead=deadh,
                             held_windings=[[a, c] for a, _, c in wh]))
    return rows


def held_scaling():
    print("\n" + "=" * 76)
    print("TEST 2d with backreaction. Skin held: energy against block radius")
    print("(bond-level 'linear', yield 90 deg, against the plain law)")
    print("=" * 76)
    rows = []
    for R in (6, 8, 10):
        B = SoftBlock(R)
        n = B.hedgehog(B.centre)
        ns, _ = B.soft_relax(n, 'bond', 'linear', x_yield(90))
        npl, _ = B.relax(n)
        Es = B.soft_energy(ns, 'bond', 'linear', x_yield(90))
        Ep = B.energy(npl)
        print(f"  R={R:2d}: plain {Ep:8.3f} J, with backreaction {Es:8.3f} J,"
              f" dead contacts {B.dead_contacts(ns, 'bond', 'linear', x_yield(90))}")
        rows.append(dict(R=R, plain=Ep, soft=Es))
    sl_p = (rows[-1]['plain'] - rows[0]['plain']) / 4
    sl_s = (rows[-1]['soft'] - rows[0]['soft']) / 4
    print(f"  growth per unit of radius: plain {sl_p:.2f} J, with backreaction {sl_s:.2f} J")
    return dict(rows=rows, slope_plain=sl_p, slope_soft=sl_s)


def soft_push(R=7):
    print("\n" + "=" * 76)
    print(f"TEST 2e with backreaction. Push along the direction with nothing special,")
    print(f"block radius {R}, skin held, out and back")
    print("=" * 76)
    B = SoftBlock(R)
    G = T2.GENERIC
    s0 = np.array([0.5, 0.5, 0.5]) - 1.5 * G
    S = np.arange(0, 3.0 + 1e-9, 1 / 40)
    rows = []
    for level, form, th in (('bond', 'linear', 90), ('bond', 'sharp', 90), ('node', 'linear', 90)):
        xy = x_yield(th)
        n = unit(B.hedgehog(s0) + 1e-6 * rng.normal(size=(B.n, 3)))
        legs = {'out': [], 'back': []}
        for leg, sv in (('out', S), ('back', S[::-1])):
            for s in sv:
                c = s0 + s * G
                n = unit(n + 1e-7 * rng.normal(size=n.shape))
                n[B.skin] = B.hedgehog(c)[B.skin]
                n, _ = B.soft_relax(n, level, form, xy, max_sweeps=3000)
                legs[leg].append((B.where(n), B.soft_energy(n, level, form, xy)))
        f, b = legs['out'], legs['back'][::-1]
        tot = [sum(w[2] for w in r[0]) for r in f + b]
        ncell = [len(r[0]) for r in f + b]
        differ = np.mean([[(w[0], w[1]) for w in rf[0]] != [(w[0], w[1]) for w in rb[0]]
                          for rf, rb in zip(f, b)])
        gap = max(abs(rf[1] - rb[1]) for rf, rb in zip(f, b))
        kinds = [r[0][0][0] if len(r[0]) == 1 else '?' for r in f]
        hops = sum(1 for a, c in zip(f[:-1], f[1:]) if a[0] != c[0])
        print(f"  {level}-level '{form}', yield {th}: total winding min {min(tot)} max {max(tot)};"
              f" gaps holding it min {min(ncell)} max {max(ncell)}; hops out {hops};"
              f" share in four-node gaps {100 * np.mean([k == 'tet' for k in kinds]):.0f}%;"
              f" legs disagree on {100 * differ:.0f}% of steps; largest energy gap"
              f" between legs {gap:.3f} J")
        rows.append(dict(level=level, form=form, yield_deg=th, total_min=int(min(tot)),
                         total_max=int(max(tot)), gaps_min=int(min(ncell)),
                         gaps_max=int(max(ncell)), hops=int(hops),
                         share_tet=float(np.mean([k == 'tet' for k in kinds])),
                         legs_disagree=float(differ), max_leg_gap=float(gap)))
    return rows


if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'ring'
    t0 = time.time()
    res = {}
    if part == 'ring':
        res['test1'] = test1()
        res['test1_kicks'] = test1_kicks(res['test1'])
        res['test1_control'] = test1_control()
    elif part == 'lattice':
        res['four_alone'] = four_alone()
        res['four_in_uniform'] = four_in_uniform()
        res['hedgehog_block'] = hedgehog_block()
        res['held_scaling'] = held_scaling()
        print(f"[{time.time() - t0:.1f} s so far]")
        res['soft_push'] = soft_push()
    else:
        raise SystemExit("usage: python3 toy3_backreaction.py ring|lattice")
    res['runtime_s'] = time.time() - t0
    print(f"\nTotal run time: {res['runtime_s']:.1f} s")
    out = f'toy3_{part}_results.json'
    with open(out, 'w') as f:
        json.dump(res, f, indent=1, default=str)
    print("saved", out)
