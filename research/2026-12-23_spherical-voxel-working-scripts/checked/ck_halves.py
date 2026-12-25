"""Second half of the independent check, tested again by me: what it found in section 9HA (the electron's two halves at a voxel with four ports).
Shares by port, the coil's rest rate, the second set of levels half a turn higher, how the one per cent hangs on the voxel's free angle, the rule of summing,
the tanks off tune, the pion. Written for this check; from halves/ha_lib.py only the net itself is taken.
Only levels of fixed nets, sums and arithmetic; nothing is stepped in time.  Run as: python3 ck_halves.py   (under a minute)   Writes out/halves.json"""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'halves'))
from ha_lib import S_two_part, U_four, common, nsig, ports, s0                       # the net of section 9HA

out, n = {}, ports(4)
rng = np.random.default_rng(20261225)


def directions(m):
    v = rng.normal(size=(m, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def turned(U):
    """Levels omega tau, sorted, and their waves."""
    e, V = np.linalg.eig(U)
    w = -np.angle(e)
    i = np.argsort(w)
    return w[i], V[:, i]


# ---------------------------------------------------------------- 1. by which ports a half comes in, in every direction
off = 0.
for k in directions(300):
    for d3 in (.25, .5, .75):
        w, V = turned(U_four(1e-4 * k, n, S_two_part(n, 1, -1, np.exp(1j * np.pi * d3))))
        for i in np.where(abs(w) < 1e-3)[0]:
            v = V[:8, i].reshape(4, 2)                                          # what comes in at a voxel of the first kind
            share = (abs(v)**2).sum(1) / (abs(v)**2).sum()
            behind = np.sign(w[i])                                              # plus: the wave runs along k; minus: against it
            off = max(off, abs(share - (1 - behind * n @ k) / 4).max())
k = directions(400000)
s = (1 - k @ n.T) / 4
two = np.sort(s, 1)[:, 2:].sum(1)
back = (k @ n.T < 0)
out['shares'] = dict(rule='share by port j = (1 - n_j.k)/4', rule_off_at_most=float(off), best_pair=dict(least=float(two.min()), mean=float(two.mean()), most=float(two.max())),
                     directions_with_two_ports_behind=float((back.sum(1) == 2).mean()), with_one=float((back.sum(1) == 1).mean()), with_three=float((back.sum(1) == 3).mean()),
                     along_a_cube_axis=sorted(((1 - n @ [1, 0, 0]) / 4).tolist()), along_a_contact=sorted(((1 - n @ n[0]) / 4).tolist()), against_a_contact=sorted(((1 + n @ n[0]) / 4).tolist()),
                     pair_along_a_cube_axis=float((1 + 1 / np.sqrt(3)) / 2))
print(out['shares'])

# ---------------------------------------------------------------- 2. the coil to ground: its rest rate against its own miss
rows = []
for x in (1e-1, 1e-2, 1e-3, 1e-4):                                              # x = Z0 tau / L
    w = brentq(lambda w: np.cos(w) + x / (4 * w) * np.sin(w) - 1, 1e-9, 1.)
    rows.append(dict(coil=x, rest_rate=w, over_root_of_half_the_coil=w / np.sqrt(x / 2), miss_at_its_own_rate=2 * np.arctan(x / (4 * w)), rest_rate_over_miss=w / (2 * np.arctan(x / (4 * w)))))
P = common(4)[::2, ::2] @ common(4)[::2, ::2].conj().T                           # one voltage a port: the common wave
rest, slope = [], 0.
for mu in (.01, .02):
    S = np.exp(1j * mu) * P + np.exp(-1j * (np.pi + mu)) * (np.eye(4) - P)       # a plain wave with a fixed miss
    w, _ = turned(U_four(np.zeros(3), n, S))
    near = np.sort(w[abs(w) < .1])
    rest.append(dict(miss=mu, levels_at_rest=near.tolist()))
    for q in directions(40):
        w, _ = turned(U_four(.02 * q, n, S))
        near = np.sort(w[abs(w) < .1])
        slope = max(slope, abs((near[-1] - near[0]) / 2 / np.sqrt(mu**2 + .02**2 / 3) - 1))
out['coil'] = dict(rows=rows, plain_wave_with_a_fixed_miss=rest, half_distance_off_at_most=float(slope))
print(out['coil'])

# ---------------------------------------------------------------- 3. the second set of levels, half a turn a hop higher, and the crossings at the zone's faces
S = S_two_part(n, np.exp(1j * .01), -np.exp(-1j * .01), 1j)
w, _ = turned(U_four(np.zeros(3), n, S))
pair = 0.
for q in rng.uniform(-4, 4, (300, 3)):
    a, _ = turned(U_four(q, n, S))
    b = np.sort((a + np.pi + np.pi) % (2 * np.pi) - np.pi)
    pair = max(pair, abs(np.sort(a) - b).max())
face = np.array([np.pi * np.sqrt(3) / 2, 0, 0])
cross = []
for mu in (0., .05):
    for d3 in (.25, .5):
        Sx = S_two_part(n, np.exp(1j * mu), -np.exp(-1j * mu), np.exp(1j * np.pi * d3))
        a, _ = turned(U_four(face, n, Sx))
        levels = np.unique(np.round(np.where(a < -np.pi + 1e-7, a + 2 * np.pi, a), 7))
        speeds = []
        for q in directions(20):
            b, _ = turned(U_four(face + 1e-4 * q, n, Sx))
            d = np.array([min(abs((y - x + np.pi) % (2 * np.pi) - np.pi) for x in levels) for y in b]) / 1e-4
            speeds += [d.min(), d.max()]
        cross.append(dict(miss=mu, free_angle_over_pi=d3, places=len(levels), waves_at_each=16 / len(levels), levels=levels.tolist(), speed=[float(min(speeds)), float(max(speeds))]))
grain = 5e-28                                                                    # m, a contact's length, the branch's working figure
c, hbar, me = 299792458., 1.054571817e-34, 9.1093837015e-31
tau = grain / (3 * c)                                                            # the halves run at a third of a contact's speed
out['doubles'] = dict(levels_at_rest_miss_0p01=w.tolist(), waves_near_nought=int((abs(w) < .1).sum()), waves_near_half_a_turn=int((abs(abs(w) - np.pi) < .1).sum()), every_level_has_one_half_a_turn_higher_off_at_most=float(pair),
                      at_the_zone_faces=cross, half_a_turn_a_hop_in_electron_rest_rates=float(np.pi / tau / (me * c**2 / hbar)))
print(out['doubles'])

# ---------------------------------------------------------------- 4. the one per cent of Q806 against the voxel's free angle
rows = []
for d3 in (.05, .1, .25, .5, .75, .9, .95):
    worst = 0.
    for sign in (1, -1):
        S = S_two_part(n, np.exp(1j * sign * .01), -np.exp(-1j * sign * .01), np.exp(1j * np.pi * d3))
        for q in directions(60):
            for kd in (.003, .01, .03):
                w, _ = turned(U_four(kd * q, n, S))
                near = np.sort(sorted(w, key=abs)[:4])[[0, -1]]
                worst = max(worst, abs((near[1] - near[0]) / 2 / np.sqrt(1e-4 + kd**2 / 9) - 1))
    rows.append(dict(free_angle_over_pi=d3, off_at_most=float(worst)))
out['one_per_cent'] = rows
print(rows)

# ---------------------------------------------------------------- 5. the cost of a push on the hands (Q814): what the rule of summing decides
B2 = lambda x: x * x - x + 1 / 6
T = np.array([n[0] - n[i] for i in (1, 2, 3)])
grid = (np.arange(12) + .5) / 12
K = np.array(list(itertools.product(grid, grid, grid))) @ (2 * np.pi * np.linalg.inv(T).T)


def push(a, S, k):
    D = np.zeros((2, 8, 8), complex)
    for j in range(4):
        for i, sg in enumerate((1, -1)):
            right = (s0 + sg * nsig(n[j])) / 2
            D[i, 2 * j:2 * j + 2, 2 * j:2 * j + 2] = np.exp(-1j * sg * n[j] @ k) * (np.exp(-1j * sg * a @ n[j]) * right + np.exp(1j * sg * a @ n[j]) * (s0 - right))
    U = np.zeros((16, 16), complex)
    U[:8, 8:], U[8:, :8] = D[1] @ S, D[0] @ S
    return -np.angle(np.linalg.eigvals(U))


S = S_two_part(n, 1, -1, 1j)
cost = {}
for a in (0., .2):
    L = np.array([push(np.array([a, 0, 0]), S, k) for k in K])
    cost[a] = (float(np.pi * B2(abs(L) / (2 * np.pi)).sum() / len(K) / 2), float(np.minimum(L, 0).sum() / len(K) / 2))
out['push'] = dict(radian_a_contact=.2, cost_with_all_levels_of_a_delay_line=(cost[.2][0] - cost[0.][0]) / .04, cost_with_one_turn_of_levels_only=(cost[.2][1] - cost[0.][1]) / .04)
print(out['push'])

# ---------------------------------------------------------------- 6. two tanks where a contact is not a whole number of turns (Q808)
rows = []
for spare in (0., .1, .2, .3):
    for store in (.2, 1., 5.):
        tank = lambda w, w0: 2 * np.arctan((w - w0) * store / 2)
        mid = brentq(lambda w0: spare + tank(0., w0), -40, 40)                    # both tanks tuned so that the halves are weightless at nought
        lev = [brentq(lambda w: w + spare + tank(w, mid + d), -1, 1) for d in (-.005, .005)]
        rows.append(dict(contact_off_by=spare, store_over_hop=store, rest_rate_over_formula=abs(lev[1] - lev[0]) / (.01 * store / (store + 1))))
out['tanks'] = rows
print([(r['contact_off_by'], r['store_over_hop'], round(r['rest_rate_over_formula'], 4)) for r in rows])

# ---------------------------------------------------------------- 7. the pion, and the electron's link to the Higgs field
e, mu, pi = .51099895, 105.6583755, 139.57039
r = (e / mu)**2 * ((pi**2 - e**2) / (pi**2 - mu**2))**2
out['pion'] = dict(turning_alone=r, measured=1.2327e-4, off=r / 1.2327e-4 - 1, with_lights_part=1.2352e-4, off_with_lights_part=1.2352 / 1.2327 - 1)
out['higgs_link'] = float(np.sqrt(3.0e-4 / 5e-9))
print(out['pion'], out['higgs_link'])
json.dump(out, open(os.path.join(HERE, 'out', 'halves.json'), 'w'), indent=1)
