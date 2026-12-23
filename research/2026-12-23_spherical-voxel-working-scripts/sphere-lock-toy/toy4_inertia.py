"""
Toy 4: the same toy with INERTIA, so that things can move in time.

Standalone (numpy only; reuses the lattice block of toy2 and the strain laws
of toy3, which sit in the same folder). Uses nothing from the AVE engines.

WHAT INERTIA MEANS HERE (as defined before the run)
---------------------------------------------------
* Every node gets a second, kinetic energy store: (1/2) I w^2 for turning and
  (1/2) m v^2 for motion of its centre. Nothing is lost: the equations are
  integrated with a time-reversible leapfrog (kick, drift, kick; the drift is
  an exact turn on the unit sphere), and the total energy is reported as a
  check on every run. Where an absorbing outer layer is used, the energy it
  takes is counted, and energy in the block plus energy absorbed is the check.
* No pattern is given a mass. Any inertia of a pattern has to come out.
* Units: J = 1 (coupling of one contact), I = 1 (turning inertia of one
  node). That fixes the wave speed and the wave impedance, so there is no
  free inertia parameter:
      line of nodes one spacing apart : c = spacing * sqrt(J / I),  Z = sqrt(J I)
      close packing (12 contacts)     : c = spacing * sqrt(2 J / I)
        (= 2 in the integer coordinates of toy2, where the spacing is sqrt 2)
* "Stiffness falls with strain at fixed inertia": the strain laws of toy3 are
  used unchanged for the coupling; the inertia never changes.

TWO CONTACT RULES
-----------------
* AGREE (toy1 to toy3): neighbours want the same arrow or frame. Energy is a
  function of orientation, so windings exist and cost energy. Spin only.
* ROLLING contact: touching spheres may roll on each other but not slip.
  Slip at a contact with unit normal n (from sphere i to sphere j):
      s = P (u_j - u_i)  -  r (theta_i + theta_j) x n ,   P = 1 - n n^T
  (u = displacement of the centre, theta = small turn, r = sphere radius).
  Energy per contact: (1/2) k_n (n.(u_j-u_i))^2 + (1/2) k_t |s|^2.
  Twist about the contact normal is free unless a twist stiffness is added.
  This couples spin to sideways motion of the centres. It is a small-turn
  rule: the turn theta is an ordinary vector, not an angle on a circle, so a
  winding cannot be defined with it (and for large turns a rolling contact
  has no energy that depends on orientation alone: it depends on the path).
  The winding tests therefore use the AGREE rule, spin only.

RUN (each part takes under five minutes)
---------------------------------------
    python3 toy4_inertia.py waves    polarizations; reflection off a soft or broken wall
    python3 toy4_inertia.py ring     does the (2,3) hold in time; turning (2,3)
    python3 toy4_inertia.py leak     the turning (2,3) touching an outside medium: leak rate
    python3 toy4_inertia.py tops     does the hedgehog hold in time; spinning arrows; their leak
    python3 toy4_inertia.py field    far field held or free; push test (force / acceleration vs E / c^2)
    python3 toy4_inertia.py knot     the cut-off knot: shed, kicked, energy; trapped wave test;
                                     ring of touching spheres under the rolling rule (count only)
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toy2_hedgehog_push as T2       # noqa: E402
import toy3_backreaction as T3        # noqa: E402

rng = np.random.default_rng(20261221)
unit = T2.unit
TWO_PI = 2 * np.pi
J = 1.0
I = 1.0


def banner(txt):
    print("\n" + "=" * 78)
    print(txt)
    print("=" * 78)


# ======================================================================
# shared: leapfrog on unit spheres (arrows in 3D or frames in 4D)
# ======================================================================
def tangent(n, f):
    return f - np.einsum('...i,...i->...', f, n)[..., None] * n


def drift(n, v, dt):
    """Exact free turn of unit vectors n with tangent velocities v."""
    s = np.linalg.norm(v, axis=-1, keepdims=True)
    a = s * dt
    sinc = np.where(a > 1e-9, np.sin(a) / np.maximum(a, 1e-300), 1.0)
    n2 = n * np.cos(a) + v * dt * sinc
    v2 = v * np.cos(a) - n * s * np.sin(a)
    return n2, v2


def tidy(n, v):
    n = n / np.linalg.norm(n, axis=-1, keepdims=True)
    return n, tangent(n, v)


# ======================================================================
# PART "waves", W1: how many kinds of small wave, and which are gapless
# ======================================================================
E12 = T2.NB.astype(float)                 # neighbour vectors, length sqrt 2
N12 = E12 / np.sqrt(2)                    # unit contact normals
D_NN = 1.0                                # distance between touching centres
R_SPH = 0.5                               # sphere radius


def cross_mat(n):
    """X with  X @ th = th x n."""
    return np.array([[0, n[2], -n[1]], [-n[2], 0, n[0]], [n[1], -n[0], 0.0]])


def dyn(kvec, kn=1.0, kt=1.0, ktw=0.0, kroll=0.0, m=1.0, Isph=0.1):
    """6x6 matrix whose eigenvalues are (angular frequency)^2 at wave vector
    kvec (in units of 1 / spacing). Order: 3 centre motions, 3 turns."""
    D = np.zeros((6, 6), complex)
    for n in N12:
        ph = np.exp(1j * np.dot(kvec, n) * D_NN)
        P = np.eye(3) - np.outer(n, n)
        b = np.zeros((1, 6), complex)
        b[0, :3] = (ph - 1) * n                       # normal squeeze
        B = np.zeros((3, 6), complex)
        B[:, :3] = (ph - 1) * P                       # slip from centre motion
        B[:, 3:] = -R_SPH * (1 + ph) * cross_mat(n)   # slip from turning
        c = np.zeros((1, 6), complex)
        c[0, 3:] = R_SPH * (ph - 1) * n               # twist about the normal
        Rr = np.zeros((3, 6), complex)
        Rr[:, 3:] = R_SPH * (ph - 1) * P              # relative rolling
        D += 0.5 * (kn * b.conj().T @ b + kt * B.conj().T @ B
                    + ktw * c.conj().T @ c + kroll * Rr.conj().T @ Rr)
    s = np.diag([1 / np.sqrt(m)] * 3 + [1 / np.sqrt(Isph)] * 3)
    return s @ D @ s


def branches(carrier, khat, kmag=0.02, **kw):
    """Eigen-frequencies and polarization at a long wavelength. A branch has
    no gap if halving the wave vector halves its frequency."""
    khat = np.asarray(khat, float)
    khat = khat / np.linalg.norm(khat)
    sl = {'centre': slice(0, 3), 'spin': slice(3, 6), 'both': slice(0, 6)}[carrier]
    w2, vec = np.linalg.eigh(dyn(kmag * khat, **kw)[sl, sl])
    w2h = np.linalg.eigvalsh(dyn(0.5 * kmag * khat, **kw)[sl, sl])
    out = []
    for a in range(len(w2)):
        w = np.sqrt(max(w2[a], 0.0))
        wh = np.sqrt(max(w2h[a], 0.0))
        v = vec[:, a]
        if carrier == 'both':
            share_centre = float(np.sum(np.abs(v[:3]) ** 2))
            part = v[:3] if share_centre > 0.5 else v[3:]
        else:
            share_centre = 1.0 if carrier == 'centre' else 0.0
            part = v
        along = float(np.abs(np.dot(part, khat)) ** 2 / max(np.sum(np.abs(part) ** 2), 1e-30))
        if w < 1e-9:
            kind = 'still'
        elif w / max(wh, 1e-30) > 1.9:
            kind = 'nogap'
        else:
            kind = 'gapped'
        out.append(dict(w=float(w), speed=float(w / kmag), share_centre=share_centre,
                        along=along, kind=kind))
    return out


def spin_band(kt=1.0, ktw=0.0, kroll=0.0, Isph=1.0, G=48):
    """Lowest and highest frequency of the spin-only waves over all wave
    vectors (grid of G^3 points in the repeating cell of wave vectors)."""
    q = TWO_PI * np.arange(G) / G
    Q = np.stack(np.meshgrid(q, q, q, indexing='ij'), -1).reshape(-1, 3)
    D = np.zeros((len(Q), 3, 3))
    for e, n in zip(E12, N12):
        cph = np.cos(Q @ e)
        P = np.eye(3) - np.outer(n, n)
        D += 0.5 * R_SPH ** 2 * ((kt * (2 + 2 * cph) + kroll * (2 - 2 * cph))[:, None, None] * P
                                 + (ktw * (2 - 2 * cph))[:, None, None] * np.outer(n, n))
    w2 = np.linalg.eigvalsh(D / Isph)
    lo = np.unravel_index(np.argmin(w2[:, 0]), (G, G, G))
    return float(np.sqrt(max(w2.min(), 0))), float(np.sqrt(w2.max())), [float(q[i]) for i in lo]


def part_polarizations():
    banner("W1. Small waves in the close packing: how many kinds, which have no gap\n"
           "    (a wave 'has no gap' if its frequency goes to zero for long waves, as light's does)")
    res = []
    sets = [
        ("rolling contact, k_n = k_t, solid spheres", dict(kn=1.0, kt=1.0, Isph=0.1)),
        ("rolling contact, k_n = 1.5 k_t, solid spheres", dict(kn=1.5, kt=1.0, Isph=0.1)),
        ("rolling contact, k_n = 10 k_t, solid spheres", dict(kn=10.0, kt=1.0, Isph=0.1)),
        ("rolling contact, k_n = k_t, hollow spheres", dict(kn=1.0, kt=1.0, Isph=1 / 6)),
        ("rolling contact with twist gripped, k_n = k_t", dict(kn=1.0, kt=1.0, ktw=1.0, Isph=0.1)),
        ("plain springs only (control: k_t = 0)", dict(kn=1.0, kt=0.0, Isph=0.1)),
        ("agree rule on the turns (control; spin only is toy1-3)", dict(kn=1.0, kt=0.0, ktw=4.0, kroll=4.0, Isph=0.1)),
    ]
    dirs = [("cube edge", (1, 0, 0)), ("face diagonal", (1, 1, 0)), ("body diagonal", (1, 1, 1))]
    for name, kw in sets:
        print(f"\n  {name}")
        for carrier in ('spin', 'centre', 'both'):
            line = []
            rec = dict(rule=name, carrier=carrier, by_direction={})
            for dname, kh in dirs:
                br = branches(carrier, kh, **kw)
                moving = [b for b in br if b['kind'] == 'nogap']
                still = [b for b in br if b['kind'] == 'still']
                gapped = [b for b in br if b['kind'] == 'gapped']
                nL = int(round(sum(b['along'] for b in moving)))
                nT = len(moving) - nL
                rec['by_direction'][dname] = dict(
                    travelling_no_gap=len(moving), along_travel=nL, across_travel=nT,
                    not_travelling=len(still), gapped=len(gapped),
                    speeds=[round(b['speed'], 4) for b in moving],
                    gaps=[round(b['w'], 4) for b in gapped])
                sp = ", ".join(f"{b['speed']:.3f}" for b in moving)
                line.append(f"{dname}: {len(moving)} no-gap ({nL} along, {nT} across) speeds [{sp}]"
                            f"; {len(gapped)} gapped; {len(still)} that do not travel")
            res.append(rec)
            print(f"    {carrier:6s} | " + "\n           | ".join(line))
    print("\n  Spin only, rolling contact: the whole band of frequencies (unit sqrt(k_t r^2 / I))")
    for label, kw in (("twist free", dict()), ("twist gripped", dict(ktw=1.0))):
        lo, hi, at = spin_band(kt=1.0, Isph=R_SPH ** 2, **kw)
        print(f"    {label:14s}: lowest {lo:.4f}, highest {hi:.4f}; lowest at wave vector {np.round(at, 3)}")
        res.append(dict(spin_band=label, lowest=lo, highest=hi, lowest_at=at))
    lo, hi, at = spin_band(kt=0.0, ktw=1.0, kroll=1.0, Isph=R_SPH ** 2)
    print(f"    agree rule    : lowest {lo:.4f}, highest {hi:.4f} (no gap)")
    res.append(dict(spin_band='agree', lowest=lo, highest=hi))
    return res


# ======================================================================
# W2: a pulse on a line of nodes meets a softer stretch (small signal)
# ======================================================================
def chain_run(Jb, phi, vel, T, dt=0.1):
    """Line of turning nodes, small-signal law: torque = Jb * difference."""
    def force(p):
        t = Jb * (p[1:] - p[:-1])
        f = np.zeros_like(p)
        f[:-1] += t
        f[1:] -= t
        return f
    f = force(phi)
    for _ in range(int(round(T / dt))):
        vel += 0.5 * dt * f / I
        phi += dt * vel
        f = force(phi)
        vel += 0.5 * dt * f / I
    return phi, vel


def chain_energy(Jb, phi, vel, lo, hi):
    """Energy held by nodes lo..hi-1 and the contacts between them."""
    k = 0.5 * I * np.sum(vel[lo:hi] ** 2)
    d = phi[1:] - phi[:-1]
    p = 0.5 * np.sum((Jb * d * d)[lo:hi - 1])
    return float(k + p)


def right_pulse(M, x0, sigma, amp):
    x = np.arange(M, dtype=float)
    phi = amp * np.exp(-(x - x0) ** 2 / (2 * sigma ** 2))
    c = np.sqrt(J / I)
    vel = c * amp * (x - x0) / sigma ** 2 * np.exp(-(x - x0) ** 2 / (2 * sigma ** 2))
    return phi, vel


def part_reflection():
    banner("W2. Reflection where the stiffness drops (line of nodes, small signal)\n"
           "    Left of the wall: stiffness 1. From the wall on: stiffness S. Inertia the same.\n"
           "    Wave impedance Z = sqrt(stiffness x inertia), so Z falls as sqrt(S).\n"
           "    Predicted reflection of the TORQUE: (sqrt S - 1) / (sqrt S + 1); of the ANGLE: the opposite sign.")
    res = []
    M, i0, x0, sig = 3000, 1500, 1000, 30.0
    print("       S   | torque reflection: measured  predicted | energy sent back: measured  predicted | energy check")
    for S in (1.0, 0.5, 0.25, 0.1, 0.01, 0.001, 0.0):
        Jb = np.ones(M - 1)
        Jb[i0:] = S
        phi, vel = right_pulse(M, x0, sig, 1e-3)
        E0 = chain_energy(Jb, phi, vel, 0, M)
        phi, vel = chain_run(Jb, phi, vel, 900.0)
        E1 = chain_energy(Jb, phi, vel, 0, M)
        left = phi[:i0 - 100]
        pk = left[np.argmax(np.abs(left))] / 1e-3              # signed angle reflection
        Eb = chain_energy(Jb, phi, vel, 0, i0) / E0
        pred = (np.sqrt(S) - 1) / (np.sqrt(S) + 1)
        print(f"    {S:6.3f} | {-pk:+18.4f}  {pred:+9.4f} | {Eb:18.4f}  {pred ** 2:9.4f} | {abs(E1 / E0 - 1):.1e}")
        res.append(dict(S=S, torque_reflection=float(-pk), predicted=float(pred),
                        energy_back=Eb, predicted_energy_back=float(pred ** 2),
                        energy_error=float(abs(E1 / E0 - 1))))
    print("\n    A THIN soft wall with normal stiffness again behind it: share of the pulse's energy that gets through")
    print("       S     wall thickness (contacts) | short pulse (length 10) | long pulse (length 30) | very long (100)")
    for S in (0.1, 0.01, 0.0):
        for wdt in (1, 3, 10):
            row = []
            for sg in (10.0, 30.0, 100.0):
                M2, j0 = 4000, 2000
                Jb = np.ones(M2 - 1)
                Jb[j0:j0 + wdt] = S
                phi, vel = right_pulse(M2, 1300, sg, 1e-3)
                E0 = chain_energy(Jb, phi, vel, 0, M2)
                phi, vel = chain_run(Jb, phi, vel, 1400.0 + 30 * wdt / max(np.sqrt(S), 0.05))
                row.append(chain_energy(Jb, phi, vel, j0 + wdt, M2) / E0)
            print(f"    {S:6.3f}   {wdt:10d}                 | {row[0]:22.4f} | {row[1]:21.4f} | {row[2]:.4f}")
            res.append(dict(thin_wall=True, S=S, thickness=wdt, through_short=row[0],
                            through_long=row[1], through_very_long=row[2]))
    return res


# ======================================================================
# W3: a wall the line made itself: one contact twisted past yield
# ======================================================================
def soft_chain_force(phi, form, xy):
    dlt = phi[1:] - phi[:-1]
    x = 2 * (1 - np.cos(dlt))
    S, F = T3.S_and_F(form, x, xy)
    t = S * np.sin(dlt)
    f = np.zeros_like(phi)
    f[:-1] += t
    f[1:] -= t
    return f, 0.5 * F, S


def part_self_wall():
    banner("W3. A wall the line made itself: one contact twisted past its yield angle (60 deg)\n"
           "    Bond-level strain law of toy3. The twisted contact is dead, the rest is unstrained:\n"
           "    that is a true resting state. A pulse of angle A comes in from the left.\n"
           "    'margin' = how far past yield the dead contact was twisted.")
    res = []
    M, i0, x0, sig, dt = 2400, 1200, 800, 30.0, 0.05
    xy = T3.x_yield(60)
    print("    form    margin  pulse A (deg) | pulse energy (J) | energy beyond the wall at the end (J) |"
          " contact at the end       | energy the wall gave up (J) | energy check")
    for form in ('linear', 'sharp'):
        for margin in (5.0, 20.0):
            for A in (0.5, 2.0, 3.0, 5.0, 12.0, 20.0, -5.0, -20.0):
                phi, vel = right_pulse(M, x0, sig, np.radians(A))
                twist = np.radians(60 + margin)
                phi[i0 + 1:] += twist
                f, eb, S = soft_chain_force(phi, form, xy)
                Ein = 0.5 * I * np.sum(vel ** 2) + eb[:i0].sum()
                E0 = 0.5 * I * np.sum(vel ** 2) + eb.sum()
                wall0 = eb[i0]
                for _ in range(int(round(900.0 / dt))):
                    vel += 0.5 * dt * f / I
                    phi += dt * vel
                    f, eb, S = soft_chain_force(phi, form, xy)
                    vel += 0.5 * dt * f / I
                E1 = 0.5 * I * np.sum(vel ** 2) + eb.sum()
                right = 0.5 * I * np.sum(vel[i0 + 1:] ** 2) + eb[i0 + 1:].sum()
                d_end = np.degrees(phi[i0 + 1] - phi[i0])
                state = "dead" if S[i0] <= 0 else "live"
                gave = wall0 - eb[i0]
                print(f"    {form:6s}  {margin:5.0f}  {A:+7.1f}       | {Ein:16.5f} | {right:37.5f} |"
                      f" {state}, twist {d_end:7.2f} deg | {gave:27.4f} | {abs(E1 / E0 - 1):.1e}")
                res.append(dict(form=form, margin_deg=margin, pulse_deg=A, pulse_energy=float(Ein),
                                energy_beyond=float(right), contact_end=state,
                                twist_end_deg=float(d_end), wall_energy_released=float(gave),
                                energy_error=float(abs(E1 / E0 - 1))))
    return res


# ======================================================================
# W4: what small waves see around a held hedgehog (graded operating point)
# ======================================================================
def tangent_basis(n):
    a = np.where(np.abs(n[:, [2]]) < 0.9, np.array([[0, 0, 1.0]]), np.array([[1.0, 0, 0]]))
    e1 = unit(np.cross(n, a))
    e2 = np.cross(n, e1)
    return np.stack([e1, e2], 1)                      # (N, 2, 3)


def bond_small_signal(d, form, xy):
    """Small-signal stiffness of one contact along its existing mismatch,
    d = cosine of the angle between the two arrows."""
    x = 2 * (1 - d)
    if form is None:
        return d, np.ones_like(d), np.zeros_like(d)
    S, _ = T3.S_and_F(form, x, xy)
    Sp = np.where((x < xy), -1.0 / xy, 0.0) if form == 'linear' else np.zeros_like(d)
    return S * d + 2 * Sp * (1 - d * d), S, Sp


def hessian(B, n, form=None, xy=None):
    """Stiffness matrix for small turns of the free arrows about the state n."""
    T = tangent_basis(n)
    free = np.where(B.free)[0]
    pos = -np.ones(B.n, int)
    pos[free] = np.arange(len(free))
    H = np.zeros((2 * len(free), 2 * len(free)))
    bi, bj = B.bonds[:, 0], B.bonds[:, 1]
    d = np.einsum('ij,ij->i', n[bi], n[bj])
    _, S, Sp = bond_small_signal(d, form, xy)
    for b in range(len(bi)):
        i, j = bi[b], bj[b]
        pi, pj = pos[i], pos[j]
        gi = T[i] @ n[j]
        gj = T[j] @ n[i]
        if pi >= 0:
            H[2 * pi:2 * pi + 2, 2 * pi:2 * pi + 2] += S[b] * d[b] * np.eye(2) + 2 * Sp[b] * np.outer(gi, gi)
        if pj >= 0:
            H[2 * pj:2 * pj + 2, 2 * pj:2 * pj + 2] += S[b] * d[b] * np.eye(2) + 2 * Sp[b] * np.outer(gj, gj)
        if pi >= 0 and pj >= 0:
            blk = -S[b] * (T[i] @ T[j].T) + 2 * Sp[b] * np.outer(gi, gj)
            H[2 * pi:2 * pi + 2, 2 * pj:2 * pj + 2] += blk
            H[2 * pj:2 * pj + 2, 2 * pi:2 * pi + 2] += blk.T
    return H, free


def part_graded(R=7):
    banner(f"W4. What a small wave meets around a HELD hedgehog (block radius {R}, skin held)\n"
           "    Small-signal stiffness of each contact at its working point, against distance from the core,\n"
           "    and the slowest small vibrations of the whole pattern (frequency in units sqrt(J / I)).")
    res = []
    B = T3.SoftBlock(R)
    c0 = np.array([0.5, 0.5, 0.5])
    cases = [("plain cosine law", None, None), ("linear fall-off, yield 120 deg", 'linear', 120),
             ("linear fall-off, yield 90 deg", 'linear', 90), ("linear fall-off, yield 60 deg", 'linear', 60)]
    # reference: all arrows parallel
    nU = np.tile(np.array([0, 0, 1.0]), (B.n, 1))
    HU, free = hessian(B, nU)
    wU = np.sqrt(np.clip(np.linalg.eigvalsh(HU), 0, None) / I)
    print(f"    reference, all arrows parallel: slowest vibrations {np.round(wU[:6:2], 4)}, fastest {wU[-1]:.4f}")
    res.append(dict(case='uniform', lowest=[float(v) for v in wU[:6]], highest=float(wU[-1])))
    bi, bj = B.bonds[:, 0], B.bonds[:, 1]
    mid = 0.5 * (B.pos[bi] + B.pos[bj])
    rb = np.linalg.norm(mid - c0, axis=1) / np.sqrt(2)          # in spacings
    edges = [0, 0.75, 1.25, 1.75, 2.5, 3.5, 5.0]
    for name, form, th in cases:
        xy = None if form is None else T3.x_yield(th)
        n = B.hedgehog(c0)
        if form is None:
            n, _ = B.relax(n)
        else:
            n, _ = B.soft_relax(n, 'bond', form, xy)
        d = np.einsum('ij,ij->i', n[bi], n[bj])
        ks, S, _ = bond_small_signal(d, form, xy)
        H, free = hessian(B, n, form, xy)
        ev, vec = np.linalg.eigh(H)
        w = np.sign(ev) * np.sqrt(np.abs(ev) / I)
        nneg = int((ev < -1e-9).sum())
        rf = np.linalg.norm(B.pos[free] - c0, axis=1) / np.sqrt(2)
        print(f"\n    {name}: winding kept {sorted(B.where(n))[0][2] if B.where(n) else 0}, "
              f"dead contacts {int((S <= 0).sum()) if form else 0}, "
              f"contacts with NEGATIVE small-signal stiffness {int((ks < 0).sum())}, "
              f"unstable vibrations {nneg}")
        prof = []
        for a, b in zip(edges[:-1], edges[1:]):
            sel = (rb >= a) & (rb < b)
            if sel.any():
                ang = np.degrees(np.arccos(np.clip(d[sel], -1, 1))).mean()
                prof.append((0.5 * (a + b), ang, ks[sel].mean(), ks[sel].min()))
        print("      distance from core (spacings) : " + "  ".join(f"{p[0]:6.2f}" for p in prof))
        print("      mean angle between neighbours : " + "  ".join(f"{p[1]:6.1f}" for p in prof))
        print("      mean small-signal stiffness   : " + "  ".join(f"{p[2]:6.3f}" for p in prof))
        print("      lowest small-signal stiffness : " + "  ".join(f"{p[3]:6.3f}" for p in prof))
        modes = []
        for a in range(4):
            amp = (vec[:, a].reshape(-1, 2) ** 2).sum(1)
            modes.append((float(w[a]), float((amp * rf).sum() / amp.sum()),
                          float(1.0 / (amp ** 2).sum() / len(amp))))
        print("      slowest vibrations (frequency, mean distance from core in spacings, share of nodes taking part):")
        print("        " + "; ".join(f"{m[0]:.4f}, {m[1]:.2f}, {100 * m[2]:.0f}%" for m in modes))
        res.append(dict(case=name, unstable=nneg, negative_contacts=int((ks < 0).sum()),
                        dead=int((S <= 0).sum()) if form else 0,
                        profile=[[float(v) for v in p] for p in prof], modes=modes))
    return res


# ======================================================================
# PART "time": do the windings hold once things can move
# ======================================================================
# ---------- ring of free frames (unit quaternions), agree rule, cosine law
def ring_init(N, eta_deg, w1=0.0, w2=0.0, noise=0.0, vnoise=0.0):
    eta = np.radians(eta_deg)
    t = TWO_PI * np.arange(N) / N
    z1 = np.cos(eta) * np.exp(2j * t)
    z2 = np.sin(eta) * np.exp(3j * t)
    Q = np.stack([z1.real, z1.imag, z2.real, z2.imag], 1)
    v1, v2 = -1j * w1 * z1, -1j * w2 * z2
    V = np.stack([v1.real, v1.imag, v2.real, v2.imag], 1)
    if noise:
        Q = Q + noise * rng.normal(size=Q.shape)
    if vnoise:
        V = V + vnoise * rng.normal(size=V.shape)
    return tidy(Q, V)


def ring_counts(Q):
    z1 = Q[:, 0] + 1j * Q[:, 1]
    z2 = Q[:, 2] + 1j * Q[:, 3]
    d1 = np.angle(np.roll(z1, -1) * np.conj(z1))
    d2 = np.angle(np.roll(z2, -1) * np.conj(z2))
    return int(np.rint(d1.sum() / TWO_PI)), int(np.rint(d2.sum() / TWO_PI))


def ring_energy(Q, V):
    return float(np.sum(1 - np.einsum('ij,ij->i', Q, np.roll(Q, -1, 0))) + 0.5 * I * np.sum(V * V))


def ring_run(Q, V, T, dt=0.05, every=10):
    """Returns (time of first loss of the (2,3) or None, share of samples that
    read (2,3), largest relative energy error, largest change of mean |z2|^2)."""
    E0 = ring_energy(Q, V)
    s0 = float(np.mean(Q[:, 2] ** 2 + Q[:, 3] ** 2))
    f = tangent(Q, np.roll(Q, 1, 0) + np.roll(Q, -1, 0))
    t_loss, good, tot, eerr, ds = None, 0, 0, 0.0, 0.0
    nst = int(round(T / dt))
    for it in range(1, nst + 1):
        V = V + 0.5 * dt * f / I
        Q, V = drift(Q, V, dt)
        f = tangent(Q, np.roll(Q, 1, 0) + np.roll(Q, -1, 0))
        V = V + 0.5 * dt * f / I
        if it % every == 0:
            if it % (100 * every) == 0:
                Q, V = tidy(Q, V)
            ok = ring_counts(Q) == (2, 3)
            tot += 1
            good += ok
            if not ok and t_loss is None:
                t_loss = it * dt
            eerr = max(eerr, abs(ring_energy(Q, V) / E0 - 1))
            ds = max(ds, abs(float(np.mean(Q[:, 2] ** 2 + Q[:, 3] ** 2)) - s0))
    return t_loss, good / tot, eerr, ds


def turning_rate(N):
    a, b = 2 * TWO_PI / N, 3 * TWO_PI / N
    return float(np.sqrt(2 * J * (np.cos(a) - np.cos(b)) / I))


def part_ring_time(sizes=(7, 8, 9, 10, 11, 12, 13, 16, 24, 40)):
    res = []
    banner("T1. The (2,3) on a ring of free frames, with inertia, STARTED AT REST\n"
           "    (cosine law, even (2,3) at 45 deg tilt plus noise of 0.001; 5 runs of 400 time units each)")
    print("     N | runs that lost the (2,3) | time of first loss (mean) | share of later readings that say (2,3) | energy check")
    for N in sizes:
        tl, sh, ee = [], [], []
        for s in range(5):
            Q, V = ring_init(N, 45, noise=1e-3)
            t, g, e, _ = ring_run(Q, V, 400.0)
            if t is not None:
                tl.append(t)
            sh.append(g)
            ee.append(e)
        after = np.mean([max(0.0, (g * 400 - (t or 400)) / max(400 - (t or 400), 1e-9)) for g, t in zip(sh, tl + [None] * 5)])
        print(f"    {N:2d} | {len(tl)}/5                      | {np.mean(tl) if tl else float('nan'):10.1f}                | "
              f"{100 * after:6.1f}%                                | {max(ee):.1e}")
        res.append(dict(test='rest', N=N, lost=len(tl), mean_loss_time=float(np.mean(tl)) if tl else None,
                        share_23_after=float(after), energy_error=float(max(ee))))

    banner("T2. The same ring TURNING. Exact solutions of the toy's equations exist whenever the two phases\n"
           "    turn at steady rates w1 (2-turn phase) and w2 (3-turn phase) with\n"
           "        I (w2^2 - w1^2) = 2 J (cos a - cos b),   a = 2*360/N,  b = 3*360/N,\n"
           "    at any tilt. Write w1 = x * wc, where wc is the rate that works with w1 = 0.\n"
           "    x = 0: only the 3-turn phase turns. x > 0: both turn the same way. x < 0: opposite ways.\n"
           "    Tilt 45 deg, noise 0.001, 2 runs of 800 time units. Entry: runs that kept the (2,3) throughout\n"
           "    (and, if any did not, the earliest loss time).")
    xs = (0.0, 1.0, 2.0, 3.0, 5.0, 10.0, -2.0)
    print("     N    wc   | " + "  ".join(f"x={x:+5.1f}  " for x in xs) + "| worst energy check")
    for N in sizes:
        wc = turning_rate(N)
        row, eem = [], 0.0
        for x in xs:
            w1 = x * wc
            w2 = float(np.sqrt(w1 * w1 + wc * wc))
            dt = min(0.05, 0.25 / w2)
            k, first = 0, None
            for s in range(2):
                Q, V = ring_init(N, 45, w1=w1, w2=w2, noise=1e-3)
                t, g, e, ds = ring_run(Q, V, 800.0, dt=dt)
                k += t is None
                eem = max(eem, e)
                if t is not None:
                    first = t if first is None else min(first, t)
            row.append(f"{k}/2" + (f" ({first:5.0f})" if first is not None else "        "))
            res.append(dict(test='turning', N=N, x=x, w1=w1, w2=w2, kept=k, of=2, first_loss=first))
        print(f"    {N:2d}  {wc:.4f} | " + " ".join(row) + f" | {eem:.1e}")

    banner("T2b. Knocks, other tilts and a wrong rate, for turning rings that held in T2\n"
           "     (3 runs of 1000 time units each; entry = runs that kept the (2,3))")
    print("     N   x  | knock 1 deg  5 deg  15 deg  30 deg | tilt 20 deg  70 deg | w2 set 10% too slow  10% too fast")
    for N, x in ((16, 3.0), (24, 2.0), (24, 5.0), (40, 2.0), (10, 5.0), (10, 10.0)):
        wc = turning_rate(N)
        w1 = x * wc
        w2 = float(np.sqrt(w1 * w1 + wc * wc))
        dt = min(0.05, 0.25 / w2)
        row = []
        for label, kw in (("k1", dict(noise=np.radians(1) / np.sqrt(3))), ("k5", dict(noise=np.radians(5) / np.sqrt(3))),
                          ("k15", dict(noise=np.radians(15) / np.sqrt(3))), ("k30", dict(noise=np.radians(30) / np.sqrt(3))),
                          ("t20", dict(eta=20)), ("t70", dict(eta=70)),
                          ("slow", dict(f2=0.9)), ("fast", dict(f2=1.1))):
            k = 0
            for s in range(3):
                Q, V = ring_init(N, kw.get('eta', 45), w1=w1, w2=w2 * kw.get('f2', 1.0), noise=kw.get('noise', 1e-3))
                t, g, e, ds = ring_run(Q, V, 1000.0, dt=dt)
                k += t is None
            row.append(k)
            res.append(dict(test='turning_checks', N=N, x=x, case=label, kept=k, of=3))
        print(f"    {N:2d} {x:4.1f} |       {row[0]}/3    {row[1]}/3    {row[2]}/3     {row[3]}/3   |"
              f"      {row[4]}/3     {row[5]}/3   |        {row[6]}/3              {row[7]}/3")

    banner("T2c. Short rings, 7 to 12 (10 is the shortest ring of the srs net), turning with x = 5,\n"
           "     at lopsided tilts (a small tilt puts little weight on the 3-turn phase).\n"
           "     2 runs of 800 time units; entry = runs that kept the (2,3); in brackets the largest\n"
           "     3-phase step in degrees (360 * 3 / N) and the weight of the 3-turn phase, sin^2(tilt).")
    print("     N  (3-phase step) | tilt 10 deg (0.03)  20 deg (0.12)  30 deg (0.25)  45 deg (0.50)")
    for N in (7, 8, 9, 10, 11, 12):
        wc = turning_rate(N)
        w1 = 5.0 * wc
        w2 = float(np.sqrt(w1 * w1 + wc * wc))
        dt = min(0.05, 0.25 / w2)
        row = []
        for eta in (10, 20, 30, 45):
            k = 0
            for s in range(2):
                Q, V = ring_init(N, eta, w1=w1, w2=w2, noise=1e-3)
                t, g, e, ds = ring_run(Q, V, 800.0, dt=dt)
                k += t is None
            row.append(k)
            res.append(dict(test='short_rings', N=N, x=5.0, tilt=eta, kept=k, of=2))
        print(f"    {N:2d}  ({1080 / N:5.1f} deg)     |      " + "              ".join(f"{k}/2" for k in row))
    return res


# ---------- the turning ring touching an outside medium that carries waves away
def part_ring_leak(N=24, M=160, sponge=60, T=3000.0):
    banner(f"T3. LEAK. A turning (2,3) (N = {N}, tilt 45 deg) with every ring node also touching one line of\n"
           f"    {M} outside nodes at rest (same agree rule, coupling g to the ring). The far end of every line\n"
           "    soaks up whatever arrives (an outgoing-wave boundary). A line of nodes can carry waves only up\n"
           "    to the frequency 2 sqrt(J / I) = 2. Two turning rates are tried: one inside that range (x = 2)\n"
           "    and one above it (x = 5).")
    res = []
    wc = turning_rate(N)
    gam = np.zeros(M + 1)
    j = np.arange(M + 1)
    gam[j > M - sponge] = 0.25 * ((j[j > M - sponge] - (M - sponge)) / sponge) ** 2
    gam = gam[None, :, None]
    print("      x   w1    w2     g   | (2,3) lost at time | turns before loss | loss rate of turning momentum: measured, g^2/w2^2 |"
          " share of the ring's energy gone by then | energy check")
    for x in (2.0, 5.0):
        w1 = x * wc
        w2 = float(np.sqrt(w1 * w1 + wc * wc))
        dt = min(0.05, 0.25 / w2)
        for g in (0.0, 0.03, 0.1, 0.3, 1.0):
            Q, V = ring_init(N, 45, w1=w1, w2=w2, noise=1e-3)
            X = np.repeat(Q[:, None, :], M + 1, axis=1)
            U = np.zeros_like(X)
            U[:, 0] = V

            def force(X):
                F = np.zeros_like(X)
                F[:, 0] = np.roll(X[:, 0], 1, 0) + np.roll(X[:, 0], -1, 0) + g * X[:, 1]
                F[:, 1] = g * X[:, 0] + X[:, 2]
                F[:, 2:M] = X[:, 1:M - 1] + X[:, 3:M + 1]
                F[:, M] = X[:, M - 1]
                return tangent(X, F)

            def energy(X, U):
                e = np.sum(1 - np.einsum('ij,ij->i', X[:, 0], np.roll(X[:, 0], -1, 0)))
                e += g * np.sum(1 - np.einsum('ij,ij->i', X[:, 0], X[:, 1]))
                e += np.sum(1 - np.einsum('ijk,ijk->ij', X[:, 1:M], X[:, 2:M + 1]))
                return float(e + 0.5 * I * np.sum(U * U))

            def L2(X, U):
                return float(I * np.sum(X[:, 0, 2] * U[:, 0, 3] - X[:, 0, 3] * U[:, 0, 2]))

            E0 = energy(X, U)

            def ring_e(X, U):
                return float(np.sum(1 - np.einsum('ij,ij->i', X[:, 0], np.roll(X[:, 0], -1, 0)))
                             + 0.5 * I * np.sum(U[:, 0] ** 2))

            Er0 = ring_e(X, U)
            absorbed = 0.0
            f = force(X)
            t_loss, Ls = None, []
            damp = np.exp(-gam * dt / 2)
            for it in range(1, int(round(T / dt)) + 1):
                k0 = 0.5 * I * np.sum(U * U)
                U = U * damp
                absorbed += k0 - 0.5 * I * np.sum(U * U)
                U = U + 0.5 * dt * f / I
                X, U = drift(X, U, dt)
                f = force(X)
                U = U + 0.5 * dt * f / I
                k0 = 0.5 * I * np.sum(U * U)
                U = U * damp
                absorbed += k0 - 0.5 * I * np.sum(U * U)
                if it % 20 == 0:
                    Ls.append((it * dt, L2(X, U)))
                    if t_loss is None and ring_counts(X[:, 0]) != (2, 3):
                        t_loss = it * dt
                        break
                if it % 2000 == 0:
                    X, U = tidy(X, U)
            Ls = np.array(Ls)
            t_end = Ls[-1, 0]
            sel = (Ls[:, 0] > 0.1 * t_end) & (Ls[:, 0] < 0.7 * t_end) & (np.abs(Ls[:, 1]) > 1e-9)
            rate = float(-np.polyfit(Ls[sel, 0], np.log(np.abs(Ls[sel, 1])), 1)[0]) if sel.sum() > 5 else float('nan')
            err = abs((energy(X, U) + absorbed) / E0 - 1)
            lost_share = 1 - ring_e(X, U) / Er0
            print(f"    {x:4.1f} {w1:.3f} {w2:.3f} {g:5.2f} | {str(round(t_loss, 1)) if t_loss else 'kept to ' + str(int(T)):18s} | "
                  f"{t_end * w2 / TWO_PI:17.0f} | {rate:26.2e}, {g * g / w2 ** 2:9.2e}        |"
                  f" {100 * lost_share:22.2f}% | {err:.1e}")
            res.append(dict(x=x, w1=w1, w2=w2, g=g, t_loss=t_loss, turns=float(t_end * w2 / TWO_PI), loss_rate=rate,
                            predicted_rate=float(g * g / w2 ** 2), ring_energy_lost_share=float(lost_share),
                            energy_error=float(err)))
    return res


# ---------- arrows that can also spin about themselves (tops)
def spin_turn(n, v, ang):
    """Turn the velocities about their own arrows by the angles ang."""
    n = n / np.linalg.norm(n, axis=-1, keepdims=True)
    v = tangent(n, v)
    return v * np.cos(ang) + np.cross(n, v) * np.sin(ang)


TET = unit(np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]]))
TET_FACES = []
for _f in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
    a, b, c = TET[list(_f)]
    TET_FACES.append(_f if np.dot(np.cross(b - a, c - a), a) > 0 else (_f[0], _f[2], _f[1]))
TET_FACES = np.array(TET_FACES)


def tet_winding(n):
    return int(np.rint(T2.Block._solid(n, TET_FACES).sum() / (4 * np.pi)))


def four_run(S, T=2000.0, dt=0.02, noise=1e-3, knock_deg=0.0):
    n = TET.copy()
    sig = noise if not knock_deg else np.radians(knock_deg) / np.sqrt(2)
    n = unit(n + sig * rng.normal(size=n.shape))
    v = np.zeros_like(n)
    ang = S * dt / (2 * I)

    def force(n):
        return tangent(n, n.sum(0)[None, :] - n)

    def energy(n, v):
        m = n.sum(0)
        return float(8 - 0.5 * m @ m + 0.5 * I * np.sum(v * v))

    E0 = energy(n, v)
    f = force(n)
    mmax, good, tot, eerr = 0.0, 0, 0, 0.0
    for it in range(1, int(round(T / dt)) + 1):
        v = v + 0.5 * dt * f / I
        if S:
            v = spin_turn(n, v, ang)
        n, v = drift(n, v, dt)
        if S:
            v = spin_turn(n, v, ang)
        n, v = tidy(n, v)
        f = force(n)
        v = v + 0.5 * dt * f / I
        if it % 25 == 0:
            mmax = max(mmax, float(np.linalg.norm(n.sum(0))))
            good += tet_winding(n) == 1
            tot += 1
            eerr = max(eerr, abs(energy(n, v) / E0 - 1))
    return mmax, good / tot, eerr


def part_four_time():
    res = []
    banner("T4/T5. Four touching arrows, outward (the four-node hedgehog), each also SPINNING about its own\n"
           "       arrow with spin S (S = 0: no spin, started at rest). The agree rule acts on the arrows only,\n"
           "       so the spin is kept. Noise 0.001. 2000 time units. |M| = length of the sum of the four\n"
           "       arrows: 0 for the hedgehog, 4 when all point one way. Estimate of where it should start to\n"
           "       hold: S^2 > (8/3) I J, that is S > 1.63 (the spin pairs each of the three falling directions\n"
           "       with a neutral one; the stiffness of a falling direction is -(8/3) J).")
    print("       S   | largest |M| reached | share of the time the four still wrap once | energy check")
    for S in (0.0, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 10.0, 20.0):
        m, g, e = four_run(S)
        print(f"    {S:6.1f} | {m:19.4f} | {100 * g:6.1f}%                                    | {e:.1e}")
        res.append(dict(test='four', S=S, max_M=m, share_wrapped=g, energy_error=e))
    print("\n    Knocks (every arrow turned by a random angle of the given r.m.s. size; 3 runs; entry = runs that\n"
          "    stayed wrapped once for all 1000 time units, and the largest |M| seen)")
    print("       S   |   5 deg          15 deg         30 deg")
    for S in (2.0, 4.0, 10.0, 20.0):
        row = []
        for kd in (5, 15, 30):
            k, mm = 0, 0.0
            for s in range(3):
                m, g, e = four_run(S, T=1000.0, knock_deg=kd)
                k += g == 1.0
                mm = max(mm, m)
            row.append(f"{k}/3 (|M| {mm:.2f})")
            res.append(dict(test='four_knock', S=S, knock_deg=kd, kept=k, of=3, max_M=mm))
        print(f"    {S:6.1f} | " + "   ".join(row))
    return res


# ---------- arrow dynamics on a block of the close packing
class Lattice:
    """Arrows with inertia on a toy2/toy3 block. Options: strain law of toy3
    (bond level), spin about the own arrow for chosen nodes, an absorbing
    outer layer, a held skin."""

    def __init__(self, B, form=None, xy=None, spin=None, sponge=0.0, width=2.5, hold_skin=False):
        self.B, self.form, self.xy = B, form, xy
        self.present = B.nb < B.n
        self.spin = spin
        r = np.linalg.norm(B.pos - B.centre, axis=1)
        self.r = r
        self.gam = sponge * np.clip((r - (B.R - width)) / width, 0, 1) ** 2
        self.fixed = B.skin.copy() if hold_skin else np.zeros(B.n, bool)
        self.absorbed = 0.0

    def force(self, n):
        ext = np.vstack([n, np.zeros((1, 3))])
        nbv = ext[self.B.nb]
        if self.form is None:
            h = nbv.sum(1)
            E = 0.5 * (self.present.sum() - np.einsum('ij,ij->', n, h))
        else:
            d = np.einsum('ni,nki->nk', n, nbv)
            x = 2 * (1 - d) * self.present
            S, F = T3.S_and_F(self.form, x, self.xy)
            S = S * self.present
            h = (S[:, :, None] * nbv).sum(1)
            E = 0.25 * (F * self.present).sum()
        return tangent(n, h), float(E)

    def kinetic(self, v):
        return float(0.5 * I * np.sum(v * v))

    def run(self, n, v, T, dt=0.04, every=25, watch=None, skin_fn=None):
        """Leapfrog. watch(t, n, v, E) is called every `every` steps; if it
        returns True the run stops. skin_fn(t) -> arrows for the held nodes."""
        f, E = self.force(n)
        damp = np.exp(-self.gam * dt / 2)[:, None] if self.gam.any() else None
        ang = None if self.spin is None else (self.spin * dt / (2 * I))[:, None]
        nst = int(round(T / dt))
        for it in range(1, nst + 1):
            if damp is not None:
                k0 = self.kinetic(v)
                v = v * damp
                self.absorbed += k0 - self.kinetic(v)
            v = v + 0.5 * dt * f / I
            v[self.fixed] = 0
            if ang is not None:
                v = spin_turn(n, v, ang)
            n, v = drift(n, v, dt)
            if skin_fn is not None:
                n[self.fixed] = skin_fn(it * dt)
            if ang is not None:
                v = spin_turn(n, v, ang)
            n, v = tidy(n, v)
            f, E = self.force(n)
            v = v + 0.5 * dt * f / I
            v[self.fixed] = 0
            if damp is not None:
                k0 = self.kinetic(v)
                v = v * damp
                self.absorbed += k0 - self.kinetic(v)
            if watch is not None and it % every == 0:
                if watch(it * dt, n, v, E):
                    break
        return n, v, E


def core_tet(B):
    t0 = int(np.argmin(np.linalg.norm(B.tet_c - B.centre, axis=1)))
    return t0, B.tets[t0]


def part_core_spin_leak(R=7):
    banner(f"T6. LEAK in three dimensions. Block of radius {R}; all arrows point one way except the four core\n"
           "    arrows, which point outward and spin about themselves with spin S. Nothing is held: the outer\n"
           "    layer soaks up waves. (Without spin this start lost its winding in one sweep in toy2.)")
    res = []
    B = T3.SoftBlock(R)
    t0, four = core_tet(B)
    print(f"    block: {B.n} nodes")
    print("       S   | core stopped wrapping at time | energy at start | soaked up by the end | left at the end | energy check")
    for S in (0.0, 2.0, 4.0, 8.0, 16.0, 32.0):
        n = np.tile(np.array([0, 0, 1.0]), (B.n, 1))
        n[four] = unit(B.pos[four] - B.tet_c[t0])
        n = unit(n + 1e-3 * rng.normal(size=n.shape))
        v = np.zeros_like(n)
        spin = np.zeros(B.n)
        spin[four] = S
        L = Lattice(B, spin=spin, sponge=0.6)
        _, E0 = L.force(n)
        state = dict(t=None)

        def watch(t, n_, v_, E_):
            wt, _ = B.windings(n_)
            if wt[t0] != 1 and state['t'] is None:
                state['t'] = t
            return False

        dt = min(0.04, 0.4 / max(S, 1e-9))
        n, v, E = L.run(n, v, 300.0, dt=dt, watch=watch)
        err = abs((E + L.kinetic(v) + L.absorbed) / E0 - 1)
        tl = state['t']
        print(f"    {S:6.1f} | {str(round(tl, 1)) if tl else 'still wrapped at 300':29s} | {E0:15.3f} | {L.absorbed:20.3f} |"
              f" {E + L.kinetic(v):15.3f} | {err:.1e}")
        res.append(dict(S=S, t_loss=tl, E0=E0, absorbed=float(L.absorbed), left=float(E + L.kinetic(v)),
                        energy_error=float(err)))
    return res


# ======================================================================
# PART "field": far field held or free; push test
# ======================================================================
def loglog_slope(x, y):
    return float(np.polyfit(np.log(x), np.log(y), 1)[0])


def part_far_field(R=10, Rfree=8):
    res = {}
    banner(f"F1. The far field of the hedgehog, HELD (static; block radius {R}, plain cosine law)\n"
           "    Three things are measured against distance r from the core (in spacings):\n"
           "      the angle between neighbouring arrows (the strain of the toy's energy);\n"
           "      the patch of the sphere of directions covered by the three arrows on one wall\n"
           "        (the 'flux' of the winding: it must add up to the whole sphere on every closed shell);\n"
           "      what each shell of thickness half a spacing holds: pair energy, and flux squared.")
    B = T3.SoftBlock(R)
    c0 = np.array([0.5, 0.5, 0.5])
    n, _ = B.relax(B.hedgehog(c0))
    bi, bj = B.bonds[:, 0], B.bonds[:, 1]
    rb = np.linalg.norm(0.5 * (B.pos[bi] + B.pos[bj]) - c0, axis=1) / np.sqrt(2)
    d = np.clip(np.einsum('ij,ij->i', n[bi], n[bj]), -1, 1)
    ang = np.arccos(d)
    F = B.tet_faces.reshape(-1, 3)
    om = np.abs(B._solid(n, F))
    rw = np.linalg.norm(B.pos[F].mean(1) - c0, axis=1) / np.sqrt(2)
    rmax = 0.8 * R / np.sqrt(2)
    sb = (rb > 1.5) & (rb < rmax)
    sw = (rw > 1.5) & (rw < rmax)
    sl_ang = loglog_slope(rb[sb], ang[sb])
    sl_flux = loglog_slope(rw[sw], om[sw])
    edges = np.arange(1.0, rmax + 0.01, 0.5)
    rows = []
    for a, b in zip(edges[:-1], edges[1:]):
        rows.append((0.5 * (a + b), float(np.degrees(ang[(rb >= a) & (rb < b)].mean())),
                     float(om[(rw >= a) & (rw < b)].mean()),
                     float((1 - d)[(rb >= a) & (rb < b)].sum()), float((om ** 2)[(rw >= a) & (rw < b)].sum())))
    print("      r (spacings)        : " + " ".join(f"{r[0]:7.2f}" for r in rows))
    print("      neighbour angle, deg: " + " ".join(f"{r[1]:7.2f}" for r in rows))
    print("      flux per wall       : " + " ".join(f"{r[2]:7.4f}" for r in rows))
    print("      pair energy in shell: " + " ".join(f"{r[3]:7.2f}" for r in rows))
    print("      flux^2 in shell     : " + " ".join(f"{r[4]:7.4f}" for r in rows))
    rr = np.array([r[0] for r in rows])
    keep = rr > 1.5
    sl_pair = loglog_slope(rr[keep], np.array([r[3] for r in rows])[keep])
    sl_f2 = loglog_slope(rr[keep], np.array([r[4] for r in rows])[keep])
    print(f"\n    fitted powers of r:  neighbour angle {sl_ang:+.2f}   flux per wall {sl_flux:+.2f}"
          f"   pair energy per shell {sl_pair:+.2f}   flux^2 per shell {sl_f2:+.2f}")
    print("    (Coulomb's field falls as r^-2 and its energy per shell as r^-2, so that the energy outside r falls as 1/r.)")
    res['held'] = dict(R=R, slope_angle=sl_ang, slope_flux=sl_flux, slope_pair_shell=sl_pair,
                       slope_flux2_shell=sl_f2, shells=rows)

    banner(f"F1b. The same hedgehog with the far field LET GO (block radius {Rfree}; nothing held, the outer layer\n"
           "     soaks up waves; inertia on). Does it settle into another profile, or leave?")
    B = T3.SoftBlock(Rfree)
    n, _ = B.relax(B.hedgehog(c0))
    n = unit(n + 1e-3 * rng.normal(size=n.shape))
    v = np.zeros_like(n)
    L = Lattice(B, sponge=0.6)
    _, E0 = L.force(n)
    bi, bj = B.bonds[:, 0], B.bonds[:, 1]
    rb = np.linalg.norm(0.5 * (B.pos[bi] + B.pos[bj]) - c0, axis=1) / np.sqrt(2)
    sb = (rb > 1.5) & (rb < 0.6 * Rfree / np.sqrt(2))
    log = []
    state = dict(t=None)

    def watch(t, n_, v_, E_):
        w = B.where(n_)
        tot = sum(abs(x[2]) for x in w)
        dist = max((np.linalg.norm(np.array(x[1]) - c0) for x in w), default=0.0) / np.sqrt(2)
        dd = np.clip(np.einsum('ij,ij->i', n_[bi[sb]], n_[bj[sb]]), -1, 1)
        a_ = np.arccos(dd)
        sl = loglog_slope(rb[sb][a_ > 1e-6], a_[a_ > 1e-6]) if (a_ > 1e-6).sum() > 10 else float('nan')
        log.append((t, tot, dist, E_, L.kinetic(v_), sl))
        if tot == 0 and state['t'] is None:
            state['t'] = t
        return False

    n, v, E = L.run(n, v, 300.0, watch=watch, every=25)
    print("      time | gaps holding a winding | their distance from the centre (spacings) | stored energy | power of r"
          " in the neighbour angle (inner part)")
    marks = [1, 5, 10, 20, 40, 60, 80, 100, 150, 200, 300]
    for m in marks:
        row = min(log, key=lambda q: abs(q[0] - m))
        print(f"    {row[0]:6.0f} | {row[1]:22d} | {row[2]:41.2f} | {row[3]:13.3f} | {row[5]:+.2f}")
    err = abs((E + L.kinetic(v) + L.absorbed) / E0 - 1)
    print(f"    winding gone from the block at time {state['t']}; crossing time of the block = radius / c = {Rfree / 2:.1f};"
          f" energy at start {E0:.2f}, left at the end {E + L.kinetic(v):.3f}; energy check {err:.1e}")
    res['free'] = dict(R=Rfree, t_gone=state['t'], E0=E0, left=float(E + L.kinetic(v)), energy_error=float(err),
                       log=[[float(x) for x in q] for q in log[::10]])
    return res


def part_push():
    res = {}
    c2 = 4 * J / I                                    # c^2 in toy2's coordinates (spacing sqrt 2)
    banner("F2. PUSH TEST for emergent inertia. Held hedgehog (plain cosine law).\n"
           "    (i) Slow-motion inertia M: move the holding pattern by a tiny step either way, let the inside settle,\n"
           "        and add up I * (change of each arrow per unit move)^2 over all nodes. Then the kinetic energy at\n"
           "        speed v is (1/2) M v^2. Compare M with (stored energy E) / c^2.")
    c0 = np.array([0.5, 0.5, 0.5])
    dlt = 0.01
    print("     block radius  direction   offset | stored energy E |     M    | M c^2 / E | share of M carried by the held skin")
    rows = []
    for R in (6, 8, 10):
        B = T3.SoftBlock(R)
        for dname, dirn in (("cube edge", np.array([1.0, 0, 0])), ("generic", T2.GENERIC)):
            for off in (0.0, 0.08):
                c = c0 + off * dirn
                n0, _ = B.relax(B.hedgehog(c), tol=1e-11)

                def at(cc):
                    st = n0.copy()
                    st[B.skin] = B.hedgehog(cc)[B.skin]
                    return B.relax(st, tol=1e-11)[0]

                dn = (at(c + dlt * dirn) - at(c - dlt * dirn)) / (2 * dlt)
                M = I * float(np.sum(dn * dn))
                Ms = I * float(np.sum(dn[B.skin] ** 2))
                E = B.energy(n0)
                print(f"     {R:6d}       {dname:10s} {off:5.2f}  | {E:15.3f} | {M:8.3f} | {M * c2 / E:9.4f} | {Ms / M:.3f}")
                rows.append(dict(R=R, direction=dname, offset=off, E=E, M=M, ratio=M * c2 / E, skin_share=Ms / M))
    res['slow_motion'] = rows

    banner("    (ii) The same in time: the holding pattern is driven along the generic direction, ramping up to a\n"
           "         steady speed v, and the kinetic energy of the inside is compared with (1/2) M_inside v^2\n"
           "         before the core's first hop. Then the push goes on for two lattice units.")
    B = T3.SoftBlock(6)
    dirn = T2.GENERIC
    rows = []
    for v0 in (0.01, 0.02, 0.05, 0.2):
        Tr = 40.0

        def s_of(t):
            if t < Tr:
                return v0 * (t / 2 - Tr / (2 * np.pi) * np.sin(np.pi * t / Tr))
            return v0 * Tr / 2 + v0 * (t - Tr)

        def v_of(t):
            return v0 * np.sin(np.pi * t / (2 * Tr)) ** 2 if t < Tr else v0

        n, _ = B.relax(B.hedgehog(c0), tol=1e-11)
        v = np.zeros_like(n)
        L = Lattice(B, hold_skin=True)
        _, E0 = L.force(n)
        log = []

        def watch(t, n_, v_, E_):
            w = B.where(n_)
            log.append((t, s_of(t), L.kinetic(v_), E_, w[0][0] if len(w) == 1 else '?', len(w)))
            return False

        Ttot = Tr + (2.0 - v0 * Tr / 2) / v0
        n, v, E = L.run(n, v, Ttot, watch=watch, every=5,
                        skin_fn=lambda t: B.hedgehog(c0 + s_of(t) * dirn)[B.skin])
        # first hop: the gap holding the winding changes kind
        hop_i = next((i for i, q in enumerate(log) if q[4] != log[0][4]), len(log))
        hops = sum(1 for a, b in zip(log[:-1], log[1:]) if a[4] != b[4])
        # compare before the first hop, at steady speed if possible
        cand = [q for q in log[:hop_i] if q[0] > Tr] or log[max(0, hop_i - 20):hop_i]
        ratios = []
        for q in cand[::max(1, len(cand) // 4)][:4]:
            c = c0 + q[1] * dirn
            ns, _ = B.relax(B.hedgehog(c), tol=1e-11)

            def at(cc):
                st = ns.copy()
                st[B.skin] = B.hedgehog(cc)[B.skin]
                return B.relax(st, tol=1e-11)[0]

            dn = (at(c + dlt * dirn) - at(c - dlt * dirn)) / (2 * dlt)
            Mi = I * float(np.sum(dn[B.free] ** 2))
            ratios.append(q[2] / (0.5 * Mi * v_of(q[0]) ** 2))
        n_rest, _ = B.relax(n.copy(), tol=1e-10)           # same held skin, inside brought to rest
        E_rest = B.energy(n_rest)
        waves = (L.kinetic(v) + E) - E_rest
        print(f"     speed v = {v0:.2f} ({100 * v0 / 2:.1f}% of c): kinetic energy / ((1/2) M_inside v^2) before the first hop ="
              f" {np.round(ratios, 3)};\n         first hop after {log[hop_i][1] if hop_i < len(log) else float('nan'):.2f} lattice units;"
              f" {hops} hops in 2 units; resting energy changed by {E_rest - E0:+.3f} J (the pattern is now off-centre in the block);"
              f"\n         energy left behind as waves {waves:.3f} J, that is a drag of {waves / 2.0:.3f} J per lattice unit;"
              f" winding always 1 in one gap: {all(q[5] == 1 for q in log)}")
        rows.append(dict(v=v0, ratios=[float(r) for r in ratios], hops=hops, rest_energy_change=float(E_rest - E0),
                         wave_energy=float(waves), always_one=bool(all(q[5] == 1 for q in log))))
    res['in_time'] = rows

    banner("    (iii) CONTROL of the method on a pattern that holds itself: the textbook kink on a line of nodes that\n"
           "          also feel a weak pull toward whole turns (an extra term that is NOT in the lock toy). A small\n"
           "          steady torque on every node pushes the kink; force / acceleration is compared with E / c^2.")
    N, V0, tau = 600, 0.01, 2e-6
    x = np.arange(N) - N / 2 + 0.5
    phi = 4 * np.arctan(np.exp(x * np.sqrt(V0)))

    def kf(p, tq=0.0):
        f = np.zeros_like(p)
        f[1:-1] = p[2:] - 2 * p[1:-1] + p[:-2] - V0 * np.sin(p[1:-1]) + tq
        return f

    for _ in range(20000):                                # settle
        phi += 0.3 * kf(phi)
    Ek = float(0.5 * np.sum(np.diff(phi) ** 2) + V0 * np.sum(1 - np.cos(phi)))
    Mad = I * float(np.sum(((phi[2:] - phi[:-2]) / 2) ** 2))

    def centre(p):
        i = int(np.argmax(p > np.pi))
        return x[i - 1] + (np.pi - p[i - 1]) / (p[i] - p[i - 1])

    vel = np.zeros(N)
    dt, ts, xs = 0.1, [], []
    f = kf(phi, tau)
    X0 = centre(phi)
    for it in range(1, 6001):
        vel += 0.5 * dt * f
        phi += dt * vel
        f = kf(phi, tau)
        vel += 0.5 * dt * f
        if it % 20 == 0:
            ts.append(it * dt)
            xs.append(centre(phi) - X0)
    ts, xs = np.array(ts), np.array(xs)
    acc = 2 * float(np.sum(xs * ts ** 2) / np.sum(ts ** 4))
    Mdyn = TWO_PI * tau / abs(acc)
    print(f"     kink energy E = {Ek:.4f}, c = 1: E / c^2 = {Ek:.4f}; slow-motion M = {Mad:.4f};"
          f" force / acceleration = {Mdyn:.4f}; ratio to E / c^2 = {Mdyn / Ek:.4f}")
    res['kink_control'] = dict(E=Ek, M_slow=Mad, M_dynamic=float(Mdyn), ratio=float(Mdyn / Ek))
    return res


# ======================================================================
# PART "knot": the cut-off knot with inertia; trapped-wave test
# ======================================================================
def knot_start(B):
    t0, four = core_tet(B)
    n = np.tile(np.array([0, 0, 1.0]), (B.n, 1))
    n[four] = unit(B.pos[four] - B.tet_c[t0])
    return unit(n + 1e-3 * rng.normal(size=n.shape))


def knot_static(B, form, th):
    xy = T3.x_yield(th)
    n = knot_start(B)
    n[B.skin] = (0, 0, 1.0)
    n, _ = B.soft_relax(n, 'bond', form, xy)
    return n, xy


def stranded(B, n, form, xy):
    """Nodes with at least 9 of their 12 contacts dead."""
    w = B.weights(n, 'bond', form, xy)
    return ((w <= 0) & (B.nb < B.n)).sum(1) >= 9


def describe(B, n, form, xy):
    w = B.where(n)
    wtxt = ", ".join(f"{a} {c:+d}" for a, _, c in w) if w else "none"
    return wtxt, B.dead_contacts(n, 'bond', form, xy), B.soft_energy(n, 'bond', form, xy), int((n[:, 2] < 0.99).sum())


def node_energy(L, n, v):
    ext = np.vstack([n, np.zeros((1, 3))])
    d = np.einsum('ni,nki->nk', n, ext[L.B.nb])
    x = 2 * (1 - d) * L.present
    if L.form is None:
        F = x
    else:
        _, F = T3.S_and_F(L.form, x, L.xy)
    return 0.5 * I * np.sum(v * v, axis=1) + 0.25 * (F * L.present).sum(1)


def part_knot(R=8):
    res = {}
    B = T3.SoftBlock(R)
    c0 = np.array([0.5, 0.5, 0.5])
    r_sp = np.linalg.norm(B.pos - c0, axis=1)
    banner(f"K1. Does a relaxing excited lock SHED a knot? Block radius {R} ({B.n} nodes), bond-level strain law.\n"
           "    Start: all arrows one way, the four core arrows outward, everything at rest. Then let go, with\n"
           "    inertia and no loss inside; the outer layer soaks up the waves (nothing held). 150 time units.\n"
           "    For comparison: what the slow, lossy relaxation of toy3 left from the same start.")
    print("    form    yield | left by slow relaxation (toy3): gaps, dead contacts, energy | left with inertia: gaps, dead contacts,"
          " energy, arrows off | energy radiated | share of outgoing energy in each eighth of space (even = 12.5%) | energy check")
    rows = []
    for form in ('linear', 'sharp'):
        for th in (30, 60, 90):
            ns, xy = knot_static(B, form, th)
            ws, ds, es, offs = describe(B, ns, form, xy)
            n = knot_start(B)
            v = np.zeros_like(n)
            L = Lattice(B, form=form, xy=xy, sponge=0.6)
            _, E0 = L.force(n)
            snap = {}

            def watch(t, n_, v_, E_):
                if 'p' not in snap and t >= 2.6:
                    e = node_energy(L, n_, v_)
                    sel = (r_sp > 2.5) & (r_sp < 5.5)
                    rel = B.pos[sel] - c0
                    octant = (rel[:, 0] > 0) * 4 + (rel[:, 1] > 0) * 2 + (rel[:, 2] > 0) * 1
                    sh = np.array([e[sel][octant == o].sum() for o in range(8)])
                    snap['p'] = (float(sh.min() / sh.sum()), float(sh.max() / sh.sum()))
                return False

            n, v, E = L.run(n, v, 150.0, watch=watch, every=5)
            wd, dd, ed, offd = describe(B, n, form, xy)
            err = abs((E + L.kinetic(v) + L.absorbed) / E0 - 1)
            print(f"    {form:6s}  {th:4d}  | {ws:18s} {ds:4d} {es:8.3f}                    | {wd:18s} {dd:4d} {ed:8.3f} {offd:4d}"
                  f"            | {L.absorbed:8.3f} of {E0:6.3f} | {100 * snap['p'][0]:4.1f}% to {100 * snap['p'][1]:4.1f}% | {err:.1e}")
            rows.append(dict(form=form, yield_deg=th, static=dict(gaps=ws, dead=ds, energy=es, off=offs),
                             with_inertia=dict(gaps=wd, dead=dd, energy=ed, off=offd, kinetic_left=L.kinetic(v)),
                             radiated=float(L.absorbed), E0=E0, spread=snap.get('p'), energy_error=float(err)))
    res['shed'] = rows

    banner("K2. Does the knot TRAVEL? The knot left by slow relaxation (linear law) is knocked: its own arrows\n"
           "    are given a turning speed w0 in random directions (3 runs each), or a wave is sent across the block\n"
           "    from one side. 120 time units, outer layer soaks up waves. 'Stranded' = an arrow with at least 9 of\n"
           "    its 12 contacts dead. 'farthest' = the largest distance from the knot's starting place at which any\n"
           "    arrow was ever stranded during the run, in spacings (the knot's own arrows sit at 0.61).")
    print("    yield  knock                        | outcome of each run: stranded arrows before -> after; dead contacts after;"
          " farthest; energy left in the block")
    rows = []
    for th in (30, 60):
        ns, xy = knot_static(B, 'linear', th)
        w0_, d0, e0, _ = describe(B, ns, 'linear', xy)
        offmask = stranded(B, ns, 'linear', xy)
        off0 = int(offmask.sum())
        cen0 = c0
        print(f"    {th:4d}   the knot at rest: gaps {w0_}; {d0} dead contacts; {off0} stranded arrows; energy {e0:.3f}")
        cases = [("own arrows, w0 = %.2f" % w, w, False) for w in (0.02, 0.05, 0.2, 0.5, 1.0, 2.0)]
        cases += [("wave from one side, w0 = %.1f" % w, w, True) for w in (0.2, 0.5)]
        for label, w0, wave in cases:
            outs = []
            for sd in range(1 if wave else 3):
                n = ns.copy()
                v = np.zeros_like(n)
                if wave:
                    slab = B.pos[:, 0] < -3
                    v[slab] = w0 * np.array([0, 1.0, 0])
                else:
                    v[offmask] = w0 * unit(tangent(n[offmask], rng.normal(size=(off0, 3))))
                v = tangent(n, v)
                L = Lattice(B, form='linear', xy=xy, sponge=0.6)
                far = dict(m=0.0)

                def watch(t, n_, v_, E_):
                    om = stranded(B, n_, 'linear', xy)
                    if om.any():
                        far['m'] = max(far['m'], float(np.linalg.norm(B.pos[om] - cen0, axis=1).max() / np.sqrt(2)))
                    return False

                n, v, E = L.run(n, v, 120.0, watch=watch, every=25)
                wd, dd, ed, _ = describe(B, n, 'linear', xy)
                offd = int(stranded(B, n, 'linear', xy).sum())
                outs.append((offd, dd, far['m'], ed + L.kinetic(v), wd))
            txt = "; ".join(f"{off0}->{o[0]}, {o[1]} dead, farthest {o[2]:.2f}, {o[3]:.3f} J" for o in outs)
            print(f"           {label:28s} | {txt}")
            rows.append(dict(yield_deg=th, knock=label, outcomes=[dict(stranded=o[0], dead=o[1], farthest=o[2],
                                                                    energy=o[3], gaps=o[4]) for o in outs]))
    res['travel'] = rows

    banner("K3. Energy of the knot against the lock's (same strain law, linear, bond level)")
    print("    yield | knot in a uniform block | four arrows alone, outward, on dead contacts | held hedgehog in this block")
    rows = []
    for th in (30, 60, 90):
        ns, xy = knot_static(B, 'linear', th)
        _, dk, ek, _ = describe(B, ns, 'linear', xy)
        e4 = 6 * xy / 4 if T3.x_yield(109.4712) > xy else 0.5 * 6 * T3.S_and_F('linear', np.array([T3.x_yield(109.4712)]), xy)[1][0]
        nh = B.hedgehog(c0)
        nh, _ = B.soft_relax(nh, 'bond', 'linear', xy)
        eh = B.soft_energy(nh, 'bond', 'linear', xy)
        print(f"    {th:4d}  | {ek:8.3f} J ({dk} dead)    | {e4:8.3f} J                                   | {eh:8.3f} J")
        rows.append(dict(yield_deg=th, knot=ek, knot_dead=dk, four_alone=float(e4), held_hedgehog=eh))
    res['energies'] = rows
    return res


class RollBlock:
    """Spin only, rolling contact (small turns), with the strain law acting on
    the slip. Units: k_t r^2 = 1, I = 1, slip measured in units of the yield slip."""

    def __init__(self, R, sponge=0.6, width=2.5):
        B = T2.Block(R)
        self.B = B
        self.present = B.nb < B.n
        self.P = np.eye(3)[None] - N12[:, :, None] * N12[:, None, :]
        r = np.linalg.norm(B.pos - B.centre, axis=1)
        self.gam = sponge * np.clip((r - (B.R - width)) / width, 0, 1) ** 2
        self.absorbed = 0.0

    def force(self, th, soft):
        ext = np.vstack([th, np.zeros((1, 3))])
        sm = th[:, None, :] + ext[self.B.nb]
        s = np.einsum('aij,naj->nai', self.P, sm) * self.present[:, :, None]
        x = (s * s).sum(-1)
        if soft:
            S, F = T3.S_and_F('linear', x, 1.0)
        else:
            S, F = np.ones_like(x), x
        f = -(S[:, :, None] * s).sum(1)
        return f, 0.25 * F.sum(1)                      # force, bond energy shared out per node


def part_trap(R=6):
    banner(f"K4. A wave TRAPPED behind its own wall? Rolling contact, spin only, block radius {R}, outer layer soaks\n"
           "    up waves. In this medium small spin waves exist only between the frequencies 1.938 and 4.000\n"
           "    (W1). The strain law (linear fall-off) acts on the slip; slip is measured in units of the yield slip.\n"
           "    One sphere is set spinning at rate w0 and let go. (With its neighbours held still its slip would\n"
           "    reach the yield slip at w0 = 2.83; they give a little, and the table shows where it breaks free.)\n"
           "    'kept near' = share of the starting energy still within 1.5 spacings of that sphere.")
    res = []
    RB = RollBlock(R)
    B = RB.B
    i0 = int(np.argmin(np.linalg.norm(B.pos - B.centre, axis=1)))
    near = np.linalg.norm(B.pos - B.pos[i0], axis=1) < 1.5 * np.sqrt(2) + 1e-9
    axis = unit(np.array([1.0, 0.37, 0.19]))
    dt = 0.02
    damp = np.exp(-RB.gam * dt / 2)[:, None]
    print("     w0   law       | kept near at t = 20, 50, 100, 200 | soaked up by 200 | the sphere at the end"
          "                      | energy check")
    for w0, soft in ((0.3, True), (2.6, False), (1.5, True), (2.2, True), (2.3, True), (2.4, True), (2.5, True),
                     (2.6, True), (3.0, True), (4.0, True), (8.0, True)):
        th = np.zeros((B.n, 3))
        v = np.zeros((B.n, 3))
        v[i0] = w0 * axis
        RB.absorbed = 0.0
        f, eb = RB.force(th, soft)
        E0 = float(0.5 * np.sum(v * v) + eb.sum())
        kept, trace = {}, []
        for it in range(1, int(round(200.0 / dt)) + 1):
            k0 = 0.5 * np.sum(v * v)
            v = v * damp
            RB.absorbed += k0 - 0.5 * np.sum(v * v)
            v = v + 0.5 * dt * f
            th = th + dt * v
            f, eb = RB.force(th, soft)
            v = v + 0.5 * dt * f
            k0 = 0.5 * np.sum(v * v)
            v = v * damp
            RB.absorbed += k0 - 0.5 * np.sum(v * v)
            t = it * dt
            if it % 5 == 0 and t > 150:
                trace.append((t, float(th[i0] @ axis), float(v[i0] @ axis)))
            for m in (20, 50, 100, 200):
                if abs(t - m) < dt / 2:
                    kept[m] = float((0.5 * np.sum(v[near] ** 2, axis=1) + eb[near]).sum() / E0)
        err = abs((0.5 * np.sum(v * v) + eb.sum() + RB.absorbed) / E0 - 1)
        tr = np.array(trace)
        turns = abs(tr[-1, 1] - tr[0, 1]) / TWO_PI
        cross = int(np.sum(np.sign(tr[1:, 2]) != np.sign(tr[:-1, 2])))
        freq = np.pi * cross / (tr[-1, 0] - tr[0, 0])
        if abs(tr[:, 2]).max() < 1e-3 * w0:
            end = "at rest"
        elif cross == 0:
            end = f"spinning freely, rate {abs(tr[:, 2]).mean():.3f}"
        else:
            end = f"swinging, frequency {freq:.3f}, speed up to {abs(tr[:, 2]).max():.3f}"
        print(f"    {w0:4.1f}  {'falls with slip' if soft else 'fixed (control)':15s} | "
              + "  ".join(f"{100 * kept[m]:6.2f}%" for m in (20, 50, 100, 200))
              + f" | {100 * RB.absorbed / E0:15.2f}% | {end:42s} | {err:.1e}")
        res.append(dict(w0=w0, softening=soft, kept={str(m): kept[m] for m in kept}, soaked=float(RB.absorbed / E0),
                        end=end, energy_error=float(err)))
    return res


# ======================================================================
# PART "beads": a ring of touching spheres under the rolling rule (count only)
# ======================================================================
def part_beads():
    banner("B1. A flat ring of N touching spheres, centres fixed, rolling contacts (no slip).\n"
           "    Count of the ways the spheres can turn without any slip ('free motions'), and, for each, how many\n"
           "    times its pattern goes round as you go once round the ring (measured in the frame that turns with\n"
           "    the ring). 'twist free': the two spheres may twist about the line through the contact;\n"
           "    'twist gripped': they may not. This is counting only: no energy, no time.")
    res = []
    print("     N | twist free: free motions, turns of the pattern round the ring | twist gripped: free motions, turns")
    for N in range(7, 13):
        t = TWO_PI * np.arange(N) / N
        cen = np.stack([np.cos(t), np.sin(t), 0 * t], 1)
        out = {}
        for rule in ('free', 'gripped'):
            rows = []
            for k in range(N):
                k1 = (k + 1) % N
                nrm = unit(cen[k1] - cen[k])
                P = np.eye(3) - np.outer(nrm, nrm)
                blk = np.zeros((3, 3 * N))
                blk[:, 3 * k:3 * k + 3] = P
                blk[:, 3 * k1:3 * k1 + 3] = P
                rows.append(blk)
                if rule == 'gripped':
                    row = np.zeros((1, 3 * N))
                    row[0, 3 * k:3 * k + 3] = -nrm
                    row[0, 3 * k1:3 * k1 + 3] = nrm
                    rows.append(row)
            A = np.vstack(rows)
            u, sv, vt = np.linalg.svd(A)
            rank = int((sv > 1e-9).sum())
            V = vt[rank:].T                                   # free motions (3N x m)
            a = TWO_PI / N
            Rz = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.0]])
            Tm = np.zeros((3 * N, 3 * N))
            for k in range(N):
                k1 = (k + 1) % N
                Tm[3 * k1:3 * k1 + 3, 3 * k:3 * k + 3] = Rz
            ev = np.linalg.eigvals(V.T @ Tm @ V)
            p = np.rint(np.angle(ev) * N / TWO_PI).astype(int)
            p = sorted(int(q) if abs(q) * 2 != N else abs(int(q)) for q in p)
            out[rule] = (V.shape[1], p)
        print(f"    {N:2d} | {out['free'][0]:2d}  {out['free'][1]} | {out['gripped'][0]:2d}  {out['gripped'][1]}")
        res.append(dict(N=N, free=dict(count=out['free'][0], turns=out['free'][1]),
                        gripped=dict(count=out['gripped'][0], turns=out['gripped'][1])))
    return res


# ======================================================================
if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'waves'
    t_start = time.time()
    out = {}
    if part == 'waves':
        out['polarizations'] = part_polarizations()
        out['reflection'] = part_reflection()
        out['self_wall'] = part_self_wall()
        out['graded'] = part_graded()
    elif part == 'ring':
        out['ring'] = part_ring_time()
    elif part == 'leak':
        out['ring_leak'] = part_ring_leak()
    elif part == 'tops':
        out['four'] = part_four_time()
        out['core_spin_leak'] = part_core_spin_leak()
    elif part == 'field':
        out['far_field'] = part_far_field()
        out['push'] = part_push()
    elif part == 'knot':
        out['knot'] = part_knot()
        out['trap'] = part_trap()
        out['beads'] = part_beads()
    print(f"\nrun time {time.time() - t_start:.0f} s")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'toy4_{part}_results.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
