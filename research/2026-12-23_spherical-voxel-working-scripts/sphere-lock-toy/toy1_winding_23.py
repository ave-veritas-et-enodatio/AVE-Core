"""
Toy 1: how many nodes does a (2,3) winding need, and does it survive relaxation?

Standalone. numpy only. Uses nothing from the AVE engines.

MODEL
-----
* A node carries a frame = a unit quaternion q = (a, b, c, d), |q| = 1.
  Written as two complex numbers z1 = a + ib, z2 = c + id with |z1|^2 + |z2|^2 = 1:
      z1 = cos(eta) * exp(i*phi1),   z2 = sin(eta) * exp(i*phi2)
  phi1, phi2 are the two phases, eta is the tilt. eta = 45 deg is the symmetric
  ("Clifford") torus. eta = 0 and eta = 90 deg are two circles where one of the
  two phases stops existing.
* A "(2,3) winding" on a closed loop of nodes: going once round the loop,
  phi1 turns 2 full turns and phi2 turns 3 full turns. Turns are counted by
  adding up the shortest phase step between neighbours (so every step must be
  under 180 deg to be counted at all).
* Two step rules:
    PHASE rule  : each of the two phases steps by less than 180 deg.
    ENGINE rule : the two neighbouring quaternions are less than 90 deg apart
                  on the 3-sphere (dot product > 0), which is the same as
                  "the two frames differ by a rotation of less than 180 deg".
* Energy = sum over touching pairs of g(angle between the two quaternions).
    'cos' : g = 1 - cos(angle)            (the usual nearest-neighbour coupling)
    'geo' : g = angle^2 / 2               (a spring linear in the angle)
    'cos2': g = 1 - cos(angle)^2          (blind to the sign of q)
  Frames are either FREE (any unit quaternion), HELD on a torus of fixed tilt
  (only the two phases can move), or SOFT-held (free, plus a penalty
  lam * (|z1|^2 - |z2|^2)^2 that pulls them toward the symmetric torus).
* Relaxation = plain gradient descent from the (2,3) state plus small noise.
"""
import json
import sys
import time

import numpy as np

TWO_PI = 2 * np.pi
rng = np.random.default_rng(20261221)


# ----------------------------------------------------------------- helpers
def ring_edges(n):
    return np.array([(k, (k + 1) % n) for k in range(n)])


def make_pq(n, eta=np.pi / 4, p=2, q=3, eta_profile=None, t=None):
    """Unit quaternions of a (p,q) winding on an n-ring."""
    if t is None:
        t = TWO_PI * np.arange(n) / n
    e = np.full(n, eta) if eta_profile is None else np.asarray(eta_profile)
    z1 = np.cos(e) * np.exp(1j * p * t)
    z2 = np.sin(e) * np.exp(1j * q * t)
    return np.stack([z1.real, z1.imag, z2.real, z2.imag], axis=1)


def phases(Q):
    z1 = Q[:, 0] + 1j * Q[:, 1]
    z2 = Q[:, 2] + 1j * Q[:, 3]
    return z1, z2


def windings(Q, cycle):
    """(w1, w2, largest phi1 step, largest phi2 step) along a closed cycle."""
    z1, z2 = phases(Q)
    c = np.asarray(cycle)
    nx = np.roll(c, -1)
    d1 = np.angle(z1[nx] * np.conj(z1[c]))
    d2 = np.angle(z2[nx] * np.conj(z2[c]))
    return (d1.sum() / TWO_PI, d2.sum() / TWO_PI,
            np.degrees(np.abs(d1).max()), np.degrees(np.abs(d2).max()))


def edge_dots(Q, edges):
    return np.einsum('ij,ij->i', Q[edges[:, 0]], Q[edges[:, 1]])


def max_s3_angle(Q, edges):
    return np.degrees(np.arccos(np.clip(edge_dots(Q, edges), -1, 1)).max())


# ------------------------------------------------------------ energy forms
def g_and_dg(kind, d):
    """Energy per bond and its derivative with respect to the dot product d."""
    if kind == 'cos':
        return 1 - d, -np.ones_like(d)
    if kind == 'cos2':
        return 1 - d * d, -2 * d
    if kind == 'geo':
        dc = np.clip(d, -1 + 1e-12, 1 - 1e-12)
        th = np.arccos(dc)
        return 0.5 * th * th, -th / np.sqrt(1 - dc * dc)
    raise ValueError(kind)


def energy_free(Q, edges, kind, lam=0.0):
    e, _ = g_and_dg(kind, edge_dots(Q, edges))
    E = e.sum()
    if lam:
        m = Q[:, 0] ** 2 + Q[:, 1] ** 2 - Q[:, 2] ** 2 - Q[:, 3] ** 2
        E += lam * (m ** 2).sum()
    return E


def grad_free(Q, edges, kind, lam=0.0):
    """Gradient of the energy on the 3-sphere (tangent part only)."""
    d = edge_dots(Q, edges)
    _, dg = g_and_dg(kind, d)
    G = np.zeros_like(Q)
    np.add.at(G, edges[:, 0], dg[:, None] * Q[edges[:, 1]])
    np.add.at(G, edges[:, 1], dg[:, None] * Q[edges[:, 0]])
    if lam:
        m = Q[:, 0] ** 2 + Q[:, 1] ** 2 - Q[:, 2] ** 2 - Q[:, 3] ** 2
        sgn = np.array([1.0, 1.0, -1.0, -1.0])
        G += (4 * lam * m)[:, None] * Q * sgn
    G -= np.einsum('ij,ij->i', G, Q)[:, None] * Q
    return G


def relax_free(Q0, edges, kind, lam=0.0, dt=0.1, max_steps=400000,
               tol=1e-10, cycle=None, record_every=200):
    """Gradient descent. Returns final state and a short history."""
    Q = Q0.copy()
    hist = []
    first_change = None
    w_start = None
    for step in range(max_steps + 1):
        G = grad_free(Q, edges, kind, lam)
        gmax = np.abs(G).max()
        if step % record_every == 0 and cycle is not None:
            w1, w2, _, _ = windings(Q, cycle)
            w = (int(round(w1)), int(round(w2)))
            if w_start is None:
                w_start = w
            if first_change is None and w != w_start:
                first_change = step
            hist.append((step, w[0], w[1], float(energy_free(Q, edges, kind, lam))))
        if gmax < tol:
            break
        # cap the step so 'geo' (stiff near 180 deg) stays stable
        s = dt if gmax * dt < 0.2 else 0.2 / gmax
        Q = Q - s * G
        Q /= np.linalg.norm(Q, axis=1, keepdims=True)
    return Q, step, first_change, hist


# ----------------------------------------------- frames held on the torus
def torus_energy(ph, n, edges, kind, eta):
    a = ph[:n][edges[:, 1]] - ph[:n][edges[:, 0]]
    b = ph[n:][edges[:, 1]] - ph[n:][edges[:, 0]]
    d = np.cos(eta) ** 2 * np.cos(a) + np.sin(eta) ** 2 * np.cos(b)
    e, _ = g_and_dg(kind, d)
    return e.sum()


def torus_grad(ph, n, edges, kind, eta):
    a = ph[:n][edges[:, 1]] - ph[:n][edges[:, 0]]
    b = ph[n:][edges[:, 1]] - ph[n:][edges[:, 0]]
    c2, s2 = np.cos(eta) ** 2, np.sin(eta) ** 2
    d = c2 * np.cos(a) + s2 * np.cos(b)
    _, dg = g_and_dg(kind, d)
    ga = dg * (-c2 * np.sin(a))          # dE/da per edge
    gb = dg * (-s2 * np.sin(b))
    G = np.zeros(2 * n)
    np.add.at(G, edges[:, 1], ga)
    np.add.at(G, edges[:, 0], -ga)
    np.add.at(G, n + edges[:, 1], gb)
    np.add.at(G, n + edges[:, 0], -gb)
    return G


def torus_windings(ph, n, cycle):
    c = np.asarray(cycle)
    nx = np.roll(c, -1)
    wrap = lambda x: (x + np.pi) % TWO_PI - np.pi
    d1 = wrap(ph[:n][nx] - ph[:n][c])
    d2 = wrap(ph[n:][nx] - ph[n:][c])
    return int(round(d1.sum() / TWO_PI)), int(round(d2.sum() / TWO_PI))


def relax_torus(ph0, n, edges, kind, eta, dt=0.1, max_steps=400000, tol=1e-10):
    ph = ph0.copy()
    for step in range(max_steps + 1):
        G = torus_grad(ph, n, edges, kind, eta)
        gmax = np.abs(G).max()
        if gmax < tol:
            break
        s = dt if gmax * dt < 0.2 else 0.2 / gmax
        ph = ph - s * G
    return ph, step


def torus_hessian_min(ph, n, edges, kind, eta, h=1e-5):
    """Lowest curvature of the energy, ignoring the two free overall phases."""
    m = 2 * n
    H = np.zeros((m, m))
    for i in range(m):
        e = np.zeros(m)
        e[i] = h
        H[:, i] = (torus_grad(ph + e, n, edges, kind, eta)
                   - torus_grad(ph - e, n, edges, kind, eta)) / (2 * h)
    H = 0.5 * (H + H.T)
    ev = np.linalg.eigvalsh(H)
    # two exact zero modes (shift all phi1, shift all phi2)
    return ev, int((ev < -1e-7).sum())


# ---------------------------------------------------------------- part A
def part_a_counts():
    print("=" * 72)
    print("PART A. How many nodes on the loop can carry a (2,3) at all")
    print("=" * 72)
    rows = []
    print("\nEvenly spaced (2,3) on a ring of N nodes")
    print("  N | phi1 step | phi2 step | PHASE rule | S3 angle, sym. torus |"
          " best tilt: S3 angle (tilt) | ENGINE rule")
    for n in range(5, 15):
        a = 2 * 360.0 / n
        b = 3 * 360.0 / n
        phase_ok = max(a, b) < 180
        d_sym = 0.5 * (np.cos(np.radians(a)) + np.cos(np.radians(b)))
        ang_sym = np.degrees(np.arccos(d_sym))
        etas = np.radians(np.linspace(0.5, 89.5, 1781))
        d_t = (np.cos(etas) ** 2 * np.cos(np.radians(a))
               + np.sin(etas) ** 2 * np.cos(np.radians(b)))
        ok = d_t > 0
        # widest tilt that still passes the engine rule (if any)
        if ok.any():
            eta_max = np.degrees(etas[ok].max())
            eta_txt = f"passes for tilt < {eta_max:5.1f}"
        else:
            eta_max = None
            eta_txt = "fails at every tilt     "
        engine_sym = ang_sym < 90
        print(f" {n:2d} | {a:8.2f}  | {b:8.2f}  | {'pass' if phase_ok else 'FAIL'}"
              f"       | {ang_sym:8.2f}             | {eta_txt}  |"
              f" sym {'pass' if engine_sym else 'FAIL'}")
        rows.append(dict(N=n, phi1_step=a, phi2_step=b, phase_rule=bool(phase_ok),
                         s3_angle_sym=float(ang_sym), engine_rule_sym=bool(engine_sym),
                         engine_rule_max_tilt_deg=eta_max))
    return rows


def loop_from_steps(a, b, tan_eta):
    """Build the loop from phase steps a_k (phi1), b_k (phi2) and tilts."""
    phi1 = np.concatenate([[0], np.cumsum(a)[:-1]])
    phi2 = np.concatenate([[0], np.cumsum(b)[:-1]])
    eta = np.arctan(tan_eta)
    z1 = np.cos(eta) * np.exp(1j * phi1)
    z2 = np.sin(eta) * np.exp(1j * phi2)
    return np.stack([z1.real, z1.imag, z2.real, z2.imag], 1)


def search_engine_rule(n, tries=40, iters=4000):
    """Look for ANY (2,3) loop of n nodes with every S3 step under 90 deg.
    Variables: the n phi1 steps (sum 720 deg), the n phi2 steps (sum 1080 deg),
    each kept under 180 deg, and the n tilts. Random-restart hill climb on the
    smallest neighbour dot product. Returns the best value found."""
    edges = ring_edges(n)
    lim = np.radians(179.5)
    best, best_cfg = -2.0, None
    for _ in range(tries):
        a = np.full(n, 2 * TWO_PI / n)
        b = np.full(n, 3 * TWO_PI / n)
        lt = rng.normal(0, 1.0, n)            # log(tan(tilt))
        cur = edge_dots(loop_from_steps(a, b, np.exp(lt)), edges).min()
        step = 0.5
        for it in range(iters):
            a2, b2, lt2 = a.copy(), b.copy(), lt.copy()
            kind = rng.integers(3)
            i, j = rng.choice(n, 2, replace=False)
            d = step * rng.normal()
            if kind == 0:
                a2[i] += d; a2[j] -= d        # keeps the sum (the winding) fixed
            elif kind == 1:
                b2[i] += d; b2[j] -= d
            else:
                lt2[i] += 2 * d
            if np.abs(a2).max() >= lim or np.abs(b2).max() >= lim:
                continue
            val = edge_dots(loop_from_steps(a2, b2, np.exp(lt2)), edges).min()
            if val > cur:
                a, b, lt, cur = a2, b2, lt2, val
            if it % 1000 == 999:
                step *= 0.6
        if cur > best:
            best, best_cfg = cur, (a.copy(), b.copy(), lt.copy())
    return best, best_cfg


def part_a_search():
    print("\nSearch over uneven loops (steps and tilts all free):")
    print("  N | smallest 'largest S3 step' found (deg) | ENGINE rule")
    out = []
    for n in (7, 8, 9, 10):
        best, cfg = search_engine_rule(n)
        ang = np.degrees(np.arccos(np.clip(best, -1, 1)))
        ok = best > 1e-9
        print(f" {n:2d} | {ang:8.2f}                              |"
              f" {'pass' if ok else 'FAIL'}")
        rec = dict(N=n, largest_s3_step_deg=float(ang), engine_rule=bool(ok))
        if cfg is not None:
            a, b, lt = cfg
            Q = loop_from_steps(a, b, np.exp(lt))
            w = windings(Q, np.arange(n))
            rec['windings'] = [float(w[0]), float(w[1])]
            rec['phi1_steps_deg'] = [float(x) for x in np.degrees(a)]
            rec['phi2_steps_deg'] = [float(x) for x in np.degrees(b)]
            rec['tilt_deg'] = [float(x) for x in np.degrees(np.arctan(np.exp(lt)))]
        out.append(rec)
    return out


def explicit_n8():
    """Hand-built 8-node loop that passes the engine rule (see write-up)."""
    n = 8
    a_steps = np.radians([140, 140, 140, 60, 60, 60, 60, 60.0])   # phi1, sum 720
    b_steps = np.radians([80, 80, 80, 168, 168, 168, 168, 168.0])  # phi2, sum 1080
    tan_eta = np.array([1.0, 5.0, 5.0, 1.0, 0.4, 0.4, 0.4, 0.4])
    phi1 = np.concatenate([[0], np.cumsum(a_steps)[:-1]])
    phi2 = np.concatenate([[0], np.cumsum(b_steps)[:-1]])
    eta = np.arctan(tan_eta)
    z1 = np.cos(eta) * np.exp(1j * phi1)
    z2 = np.sin(eta) * np.exp(1j * phi2)
    Q = np.stack([z1.real, z1.imag, z2.real, z2.imag], 1)
    w = windings(Q, np.arange(n))
    ang = max_s3_angle(Q, ring_edges(n))
    print(f"\nHand-built 8-node loop: windings ({w[0]:.3f}, {w[1]:.3f}),"
          f" largest phase steps ({w[2]:.1f}, {w[3]:.1f}) deg,"
          f" largest S3 step {ang:.2f} deg")
    return dict(windings=[float(w[0]), float(w[1])], largest_s3_step_deg=float(ang))


# ---------------------------------------------------------------- part B
def full_turn_left(Q, edges):
    """Sign-blind read-out on a ring: True if going round the ring the frame
    comes back turned by one full 360 deg turn (q returns as -q)."""
    return bool(np.prod(np.sign(edge_dots(Q, edges))) < 0)


def part_b_free(ns, kinds=('cos', 'geo', 'cos2'), noise=1e-3, seeds=10):
    print("\n" + "=" * 72)
    print("PART B1. FREE frames: start on the (2,3), add small noise, relax")
    print(f"          {seeds} runs per size, each with different noise")
    print("=" * 72)
    out = []
    for kind in kinds:
        print(f"\ncoupling = {kind}")
        if kind == 'cos2':
            print("  N | runs that lost the (2,3) | ended with nothing | ended with"
                  " one full turn | energy of the full-turn state")
        else:
            print("  N | runs that lost the (2,3) | ended fully unwound |"
                  " steps until first change (min..max)")
        for n in ns:
            edges = ring_edges(n)
            cyc = np.arange(n)
            lost = flat = turn = 0
            firsts, e_turn = [], []
            for s in range(seeds):
                Q0 = make_pq(n)
                Q0 = Q0 + noise * rng.normal(size=Q0.shape)
                Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
                Q, steps, first, hist = relax_free(Q0, edges, kind, cycle=cyc,
                                                   max_steps=300000, record_every=10)
                w = windings(Q, cyc)
                E = energy_free(Q, edges, kind)
                if kind == 'cos2':
                    ft = full_turn_left(Q, edges)
                    # the (2,3) survives only if energy stays near its start value
                    lost += int(first is not None)
                    turn += int(ft)
                    flat += int((not ft) and E < 1e-8)
                    if ft:
                        e_turn.append(E)
                else:
                    lost += int((round(w[0]), round(w[1])) != (2, 3))
                    flat += int(E < 1e-8)
                firsts.append(first if first is not None else -1)
            if kind == 'cos2':
                et = f"{np.mean(e_turn):.3f}" if e_turn else "-"
                print(f" {n:2d} | {lost:2d}/{seeds}                    | {flat:2d}/{seeds}"
                      f"              | {turn:2d}/{seeds}                  | {et}")
                out.append(dict(coupling=kind, N=n, runs=seeds, lost=lost,
                                ended_nothing=flat, ended_full_turn=turn,
                                full_turn_energy=(float(np.mean(e_turn)) if e_turn else None)))
            else:
                print(f" {n:2d} | {lost:2d}/{seeds}                    | {flat:2d}/{seeds}"
                      f"               | {min(firsts)}..{max(firsts)}")
                out.append(dict(coupling=kind, N=n, runs=seeds, lost=lost,
                                ended_unwound=flat, first_change_min=int(min(firsts)),
                                first_change_max=int(max(firsts))))
    return out


def part_b_torus(ns, kinds=('cos', 'geo'), noise=1e-3):
    print("\n" + "=" * 72)
    print("PART B2. Frames HELD on the symmetric torus (only the phases move)")
    print("=" * 72)
    out = []
    eta = np.pi / 4
    for kind in kinds:
        print(f"\ncoupling = {kind}")
        print("  N | lowest curvature at (2,3) | unstable directions |"
              " after relaxing from (2,3)+noise")
        for n in ns:
            edges = ring_edges(n)
            cyc = np.arange(n)
            t = TWO_PI * np.arange(n) / n
            ph0 = np.concatenate([2 * t, 3 * t])
            ev, nneg = torus_hessian_min(ph0, n, edges, kind, eta)
            ph, steps = relax_torus(ph0 + noise * rng.normal(size=2 * n), n, edges,
                                    kind, eta, max_steps=300000)
            w = torus_windings(ph, n, cyc)
            print(f" {n:2d} | {ev[0]:+10.4f}                | {nneg:2d}                  |"
                  f" ({w[0]},{w[1]})")
            out.append(dict(coupling=kind, N=n, lowest_curvature=float(ev[0]),
                            unstable_directions=nneg, end=[int(w[0]), int(w[1])]))
    return out


def part_b_soft(ns, lams, kind='cos', noise=1e-3):
    print("\n" + "=" * 72)
    print("PART B3. SOFT hold: free frames + lam*(|z1|^2-|z2|^2)^2 per node")
    print("          entry = windings left after relaxing from (2,3)+noise")
    print("=" * 72)
    out = []
    print("   N  \\ lam: " + " | ".join(f"{l:<7g}" for l in lams))
    for n in ns:
        edges = ring_edges(n)
        cyc = np.arange(n)
        row = []
        for lam in lams:
            Q0 = make_pq(n)
            Q0 = Q0 + noise * rng.normal(size=Q0.shape)
            Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
            dt = 0.1 / (1 + 2 * lam)
            Q, steps, first, _ = relax_free(Q0, edges, kind, lam=lam, dt=dt,
                                            cycle=cyc, max_steps=300000,
                                            record_every=200)
            w = windings(Q, cyc)
            row.append((int(round(w[0])), int(round(w[1]))))
            out.append(dict(N=n, lam=lam, end=list(row[-1]), steps=int(steps)))
        print(f"  {n:3d} | " + " | ".join(f"{str(r):7s}" for r in row))
    return out


def part_b_cluster(noise=1e-3):
    """Same test on a compact cluster instead of a bare ring: 7 touching
    spheres as a pentagonal bipyramid (5 in a ring, one above, one below)."""
    print("\n" + "=" * 72)
    print("PART B4. A compact 7-sphere cluster (pentagonal bipyramid)")
    print("=" * 72)
    # nodes 0..4 ring, 5 top, 6 bottom
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges += [(i, 5) for i in range(5)] + [(i, 6) for i in range(5)]
    edges = np.array(edges)
    # a closed loop through all 7: 5-0-1-6-2-3-4-5
    cyc = np.array([5, 0, 1, 6, 2, 3, 4])
    n = 7
    Q = np.zeros((n, 4))
    Qr = make_pq(n)
    Q[cyc] = Qr                     # (2,3) laid along that loop
    w = windings(Q, cyc)
    z1, z2 = phases(Q)
    d1 = np.degrees(np.abs(np.angle(z1[edges[:, 1]] * np.conj(z1[edges[:, 0]]))))
    d2 = np.degrees(np.abs(np.angle(z2[edges[:, 1]] * np.conj(z2[edges[:, 0]]))))
    print(f"15 contacts. Laid along a 7-loop: windings ({w[0]:.2f},{w[1]:.2f});"
          f" largest phase step over ALL contacts: {max(d1.max(), d2.max()):.1f} deg;"
          f" largest S3 step over all contacts: {max_s3_angle(Q, edges):.1f} deg")
    out = dict(start=[float(w[0]), float(w[1])],
               largest_phase_step_all_contacts=float(max(d1.max(), d2.max())),
               largest_s3_step_all_contacts=float(max_s3_angle(Q, edges)), runs=[])
    for kind in ('cos', 'geo'):
        Q0 = Q + noise * rng.normal(size=Q.shape)
        Q0 /= np.linalg.norm(Q0, axis=1, keepdims=True)
        Qf, steps, first, _ = relax_free(Q0, edges, kind, dt=0.05, cycle=cyc,
                                         max_steps=300000, record_every=50)
        wf = windings(Qf, cyc)
        E = energy_free(Qf, edges, kind)
        print(f"  free frames, coupling {kind}: end windings"
              f" ({round(wf[0])},{round(wf[1])}), end energy {E:.2e}, steps {steps}")
        out['runs'].append(dict(coupling=kind, end=[int(round(wf[0])), int(round(wf[1]))],
                                end_energy=float(E), steps=int(steps)))
    # same cluster with frames held on the symmetric torus
    t = np.zeros(n)
    t[cyc] = TWO_PI * np.arange(n) / n
    ph0 = np.concatenate([2 * t, 3 * t])
    for kind in ('cos', 'geo'):
        ph, steps = relax_torus(ph0 + noise * rng.normal(size=2 * n), n, edges, kind,
                                np.pi / 4, dt=0.05, max_steps=300000)
        wt = torus_windings(ph, n, cyc)
        print(f"  held on torus, coupling {kind}: end windings along the loop"
              f" ({wt[0]},{wt[1]})")
        out['runs'].append(dict(coupling=kind, held_on_torus=True,
                                end=[int(wt[0]), int(wt[1])]))
    return out


if __name__ == '__main__':
    t0 = time.time()
    res = {}
    res['A_even'] = part_a_counts()
    res['A_n8_explicit'] = explicit_n8()
    res['A_search'] = part_a_search()
    ns = [7, 8, 9, 10, 11, 12, 13, 14, 16, 20, 24, 32, 40]
    res['B1_free'] = part_b_free(ns)
    res['B2_torus'] = part_b_torus(ns)
    res['B3_soft'] = part_b_soft([9, 11, 13, 16, 20, 24, 32, 40],
                                 [0.0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0])
    res['B4_cluster'] = part_b_cluster()
    res['runtime_s'] = time.time() - t0
    print(f"\nTotal run time: {res['runtime_s']:.1f} s")
    out = sys.argv[1] if len(sys.argv) > 1 else 'toy1_results.json'
    with open(out, 'w') as f:
        json.dump(res, f, indent=1)
    print("saved", out)
