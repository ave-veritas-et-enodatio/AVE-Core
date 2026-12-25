"""One seam: rest states, when it has a hand, the ring of 1994 against a seam of foam (Q2100, Q2101, Q2102, part of Q2116).

Three walls round a loop, each asking for half a turn: E = J1 cos a + J2 cos b + J3 cos c, with a + b + c = flux through
the loop, counted as a phase, and that flux stored in the loop's coil. Rest states by search from many starts.
"""
import numpy as np
from scipy.optimize import minimize, brentq
import mo_lib as m
from mo_lib import HBAR, H, Q, C, ALPHA, MU0, BEAT, D

rng = np.random.default_rng(1)
res = {}

# ------------------------------------------------------------------------------------------------ Q2100, rest states
print('--- three alike walls, no coil: which rest states')


def three(J, K=None):
    """Lowest and all other rest states. K: stiffness of the flux, (quantum/2 pi)^2 / L; None: no coil at all."""
    def f(y):
        a, b, x = y[0], y[1], (y[2] if K is not None else 0.0)
        c = x - a - b
        e = J[0] * np.cos(a) + J[1] * np.cos(b) + J[2] * np.cos(c) + (0.5 * K * x * x if K is not None else 0)
        s = [-J[0] * np.sin(a) + J[2] * np.sin(c), -J[1] * np.sin(b) + J[2] * np.sin(c)]
        return e, np.array(s + ([-J[2] * np.sin(c) + K * x] if K is not None else []))
    return f


def rest(J, K=None, starts=40):
    f = three(J, K)
    out = []
    for _ in range(starts):
        y0 = np.r_[rng.uniform(-np.pi, np.pi, 2), ([rng.normal() * np.pi] if K is not None else [])]
        r = minimize(f, y0, jac=True, method='BFGS', options=dict(gtol=1e-12, maxiter=2000))
        y = r.x
        x = y[2] if K is not None else 0.0
        steps = m.wrap(np.array([y[0], y[1], x - y[0] - y[1]]))
        out.append((r.fun, *steps, x))
    out = np.array(sorted(out))
    kinds = []
    for o in out:
        if not any(abs(o[0] - k[0]) < 1e-7 and np.all(abs(m.wrap(o[1:4] - k[1:4])) < 1e-3) for k in kinds):
            kinds.append(o)
    return kinds


kinds = rest([1, 1, 1], starts=200)
for k in kinds:
    print('  level %.6f J, steps %s degrees, size of the hand %+.4f' % (k[0], np.round(np.degrees(k[1:4]), 3), 2 / 3 / np.sqrt(3) * np.sin(k[1:4]).sum()))
wish = 3.0
res['alike'] = dict(states=len(kinds), level=kinds[0][0], share_of_wish_kept_as_strain=1 + kinds[0][0] / wish,
                    steps=[np.degrees(k[1:4]) for k in kinds])
twist = -1.0                                                       # what one wall does to what is handed on
res['rounds'] = {str(n): twist ** (3 * n) for n in (1, 2, 3, 4)}
ring = np.array([2 * np.cos(2 * np.pi * (n + 0.5) / 3) for n in range(3)])
A = -(np.roll(np.eye(3), 1, 0) + np.roll(np.eye(3), -1, 0))
print('  a wave handed round three walls that turn it over: levels', np.sort(np.linalg.eigvalsh(A)).round(6),
      'against half-whole numbers of waves', np.sort(ring).round(6))
res['ring_levels'] = np.sort(np.linalg.eigvalsh(A))

print('--- three unlike walls: the closed formula against the search')
worst = 0
for _ in range(300):
    J = rng.uniform(0.2, 1, 3)
    e = rest(J, starts=6)[0][0]
    a, b, c = np.sort(J)[::-1]
    form = -0.5 * (a * b / c + b * c / a + c * a / b) if 1 / c < 1 / a + 1 / b else -(a + b - c)
    worst = max(worst, abs(e - form))
print('  300 sets, largest difference %.2g' % worst)
res['formula_worst'] = worst

# -------------------------------------------------------------------------------------------------- Q2101, the rule
print('--- the rule with a coil: weakest wall against the others and the loop in a row')
wrong, n = 0, 0
for _ in range(1500):
    J = np.sort(10 ** rng.uniform(-1, 1, 3))[::-1]
    K = 10 ** rng.uniform(-1.5, 1.5)
    s = rest(J, K, starts=8)[0]
    has = abs(np.sin(s[1:4])).max() > 1e-4
    rule = 1 / J[2] < 1 / J[0] + 1 / J[1] + 1 / K
    n += 1
    wrong += has != rule
print('  %d sets of three couplings and a coil: the rule is wrong %d times' % (n, wrong))
gaps = []
for _ in range(40):
    J = 10 ** rng.uniform(-.5, .5, 2)
    K = 10 ** rng.uniform(-1, 1)
    j3 = 1 / (1 / J[0] + 1 / J[1] + 1 / K)
    if j3 > J.min():
        continue

    def soft(j):                                                  # lowest stiffness of the flat state at this J3
        Hs = np.array([[-J[0] * -1 - j, -j, j], [-j, J[1] - j, j], [j, j, K - j]])
        return np.linalg.eigvalsh(Hs)[0]
    gaps.append(brentq(soft, 1e-3 * j3, 5 * j3) / j3 - 1)
print('  where the flat state gives way, against the rule: largest relative difference %.2g in %d cases' % (max(map(abs, gaps)), len(gaps)))
one = brentq(lambda K: abs(np.sin(rest([1e6, 1e6, 1.0], K, starts=10)[0][3])) - 1e-3, 0.5, 1.2)
print('  a loop with one wall (two others very strong): a hand from J (2 pi/quantum)^2 L = %.4f on, that is 2 pi L I over one quantum' % (1 / one))
res['rule'] = dict(sets=n, wrong=wrong, edge_worst=max(map(abs, gaps)), one_wall=1 / one)

# ------------------------------------------------------------------------------------- Q2102, the ring and the seam
print('--- the ring of 1994')
P0 = H / (2 * Q)
Lr, Ir = 100e-12, 1.8e-3
EJ = P0 * Ir / 2 / np.pi


def flux(J, L, quantum):
    """Flux in quanta and the walls' distance from their wish in degrees, lowest state."""
    K = (quantum / 2 / np.pi) ** 2 / L
    s = min(rest(np.array(J) / max(J), K / max(J), starts=30), key=lambda k: k[0])
    return abs(s[4]) / 2 / np.pi, 180 - np.degrees(abs(s[1:4])), s[0] * max(J)


ring = {}
for tag, f in (('three alike', (1, 1, 1)), ('one weaker by 20 per cent', (1, 1, .8)), ('two weaker by 20 per cent', (1, .8, .8))):
    x, off, e = flux(np.array(f) * EJ, Lr, P0)
    flat = -(sum(f) - 2 * min(f)) * EJ
    fld = (x * P0) ** 2 / 2 / Lr
    ring[tag] = dict(flux=x, off=off, set_free_eV=(flat - e) / Q, field_eV=fld / Q)
    print('  %-28s flux %.4f of a quantum, walls %s degrees off, set free %.2f eV, left in its field %.4f eV' % (tag, x, off.round(3), (flat - e) / Q, fld / Q))
print('  L I = %.1f quanta, one wall %.2f eV, 4.2 K is %.2g eV' % (Lr * Ir / P0, EJ / Q, 1.380649e-23 * 4.2 / Q))
Lone = P0 / (2 * np.pi * Ir)
print('  with only one weak wall the same ring would need %.2g pH, about %.2g micrometers round; it has %.0f times that' % (Lone * 1e12, Lone / MU0 * 1e6, Lr / Lone))
sizes = []
for l in 10 ** np.linspace(-6, 3, 37):                             # L I in quanta, three alike walls
    x = brentq(lambda x: x - l * np.sin((np.pi - 2 * np.pi * x) / 3), 0, 0.5)
    sizes.append((l, x, np.degrees((np.pi - 2 * np.pi * x) / 3)))
res['ring'] = dict(LI=Lr * Ir / P0, wall_eV=EJ / Q, states=ring, one_wall_needs_pH=Lone * 1e12)
res['flux_by_size'] = sizes

print('--- a seam of foam, at the edge of the lock')
rows = []
for f in (m.kelvin_box(5), m.weaire_phelan(3), m.thrown(1), m.thrown(2), m.thrown(11, even=3), m.thrown(12, even=3)):
    p = f.area / f.h                                              # wall capacitors in eps0 d; couplings go as these
    n = f.N
    Ci, cost = m.capacitors(f)
    adj = np.zeros((n, n))
    np.add.at(adj, (f.wi, f.wj), p)
    np.add.at(adj, (f.wj, f.wi), p)
    ev = np.linalg.eigvalsh(adj)
    x_plain, x_half = cost.mean() / ev[-1], cost.mean() / -ev[0]   # by averages: largest gain against one charge's cost
    Jw = x_half * p
    move = 0.5 * m.UNIT * (Ci[f.wi, f.wi] + Ci[f.wj, f.wj] - 2 * Ci[f.wi, f.wj])
    Js = Jw[f.seam_w]
    pick = np.argsort(np.random.default_rng(0).random(len(f.seams)))[:300]
    co = m.Coils(f)
    I = np.zeros((len(f.walls), len(pick)))                        # one ampere round each of these seams, nothing elsewhere
    for k in range(3):
        np.add.at(I, (f.seam_w[pick, k], np.arange(len(pick))), f.seam_s[pick, k])
    own = co.flux(I)[pick, np.arange(len(pick))]
    amps = Q / HBAR * Js.mean(1)[pick] * np.sin(np.pi / 3)
    x = MU0 * D * own * amps / (H / Q)
    s3 = np.sort(Js, 1)
    can = 1 / s3[:, 0] < 1 / s3[:, 1] + 1 / s3[:, 2]
    row = dict(foam=f.name, cost_J=cost.mean(), more_than_plain=x_half / x_plain, sum_per_voxel_J=2 * Jw.sum() / n, wall_J=Jw.mean(),
               move_J=(move * p).sum() / p.sum(), J_over_move=(Jw * p).sum() / p.sum() / ((move * p).sum() / p.sum()),
               ampere=float(np.median(amps)), coil_mu0d=float(np.median(own)), flux_median=float(np.median(x)),
               flux_most=float(x.max()), seams_that_could_have_a_hand_alone=float(can.mean()), set_free_J=float(np.median(Js.mean(1)) / 2))
    rows.append(row)
    print('  ' + ', '.join(f'{k} {v:.4g}' if isinstance(v, float) else f'{v}' for k, v in row.items()))
res['foam'] = rows
m.save('seam', res)
