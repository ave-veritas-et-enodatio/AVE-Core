"""Q1940 to Q1947: the control view of the foam circuit. What one shunt in the common return sees, the echo at standstill, the voxel as a virtual
neutral, how the return of a moving charge splits, and how late light's loop may answer. Writes out/control.json."""
import itertools
import time
from scipy.optimize import brentq
from v2_lib import *

t0 = time.time()
res = {}
rng = np.random.default_rng(1940)
beat = C / D                                                                            # rad/s, c/d

# ---------------------------------------------------------------- Q1940: eight states, one shunt, one neutral
Clarke = np.array([[2 / 3, -1 / 3, -1 / 3], [0, 1 / np.sqrt(3), -1 / np.sqrt(3)], [1 / 3, 1 / 3, 1 / 3]])
rows = {}
I3 = rng.normal(size=(2000, 3))
floating = I3 - I3.mean(1, keepdims=True)
for S in itertools.product((0, 1), repeat=3):
    s = np.array(S, float)
    i_f, i_n = floating @ s, I3 @ s                                                     # what flows from the plus rail through the high sides that are on
    one = min(np.abs(i_f - k * floating[:, j]).max() for j in range(3) for k in (-1, 1))
    a, b, z = Clarke @ s
    low_f, low_n = floating @ (1 - s), I3 @ (1 - s)                                     # the shunt in the common return of the three low sides
    rows[''.join(map(str, S))] = dict(low_side_floating=float(np.abs(low_f).max()), low_side_with_neutral_wire_is_the_whole_neutral_current_to=float(np.abs(low_n - I3.sum(1)).max()),
                                      shunt_floating=float(np.abs(i_f).max()), equals_one_phase_to=float(one), shunt_with_neutral_wire=float(np.abs(i_n).max()),
                                      whole_neutral_current_to=float(np.abs(i_n - I3.sum(1)).max()), alpha_beta=float(np.hypot(a, b)), zero=float(z))
res['states'] = rows
sig_ab = {tuple(np.round((Clarke @ np.array(s, float))[:2], 9) + 0.0) for s in itertools.product((0, 1), repeat=3)}
sig_z = {round((Clarke @ np.array(s, float))[2], 9) for s in itertools.product((0, 1), repeat=3)}
res['told_apart'] = dict(by_alpha_beta=len(sig_ab), by_zero=len(sig_z), by_both=len({tuple(np.round(Clarke @ np.array(s, float), 9) + 0.0) for s in itertools.product((0, 1), repeat=3)}))

# ---------------------------------------------------------------- Q1941: the echo of a short stretch, and the drive's
tie = 9.1093837139e-31 * C / HBAR * D                                                   # turned amplitude a voxel


def echo(E, m, length):
    """one half sent in at beat E through a stretch where m (complex) ties the halves: i R' = -E R + m L, -i L' = -E L + m* R; what comes back"""
    A = 1j * np.array([[E, -m], [np.conj(m), -E]])
    w, V = np.linalg.eig(A * length)
    M = V @ np.diag(np.exp(w)) @ np.linalg.inv(V)                                       # (R, L) at the far end from (R, L) at the near end
    return -M[1, 0] / M[1, 1]                                                           # nothing comes in from the far side


out = []
for over in (1.01, 2, 10, 1e2, 1e4):
    ell = .01 * 2 * np.pi / over / 2                                                    # half a hundredth of a wave, in electron lengths
    r = echo(over, 1.0, ell)
    out.append([over, ell, float(abs(r) / ell)])                                        # echo over length in electron lengths: N ties
turn = [[float(a), float(np.angle(echo(3., np.exp(2j * a), .01) / echo(3., 1., .01)))] for a in np.linspace(0, np.pi, 9)]


def drive(Ld, Lq, th, wh=1.0):
    """current answer to a voltage that turns: L di/dt = v in the frame that stands still; parts that turn with it and against it"""
    c, s = np.cos(th), np.sin(th)
    Rm = np.array([[c, -s], [s, c]])
    Y = Rm @ np.diag([1 / Ld, 1 / Lq]) @ Rm.T
    v = np.array([1, -1j])                                                              # v = Re[(1, -i) e^{i w t}], turns forward
    i = Y @ v / (1j * wh)
    fwd, bwd = (i[0] + 1j * i[1]) / 2, (i[0] - 1j * i[1]) / 2                           # i = fwd (1,-i) + bwd (1, i)
    return fwd, bwd


dr = []
for Ld, Lq, th, wh in ((1, 2, .3, 1), (1, 1.1, 1.2, 50), (3, .5, 2.0, 1e3)):
    f, b = drive(Ld, Lq, th, wh)
    f0, b0 = drive(Ld, Lq, 0, wh)
    dr.append(dict(Ld=Ld, Lq=Lq, ratio=float(abs(b / f)), said=abs(Ld - Lq) / (Ld + Lq), phase=float(np.angle(b / b0)), said_phase=float(np.angle(np.exp(2j * th * np.sign(1)))), half_turn=float(abs(drive(Ld, Lq, th + np.pi, wh)[1] - b))))
chart = {}
for beta in (0., .5, .9, 1 - 1e-6):                                                     # a line without end: the wave that runs right, its other half over its one half
    g = 1 / np.sqrt(1 - beta ** 2)
    w_, V_ = np.linalg.eig(np.array([[g * (1 + 1e-13j), -1.], [1., -g * (1 + 1e-13j)]]))
    j = np.argmax(w_.real) if beta else np.argmax(w_.imag)
    chart[beta] = [float(abs(V_[1, j] / V_[0, j])), float(np.sqrt((1 - beta) / (1 + beta)))]
under = {}
for share in (.1, .5, .99):
    w_, V_ = np.linalg.eig(np.array([[share + 0j, -1.], [1., -share]]))
    j = np.argmax(w_.imag)
    under[share] = float(abs(V_[1, j] / V_[0, j]))
res['chart'] = dict(out_from_the_middle_by_speed=chart, under_its_own_beat=under, one_voxel=tie, d_and_q_apart_MeV=2 * 9.1093837139e-31 * C ** 2 / Q / 1e6)
res['echo'] = dict(tie_a_voxel=tie, over_N_ties=out, turned=turn, drive=dr)


# ---------------------------------------------------------------- Q1942, Q1943: is a voxel a virtual neutral?
def ends(f):
    a = np.zeros((len(f.walls), f.N))
    for i, w in enumerate(f.walls):
        a[i, w.b[0]] += 1
        a[i, w.a[0]] -= 1
    return a


def kelvin_box(m):
    a = 2 ** (1 / 3)
    p = np.array([[i, j, k] for i in range(m) for j in range(m) for k in range(m)], float)
    return fc.Foam(np.vstack([p, p + .5]) * a, m * a * np.eye(3), f'Kelvin, {2*m**3} voxels', reach=1)


foams = [fc.kelvin(), fc.weaire_phelan()] + [fc.disordered(s, 40) for s in (1, 2, 3)]
own, off = {}, {}
for f in foams:
    n = Lumps(f)
    worst, ident, clean = 0, 0, 0
    for _ in range(6):                                                                  # waves at any wave number: the charges on each voxel's walls
        k = rng.normal(size=3) * 2
        w, v = np.linalg.eigh(n.matrix(k))
        q = np.sqrt(n.C)[:, None] * v                                                   # charge on every wall
        s = np.abs(n.D0(k).conj().T @ q)
        moving = w > 1e-8 * w.max()
        worst = max(worst, s[:, moving].max())
        ident = max(ident, np.abs(n.D1(k) @ n.D0(k)).max())                             # round a seam, voltages that come from potentials cancel
        assert moving.sum() == n.nw - f.N
        A = n.D1(k) / np.sqrt(n.L)[:, None] / np.sqrt(n.C)[None, :]                     # the same waves by the net's own two maps, seams from walls
        sv, vh = np.linalg.svd(A, full_matrices=False)[1:]
        q = np.sqrt(n.C)[:, None] * vh[sv > 1e-6 * sv.max()].conj().T
        assert q.shape[1] == n.nw - f.N
        clean = max(clean, np.abs(n.D0(k).conj().T @ q).max())
    # an even field: V = -E.x; what a neutral voxel settles at beside its own middle
    A = np.array([w.area for w in f.walls])
    nrm = np.array([f.pts[w.b[0]] + np.array(w.b[1]) @ f.cell - f.pts[w.a[0]] - np.array(w.a[1]) @ f.cell for w in f.walls])
    h = np.linalg.norm(nrm, axis=1)
    offset = {}
    for nm, c in (('area over distance', A / h), ('area alone', A.copy())):
        tot = np.zeros(f.N)
        shift = np.zeros((f.N, 3))
        for i, w in enumerate(f.walls):
            tot[w.a[0]] += c[i]; tot[w.b[0]] += c[i]
            shift[w.a[0]] += c[i] * nrm[i]; shift[w.b[0]] -= c[i] * nrm[i]
        shift /= tot[:, None]
        # one voxel alone, neighbours at the field's own values; and all voxels free together
        G = n.D0(np.zeros(3)).real
        b = -G.T @ (c[:, None] * nrm)
        free = np.linalg.lstsq(G.T @ (c[:, None] * G), b, rcond=None)[0]
        free -= free.mean(0)
        offset[nm] = dict(alone_rms=float(np.sqrt((shift ** 2).sum(1).mean() / 3)), together_rms=float(np.sqrt((free ** 2).sum(1).mean() / 3)), alone_most=float(np.linalg.norm(shift, axis=1).max()))
    signs = []
    for _ in range(400):
        s = rng.choice((-1., 1.), size=f.N) if f.N > 1 else None
        if s is None:
            break
        num, tot = np.zeros(f.N), np.zeros(f.N)
        for i, w in enumerate(f.walls):
            num[w.a[0]] += n.C[i] * s[w.b[0]]; num[w.b[0]] += n.C[i] * s[w.a[0]]
            tot[w.a[0]] += n.C[i]; tot[w.b[0]] += n.C[i]
        signs.append((num / tot) ** 2)
    own[f.name] = dict(plain_solver=float(worst), by_singular_vectors=float(clean), voltages_round_a_seam_from_potentials=float(ident))
    off[f.name] = dict(even_field=offset, random_signs_rms=float(np.sqrt(np.mean(signs))) if signs else None)
res['neutral'] = dict(charges_on_a_voxels_walls_in_a_wave=own, offsets=off)
kb = kelvin_box(3)
n = Lumps(kb)
G = ends(kb)
A = G.T @ (n.C[:, None] * G)
# at rest: solve with all others given, compare with the weighted average
V = rng.normal(size=kb.N)
one = n.C[np.abs(G[:, 0]) > 0]
assert len(one) == 14
i = 0
avg = -(A[i] @ V - A[i, i] * V[i]) / A[i, i]
U = lambda x: .5 * (n.C * (G @ np.where(np.arange(kb.N) == i, x, V)) ** 2).sum()
h_ = .5
big_ = one > one.mean()
sponge = float((one[~big_].sum() - one[big_].sum()) / one.sum())                        # plus and minus in turn: the eight across large walls opposite, the six across small ones alike
res_kelvin_signs = float(np.sqrt((one ** 2).sum()) / one.sum())
least = brentq(lambda x: (U(x + h_) - U(x - h_)) / 2 / h_, -9, 9)
all_ = load('parts')
p = all_['parts']
block = np.zeros(kb.N)
block[:10] = 1.
res['neutral'].update(random_signs_rms_on_Kelvins=res_kelvin_signs, neighbours_of_a_plus_voxel_in_an_ordered_sponge=sponge, at_rest_off_by=float(abs(least - avg)), one_charge_neighbours_held_V=Q / p['C_voxel_to_all_neighbours_F'], one_charge_neighbours_follow_V=p['one_charge']['V'],
                      share_of_large_walls=float(n.C.max() * 8 / A[0, 0]), weight_large_over_small=float(n.C.max() / n.C.min()), area_large_over_small=p['area_large_m2'] / p['area_small_m2'],
                      block_of_ten=dict(walls_that_see_it=int((np.abs(G @ block) > 0).sum()), walls_inside=int(((G @ block == 0) & ((np.abs(G) @ block) > 1.5)).sum())),
                      bend_at_an_electron_length=float((D / 3.8615926744e-13) ** 2))

# ---------------------------------------------------------------- Q1944: the return of a charge that crosses a wall: share that comes straight back through the same wall
ret = {}
for f in (kelvin_box(3), kelvin_box(4), fc.disordered(1, 40), fc.disordered(2, 40), fc.disordered(3, 40)):
    n = Lumps(f)
    G = ends(f)
    Ai = np.linalg.pinv(G.T @ (n.C[:, None] * G))
    x = n.C * np.einsum('ij,jk,ik->i', G, Ai, G)
    big = n.C > n.C.mean()
    ret[f.name] = dict(average=float(x.mean()), rule=(f.N - 1) / n.nw, range=[float(x.min()), float(x.max())], large=float(x[big].mean()) if 'Kelvin' in f.name else None, small=float(x[~big].mean()) if 'Kelvin' in f.name else None)
# endless foam: one cell, all wave numbers
kel = fc.kelvin()
n = Lumps(kel)
big = n.C > n.C.mean()
inf = {}
for g in (24, 48):
    x = np.zeros(n.nw)
    ks = even_grid(kel, g)
    for k in ks:
        d = n.D0(k)[:, 0]
        x += n.C * np.abs(d) ** 2 / (np.abs(d) ** 2 * n.C).sum()
    x /= len(ks)
    inf[g] = [float(x[big].mean()), float(x[~big].mean()), float(x.sum())]
ret['Kelvin, endless'] = dict(by_grid=inf)
res['return'] = ret

# ---------------------------------------------------------------- Q1945: poles of light's loop, as they come from its two integrators
f = fc.disordered(1, 40)
n = Lumps(f)
worst, grow = 0, 0
for _ in range(20):
    c, l = n.C * np.exp(rng.normal(size=n.nw)), n.L * np.exp(rng.normal(size=n.ns))
    M = n.D1(rng.normal(size=3))
    A = np.block([[np.zeros((n.nw, n.nw)), -M.conj().T / l[None, :]], [M / c[None, :], np.zeros((n.ns, n.ns))]])          # d/dt (charge, flux)
    s = np.sqrt(np.concatenate([1 / c, 1 / l]))                                                                           # the same loop in units in which the store is a plain sum of squares
    ev = np.linalg.eigvals(s[:, None] * A / s[None, :])
    worst = max(worst, np.abs(ev.real).max() / np.abs(ev).max())
kk = 1.0
gain = lambda w: kk ** 2 / (1j * w) ** 2
res['loop'] = dict(poles_off_the_axis_by=float(worst), gain_at_its_beat=float(abs(gain(kk))), phase_margin_deg=float(abs(180 - abs(np.degrees(np.angle(gain(kk) + 0j))))))

# ---------------------------------------------------------------- Q1946: a lag in the coils
lag = []
for kt in (1e-3, 1e-2, .1):
    w = 1 + 0j
    for _ in range(200):                                                                # w^2 = exp(i w tau), growth is Im w
        w = np.exp(.5j * w * kt)
    lag.append([kt, float(w.imag), kt / 2])
pev = 3.735e15 * Q / HBAR
T = 9.67 * 3.0856775814913673e19 / C
tau = 2 / pev ** 2 / T
res['lag'] = dict(growth=lag, beat_rad_per_s=pev, time_on_the_way_s=T, tau_for_one_e_fold_s=tau, shortest_waves_e_fold_s=2 / tau / (2 * np.pi * all_['all_waves_c_over_d']['light'][1] * beat) ** 2, swings_without_loss_Q=pev * T / 2, over_time_across_a_voxel=tau * beat)

# ---------------------------------------------------------------- Q1947: expansion as the only damper of a swing shared by all
hub = {}
for H0 in (67.4, 73.0):
    r = 3 * H0 * 1e3 / 3.0856775814913673e22
    hub[H0] = dict(rate_per_s=r, e_fold_Gyr=1 / r / 3.15576e16, per_swing_of_a_large_wall=r / p['corner_Hz']['large_wall'])
res['expansion'] = hub
# the bias's own ripple as a regulator, from the table values: 125.2 GeV and 4.1 MeV
res['bias'] = dict(damping_ratio=4.1e-3 / 2 / 125.2, swings_to_one_over_e_of_the_energy=125.2 / 4.1e-3 / 2 / np.pi)
save('control', res)
print(json.dumps(res, indent=1, default=float))
print(f'{time.time()-t0:.0f} s')
