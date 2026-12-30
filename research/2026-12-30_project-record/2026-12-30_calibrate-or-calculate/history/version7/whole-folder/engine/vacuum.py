"""The law that kinds of vacuum share: from the settings of a kind to everything we measure.

smooth_law:  strengths for each meter, no parts.
parts_law:   a capacitor on each link or wall, a coil on each loop or seam, a size. The strengths at one part are carried
             up to our scale by software.carry, and every weight is what is left of an amount at one part.
Both give back light's speed, Planck's constant, the electron's charge and gravity's strength in SI, the 26 as pure numbers,
the exact ones, and what follows. The kilogram, meter, second and coulomb may be anything: "GeV" is a fixed share of Planck's energy.
"""
from math import pi, sqrt, log, log10, exp
import numpy as np
from engine import software as S
from engine.sweep import Setting as Set
import thelist as L
PG = S.planck_energy_J() / S.GEV                                       # Planck's energy in GeV, a pure number once GeV is a share of it
UP = S.planck_density()
PURE = {n['id']: (n['value'] / PG if n['unit'] == 'GeV' else n['value'] / UP if n['id'] == 'dark' else n['value']) for n in L.N}
MEAS = {n['id']: n['value'] for n in L.N}
Z0 = S.settings_from(MEAS)                                              # settings at the top's scale that give what's measured
A1, A2, A3 = (Z0[k]**2 / (4*pi) for k in ('g1', 'g2', 'g3'))
def _inv_alpha(a1, a2): return 1/a2 + 1/(0.6*a1)
ALPHA_TOP = 1 / _inv_alpha(A1, A2); SHARE_TOP = ALPHA_TOP / A2

def out(c, h, e, G, z, exact, strong):
    """everything we measure, from strengths at the top's scale"""
    n = S.numbers(z); f = S.follows(dict(n, dark=n['dark']*_dens(c, h, G)/UP), c, h, e, G)
    r = dict(c=c, h=h, e=e, G=G)
    for i in S.IDS26: r[i] = n[i]/PG if L.BY[i]['unit'] == 'GeV' else n[i]/UP if i == 'dark' else n[i]
    r.update(exact); r['x_strong'] = strong
    m = n['me'] * _gev(c, h, G) / c**2; hb = h/(2*pi)
    f.update(rydberg=n['alpha']**2 * n['me'] * _gev(c, h, G)/2, bohr=hb/(m*c*n['alpha']), wave=hb/(m*c), pairfield=m**2*c**3/(e*hb), thomson=8*pi/3*(n['alpha']*hb/(m*c))**2,
             muonlife=f['muonlife']*1e9*e/_gev(c, h, G), pushpull=n['alpha']*hb*c/(G*m**2))
    for i in ('w', 'z', 'proton'): f[i] = f[i]*_gev(c, h, G)
    r.update({'f_'+i: v for i, v in f.items()}); return r
def _gev(c, h, G): return S.planck_energy_J(c, h, G) / PG
def _dens(c, h, G): return S.planck_density(c, h, G)
FOLLOW_SI = {'rydberg': S.E, 'w': S.GEV, 'z': S.GEV, 'proton': S.GEV}   # measured in eV or GeV, our law gives joules
SMOOTH_EXACT = dict(x_light=0.0, x_pace=1.0, x_way=1.0, x_hands=1.0, x_charge=1.0, x_gravity=1.0, x_fall=1.0)

TIES = {k: Z0['y_'+k] for k in S.WEIGHTS}; ANGLES = {k: Z0[k] for k in S.MIX}
def _z(c, h, G, at, share, color, steep, trough_gev, ties, d, level):
    a2 = at/share; a1 = at/(1-share)/0.6
    z = dict(g1=sqrt(4*pi*a1), g2=sqrt(4*pi*a2), g3=sqrt(4*pi*color), lam=steep, v=trough_gev, dark=level/_dens(c, h, G)*UP)
    z.update({'y_'+k: ties[k] for k in S.WEIGHTS}); z.update({k: d[k] for k in S.MIX}); return z

# ---------------------------------------------------------------- no parts
def smooth_law(d, exact=None):
    c = 1/sqrt(d['cap']*d['coil']); at = sqrt(d['coil']/d['cap'])*d['e']**2/(2*d['h']); h, e, G = d['h'], d['e'], d['G']
    z = _z(c, h, G, at, d['weakloop'], d['colorloop'], d['steep'], d['trough']/_gev(c, h, G), {k: d['tie_'+k] for k in S.WEIGHTS}, d, d['level'])
    return out(c, h, e, G, z, exact or SMOOTH_EXACT, d['strongangle'])
_R = S.H/S.E**2; _Z = 2*ALPHA_TOP*_R
UNIT_SETTINGS = lambda: [
    Set('h', 'the size of one count', S.H, 'J s', 'size', 'It sets a unit. A drawing has no kilogram.', (2, -1, 1, 0), si='h', where='everywhere'),
    Set('e', 'the size of one charge', S.E, 'C', 'size', 'It sets a unit. A drawing has no coulomb.', (0, 0, 0, 1), si='e', where='everywhere'),
    Set('G', 'how easily space bends', S.G, 'm3/(kg s2)', 'strength', 'It sets a unit. That space bends is form, how easily is a strength.', (3, -2, -1, 0), si='G', where='everywhere')]
def _angles(at=None): return [Set(k, L.BY[k]['name'] + (', at one part' if at else ''), float((at or ANGLES)[k]), 'rad', 'angle', L.BY[k]['reason'], add=True, si=k) for k in S.MIX]
def _strong(): return [Set('strongangle', "color's angle", 0.0, 'rad', 'angle', L.XBY['x_strong']['form'], add=True, si='x_strong', limit='under 1 in 10^10', reading='a neutron with a plus side and a minus side. None has been seen', source='datasheet, parameter list')]
def smooth_settings():
    s = [Set('cap', "space's capacitor for each meter, at the shortest lengths we have looked at", 1/(_Z*S.C), 'F/m', 'strength', L.BY['alpha']['reason'], (-3, 2, -1, 2), si='c'),
         Set('coil', "space's coil for each meter, at the same lengths", _Z/S.C, 'H/m', 'strength', L.BY['alpha']['reason'], (1, 0, 1, -2), si='alpha')] + UNIT_SETTINGS()
    s += [Set('weakloop', "the weak loop's strength against light's", SHARE_TOP, '', 'strength', L.BY['weak']['reason'], si='weak'),
          Set('colorloop', "color's loop strength", A3, '', 'strength', L.BY['color']['reason'], si='color'),
          Set('steep', "how steep the trough is", Z0['lam'], '', 'strength', L.BY['higgs']['reason'], add=False, si='higgs'),
          Set('trough', "how wide the trough is", Z0['v']*S.GEV, 'J', 'size', L.BY['bias']['reason'], (2, -2, 1, 0), si='bias')]
    s += [Set('tie_'+k, 'the tie behind ' + L.BY[k]['name'], TIES[k], '', 'strength', L.BY[k]['reason'], si=k) for k in S.WEIGHTS]
    s += _angles() + [Set('level', "gravity's zero for empty space", MEAS['dark'], 'J/m3', 'level', L.BY['dark']['reason'], (-1, -2, 1, 0), si='dark')] + _strong()
    return s

# ---------------------------------------------------------------- parts of size a
_cache = {}
def local(a):
    """strengths at one part of size a (meters), carried down from what's measured"""
    key = (a, S.LOOPS)
    if key not in _cache:
        q = S.HB*S.C/a/S.GEV; z = S.carry(Z0, S.MTOP, q); a1, a2, a3 = (z[k]**2/(4*pi) for k in ('g1', 'g2', 'g3')); at = 1/_inv_alpha(a1, a2)
        _cache[key] = dict(z=z, q=q, alpha=at, share=at/a2, color=a3, steep=z['lam'], amount={k: z['y_'+k]*z['v']/sqrt(2)/q for k in S.WEIGHTS}, balance=(z['v']/q)**2)
    return _cache[key]
def share_for(amount, stages):
    """what a wave keeps at each stage, so that this much of the full amount is left: (1 - w^2) w^stages = amount"""
    lo, hi = 1e-9, 0.99
    for _ in range(200):
        w = sqrt(lo*hi)
        if (1-w*w)*w**stages < amount: lo = w
        else: hi = w
    return sqrt(lo*hi)
def stages_for(a, keep=0.5):
    """how many stages behind each place of a part of size a: as many as make an electron as light as it is at 6 dB each, but never so many that the top quark can't be made any more"""
    am = local(a)['amount']; n = max(1, round(log(am['me']/(1 - keep*keep))/log(keep)))
    most = lambda k: max((1 - w*w)*w**k for w in np.linspace(0.01, 0.99, 197))
    while n > 1 and most(n) < am['top']*1.0001: n -= 1
    return n
FULL = 2.0e6                                                            # J at 1e-31 m: each of the two amounts at a corner of our voxels, 1.4 to 2.7 million (datasheet)
def parts_law(stages=None, exact=None, dark=True, counts=None):
    """stages: None when every weight is the small difference of two large amounts, else how many stages stand behind each place.
    counts: one sort of part for all particles (A10). Then all share one loss at a stage, and only a whole count of stages tells them apart"""
    def law(d):
        c = d['size']/sqrt(d['cap']*d['coil']); h, e, G = d['h'], d['e'], d['G']; at = sqrt(d['coil']/d['cap'])*e**2/(2*h)
        q = h/(2*pi)*c/d['size']/_gev(c, h, G); v = q*sqrt(d['balance'])
        if counts: am = {k: (1 - d['share']**2)*d['share']**counts[k] for k in S.WEIGHTS}
        elif stages: am = {k: (1 - d['share_'+k]**2)*d['share_'+k]**stages for k in S.WEIGHTS}
        else: am = {k: d['full']*d['left_'+k] for k in S.WEIGHTS}
        z = _z(c, h, G, at, d['weakloop'], d['colorloop'], d['steep'], v, {k: am[k]*q*sqrt(2)/v for k in S.WEIGHTS}, d, d['level'])
        x = dict(SMOOTH_EXACT); x.update({k: (f(d) if callable(f) else f) for k, f in (exact or {}).items()})
        return out(c, h, e, G, S.carry(z, q, S.MTOP), x, d['strongangle'])
    return law
def parts_settings(a, words, stages=None, share=None):
    """words: how this kind calls its size, its capacitor, its coil. share: one loss at a stage for all particles (A10), else each has its own"""
    q = local(a); Z = 2*q['alpha']*_R; w = words
    s = [Set('size', w['size'], a, 'm', 'size', 'A drawing has no size. Make all of it twice as large, and nobody touches anybody new.', (1, 0, 0, 0), new=True, limit=w['limit'], reading=w['reading'], source=w['limit_src']),
         Set('cap', w['cap'], a/(Z*S.C), 'F', 'strength', L.BY['alpha']['reason'], (-2, 2, -1, 2), si='c'),
         Set('coil', w['coil'], a*Z/S.C, 'H', 'strength', L.BY['alpha']['reason'], (2, 0, 1, -2), si='alpha')] + UNIT_SETTINGS()
    s += [Set('weakloop', "the weak loop's strength against light's, at one part", q['share'], '', 'strength', L.BY['weak']['reason'], si='weak'),
          Set('colorloop', "color's loop strength at one part", q['color'], '', 'strength', L.BY['color']['reason'], si='color'),
          Set('steep', 'how steep the trough is at one part', q['steep'], '', 'strength', L.BY['higgs']['reason'], add=True, si='higgs', step=1e-5),
          Set('balance', "what's left when the two large amounts behind the bias cancel", q['balance'], '', 'size', L.BY['bias']['reason'], si='bias')]
    if stages: s += [Set('pair', w['pair'], 1.0, '', 'strength', 'How much a pair costs at one part, next to a step. Any amount fits the drawing, as long as the copies at the corners stay heavy.', new=True, limit=w['pair_limit'], reading=w['pair_reading'], source='engine/stack.py; arXiv hep-lat/9209002')]
    if share: s += [Set('share', 'what every wave keeps at each stage, the same for all particles', share, '', 'strength', 'What is lost at a stage is free, and the drawing allows any share.', si='me', step=1e-6)]
    elif stages: s += [Set('share_'+k, 'what a wave keeps at each stage, for ' + L.BY[k]['name'], share_for(q['amount'][k], stages), '', 'strength', L.BY[k]['reason'], si=k, step=1e-6) for k in S.WEIGHTS]
    else:
        full = FULL/(S.HB*S.C/1e-31)
        s += [Set('full', w['full'], full, '', 'strength', 'How much a pair costs at one part, next to a step. Any amount fits the drawing.', new=True, limit=w['full_limit'], reading=w['full_reading'], source='datasheet, parameter list')]
        s += [Set('left_'+k, "what's left when two large amounts cancel, for " + L.BY[k]['name'], q['amount'][k]/full, '', 'strength', L.BY[k]['reason'], si=k) for k in S.WEIGHTS]
    return s + _angles(q['z']) + [Set('level', "gravity's zero for empty space", MEAS['dark'], 'J/m3', 'level', L.BY['dark']['reason'], (-1, -2, 1, 0), si='dark')] + _strong()
def trim_digits(x): return 0 if x >= 1e-2 else int(round(-log10(x)))
