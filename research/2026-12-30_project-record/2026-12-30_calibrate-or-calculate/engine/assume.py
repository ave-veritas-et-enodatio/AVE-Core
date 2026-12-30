"""Eleven assumptions that are baked into the sweep, and what happens when each one is turned off, asked the same way of every kind.
What can be worked out is worked out here. The words stand in switches.py."""
import numpy as np
from math import log10, pi
from engine import sweep as W, judge as Jd, grade as Gr, software as S, nets, vacuum as V
import thelist as L
def turn(dim):
    """How a setting reads from afar near a mass, for each unit of depth U = GM/(r c^2): a meter there is shorter by U, a second longer by U, a kilogram heavier by 3U, and a charge stays.
    So a setting in m^a s^b kg^k C^q turns by (-a + b + 3k) U. That h and e stay is what whole counts do."""
    a, b, k, q = dim; return -a + b + 3*k
_memo = {}
def place(m):
    """A1. Turn every setting the way a mass turns it: which number moves? Then turn light's speed alone. And in how many ways could the settings differ from place to place without any pure number moving?"""
    if m['id'] in _memo: return _memo[m['id']]
    ids = [q.id for q in m['numbers'] if q.kind in ('unit', '26', 'exact')]; base, J = W.table(m['settings'], m['law'], ids); have = [i for i, k in enumerate(ids) if base.get(k) is not None]
    pure = [i for i in have if ids[i] not in ('c', 'h', 'e', 'G')]; sets = m['settings']; g = np.array([0.0 if s.add and not any(s.dim) else turn(s.dim) for s in sets])
    for j, s in enumerate(sets):
        if s.add and any(s.dim): g[j] = turn(s.dim)*(s.value/s.scale if s.value else 0.0)                                   # a level that is turned as a share of itself
    move = J @ g; r = dict(law=bool(pure), slip=float(max([abs(move[i]) for i in pure], default=0.0)), units={ids[i]: round(float(move[i]), 6) for i in have if ids[i] in ('c', 'h', 'e', 'G')}, turns={s.id: float(turn(s.dim)) for s in sets if any(s.dim)})
    P = J[pure] if pure else np.zeros((0, len(sets))); r['unseen'] = len(sets) - W.rank(P); r['new'] = sum(s.new for s in sets)
    names = [s.id for s in sets]
    if 'cap' in names and 'coil' in names:                                                                                    # light's speed alone: coil and capacitor grow alike, so its ohms stay
        f = np.zeros(len(sets)); f[names.index('cap')] = f[names.index('coil')] = -0.5; f = f*1.0; x = J @ f; r['alone'] = {ids[i]: round(float(x[i]), 3) for i in have if abs(x[i]) > 1e-6}
    _memo[m['id']] = r; return r
def sizes(m, crit, at=(1e-19, 1e-25, 1e-31, 1.616e-35)):
    """A5. The same kind with parts of another size: does a verdict on one of the 26 move, and how many digits cancel by hand? The number of stages goes along with the size."""
    if not m.get('make'): return None
    ids = [q for q in m['numbers'] if q.kind in ('unit', '26')]; rows = []; first = None; q0 = (2.388 if m['net'] == 'cubes' else 11.82)
    for a in at:
        n = V.stages_for(a) if m['net'] == 'cubes' else None; s = m['make'](a, n) if n else m['make'](a); g = Gr.grade(dict(m, settings=s, numbers=ids, law=m['make_law'](n) if n else m['make_law']()), crit); v = {k: x['verdict'] for k, x in g['verdicts'].items()}; first = first or v; bal = next(x.value for x in s if x.id == 'balance')
        rows.append(dict(size=a, stages=n, moved=[k for k in v if v[k] != first[k]], back=float(max(abs(x['off'] or 0) for x in g['verdicts'].values())), bias=round(-log10(bal)), noise=round(log10(q0*S.HB*S.C/a**4/5.25e-10)), alpha=1/V.local(a)['alpha'], steep=V.local(a)['steep']))
    return rows
def directions(dims=(2, 3, 4), r=(16, 32)):
    """A7. An LC net in two, three and four directions: how many waves, how the push of a charge falls, and whether 1/137 is a pure number there"""
    from scipy.special import ive
    from scipy.integrate import quad
    out = []
    for d in dims:
        k = np.random.default_rng(d).normal(size=d)*1e-2; pairs = [(i, j) for i in range(d) for j in range(i)]; K = np.zeros((len(pairs), d), complex)
        for n, (i, j) in enumerate(pairs): K[n, i] = 1 - np.exp(1j*k[j]); K[n, j] = -(1 - np.exp(1j*k[i]))                       # one coil round each square
        w = np.linalg.eigvalsh(K.conj().T @ K); waves = int(np.sum(w > 1e-9*w.max()))
        push = lambda x: quad(lambda t: ive(0, 2*t)**(d - 1)*(ive(x, 2*t) - ive(x + 1, 2*t)), 0, np.inf, limit=800, epsabs=0, epsrel=1e-9)[0]
        a, b = push(r[0]), push(r[1]); out.append(dict(dims=d, waves=waves, power=float(np.log(a/b)/np.log((r[1] + 0.5)/(r[0] + 0.5))), pure=d == 3))
    return out
def slots(m, crit):
    """A4. Take the borrowed law away: how many of the boxes to calibrate are left?"""
    n = {}
    for law in ('known', 'own', 'circuits'):
        b = Jd.judge(m, dict(crit, law=law))['boxes']; n[law] = {f: sum(b[k]['final'] == f for k in L.BY) for f in ('calibrate', 'calculate', 'not shown', 'no place')}
    return n
def refit(sets, law, nums, ids, rounds=8):
    """turn the settings until the numbers in ids are back at what's read. The units stay, and a setting that moves none of them stays, too"""
    want = {q.id: q.value for q in nums}; plain = lambda k: k.startswith('q') or k in ('n12', 'n23', 'n13', 'nd')
    for _ in range(rounds):
        base, J = W.table(sets, law, ids); hold = [j for j, s in enumerate(sets) if s.id in ('h', 'e', 'G')]; J[:, hold] = 0
        r = np.array([want[k] - base[k] if plain(k) else np.log(want[k]/base[k]) for k in ids]); x = np.linalg.lstsq(J, r, rcond=1e-12)[0]
        for s, y in zip(sets, x): s.value = s.value + y*s.scale if s.add else s.value*float(np.exp(y))
        if np.abs(r).max() < 1e-12: break
    return float(np.abs(r).max())
def one_material(m):
    """A10. One sort of part for all particles: one loss at each stage, and a whole count of stages for each. The other settings are fitted again. Only for the kinds with a stack of stages"""
    from engine import ladder
    from materials import rows
    if m.get('net') != 'cubes' or m['group'] != 'kept': return None, None
    t = ladder.table(); n = {r['id']: r['count'] for r in t['rows']}; words = rows.WORDS; a, w = t['size'], float(t['keep'])
    sets = V.parts_settings(a, words, rows.STAGES, share=w) + [s for s in m['settings'] if s.id == 'hop']
    law = V.parts_law(rows.STAGES, exact={'x_pace': lambda d: d.get('hop', 1.0)}, counts=n); name = 'One loss at each stage for all particles, and a whole count of stages: %d'
    for s in sets:
        if s.id == 'size': s.si, s.new = 'mu', False                                         # the electron's and the muon's weight set the loss and the size of a part, so both are matched now
    refit(sets, law, m['numbers'], ['c'] + [k for k in L.BY if k not in n or k in ('me', 'mu')])
    return dict(m, id=m['id'] + '+one', settings=sets, law=law, make=None, ties={k: name % n[k] for k in n if k not in ('me', 'mu')}), t
def one_sort(m, crit):
    """which weights are tied then, and do they hit?"""
    q, t = one_material(m)
    if q is None: return None
    b = Jd.judge(q, crit)['boxes']; own = {o['id']: o['cls'] for o in Jd.own_values(q, crit)}
    tied = [k for k in L.BY if b[k]['final'] == 'tied']; return dict(tied=tied, hit=[k for k in tied if b[k]['hit']], calibrate=[k for k in L.BY if b[k]['final'] == 'calibrate'], needs={k: b[k]['from_'][0] for k in tied}, size=own['size'], off={k: b[k]['off'] for k in tied}, table=t)
