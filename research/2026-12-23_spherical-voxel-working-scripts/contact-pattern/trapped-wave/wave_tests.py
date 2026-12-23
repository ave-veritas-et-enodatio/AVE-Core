"""A trapped wave on the inner voxel's surface: the tests P1 to P9 and Q1 to Q3 of the note of 2026-12-23.
(A first attempt stopped on the frame check in harmonics() before any figure: its log is run_log_first_attempt.txt.
The only change since is good_rot(), which draws the frame again until no contact is near its pole, and the Q tests.)
Static: ranks and null vectors of fixed tables of surface harmonics at fixed contact points, exact rational
algebra, and static searches for a direction or a least value (the path of a search means nothing).
Nothing is stepped in time. Run: python3 wave_tests.py (about three minutes; writes wave_tests.json)."""
import json, os, math, itertools, collections
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog, least_squares, minimize
from scipy.special import lpmv

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "..", "cage-store"); ROLL = os.path.join(HERE, "..", "rolling-cage")
src = open(os.path.join(STORE, "store_tests.py")).read().split("# ---- W1")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = STORE")
exec(src)                                                         # the same cages and tables as the cage-store step, none of its tests
HERE = os.path.dirname(os.path.abspath(__file__))
P = {"arrangements": dict(seven=len(sevens), eight=len(eights))}
prism = np.vstack([tri, tri*np.array([1, 1, -1.0])])
LMAX = 12; LMAX_M = 14
rot_rng = np.random.default_rng(20261223)


def rand_rot(g):
    q = g.normal(size=4); q /= np.linalg.norm(q); a, b, c, d = q
    return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])


def norm(l, m): return math.sqrt((2*l+1)/(4*math.pi)*math.factorial(l-m)/math.factorial(l+m))*(math.sqrt(2) if m else 1.0)


def harmonics(l, pts):
    """Real surface harmonics of order l, orthonormal over the unit sphere, at the points: values (n, 2l+1) and the two
    parts of the surface slope (along the polar angle, and round the axis). Columns: m = 0, then (cos, sin) for m = 1..l."""
    pts = np.asarray(pts, float); x = pts[:, 2]; s = np.sqrt(1 - x*x); assert s.min() > 0.02, "a contact too near the pole of the frame"
    ph = np.arctan2(pts[:, 1], pts[:, 0]); V = []; T = []; F = []
    for m in range(l+1):
        Pm = lpmv(m, l, x); up = lpmv(m+1, l, x) if m+1 <= l else 0*x
        dn = lpmv(m-1, l, x) if m >= 1 else -lpmv(1, l, x)/(l*(l+1)) if l else 0*x
        dth = -0.5*((l+m)*(l-m+1)*dn - up); N = norm(l, m)
        if m == 0: V.append(N*Pm); T.append(N*dth); F.append(0*x)
        else:
            V += [N*Pm*np.cos(m*ph), N*Pm*np.sin(m*ph)]; T += [N*dth*np.cos(m*ph), N*dth*np.sin(m*ph)]
            F += [-m*N*Pm*np.sin(m*ph)/s, m*N*Pm*np.cos(m*ph)/s]
    return np.array(V).T, np.array(T).T, np.array(F).T


# self-check of the harmonics: orthonormal by quadrature, and slopes against differences
def _check():
    g = np.random.default_rng(5); n = 40
    xg, wg = np.polynomial.legendre.leggauss(n); phg = np.arange(2*n)*math.pi/n
    pts = np.array([[math.sqrt(1-a*a)*math.cos(b), math.sqrt(1-a*a)*math.sin(b), a] for a in xg for b in phg]); w = np.repeat(wg, 2*n)*math.pi/n
    worst = 0.0
    for l in (1, 2, 3, 7, 12):
        V, T, F = harmonics(l, pts); G = (V*w[:, None]).T @ V; worst = max(worst, abs(G - np.eye(2*l+1)).max())
        S2 = ((T*T + F*F)*w[:, None]).sum(0); worst = max(worst, abs(S2 - l*(l+1)).max())
        th = g.uniform(0.3, 2.8, 5); ph = g.uniform(0, 6.2, 5); h = 1e-6
        pt = lambda t, p: np.c_[np.sin(t)*np.cos(p), np.sin(t)*np.sin(p), np.cos(t)]
        _, T0, F0 = harmonics(l, pt(th, ph))
        dT = (harmonics(l, pt(th+h, ph))[0] - harmonics(l, pt(th-h, ph))[0])/(2*h); dF = (harmonics(l, pt(th, ph+h))[0] - harmonics(l, pt(th, ph-h))[0])/(2*h)/np.sin(th)[:, None]
        worst = max(worst, abs(T0 - dT).max()/l**2, abs(F0 - dF).max()/l**2)
    return worst
P["self_check_of_the_harmonics_worst_error"] = _check(); assert P["self_check_of_the_harmonics_worst_error"] < 1e-7


def good_rot(pts, g):
    """A frame drawn at random in which no contact is near the pole (the counts do not depend on the frame)."""
    while True:
        R = rand_rot(g); q = np.asarray(pts) @ R.T
        if np.sqrt(1 - q[:, 2]**2).min() > 0.1: return R


def tableV(l, pts):
    _, T, F = harmonics(l, pts); return np.vstack([T, F])       # no shift at a contact: both parts of the slope vanish


def tableS(l, pts): return harmonics(l, pts)[0]


def null(A):
    U, s, Vt = np.linalg.svd(A, full_matrices=True); r = int((s > TOL*s[0]).sum()); return Vt[r:].T, s


def tableM(l, pts):
    V, T, F = harmonics(l, pts); return np.vstack([V, T, F])     # all three parts of the motion held: the value and both parts of the slope


def untouched(pts, reading, R=None, lmax=None):
    R = good_rot(pts, rot_rng) if R is None else R; q = np.asarray(pts) @ R.T; tb = dict(V=tableV, S=tableS, M=tableM)[reading]
    return [null(tb(l, q))[0].shape[1] for l in range(1, (lmax or LMAX)+1)]


# ---- P1 seven round one, the count
exp7 = dict(V=[max(0, 2*l+1-14) for l in range(1, LMAX+1)], S=[max(0, 2*l+1-7) for l in range(1, LMAX+1)])
P1 = {}
for rd in "VS":
    got = [untouched(Q, rd) for Q in sevens]; P1[rd] = dict(expected=exp7[rd], stored_arrangement=got[0], arrangements_as_expected=sum(g == exp7[rd] for g in got), of=len(got),
                                                             others=[g for g in got if g != exp7[rd]][:5])
P["P1"] = P1; P["P1_holds"] = all(P1[rd]["arrangements_as_expected"] == len(sevens) for rd in "VS")

# ---- P2 two triangles
expA = dict(V=[max(0, 2*l+1-6) for l in range(1, LMAX+1)], S=[max(0, 2*l+1-3) for l in range(1, LMAX+1)])
P2 = {}
for rd in "VS":
    ga = [untouched(two_tri, rd) for _ in range(5)]; gp = [untouched(prism, rd) for _ in range(5)]
    assert all(g == ga[0] for g in ga) and all(g == gp[0] for g in gp)                     # the count does not depend on the frame
    P2[rd] = dict(expected_antiprism=expA[rd], antiprism=ga[0], prism=gp[0])
P2["antiprism_contacts_are_opposite_pairs"] = bool(all(min(np.linalg.norm(two_tri + p, axis=1)) < 1e-12 for p in two_tri))
P2["prism_has_an_opposite_pair"] = bool(any(min(np.linalg.norm(prism + p, axis=1)) < 1e-9 for p in prism))
P["P2"] = P2; P["P2_holds"] = all(P2[rd]["antiprism"] == expA[rd] for rd in "VS")

# ---- P3 the lock again
P3 = dict(seven=sum(untouched(Q, "V")[0] == 0 for Q in sevens), eight=sum(untouched(Q, "V")[0] == 0 for Q in eights),
          antiprism=untouched(two_tri, "V")[0], prism=untouched(prism, "V")[0])
P["P3"] = P3; P["P3_holds"] = bool(P3["seven"] == len(sevens) and P3["antiprism"] == 0)
P["eight_counts"] = {rd: dict(zigzag=untouched(zig8, rd), all_alike=bool(all(untouched(Q, rd) == [max(0, 2*l+1-(16 if rd == "V" else 8)) for l in range(1, LMAX+1)] for Q in eights))) for rd in "VS"}


# ---- P4 the lowest untouched patterns
def rate(l, rd): return math.sqrt((l-1)*(l+2)) if rd == "V" else math.sqrt(l*(l+1))


def shares(pts, l, rd, R):
    N, _ = null(tableV(l, pts @ R.T) if rd == "V" else tableS(l, pts @ R.T)); k = N.shape[1]; Pr = (N*N).sum(1)/k    # diagonal of the projector, shared out
    return np.array([Pr[0]] + [Pr[2*m-1] + Pr[2*m] for m in range(1, l+1)])


def axis_rot(th, ph):
    z = np.array([math.sin(th)*math.cos(ph), math.sin(th)*math.sin(ph), math.cos(th)]); a = np.cross(z, [0.3, 0.5, 0.81]); a /= np.linalg.norm(a)
    return np.array([a, np.cross(z, a), z])                        # rows: the new frame; the new pole is z


def best_axis(pts, l, rd):
    """Static search over directions for the axis about which one m holds the largest share."""
    best = (-1, None)
    g = np.random.default_rng(77)
    for _ in range(400):
        th = math.acos(g.uniform(-1, 1)); ph = g.uniform(0, 2*math.pi)
        try: v = shares(pts, l, rd, axis_rot(th, ph)).max()
        except AssertionError: continue
        if v > best[0]: best = (v, (th, ph))
    def f(a):
        try: return -shares(pts, l, rd, axis_rot(a[0], a[1])).max()
        except AssertionError: return 0.0
    r = minimize(f, best[1], method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-13, maxiter=4000))
    th, ph = r.x; sh = shares(pts, l, rd, axis_rot(th, ph)); z = axis_rot(th, ph)[2]
    return dict(axis=[float(v) for v in z], share_by_m=[float(v) for v in sh], largest_share=float(sh.max()), its_m=int(sh.argmax()))


P4 = {}
tilt = axis_rot(0.0, 0.0)
for name, pts, exp in (("seven", sevens[0], exp7), ("antiprism", two_tri, expA)):
    for rd in "VS":
        cnt = P1[rd]["stored_arrangement"] if name == "seven" else P2[rd]["antiprism"]
        l0 = 1 + next(i for i, c in enumerate(cnt) if c > 0); l2 = 1 + next(i for i, c in enumerate(cnt) if c >= 2)
        d = dict(lowest_level=l0, patterns_there=cnt[l0-1], rate_in_v_over_R=rate(l0, rd), rate_squared=round(rate(l0, rd)**2), lowest_level_with_two_or_more=l2, patterns_at_that_level=cnt[l2-1])
        d["about_best_axis"] = best_axis(np.asarray(pts), l0, rd)
        if name == "antiprism":
            Rz = np.array([[math.cos(0.3), -math.sin(0.3), 0], [math.sin(0.3), math.cos(0.3), 0], [0, 0, 1.0]])
            d["share_by_m_about_the_threefold_axis"] = [float(v) for v in shares(np.asarray(pts), l0, rd, Rz)]
            d["cosine_of_best_axis_with_the_threefold_axis"] = abs(d["about_best_axis"]["axis"][2])
        P4[f"{name}_{rd}"] = d
P["P4"] = P4

# ---- P5 how nearly the lower patterns fit (reading V, seven round one, stored arrangement)
P5 = {}
R5 = good_rot(sevens[0], np.random.default_rng(11)); q5 = sevens[0] @ R5.T
for l in range(1, P4["seven_V"]["lowest_level"]):
    _, T, F = harmonics(l, q5); n = 2*l+1; rms = math.sqrt(l*(l+1)/(4*math.pi))
    def worst(c): return max(math.hypot(T[j] @ c, F[j] @ c) for j in range(7))/(np.linalg.norm(c)*rms)
    best = 1e9; g = np.random.default_rng(100 + l)
    cons = [dict(type="ineq", fun=lambda z, j=j: z[-1]**2 - (T[j] @ z[:-1])**2 - (F[j] @ z[:-1])**2) for j in range(7)] + [dict(type="eq", fun=lambda z: z[:-1] @ z[:-1] - 1)]
    for _ in range(60):
        c0 = g.normal(size=n); c0 /= np.linalg.norm(c0); t0 = max(math.hypot(T[j] @ c0, F[j] @ c0) for j in range(7))
        r = minimize(lambda z: z[-1], np.r_[c0, t0], constraints=cons, method="SLSQP", options=dict(maxiter=500, ftol=1e-14))
        if r.success or r.status in (0, 9): best = min(best, worst(r.x[:-1]))
    Gs = np.vstack([T, F]); sv = np.linalg.svd(Gs, compute_uv=False)
    P5[str(l)] = dict(patterns=n, least_greatest_motion_at_a_contact_over_rms=float(best), least_root_mean_square_motion_at_the_contacts_over_rms=float(sv[min(n, 14)-1]/math.sqrt(7)/rms) if n <= 14 else 0.0)
P["P5"] = P5


# ---- P6 what pushes back
def swell(pts, **kw):
    X, C = cage(pts, **kw); A, tag = conditions(X, C, True); t = len(X) - 1; A = A[:, :6*t]         # the trapped sphere held still
    b = np.array([1.0 if (kind == "push" and C[ci][0] == t) else 0.0 for (ci, kind, e) in tag])
    x, res, rk, sv = np.linalg.lstsq(A, b, rcond=None); left = float(np.linalg.norm(A @ x - b))
    U, s, Vt = np.linalg.svd(A); r = int((s > TOL*s[0]).sum()); K = U[:, r:]
    return dict(remainder=left, greatest_move=float(max(np.linalg.norm(x[6*i:6*i+3]) for i in range(t))), greatest_turn=float(max(np.linalg.norm(x[6*i+3:6*i+6]) for i in range(t))),
                free=int(A.shape[1] - r), kept=int(K.shape[1]), share_of_the_demand_along_kept=float(np.linalg.norm(K.T @ b)/np.linalg.norm(b)) if K.shape[1] else 0.0)
s7 = [swell(Q) for Q in sevens]; s8 = [swell(Q) for Q in eights]; sa = swell(two_tri, all_touching=True); sp_ok = len(cage(prism, all_touching=True)[1])
P6 = dict(seven=dict(taken_up=sum(v["remainder"] < 1e-9 for v in s7), of=len(s7), greatest_remainder=max(v["remainder"] for v in s7), kept=tally([v["kept"] for v in s7]), free=tally([v["free"] for v in s7]),
                     greatest_move_min_max=[min(v["greatest_move"] for v in s7), max(v["greatest_move"] for v in s7)], greatest_move_stored=s7[0]["greatest_move"],
                     greatest_turn_min_max=[min(v["greatest_turn"] for v in s7), max(v["greatest_turn"] for v in s7)]),
          antiprism=sa,
          eight=dict(taken_up=sum(v["remainder"] < 1e-9 for v in s8), of=len(s8), remainder_min_max=[min(v["remainder"] for v in s8), max(v["remainder"] for v in s8)], kept=tally([v["kept"] for v in s8]), free=tally([v["free"] for v in s8]),
                     share_of_the_demand_along_kept_min_max=[min(v["share_of_the_demand_along_kept"] for v in s8), max(v["share_of_the_demand_along_kept"] for v in s8)], zigzag=s8[0]),
          prism_contacts=sp_ok)
P["P6"] = P6; P["P6_holds"] = bool(P6["seven"]["taken_up"] == len(s7) and sa["remainder"] < 1e-9)

# ---- P7 bookkeeping, the balance (exact rational algebra; k stands for 4 pi P, s for 4 pi sigma, A for J x v)
g = np.random.default_rng(3); bad = 0; n7 = 0
def fr(): return Fr(int(g.integers(1, 40)), int(g.integers(1, 40)))
for _ in range(200):
    R0, k, t = fr(), fr(), fr(); A = k*R0**4; E = lambda R, A=A: A/R + k*R**3/3
    ok = (-A/R0**2 + k*R0**2 == 0) and (2*A/R0**3 + 2*k*R0 > 0) and (E(R0) == Fr(4, 3)*A/R0) and all(E(R0*(1+e)) > E(R0) for e in (Fr(1, 50), Fr(-1, 50)))
    A2 = A*t**4; R2 = R0*t; ok = ok and (-A2/R2**2 + k*R2**2 == 0) and (A2/R2 + k*R2**3/3 == E(R0)*t**3)          # A times t^4 gives E times t^3: E as A^(3/4)
    s = fr(); A = 2*s*R0**3; E = lambda R, A=A: A/R + s*R**2
    ok = ok and (-A/R0**2 + 2*s*R0 == 0) and (E(R0) == Fr(3, 2)*A/R0) and all(E(R0*(1+e)) > E(R0) for e in (Fr(1, 50), Fr(-1, 50)))
    A2 = A*t**3; R2 = R0*t; ok = ok and (-A2/R2**2 + 2*s*R2 == 0) and (A2/R2 + s*R2**2 == E(R0)*t**2)             # A times t^3 gives E times t^2: E as A^(2/3)
    n7 += 1; bad += (not ok)
P["P7"] = dict(cases_checked=n7, failures=int(bad)); P["P7_holds"] = bad == 0

# ---- P8 the ratios on offer
P8 = {}
for name, cnts in (("seven", {rd: P1[rd]["stored_arrangement"] for rd in "VS"}), ("antiprism", {rd: P2[rd]["antiprism"] for rd in "VS"})):
    for rd in "VS":
        lv = [l for l in range(1, LMAX+1) if cnts[rd][l-1] > 0][:5]; x = [rate(l, rd) for l in lv]
        P8[f"{name}_{rd}"] = dict(levels=lv, patterns=[cnts[rd][l-1] for l in lv], size_cannot_give=[v/x[0] for v in x], steady_pressure=[(v/x[0])**0.75 for v in x], skin_tension=[(v/x[0])**(2/3) for v in x])
mu = 206.7682827
P8["for_the_muons_ratio_the_pure_number_would_be_times_the_lowest"] = dict(size_cannot_give=mu, steady_pressure=mu**(4/3), skin_tension=mu**1.5)
P["P8"] = P8

# ---- P9 bookkeeping, the moving box (exact rational algebra; c = 1)
bad = 0; n9 = 0; third = Fr(1, 3)
for (a, b, c) in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (9, 40, 41), (11, 60, 61), (28, 45, 53), (60, 11, 61), (99, 20, 101), (1, 1, None)]:
    if c is None: continue
    for be, ig in ((Fr(a, c), Fr(b, c)), (Fr(b, c), Fr(a, c))):       # speed and 1/gamma
        ga = 1/ig; L = Fr(7, 3); T0 = 2*L
        along = (L*ig)/(1 - be) + (L*ig)/(1 + be); across2 = (2*L)**2/(1 - be**2)                 # across: (cT/2)^2 = L^2 + (uT/2)^2
        ok = (along == ga*T0) and (across2 == (ga*T0)**2) and (L/(1 - be) + L/(1 + be) == ga*ga*T0) and (ga*ga*T0 != ga*T0)
        Ew = Fr(5, 2)
        # the wave alone, direction cosine mu in the rest frame: rate times gamma (1 + be mu); number at one time of the moving frame weighted by (1 + be mu)
        m1, m2 = Fr(0), third                                          # averages of mu and mu^2 over all directions
        E_wave = ga*Ew*(1 + 2*be*m1 + be*be*m2); p_wave = ga*Ew*(m1 + be + be*m2 + be*be*m1)
        ok = ok and (E_wave == ga*Ew*(1 + be*be/3)) and (p_wave == Fr(4, 3)*ga*be*Ew)
        # general rule for a part with rest energy E0 and summed stress S along the motion: E = gamma (E0 + be^2 S), p = gamma be (E0 + S)
        rule = lambda E0, S: (ga*(E0 + be*be*S), ga*be*(E0 + S))
        ok = ok and rule(Ew, Ew/3) == (E_wave, p_wave)
        Eh, Sh = Ew/3, -Ew/3; Eb = rule(Eh, Sh); tot = (E_wave + Eb[0], p_wave + Eb[1]); ok = ok and tot == (ga*Fr(4, 3)*Ew, ga*be*Fr(4, 3)*Ew) and Eb[1] == 0     # (b) steady pressure
        Es, Ss = Ew/2, -Fr(2, 3)*(Ew/2); Ec = rule(Es, Ss); tot = (E_wave + Ec[0], p_wave + Ec[1]); ok = ok and tot == (ga*Fr(3, 2)*Ew, ga*be*Fr(3, 2)*Ew)        # (c) skin tension
        ok = ok and (Ew/3 + Sh == 0) and (Ew/3 + Ss == 0)             # at the balance the summed stress of wave and holder is nothing
        # one dimension, by counting: forward share (1 + be)/2 at rate gamma (1 + be), backward (1 - be)/2 at gamma (1 - be)
        E1 = ga*Ew*((1 + be)**2/2 + (1 - be)**2/2); p1 = ga*Ew*((1 + be)**2/2 - (1 - be)**2/2); ok = ok and (E1, p1) == rule(Ew, Ew)
        n9 += 1; bad += (not ok)
P["P9"] = dict(speeds_checked=n9, failures=int(bad)); P["P9_holds"] = bad == 0
P["P10"] = "NOT YET APPLICABLE: the pattern as defined has no way to move"

# ---- Q1 the rates of each kind, against the skin's energy summed over the sphere (patterns with no waves round the axis)
from numpy.polynomial import legendre as Lg
def skin_rates(l, kap, nq=60):
    """Thin skin, shear stiffness 1, area stiffness kap (so lambda = kap - 1, mu = 1), density 1, radius 1. Motion: along the
    meridian u = a dPl/dtheta, in-and-out w = b Pl, round the axis t = c dPl/dtheta. Strains: e_tt = du/dtheta + w,
    e_pp = u cot(theta) + w, e_tp = (dt/dtheta - t cot(theta))/2. Energy density (lambda (e_tt + e_pp)^2 + 2 mu (e_tt^2 + e_pp^2 + 2 e_tp^2))/2."""
    x, wq = Lg.leggauss(nq); sn = np.sqrt(1 - x*x); c = np.zeros(l+1); c[l] = 1
    Pv = Lg.legval(x, c); d1 = Lg.legval(x, Lg.legder(c)) if l else 0*x; d2 = Lg.legval(x, Lg.legder(c, 2)) if l > 1 else 0*x
    dth = -sn*d1; d2th = sn*sn*d2 - x*d1; cot = x/sn; lam = kap - 1.0
    # the three unit motions: (u, w, t) and their strains
    fields = [dict(u=dth, w=0*x, t=0*x, ett=d2th, epp=dth*cot, etp=0*x), dict(u=0*x, w=Pv, t=0*x, ett=Pv, epp=Pv, etp=0*x), dict(u=0*x, w=0*x, t=dth, ett=0*x, epp=0*x, etp=0.5*(d2th - dth*cot))]
    K = np.zeros((3, 3)); M = np.zeros((3, 3))
    for i, f in enumerate(fields):
        for j, h in enumerate(fields):
            K[i, j] = (wq*(lam*(f["ett"] + f["epp"])*(h["ett"] + h["epp"]) + 2*(f["ett"]*h["ett"] + f["epp"]*h["epp"] + 2*f["etp"]*h["etp"]))).sum()
            M[i, j] = (wq*(f["u"]*h["u"] + f["w"]*h["w"] + f["t"]*h["t"])).sum()
    if l == 0: return dict(mixed=[K[1, 1]/M[1, 1]], twisting=None)
    mix = np.linalg.eigvals(np.linalg.solve(M[:2, :2], K[:2, :2])).real; return dict(mixed=sorted(float(v) for v in mix), twisting=float(K[2, 2]/M[2, 2]))
def mine(l, kap):
    if l == 0: return [4*kap]
    b = (kap+1)*l*(l+1) + 4*kap - 2; c = 4*kap*(l-1)*(l+2); r = math.sqrt(b*b - 4*c); return [(b - r)/2, (b + r)/2]
worstQ = 0.0; rowsQ = []
for kap in (0.5, 1.0, 3.0):
    for l in range(0, 9):
        got = skin_rates(l, kap); me = mine(l, kap); scale = max(1.0, max(me))
        e = max(abs(a_ - b_) for a_, b_ in zip(got["mixed"], me))/scale
        if l >= 1: e = max(e, abs(got["twisting"] - (l-1)*(l+2))/scale)
        worstQ = max(worstQ, e); rowsQ.append(dict(kappa=kap, l=l, by_quadrature=got, by_the_formula=me))
P["Q1"] = dict(worst_difference_as_a_share=worstQ, cases=len(rowsQ), sample=[r for r in rowsQ if r["kappa"] == 1.0 and r["l"] in (0, 1, 2, 3)]); P["Q1_holds"] = worstQ < 1e-9

# ---- Q2 the mixed kind, the count
expM7 = [max(0, 2*l+1-21) for l in range(1, LMAX_M+1)]; expMA = [max(0, 2*l+1-9) for l in range(1, LMAX_M+1)]
gotM = [untouched(Q, "M", lmax=LMAX_M) for Q in sevens]; gotA = [untouched(two_tri, "M", lmax=LMAX_M) for _ in range(5)]; assert all(g == gotA[0] for g in gotA)
P["Q2"] = dict(expected_seven=expM7, stored_arrangement=gotM[0], arrangements_as_expected=sum(g == expM7 for g in gotM), of=len(gotM), others=[g for g in gotM if g != expM7][:5],
               expected_antiprism=expMA, antiprism=gotA[0], prism=untouched(prism, "M", lmax=LMAX_M))
P["Q2_holds"] = bool(P["Q2"]["arrangements_as_expected"] == len(sevens) and gotA[0] == expMA)

# ---- Q3 the ratios each kind offers
def five(cnt, lmax): return [l for l in range(1, lmax+1) if cnt[l-1] > 0][:5]
Q3 = {}
for name, cT, cS, cM in (("seven", P1["V"]["stored_arrangement"], P1["S"]["stored_arrangement"], gotM[0]), ("antiprism", P2["V"]["antiprism"], P2["S"]["antiprism"], gotA[0])):
    lv = five(cT, LMAX); x = [math.sqrt((l-1)*(l+2)) for l in lv]; Q3[f"{name}_twisting"] = dict(levels=lv, rates=x, over_lowest=[v/x[0] for v in x])
    lv = five(cS, LMAX); x = [math.sqrt(l*(l+1)) for l in lv]; Q3[f"{name}_one_number"] = dict(levels=lv, rates=x, over_lowest=[v/x[0] for v in x])
    lv = five(cM, LMAX_M)
    for kap in (0.5, 1.0, 3.0):
        lo = [math.sqrt(mine(l, kap)[0]) for l in lv]; hi = [math.sqrt(mine(l, kap)[1]) for l in lv]; ceil = math.sqrt(4*kap/(kap+1))
        Q3[f"{name}_mixed_kappa_{kap}"] = dict(levels=lv, lower_rates=lo, lower_over_lowest=[v/lo[0] for v in lo], lowest_lower_rate_as_a_share_of_its_ceiling=lo[0]/ceil, ceiling=ceil,
                                               upper_rates=hi, upper_over_lowest=[v/hi[0] for v in hi], lowest_upper_over_lowest_lower=hi[0]/lo[0], breathing_rate=math.sqrt(4*kap))
P["Q3"] = Q3
P["S2"] = "EACH KIND HAS ITS OWN LOWEST WHOLE NUMBER AND ITS OWN RATIOS, AND NONE IS CHOSEN HERE" if (P["Q1_holds"] and P["Q2_holds"]) else "SEE Q1 AND Q2"

P["S1"] = ("THE CAGE PICKS A WHOLE NUMBER AND NO SCALE" + (", AND THE CAGE ALONE DOES NOT PUSH BACK" if P["P6_holds"] else "")) if (P["P1_holds"] and P["P2_holds"] and P["P3_holds"]) else "COUNT NOT AS EXPECTED"
json.dump(plain(P) if "plain" in globals() else P, open(os.path.join(HERE, "wave_tests.json"), "w"), indent=1)
for kk in ("P1_holds", "P2_holds", "P3_holds", "P6_holds", "P7_holds", "P9_holds", "S1", "Q1_holds", "Q2_holds", "S2"): print(kk, P[kk])
