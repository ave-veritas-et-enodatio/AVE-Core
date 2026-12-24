"""Works lines Q620 to Q624, the first part of Q627, and Q628 to Q631 of the test note
research/2026-12-24_does-a-melted-skin-keep-a-black-hole-black-..._prereg.md.

Closed formulas, and wave equations solved at fixed rates. Nothing is stepped in time.
The nets of voxels (Q625, Q626, the second part of Q627) are in ms_net.py.
Usage: python ms_lines.py   (some 15 s; needs numpy, scipy, mpmath)
"""
import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, linprog, minimize_scalar

from ms_common import *

lines, num = [], {}

# ================================================================ Q620 the limit, and this hole's own numbers
suns, z, spin = val("GW250114_suns_far"), val("GW250114_z"), val("GW250114_spin")
T = suns * MSUN_T                                                    # GM/c^3 as seen by us, s
length = suns / (1 + z) * MSUN_LEN                                   # GM/c^2 at the hole, m
rp, rm, turn, own = edge_of(spin)
ring = kerr_ring(spin)
W0, W1 = measure(0.37367), measure(ring.real, spin)
unit_ms = T / own * 1e3                                              # the edge's own unit of time, as seen by us


def first_return_s(dist):
    """The search's own formulas: a surface at the real distance dist, in m."""
    eps = (rp - rm) * (dist / length / (2 * rp))**2
    return -4 * rp / (rp - rm) * math.log(eps / 2) * T


passed = json.loads((HERE.parent / "yield/level.json").read_text())["numbers"]["Q606"]["passed"]
before = LIMIT_BEFORE / passed
back = [first_return_s(q * D) for q in (0.5, 12)]
num["Q620"] = dict(limit_height=LIMIT, limit_power=LIMIT**2, limit_dB=20 * math.log10(LIMIT), used_before_power=before,
                   times_tighter=before / LIMIT**2, ring_down_rate=ring, ring_down_Hz=ring.real / (2 * math.pi * T),
                   unit_ms=unit_ms, first_return_s={"last voxel": back[0], "12 spacings": back[1]},
                   measure_with_spin=W1, measure_with_spin_and_decay=measure(ring, spin), measure_without_spin=W0,
                   wavelength_over_distance=dict(with_spin=2 * math.pi / W1, without_spin=2 * math.pi / W0))
lines.append(("Q620", 25 <= before / LIMIT**2 <= 30 and all(0.20 <= q <= 0.27 for q in back) and 0.60 <= W1 <= 0.70
              and 9 <= 2 * math.pi / W1 <= 10.5,
              f"{before/LIMIT**2:.1f} times tighter; first return {back[1]:.3f} to {back[0]:.3f} s; measure {W1:.3f}; wavelength {2*math.pi/W1:.2f} distances"))


# ================================================================ Q621 a net in good order
def far_wave(W, top, sign):
    """The wave rho^(sign i W) on the net in order, at layers top+1 and top; matched where the net is smooth."""
    n0 = int(max(4000, 60 * abs(W)**1.5, 4 * top))

    def smooth(r):                                                   # the net's own rule for the phase, 2 asin(W/2r) in place of W/r
        k = 2 * cmath.asin(W / (2 * r))
        return cmath.sqrt(1 / cmath.cos(k / 2)) * cmath.exp(sign * 1j * (W * cmath.log(r) + phase_tail(W, r)))
    u1, u0 = smooth(n0 + 0.5), smooth(n0 - 0.5)                      # layers n0+1 and n0
    for n in range(n0, top, -1):                                     # (n-1) u_(n-1) = ((2n-1) - W^2/rho_n) u_n - n u_(n+1)
        u1, u0 = u0, (((2 * n - 1) - W * W / (n - 0.5)) * u0 - n * u1) / (n - 1)
    return u1, u0


def phase_tail(W, r):
    """What the net's phase from r to far out differs by from W ln r: minus the integral of 2 asin(W/2r) - W/r."""
    x = W / (2 * r)
    t, ck = 0, 1.0                                                   # by the series of asin
    for k in range(1, 12):
        ck = ck * (2 * k - 1) / (2 * k)
        t += ck / (2 * k + 1) * x**(2 * k) / (2 * k)
    return -W * t


def ordered_return(W):
    """The return of the net in order, last voxel at half a spacing, nothing below it."""
    top = int(max(200, 3 * abs(W)))
    a, b = 1.0 + 0j, (1 - W * W / 0.5) * 1.0                         # u_1, and n u_2 = ((2n-1) - W^2/rho) u_1 at n = 1
    for n in range(2, top + 1):
        a, b = b, (((2 * n - 1) - W * W / (n - 0.5)) * b - (n - 1) * a) / n
        if abs(b) > 1e200:
            a, b = a / 1e200, b / 1e200
    # a = u_top, b = u_(top+1)
    i1, i0 = far_wave(W, top, -1)
    o1, o0 = far_wave(W, top, +1)
    # b/a = (i1 + R o1)/(i0 + R o0)
    return (a * i1 - b * i0) / (b * o0 - a * o1)


mirror = {}
for W in (0.3, W1, W0, 3.0, 10.0, 30.0, 100.0, 300.0):
    R = ordered_return(W)
    h = 1e-3 * max(1, W)**0.5
    slope = cmath.phase(ordered_return(W + h) / ordered_return(W - h)) / (2 * h)
    # the return's phase is 2 W ln(q): a mirror at rest at q gives a time -2 ln q against the wave's own arrival
    mirror[f"{W:.4g}"] = dict(height=abs(R), miss=abs(abs(R) - 1), time=slope, by_the_ray_rule=-2 * math.log(W / 4),
                              time_off=abs(slope + 2 * math.log(W / 4)))


def light_turns(mass, hz):
    Wl = 4 * mass * MSUN_T * 2 * math.pi * hz
    return Wl, Wl / 2 * D


light = {}
for name, mass in (("SgrA", Y.val("mass_SgrA")), ("M87", Y.val("mass_M87_ring"))):
    Wl, place = light_turns(mass, val("EHT_hz"))
    r_light_ring = 3.0489 * mass * MSUN_LEN                          # real distance from the edge to 3GM/c^2, no spin
    light[name] = dict(measure=Wl, turns_at_m=place, spacings=place / D, e_folds_from_the_light_ring=math.log(r_light_ring / place),
                       back_after_s=2 * 2 * mass * MSUN_T * 2 * math.log(4 * mass * MSUN_LEN / place))
num["Q621"] = dict(mirror=mirror, light=light)
# "to 1 per cent": of the way from there to the light ring's distance, in the same units of time, checked on 2 ln(rho/turn) from rho = 1000 W out
far = lambda W: 2 * math.acosh(2 * 1000 * W / W)
good_time = all(mirror[k]["time_off"] / far(float(k)) < 0.01 for k in mirror if float(k) >= 30)
lines.append(("Q621", all(q["miss"] < 1e-9 for q in mirror.values()) and good_time and 2e-14 <= light["SgrA"]["turns_at_m"] <= 5e-14
              and 3e-11 <= light["M87"]["turns_at_m"] <= 7e-11 and min(q["spacings"] for q in light.values()) > 1e13,
              f"largest miss from 1: {max(q['miss'] for q in mirror.values()):.1e}; times off by at most {max(mirror[k]['time_off'] for k in mirror if float(k) >= 30):.1e} units; "
              f"light turns at {light['SgrA']['turns_at_m']:.2e} m and {light['M87']['turns_at_m']:.2e} m"))

# ================================================================ Q622 a yield, as a metal gives
t = (np.arange(200000) + 0.5) / 200000 * 2 * math.pi
push = np.sin(t)                                                     # of the wave, along the load that is already at its yield
let_in = np.minimum(push, 0)                                         # the skin can shed load and take it back, and carries no more
sent_back = let_in - push
power = (sent_back**2).mean() / (push**2).mean()
own_rate = abs((sent_back * np.exp(-1j * t)).mean() / (push * np.exp(-1j * t)).mean())


def across(height, steps=40000):
    """Load held at the yield along 1, a small shake along 2: the share of the push across that is missing."""
    s1, s2, missing, old = 1.0, 0.0, 0.0, 0.0
    for x in height * np.sin(np.arange(1, steps + 1) / steps * 2 * math.pi):
        s2 += x - old                                                # stiffness 1, yield load 1
        old = x
        size = math.hypot(s1, s2)
        if size > 1:
            s1, s2 = s1 / size, s2 / size
        missing = max(missing, abs(s2 - x))
    return missing / height


missing = {str(q): across(q) for q in (0.1, 0.01, 0.001)}
num["Q622"] = dict(along=dict(power=power, height_at_own_rate=own_rate, power_at_own_rate=own_rate**2, over_limit=own_rate**2 / LIMIT**2),
                   across_missing_share=missing, across_goes_as_power=math.log10(missing["0.01"] / missing["0.001"]))
lines.append(("Q622", abs(power - 0.5) < 1e-4 and abs(own_rate**2 - 0.25) < 1e-4 and own_rate**2 / LIMIT**2 >= 70 and num["Q622"]["across_goes_as_power"] > 0.99,
              f"{power:.4f} of the power, {own_rate**2:.4f} at its own rate, {own_rate**2/LIMIT**2:.1f} times the limit; across: missing share falls {missing['0.01']/missing['0.001']:.1f} times for 10 times less height"))


# ================================================================ Q623 a thin melt with one relaxation time
def melt_return(W, theta, depth, floor):
    """theta: relaxation time over the time light takes for the distance of the melt's front. depth: front over last voxel. Bessel's equation, exact."""
    nu = 2j * mp.mpf(W)
    arg = lambda s: 2 * mp.sqrt(1j * W * s / mp.mpf(theta))
    P = lambda sg, s: mp.besselj(sg * nu, arg(s))
    dP = lambda sg, s: mp.besselj(sg * nu, arg(s), 1)
    sb = mp.mpf(1) / depth
    f = P if floor == "free" else dP
    A, B = f(-1, sb), -f(1, sb)
    top, dtop = A * P(1, 1) + B * P(-1, 1), A * dP(1, 1) + B * dP(-1, 1)
    Yq = -2 * W * W * top / (arg(1) * dtop)                          # flux over height at the front
    y = 1j * Yq / W
    return complex((1 - y) / (1 + y))


def melt_many(W, theta, depth, floor, steps=1200):
    """The same for whole arrays at once. The return itself obeys dR/d(ln s) = 2 i W R + s (1-R)^2/(2 theta), from +1 (free) or -1 (held)."""
    W, theta, depth = np.broadcast_arrays(np.asarray(W, float), np.asarray(theta, float), np.asarray(depth, float))
    R = np.full(W.shape, 1.0 if floor == "free" else -1.0, complex)
    x0 = -np.log(depth)
    h = -x0 / steps
    f = lambda x, R: 2j * W * R + np.exp(x) * (1 - R)**2 / (2 * theta)
    for n in range(steps):
        x = x0 + n * h
        k1 = f(x, R); k2 = f(x + h / 2, R + h / 2 * k1); k3 = f(x + h / 2, R + h / 2 * k2); k4 = f(x + h, R + h * k3)
        R = R + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return R


FRONT = 12 / 0.5                                                     # from half a spacing to 12
band = np.linspace(0.5 * W1, 1.5 * W1, 21)
thetas = np.logspace(-2, 3, 201)
thin = {}
for floor in ("free", "held"):
    R = melt_many(band[:, None], thetas[None, :], FRONT, floor)
    over = np.sqrt((abs(R)**2).mean(0))
    one = abs(R[10])                                                 # the middle of the band is the ring-down's own measure
    k, j = int(np.argmin(over)), int(np.argmin(one))
    w3, q3 = (band[0], band[-1]), (thetas[k // 2], thetas[k], thetas[160])
    thin[floor] = dict(least_over_the_band=over[k], at_time_in_crossings_of_the_skin=thetas[k], at_time_in_voxel_crossings=12 * thetas[k],
                       least_at_the_ring_down=one[j], at_time_for_that=thetas[j], over_the_band_at_that_time=over[j],
                       worst_miss_against_bessel=max(abs(melt_return(w, q, FRONT, floor) - melt_many(w, q, FRONT, floor)) for w in w3 for q in q3),
                       at_a_thousandth=abs(melt_return(W1, 1e-3, FRONT, floor)),
                       curve=[[float(a), float(b)] for a, b in zip(thetas[::4], over[::4])])
least = min(q["least_over_the_band"] for q in thin.values())
num["Q623"] = dict(band=[band[0], band[-1]], **thin)
lines.append(("Q623", least > 0.15, f"least over the band {thin['free']['least_over_the_band']:.3f} (free) and {thin['held']['least_over_the_band']:.3f} (held); "
              f"least at the ring-down's own measure {thin['free']['least_at_the_ring_down']:.3f} and {thin['held']['least_at_the_ring_down']:.3f}"))

# not a line: with the skin's depth as a second dial
depths = np.array([1.05, 1.1, 1.2, 1.25, 1.3, 1.5, 2, 3, 4, 6, 8, 12, 24, 48, 100, 1000])
fine = np.logspace(-2.5, 3, 441)
second = {}
for floor in ("free", "held"):
    R = melt_many(band[::4, None, None], fine[None, :, None], depths[None, None, :], floor, steps=600)
    over = np.sqrt((abs(R)**2).mean(0))
    k = over.argmin(0)
    second[floor] = [dict(front_over_last_voxel=float(d), least_over_the_band=float(over[k[i], i]), at_time=float(fine[k[i]]),
                          times_that_pass=[float(q) for q in fine[over[:, i] <= LIMIT][[0, -1]]] if (over[:, i] <= LIMIT).any() else None)
                     for i, d in enumerate(depths)]
num["any_depth"] = second

# ================================================================ Q624 a deep melt
deep = 6e13
x = 2 * mp.sqrt(1j * mp.mpf(W1) / (1000 / mp.mpf(deep)))             # the solution that dies away inward; its slope by the series for large argument
nu2 = 4 * (2j * mp.mpf(W1))**2
slope = -1j - 1 / (2 * x) + 1j * (nu2 - 1) / (8 * x * x)
y = 2j * mp.mpf(W1) * -1 / (x * slope)                               # i Y/W, with Y = -2 W^2 P/(x P')
front = complex((1 - y) / (1 + y))
simple = 1 - 4 * (cmath.sqrt(-1j * W1 * 1000 / deep)).real           # a wave meeting a runny half-space, by hand
num["Q624"] = dict(power_returned=abs(front)**2, power_not_returned=1 - abs(front)**2, by_hand=1 - simple, share_of_a_radian_it_holds_shape=W1 * 1000 / deep)
lines.append(("Q624", abs(front)**2 > 0.999, f"power not returned {1-abs(front)**2:.2e} (by hand {1-simple:.2e})"))

# ================================================================ Q627, first part: the best uneven edge
A = math.acosh(1 / LIMIT)
factor = math.exp(A / W1)
left = 1 / math.cosh(W1 * math.log(FRONT))


def by_search(width, w_min, w_max=25.0, cells=241, rates=700):
    """Least worst return over all rates in [w_min, w_max], over every share-out of depths in ln-depth of given width: a linear program."""
    x = np.linspace(-width / 2, width / 2, cells)
    w = np.linspace(w_min, w_max, rates)
    K = np.cos(2 * np.outer(w, x))
    cost = np.r_[np.zeros(cells), 1]
    up = np.block([[K, -np.ones((rates, 1))], [-K, -np.ones((rates, 1))]])
    s = linprog(cost, A_ub=up, b_ub=np.zeros(2 * rates), A_eq=[np.r_[np.ones(cells), 0]], b_eq=[1], bounds=[(0, None)] * cells + [(0, None)], method="highs")
    return s.fun


ends_per_e_fold = 2 * W1 * LIMIT / math.sqrt(1 - LIMIT**2)            # reported: if the same share of what is left ends in every e-fold, |R| = p/|p - 2iW|
num["Q627a"] = dict(factor_needed=factor, or_an_even_share_ending_in_each_e_fold=ends_per_e_fold, which_takes_e_folds=1 / ends_per_e_fold, factor_needed_at_0_645=math.exp(A / 0.645), least_left_between_half_and_12=left, by_search=by_search(math.log(FRONT), W1),
                    factor_without_spin=math.exp(A / W0), factor_from_half_the_ring_downs_measure=math.exp(A / (W1 / 2)))
q627a = factor >= 236 and left >= 0.25

# ================================================================ the ring-down with something else at its inner end, no spin, lengths in GM/c^2
def ring_down(level=None, loss=0.0, guess=0.37367 - 0.08896j):
    """Rate at which the standard hump for a two-lobed wave rings.

    level: a matched load sits where 2GM/(rc^2) = level, in place of the edge. loss: a share of the height lost in each e-fold of
    the clock rate, each way, in step with the pull: a drag rate g/(b c) with b = 1/(2 loss), which is 1/(b r^2) seen from far away.
    """
    drag = lambda r: 2 * loss / r**2
    V = lambda r: (1 - 2 / r) * (6 / r**2 - 6 / r**3)
    rm = max(3.0, 2 / level if level else 0)

    def wronskian(w):
        Q = lambda r: w * w + 1j * w * drag(r) - V(r)
        rhs = lambda r, y, turn=1: [turn * y[1] / (1 - 2 / r), -turn * Q(r) * y[0] / (1 - 2 / r)]
        # outside: along a slanted path into the complex plane, on which the wave that leaves dies away
        turn = cmath.exp(1j * 1.2)
        X = 70.0
        rX = rm + X * turn
        start = [1.0 + 0j, 1j * cmath.sqrt(Q(rX))]
        s = solve_ivp(lambda x, y: [-q for q in rhs(rm + (X - x) * turn, y, turn)], (0, X), start, rtol=1e-10, atol=1e-30, method="DOP853")
        out = s.y[:, -1]
        if level and 2 / level >= rm:
            inn = np.array([1.0, -1j * w])
        else:
            if level:
                r0, y0 = 2 / level, [1.0 + 0j, -1j * w]
            else:                                                    # exp(-i k r*) (1 + a1 (r-2)) next to the edge
                k = cmath.sqrt(w * w + 1j * w * drag(2.0))
                q1 = (V(2 + 1e-6) - 1j * w * (drag(2 + 1e-6) - drag(2.0))) / 1e-6
                a1 = q1 / (0.5 * (0.5 - 2j * k))
                r0 = 2 + 1e-6
                y0 = [1 + a1 * 1e-6, -1j * k * (1 + a1 * 1e-6) + (1 - 2 / r0) * a1]
            inn = solve_ivp(rhs, (r0, rm), np.array(y0, complex), rtol=1e-10, atol=1e-13, method="DOP853").y[:, -1]
        return (inn[1] * out[0] - inn[0] * out[1]) / (abs(inn[0]) * abs(out[0]))
    return newton(wronskian, guess, h=1e-5, tol=1e-9)


free = ring_down()
off = lambda w: (w.real / free.real - 1, free.imag / w.imag - 1)     # pitch, time of dying away
trail, w = [], free
for lev in (0.999, 0.995, 0.99, 0.98, 0.97, 0.96, 0.95, 0.94, 0.93, 0.92, 0.91, 0.90, 0.88, 0.86, 0.84, 0.82, 0.80, 0.75, 0.70, 0.667):
    w = ring_down(level=lev, guess=w)
    trail.append((lev, w, *off(w)))
allowed = lambda q: abs(q[2]) <= 0.04 and abs(q[3]) <= 0.11
k = next(i for i, q in enumerate(trail) if not allowed(q))
hold = [trail[k - 1][1]]


def beyond(lev):
    hold[0] = ring_down(level=lev, guess=hold[0])
    p, d = off(hold[0])
    return max(abs(p) / 0.04, abs(d) / 0.11) - 1


least_level = brentq(beyond, trail[k][0], trail[k - 1][0], xtol=1e-5)
real_way = lambda lev: math.sqrt((2 / lev) * (2 / lev - 2)) + 2 * math.log((math.sqrt(2 / lev) + math.sqrt(2 / lev - 2)) / math.sqrt(2))
num["Q629"] = dict(checked_against_standard=free, trail=[dict(level=q[0], rate=q[1], pitch=q[2], dying_time=q[3], allowed=bool(allowed(q))) for q in trail],
                   least_level=least_level, that_is_at_r=2 / least_level, real_distance_from_edge=real_way(least_level),
                   km_from_the_edge_of_62_suns=real_way(least_level) * 62 * MSUN_LEN / 1e3)
lines.append(("Q629", 0.85 <= least_level <= 0.98 and abs(free - (0.37367168 - 0.08896232j)) < 1e-6,
              f"least level {least_level:.4f}, r = {2/least_level:.3f} GM/c^2; without it {free:.7f}"))

# ================================================================ Q628 a small loss over the whole approach
way = real_way(2 / 3)                                                # from the edge to the light ring along a real ruler
folds = math.log(way * 62 * MSUN_LEN / (0.5 * D))
need = -math.log(LIMIT) / (2 * folds)                                # height lost in each e-fold, each way: exp(-2 folds x) = limit
too_much = brentq(lambda q: abs(off(ring_down(loss=q))[1]) - 0.10, 0.02, 0.4, xtol=1e-5)
at_need = off(ring_down(loss=need))
pulsar_level = 2 * MSUN_LEN * Y.val("J0740_mass") / (Y.val("J0740_km") * 1e3)
pulsar = 1 - math.exp(-2 * need * 0.5 * math.log(1 / (1 - pulsar_level)))
num["Q628"] = dict(light_ring_from_edge_GM=way, e_folds=folds, loss_needed=need, loss_needed_dB_per_e_fold=-20 * math.log10(math.exp(-need)),
                   loss_the_ring_down_allows=too_much, ring_down_at_the_least_loss=dict(pitch=at_need[0], dying_time=at_need[1]),
                   ring_down_at_the_most=dict(pitch=off(ring_down(loss=too_much))[0]),
                   window=too_much / need, pulsar_light_power_lost=pulsar,
                   with_the_planck_length_as_spacing=dict(e_folds=math.log(way * 62 * MSUN_LEN / (0.5 * Y.L_PLANCK)), loss=-math.log(LIMIT) / (2 * math.log(way * 62 * MSUN_LEN / (0.5 * Y.L_PLANCK)))),
                   light_of_the_pictures_height_back=math.exp(-2 * need * light["SgrA"]["e_folds_from_the_light_ring"]),
                   for_this_holes_own_spin_and_mass=dict(e_folds_from_one_GM=math.log(length / (0.5 * D))),
                   light_time_to_lose_2_718_at_the_ground_years=299792458.0 / (9.81 * need) / Y.YEAR)
lines.append(("Q628", 70 <= folds <= 80 and 0.017 <= need <= 0.021 and 0.06 <= too_much <= 0.12 and pulsar < 0.02,
              f"{folds:.1f} e-folds; {100*need:.2f} per cent each, each way; the ring-down allows {100*too_much:.1f}; pulsar light loses {100*pulsar:.2f} per cent"))

# reported, by hand: clock rates that differ from patch to patch at every size, patches one doubling of the depth high and several times
# broader than deep. The wave goes through each patch twice: height lost in each e-fold, both ways, 2 W^2 var(1/factor) ln 2.
uneven = lambda s: math.sinh(2 * math.log(s)) / (2 * math.log(s)) - (math.sinh(math.log(s)) / math.log(s))**2     # of 1/factor, by up to s either way
var = need / (W1**2 * math.log(2))
num["unevenness_at_every_size"] = dict(rms_needed=math.sqrt(var), up_to_either_way=brentq(lambda s: uneven(s) - var, 1.01, 10),
                                       lost_per_doubling_at_up_to_2=2 * W1**2 * uneven(2) * math.log(2)**2)

# ================================================================ Q630 room
share = lambda d, layers=12: 2 * math.pi * layers**2 * Y.L_PLANCK**2 / d**2   # of M c^2, with hbar c/d in every voxel of the skin, seen from far away
largest = math.sqrt(2 * math.pi) * 12
by_sum = {}
for m in (10.0, 62.0, 4.3e6):                                        # layer by layer, each at its own clock rate
    rs = 2 * m * MSUN_LEN
    by_sum[str(m)] = sum(4 * math.pi * rs**2 / D**2 * hbar * c / D * (n - 0.5) * D / (2 * rs) for n in range(1, 13)) / (m * SUN * c**2)
num["Q630"] = dict(share_at_5e_28=share(D), by_layers=by_sum, largest_spacing_in_planck_lengths=largest, layers_needed_at_5e_28=D / Y.L_PLANCK / math.sqrt(2 * math.pi),
                   that_is_m=D * D / Y.L_PLANCK / math.sqrt(2 * math.pi))
lines.append(("Q630", 30 <= largest <= 35 and share(D) < 1e-11 and all(abs(q / share(D) - 1) < 0.01 for q in by_sum.values()),
              f"spacing under {largest:.1f} Planck lengths; at 5e-28 m {share(D):.2e} of it"))

# ================================================================ Q631 the order there is in free space
PeV = 1e15 * e / (hbar * c)
path = lambda k, spread: 1 / (2 / (3 * math.pi) * spread**2 * k**4 * D**3)
way_m = val("light_way_kpc") * 1e3 * Y.PC
spread = math.sqrt(1 / (2 / (3 * math.pi) * (val("light_PeV") * PeV)**4 * D**3 * way_m))
num["Q631"] = dict(path_of_1_PeV_at_10_per_cent_m=path(PeV, 0.1), way_m=way_m, largest_spread=spread,
                   spacing_at_which_10_per_cent_would_do=(1 / (2 / (3 * math.pi) * 0.01 * (val("light_PeV") * PeV)**4 * way_m))**(1 / 3),
                   path_of_starlight_500_nm_on_l_node_cells_at_10_per_cent_m=1 / (2 / (3 * math.pi) * 0.01 * (2 * math.pi / 500e-9)**4 * Y.ELL**3))
lines.append(("Q631", path(PeV, 0.1) < 0.01 and spread < 1e-11, f"path {path(PeV, 0.1)*1e3:.1f} mm; differences under {spread:.1e}"))

if __name__ == "__main__":
    num["Q627a"]["holds"] = bool(q627a)
    report("lines.json", lines, num)
    print("Q627, first part", "HOLDS" if q627a else "FAILS", f"factor {factor:.0f}; least left {left:.3f} (by search {num['Q627a']['by_search']:.3f})")
