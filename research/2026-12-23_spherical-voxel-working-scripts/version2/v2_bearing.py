"""Q1931 to Q1935 and the second half of Q1939: a wall whose gap is held by a trapped flux that pushes and a charge that pulls. One wall, a
line of walls, and a foam of voxels at one potential each. Writes out/bearing.json."""
import time
from scipy.optimize import linprog, minimize_scalar
from v2_lib import *

t0 = time.time()
res = {}
RK = H / Q ** 2
beat = HBAR * C / D
rng = np.random.default_rng(20261225)

# ---------------------------------------------------------------- Q1931: one wall, searched without the formula
rows = []
for n, m, ohm, l, w in ((1, 1, Z0, 1, 1), (97, 1, Z0, 1, 1), (97, 1, 5 * Z0, 1, 1), (3, 2, .3 * Z0, 2, .5), (50, 1, 2 * Z0, .7, .8)):
    cw = np.sqrt(2) * C                                                                 # thin walls: their own speed is 1.41 times light's
    e_w, m_w = 1 / (ohm * cw), ohm / cw
    q, F, L_, W_ = n * Q, m * H / Q, l * D, w * D                                       # flux runs across the width W_, the wall is L_ long the other way
    Ue, Um = lambda g: q ** 2 * g / (2 * e_w * L_ * W_), lambda g: F ** 2 * L_ / (2 * m_w * W_ * g)
    lg = np.linspace(-40, 20, 60001)                                                    # gap over spacing, natural logarithm
    U = Ue(np.exp(lg) * D) + Um(np.exp(lg) * D)
    lows = int(((U[1:-1] < U[:-2]) & (U[1:-1] < U[2:])).sum())
    s = minimize_scalar(lambda x: (Ue(np.exp(x) * D) + Um(np.exp(x) * D)) / beat, bracket=(lg[U.argmin()] - .1, lg[U.argmin()] + .1), tol=1e-14)
    g = np.exp(s.x) * D
    Cw, Lw = e_w * L_ * W_ / g, m_w * g * L_ / W_                                       # as a line of length L_: C and L of the whole wall
    rows.append(dict(charges=n, fluxes=m, wall_ohms=ohm, length=l, width=w, lowest_points=lows, gap_over_d=g / D, formula=float(L_ * F / q / ohm / D),
                     stores_equal_to=abs(Ue(g) / Um(g) - 1), root_L_over_C=np.sqrt(Lw / Cw), flux_over_charge_times_shape=F / q * L_ / W_,
                     store_hbar_c_over_d=(Ue(g) + Um(g)) / beat, quanta_round_the_wall=n * m * H * cw / W_ / beat))
res['one_wall'] = rows

# ---------------------------------------------------------------- Q1932: every wall of a foam held so: light's ohms are a shape times flux over charge
kel = fc.kelvin()


def shapes(wall):
    """root 2 times area over (width across the field times the distance of the middles), for all directions of the field in the wall"""
    e1 = (wall.poly[0] - wall.poly.mean(0))
    e1 = e1 / np.linalg.norm(e1)
    e2 = np.cross(wall.n, e1)
    out = []
    for a in np.linspace(0, np.pi, 721):
        u = np.cos(a) * e1 + np.sin(a) * e2                                             # the direction across the field
        out.append(np.sqrt(2) * wall.area / (np.ptp(wall.poly @ u) * wall.h))
    return min(out), max(out)


S = {'cubes': shapes(fc.cubes().walls[0])}
big = max(kel.walls, key=lambda w: w.area)
small = min(kel.walls, key=lambda w: w.area)
S['Kelvin, large walls'], S['Kelvin, small walls'] = shapes(big), shapes(small)
S['cubes'] = (np.sqrt(2), np.sqrt(2))                                                   # the field along an edge
res['shape'] = {k: dict(shape=v, ohms_one_and_one=[x * RK for x in v], charges_per_flux_for_377=[x * RK / Z0 for x in v]) for k, v in S.items()}

# the store of such a wall, with one whole flux and the charges that 377 ohms asks for
bear = {}
for nm, w, per in (('cubes', None, 3), ('Kelvin, large walls', big, 4), ('Kelvin, small walls', small, 3)):
    lohi = []
    for s in res['shape'][nm]['shape']:
        n = s * RK / Z0
        width = 1.0 if w is None else np.sqrt(2) * w.area / (s * w.h)
        lohi.append(n * 2 * np.pi * np.sqrt(2) / width)                                 # n quanta of 2 pi hbar c_w over the width
    bear[nm] = dict(store_per_wall_hbar_c_over_d=lohi, walls_owned=per)
noise = load('parts')['all_waves_c_over_d']['noise_light_hbar_c_over_d']
tot = {'cubes': [3 * bear['cubes']['store_per_wall_hbar_c_over_d'][0]] * 2,
       'Kelvin': [sum(bear[k]['walls_owned'] * f(bear[k]['store_per_wall_hbar_c_over_d']) for k in ('Kelvin, large walls', 'Kelvin, small walls')) for f in (min, max)]}
res['store'] = dict(per_wall=bear, per_voxel_hbar_c_over_d=tot, over_lights_noise={k: [x / noise for x in v] for k, v in tot.items()},
                    J_per_m3={k: [x * beat / D ** 3 for x in v] for k, v in tot.items()}, volts_times_e_on_cubes_hbar_c_over_d=float(res['shape']['cubes']['charges_per_flux_for_377'][0] * 4 * np.pi * ALPHA),
                    charges_on_a_cube_with_all_neighbours_opposite=6 * res['shape']['cubes']['charges_per_flux_for_377'][0], pairs_from_charges_on_one_voxel=[59, 86])


# ---------------------------------------------------------------- Q1933: a foam of voxels at one potential each
def ends(f):
    a = np.zeros((len(f.walls), f.N))
    for i, w in enumerate(f.walls):
        a[i, w.b[0]] += 1
        a[i, w.a[0]] -= 1
    return a


def foam_case(f, seed, reach=None):
    n = Lumps(f)
    r = np.random.default_rng(seed)
    G = ends(f)
    q = r.normal(size=f.N)
    q -= q.mean()                                                                       # charges on the voxels, together nought
    C0 = n.C

    def volts(y):
        c = C0 * np.exp(-y)                                                             # a gap grown by the factor e^y
        return G @ np.linalg.lstsq(G.T @ (c[:, None] * G), q, rcond=None)[0], c

    v, c = volts(np.zeros(n.nw))
    ue = .5 * c * v ** 2                                                                # electric store of each wall
    # (a) each wall keeps a flux of its own, as large as the balance asks
    Ea = lambda y: .5 * (lambda V: (V[1] * V[0] ** 2).sum())(volts(y)) + (ue * np.exp(-y)).sum()
    # exact second derivatives: electric store at fixed charges on the voxels, magnetic store at fixed flux
    A = G.T @ (c[:, None] * G)
    P = G @ np.linalg.pinv(A) @ (G.T * c)                                               # how the voltages answer
    # d v / d y_w = P[:, w] v_w  (charge that is pushed over by C_w getting smaller)
    dv = P * v[None, :]
    #  dU_e/dy_w = + ue_w(y) = c_w v_w^2 / 2 ;  second derivative: -c_w v_w^2/2 delta + c_w v_w dv_w/dy_x
    Hel = -np.diag(ue) + (c * v)[:, None] * dv
    Ha = Hel + np.diag(ue)
    Ha = (Ha + Ha.T) / 2
    # closed form of the test note, in the logarithm of the gap: 1/2 |(1 - Pi) z|^2 with z = sqrt(2 ue) y
    Pi_rest = np.sqrt(c)[:, None] * G @ np.linalg.pinv(A) @ G.T * np.sqrt(c)[None, :]
    z = np.sqrt(c) * v                                                                  # z^2 is twice the electric store, its sign that of the voltage
    form = z[:, None] * Pi_rest * z[None, :]
    # a direct check by finite steps along a few ways
    miss = 0
    for _ in range(6):
        d = r.normal(size=n.nw)
        d /= np.linalg.norm(d)
        h = 2e-3
        num = (Ea(h * d) - 2 * Ea(0 * d) + Ea(-h * d)) / h ** 2
        miss = max(miss, abs(num - d @ Ha @ d) / ue.max())
    ev = np.linalg.eigvalsh(Ha)
    big_ = ev.max()
    held, slack, run = int((ev > 1e-7 * big_).sum()), int((abs(ev) <= 1e-7 * big_).sum()), int((ev < -1e-7 * big_).sum())
    # (b) the flux belongs to a seam and may spread over its three walls: L_s goes as the sum over its walls of a share f_sw e^y, where the share is
    # the wall's piece of the triangle of the three middles, cut from the point at one distance from all three (the seam's own point)
    fsw = np.zeros((n.ns, n.nw))
    for s_, key in enumerate(n.seams):
        x = np.array([f.pts[i] + np.array(T) @ f.cell for i, T in key])
        e1, e2 = x[1] - x[0], x[2] - x[0]
        nn = np.cross(e1, e2)
        cen = x[0] + np.cross((e1 @ e1) * e2 - (e2 @ e2) * e1, nn) / (2 * nn @ nn)
        assert np.ptp(np.linalg.norm(x - cen, axis=1)) < 1e-9
        for t_, (a_, b_) in zip(np.nonzero(n.r == s_)[0], ((0, 1), (1, 2), (2, 0))):
            i = n.c[t_]
            assert abs(np.linalg.norm(x[a_] - x[b_]) - n.h[i]) < 1e-9                   # that side of the triangle does cross this wall
            fsw[s_, i] += np.cross(x[a_] - cen, x[b_] - cen) @ nn / (nn @ nn)
    assert np.allclose(fsw.sum(1), 1)
    out = dict(foam=f.name, voxels=f.N, walls=n.nw, held=held, slack=slack, run_away=run, at_most_held=f.N - 1, slack_share=slack / n.nw, finite_steps_off_by=float(miss),
               closed_form_off_by=float(np.abs(Ha - form).max() / np.abs(form).max()), blunt_triangles=float((fsw.min(1) < 0).mean()))
    # the seams' fluxes do as much of the push as they can, sum_s f_sw u_s <= u_e,w; what is left each wall does with a flux of its own
    lp = linprog(-np.ones(n.ns), A_ub=fsw.T, b_ub=ue, bounds=(0, None), method='highs')
    us = lp.x
    own = ue - fsw.T @ us
    assert lp.status == 0 and own.min() > -1e-9 * ue.max()
    #  U_M = sum_s u_s / (sum_w f_sw e^y_w) + sum_w own_w e^-y_w: second derivative 2 u f f^T - u diag(f) + diag(own)
    Hb = Hel + 2 * (fsw.T * us) @ fsw - np.diag(fsw.T @ us) + np.diag(own)
    Hb = (Hb + Hb.T) / 2
    Eb = lambda y: .5 * (lambda V: (V[1] * V[0] ** 2).sum())(volts(y)) + (us / (fsw @ np.exp(y))).sum() + (own * np.exp(-y)).sum()
    miss = 0
    for _ in range(6):
        d = r.normal(size=n.nw)
        d /= np.linalg.norm(d)
        h = 2e-3
        miss = max(miss, abs((Eb(h * d) - 2 * Eb(0 * d) + Eb(-h * d)) / h ** 2 - d @ Hb @ d) / ue.max())
    evb = np.linalg.eigvalsh(Hb)
    cut = 1e-7 * abs(evb).max()
    out['seam_flux'] = dict(share_of_the_push=float(us.sum() / ue.sum()), held=int((evb > cut).sum()), slack=int((abs(evb) <= cut).sum()), run_away=int((evb < -cut).sum()),
                            most_negative_over_most_positive=float(evb.min() / evb.max()), finite_steps_off_by=float(miss), walls_no_flux_seam_touches=int(((fsw.T @ us) < 1e-9 * ue.max()).sum()))
    return out


def kelvin_box(m):
    """m^3 cells of Kelvin's foam in one box, so that voxels can hold unlike charges"""
    a = 2 ** (1 / 3)
    p = np.array([[i, j, k] for i in range(m) for j in range(m) for k in range(m)], float)
    return fc.Foam(np.vstack([p, p + .5]) * a, m * a * np.eye(3), f'Kelvin, {2*m**3} voxels', reach=1)


cases = [foam_case(kelvin_box(2), 1), foam_case(kelvin_box(3), 2)] + [foam_case(fc.disordered(s, 40), s) for s in (1, 2, 3)]
res['foam'] = cases


# ---------------------------------------------------------------- Q1934: slow light along a line of such walls
def line(k, K, mass):
    """charge a, flux b, gap y and its rate p, all as shares; k in 1/length, speed 1; K: holder's stiffness over the flux's own; mass: the gap's
    own swing would be at sqrt((1+K)/mass). d/dt of each."""
    M = np.zeros((4, 4), complex)
    i = 1j * k
    M[0, 1], M[0, 2] = -i, i                                                            # a' = -d/dx (b - y)
    M[1, 0], M[1, 2] = -i, -i                                                           # b' = -d/dx (a + y)
    M[2, 3] = 1
    M[3, 0], M[3, 1], M[3, 2] = -1 / mass, 1 / mass, -(1 + K) / mass                    # mass y'' = b - a - y - K y
    return np.linalg.eigvals(M) * 1j                                                    # beats: exp(-i beat t)


rows = []
for K in (0, .5, 1, 3, 10, 1e3, 1e6):
    k = 1e-3
    b = line(k, K, 1.0)
    b = np.sort_complex(b)
    slow = np.sort((b[np.abs(b) < .1] / k).real)
    fast = np.abs(b[np.abs(b) > .1])
    rows.append(dict(holder=K, slow_speeds=slow.tolist(), said=[(1 - K) / (1 + K), 1.0], gap_beat=fast.tolist(), growing=float(np.abs(b.imag).max())))
res['slow_light'] = rows
hi = np.sort(line(1e3, 0, 1.0).real / 1e3)
res['fast_light_speeds'] = hi.tolist()
# the wall seen from a slow meter: what is left of 1/C and 1/L
res['slow_meter'] = {str(K): K / (1 + K) for K in (0, 1, 10, 1e3)}


# ---------------------------------------------------------------- Q1935: rings that can keep a flux
def rings(f):
    G = ends(f)
    E, V, r = G.shape[0], G.shape[1], np.linalg.matrix_rank(G)
    return dict(foam=f.name, islands=0, all_walls_carry=int(E - r), per_voxel=float((E - r - 1) / V), of_them_the_box_itself=3)


res['rings'] = [rings(kelvin_box(3)), rings(fc.disordered(1, 40))]
save('bearing', res)
print(json.dumps(res, indent=1, default=float))
print(f'{time.time()-t0:.0f} s')
