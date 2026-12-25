"""Added after the fixed lines: does the one box of section 9YA keep light and the electron equally fast at the highest energies seen, and does a trim help?
Asked by a remark from the lane of section 9UB. Waves of the box itself, one wave number at a time, then two rules of energy and momentum.

A wave of wave number k runs at E = k [1 + a (kd)^2]. The factor a goes by direction through S = nx^4 + ny^4 + nz^4 alone. The electron has besides its
weight, the shift of its long waves (-d/3L for b = 1, +d/3L for b = -1, L the electron's length), and a trim, one number set by hand.
Not seen, so not allowed:
  (1) an electron of up to 2.3 PeV that sheds light because it is the faster             (Crab nebula)
  (2) light of up to 3.7 PeV that falls apart into electron and positron because it is   (Cygnus X-3)
Lengths in contacts d, energies in hbar c/d, unless a name says otherwise. Writes out/pace.json."""
from ci_tables import *

HC, MEC2, L = 1.973269804e-7, 510998.95, LAM                                  # eV m, eV, m
CRAB, CRAB_LIGHT, CYG, CYG_LOW = 2.3e15, 1.12e15, 3.735e15, 3.324e15          # eV. LHAASO 2021 (the first two), 2026: 3.735 +- 0.411
out = dict(energies_eV=dict(crab_electrons=CRAB, crab_light=CRAB_LIGHT, cygnus_x3_light=CYG, less_one_sigma=CYG_LOW))

# ---------------------------------------------------------------- how much a short wave lags or leads, by direction
uu = np.vstack([dirs(200, 812), np.eye(3), np.array([[1, 1, 1], [1, 1, -1]]) / np.sqrt(3), np.array([[1, 1, 0], [1, 0, 1]]) / np.sqrt(2)])
S4 = (uu ** 4).sum(1)
fits = {}
for nm, table, turns in (('light', light, turns_l), ('electron, b = 1', electron(0, 1e-9, 1.0), turns_e), ('electron, b = -1', electron(0, 1e-9, -1.0), turns_e)):
    a = {}
    for k in (.05, .1):
        e = np.array(beats(turns(uu * k), table, 1e-4, 1.6 * k, 8))
        assert e.shape == (len(uu), 2)
        a[k] = (e / k - 1) / k ** 2
    a0 = (4 * a[.05] - a[.1]) / 3                                             # the next power out
    A = np.stack([np.ones(len(uu)), S4], axis=1)
    c = np.linalg.lstsq(A, a0.mean(1), rcond=None)[0]
    fits[nm] = dict(at_S_0=float(c[0]), times_S=float(c[1]), worst=float(abs(A @ c - a0.mean(1)).max()), two_waves_apart=float(abs(a0[:, 0] - a0[:, 1]).max()),
                    along_an_axis=float(c.sum()), along_a_face_diagonal=float(c @ [1, .5]), along_a_contact=float(c @ [1, 1 / 3]))
out['lead_of_short_waves'] = dict(columns='a = at_S_0 + times_S * S in E = k [1 + a (kd)^2]', fits=fits)
AE = np.array([fits['electron, b = 1']['at_S_0'], fits['electron, b = 1']['times_S']])
AL = np.array([fits['light']['at_S_0'], fits['light']['times_S']])
law = lambda c, S: c[0] + c[1] * S

# the shift that the weight brings, read off fast waves (k 30 to 100 times the weight) and not off slow ones as in ci_box.py
sh = []
for b in (1.0, -1.0):
    for m, k in ((1e-3, .03), (1e-3, .1), (5e-4, .05)):
        e = np.array(beats(turns_e(uu[:40] * k), electron(0, m, b), .5 * k, 1.5 * k, 8))[:, -2:].mean(1)
        e0 = np.array(beats(turns_e(uu[:40] * k), electron(0, 1e-12, b), .5 * k, 1.5 * k, 8))[:, -2:].mean(1)
        q = ((e - e0) / k - m * m / (2 * k * k)) / m
        sh.append([b, m, k, float(q.min()), float(q.max())])
out['shift_of_fast_waves_by_the_weight'] = dict(columns='b, w0, k, least and most of (v/c - 1)/w0, without the plain part w0^2/2k^2', rows=sh)

# ---------------------------------------------------------------- the two rules
XS = np.concatenate([np.geomspace(1e-7, .1, 60), np.linspace(.1, .9, 81)[1:-1], 1 - np.geomspace(.1, 1e-7, 60)])
FR = np.linspace(.02, 1, 50)                                                  # all energies under the highest are seen too


def room(d, S, top, which):
    """how far the electron's long waves may lead (rule 1, an upper end) or lag (rule 2, a lower end), for a spacing d in m: all S given have to pass"""
    m2 = (d / L) ** 2
    S = np.atleast_1d(S)[:, None, None]
    p2 = ((top * FR) * d / HC)[None, :, None] ** 2
    ae, al = law(AE, S), law(AL, S)
    if which == 'electron':
        x = XS[None, None, :]
        return float((m2 / (2 * p2) / (1 - x) - ae * p2 * (3 - 3 * x + x * x) + al * p2 * x * x).min())
    u = (XS * (1 - XS))[None, None, :]
    return float((al * p2 - ae * p2 * (1 - 3 * u) - m2 / (2 * p2) / u).max())


def largest(test):
    """the largest spacing up to which every spacing passes"""
    ds = np.geomspace(1e-34, 1e-27, 1401)
    ok = np.array([test(d) for d in ds])
    if ok.all():
        return np.inf
    i = int(np.argmin(ok))
    lo, hi = ds[i - 1], ds[i]
    for _ in range(40):
        q = np.sqrt(lo * hi)
        lo, hi = (q, hi) if test(q) else (lo, q)
    return float(lo)


ALL = np.linspace(1 / 3, 1, 41)
first = lambda b: -b / (3 * L)                                                # the shift of long waves for each meter of spacing
res = {}
for nm, E in (('3.735 PeV', CYG), ('3.324 PeV', CYG_LOW)):
    res[nm] = dict(light_may_lead_by=2 * (MEC2 / E) ** 2, spacing_for_that=2 * (MEC2 / E) ** 2 * 3 * L)
res['electron_may_lead_by'] = .5 * (MEC2 / CRAB) ** 2
res['spacing_for_that'] = .5 * (MEC2 / CRAB) ** 2 * 3 * L
out['long_waves_alone'] = res

box = {}
for b in (1, -1):
    ok = lambda d: room(d, ALL, CYG, 'light') <= first(b) * d <= room(d, ALL, CRAB, 'electron')
    box[f'b = {b}, nothing set, every direction'] = largest(ok)
box['best trim, every direction'] = largest(lambda d: room(d, ALL, CYG, 'light') <= room(d, ALL, CRAB, 'electron'))
box['best trim, every direction, no weight pull and 3.324 PeV'] = largest(lambda d: room(d, ALL, CYG_LOW, 'light') <= room(d, ALL, CRAB, 'electron'))
# the kindest reading: only the line of sight to the Crab, along which its light of 1.12 PeV comes and the electrons that made it ran, and a trim made for it
w = dirs(4000, 77); SS = np.sort((w ** 4).sum(1))
grid = np.linspace(1 / 3, 1, 121)
one = np.array([largest(lambda d: room(d, s, CRAB_LIGHT, 'light') <= room(d, s, CRAB, 'electron')) for s in grid])
per = np.interp(SS, grid, one)
box['one line of sight, a trim made for it'] = dict(half_of_all_directions=float(np.median(per)), nine_in_ten=float(np.percentile(per, 90)), ninety_nine=float(np.percentile(per, 99)),
                                                    kindest_S=float(grid[one.argmax()]))
kind = (AL[0] - AE[0]) / (AE[1] - AL[1])
box['S where both short waves keep step'] = float(kind)
near = {}
for off in (1e-2, 1e-3, 1e-4):
    near[off] = [largest(lambda d: room(d, kind + z * off, CRAB_LIGHT, 'light') <= room(d, kind + z * off, CRAB, 'electron')) for z in (1, -1)]
box['near it'] = near
out['largest_spacing_m'] = box

# at the branch's ceiling for four ports
d = D
p2 = (CRAB * d / HC) ** 2
out['at_35e_30_m'] = dict(kd_of_the_crabs_electrons=float(np.sqrt(p2)), an_electron_leads_along_an_axis_by=float(3 * law(AE, 1.) * p2), over_what_is_allowed=float(3 * law(AE, 1.) * p2 / (.5 * (MEC2 / CRAB) ** 2)),
                          light_of_3p7_PeV_leads_along_a_contact_by=float((law(AL, 1 / 3) - law(AE, 1 / 3) / 4) * (CYG * d / HC) ** 2),
                          highest_light_Hz=CYG * 1.602176634e-19 / H, its_error_Hz=.411e15 * 1.602176634e-19 / H,
                          over_the_hard_edge=[float(CYG * d / HC / x) for x in (RT3, 1.5)], shift_of_long_waves=float(D / LAM / 3))


def first_energy(which, dl, d=D):
    """the least energy in eV at which rule 1 or rule 2 is broken in some direction, the electron's long waves leading by dl"""
    m2 = (d / L) ** 2
    ae, al = law(AE, ALL)[:, None], law(AL, ALL)[:, None]
    for E in np.geomspace(1e12, 4e15, 4001):
        p2 = (E * d / HC) ** 2
        if which == 'electron':
            x = XS[None]
            bad = (dl + ae * p2 * (3 - 3 * x + x * x) - al * p2 * x * x > m2 / (2 * p2) / (1 - x)).any()
        else:
            u = (XS * (1 - XS))[None]
            bad = (al * p2 - dl - ae * p2 * (1 - 3 * u) > m2 / (2 * p2) / u).any()
        if bad:
            return float(E)
    return None


out['at_35e_30_m']['least_energy_eV_at_which'] = {f'b = {b}': dict(an_electron_sheds_light=first_energy('electron', first(b) * D), light_falls_apart=first_energy('light', first(b) * D)) for b in (1, -1)}
save('pace', out)
