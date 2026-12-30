"""Grade one material: the same steps for a glass of water and for a kind of vacuum."""
import numpy as np
from engine import sweep as W

def hit(calc, num, sigmas):
    """Is a calculated value inside the measurement, given how good our sum claims to be?"""
    if num.value is None or calc is None: return None
    room = sigmas * num.err + num.good * abs(num.value)
    return bool(abs(calc - num.value) <= max(room, 1e-15 * abs(num.value)))

def grade(m, crit):
    """m: a material with settings, law, numbers. Gives a verdict for each number, in the order of the list:
    calculate (nothing moves it), follows (the ones calibrated so far give it, up to a hundredth when any setting doubles), calibrate (a setting of its own moves it).
    The units (and what m says is given) are always in."""
    ids = [n.id for n in m['numbers']]; given = set(m.get('given', [])); room = crit['coarse_move']
    settings = [s for s in m['settings']]; base, J = W.table(settings, m['law'], ids, m.get('eps', 1e-4))
    free = [j for j, s in enumerate(settings) if s.id not in given]                     # what is given (units, the place it stands in) isn't the material's to set
    J = J[:, free]; settings = [settings[j] for j in free]; w = np.array([1.0 if s.add else np.log(2) for s in settings])
    F = W.grade_table(J, settings, room); out = {}; kept, always = [], []
    for i, n in enumerate(m['numbers']):
        mv = W.movers(J[i], settings, room); rows = [J[k] for k in kept]
        if not mv: o = dict(verdict='calculate', from_=[], movers=[])
        elif n.kind == 'unit': o = dict(verdict='unit', from_=[], movers=mv); always.append(J[i])
        elif W.leftover(always + rows, J[i], w) <= room:
            x = W.depends_on(always + rows, J[i])[len(always):]; uw = [1.0 if m['numbers'][k].add else np.log(2) for k in kept]
            o = dict(verdict='follows', from_=[[ids[k] for k, a, u in zip(kept, x, uw) if abs(a)*u > room]], powers={ids[k]: round(float(a), 4) for k, a, u in zip(kept, x, uw) if abs(a)*u > room}, movers=mv)
        else: o = dict(verdict='calibrate', from_=[], movers=mv); kept.append(i)
        out[n.id] = o; o['value'] = base[n.id]
        o['hit'] = hit(base[n.id], n, crit['hit_within_sigmas']) if o['verdict'] in ('calculate', 'follows') else None
        o['off'] = (base[n.id]/n.value - 1) if n.value not in (None, 0) else None
    return dict(verdicts=out, J=J, F=F, ids=ids, settings=settings, w=w, base=base, calibrated=[ids[k] for k in kept], units=always)

def rulers(m, seed=0):
    """T2: change the meter, second, kilogram and coulomb. Every number has to follow its unit, and pure numbers may not move."""
    f = np.array([2.0, 3.0, 5.0, 7.0]); d = {s.id: s.value for s in m['settings']}
    d2 = {s.id: s.value * np.prod(f**np.array(s.dim, float)) for s in m['settings']}
    a, b = m['law'](d), m['law'](d2); worst = 0.0
    for n in m['numbers']:
        if a.get(n.id) in (None, 0): continue
        worst = max(worst, abs(b[n.id] / (a[n.id] * np.prod(f**np.array(n.dim, float))) - 1))
    return worst < 1e-6, 'largest slip %.1e' % worst

def clean(g):
    """The table with rounding noise taken off: a number that follows gets exactly the mix it follows from."""
    J = g['J'].copy(); kept = [i for i, k in enumerate(g['ids']) if g['verdicts'][k]['verdict'] in ('calibrate', 'unit')]
    for i, k in enumerate(g['ids']):
        if g['verdicts'][k]['verdict'] == 'follows': x = W.depends_on([J[j] for j in kept], J[i]); J[i] = np.array([J[j] for j in kept]).T @ np.where(np.abs(x) < 1e-6, 0, x)
        elif g['verdicts'][k]['verdict'] == 'calculate': J[i] = 0
    return J
