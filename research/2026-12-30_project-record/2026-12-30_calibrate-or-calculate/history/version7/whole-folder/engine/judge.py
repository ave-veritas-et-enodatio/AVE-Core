"""Judge one kind of vacuum: the tester's verdict from its law, held against the marks of the hardware map.
Since version 2 every box also says whose law answered, names the number's own setting, and "calculate" names the likeness or the count that forbids anything else.
Since version 3 one of the 26 that comes out of others by a count or a likeness with a name is "tied", hit or miss.
Since version 6 each number is asked at its own meter (METER in thelist.py), and not at its whole line of the spec."""
import numpy as np
from engine import sweep as W, grade as Gr, circuits
import thelist as L
from materials.common import SPEC, MET
GROUPS = {k: [g if isinstance(g, tuple) else (g,) for g in v] for k, v in L.METER.items()}; NEED = {k: sorted({SPEC[r]['line'] for g in v for r in g}) for k, v in GROUPS.items()}      # the lines that a number's readings stand under
KIND = {**{n['id']: '26' for n in L.N}, **{x['id']: 'exact' for x in L.EXACT}, **{'f_' + f[0]: 'follows' for f in L.FOLLOWS}}
ONLY = 'on this drawing only'
def met(m, r): return m['meters'][r][0] in MET
def meter(m, k):
    """does the number's own meter run on this kind? 'runs', 'open' or 'fails'. Of readings in brackets any one will do"""
    if k in GROUPS and not GROUPS[k]: return 'open'                                          # nobody has named a reading, so nothing runs
    st = ['runs' if any(met(m, r) for r in g) else 'fails' if all(m['meters'][r][0] == 'fails' for r in g) else 'open' for g in GROUPS.get(k, [])]
    return 'fails' if 'fails' in st else 'open' if 'open' in st else 'runs'
_memo = {}
def computed(m, crit):
    key = (m['id'], str(sorted((k, v) for k, v in crit.items() if k != 'law')))             # whose law may answer is decided later, on the same table
    if key not in _memo: _memo[key] = _computed(m, crit)
    return _memo[key]
def _computed(m, crit):
    """the tester's verdicts for everything the law gives a value for"""
    base = m['law']({s.id: s.value for s in m['settings']}); live = [q for q in m['numbers'] if base.get(q.id) is not None and not (q.id == 'x_strong' and m.get('no_free'))]
    return Gr.grade(dict(m, numbers=live), crit), base
def sheet(m, g):
    """the table of the 26 that all combinations are tried on. Where numbers are tied by name, each calibrated one counts as itself and each tied one as the mix it follows from, up to a hundredth"""
    ids = [k for k in g['ids'] if k in L.BY]; J = g['J']; at = {k: i for i, k in enumerate(g['ids'])}
    if not ids: return np.zeros((0, 1))
    if not m.get('ties'): return J[[at[k] for k in ids]]
    own = [k for k in g['ids'] if g['verdicts'][k]['verdict'] in ('calibrate', 'unit')]; M = np.zeros((len(ids), len(own)))
    for r, k in enumerate(ids):
        if k in own: M[r, own.index(k)] = 1
        elif g['verdicts'][k]['verdict'] == 'follows': x = W.depends_on([J[at[i]] for i in own], J[at[k]]); M[r] = np.round(x, 2)
    return M
def own_setting(m, k):
    """the number's own settings: the ones that a material's file writes down for it. 1/137 has two, a coil against a capacitor"""
    own = [s for s in m['settings'] if (getattr(s, 'moves', None) or s.si) == k]
    return own + [s for s in m['settings'] if s.si == 'c' and s.id == 'cap'] if k == 'alpha' else own
def whose(m, k, crit):
    """who answered: known physics itself, its law carried down to this kind, or this kind's own drawing (and where that was asked)"""
    if m['whose'] == 'known': return 'known', None
    if k in m['asked']: return 'own', m['asked'][k]
    if KIND[k] == 'exact': return 'own', None                                               # what a kind's file writes down for it itself
    return m['whose'], None
def judge(m, crit):
    g, base = computed(m, crit); out = {}; J = {k: g['J'][i] for i, k in enumerate(g['ids'])}; ids = [s.id for s in g['settings']]; bias = meter(m, 'bias'); halves = met(m, 'one_sided') and met(m, 'no_twin'); dbl = L.doubled(); law = crit.get('law', 'known')
    for q in m['numbers']:
        if q.kind == 'unit': continue
        k = q.id; v = g['verdicts'].get(k); st = meter(m, k); w, how = whose(m, k, crit); o = dict(id=k, kind=KIND[k], line=NEED[k], state=st, whose=w, how=how)
        if v:
            mine = [s for s in own_setting(m, k) if s.id in ids and abs(J[k][ids.index(s.id)]) > 1e-9] if KIND[k] != 'follows' else []
            o.update(verdict=v['verdict'], from_=v['from_'], movers=v['movers'], by=[s.id for s in mine], value=v['value'], hit=v['hit'], off=v['off'])
            if mine:
                s = mine[0]; tr = next((x.trim for x in mine if getattr(x, 'trim', None)), None); reason = s.reason
                if k in ('me', 'mu', 'tau', 'up', 'down', 'strange', 'charm', 'bottom', 'top', 'nu1', 'nu2', 'nu3') and bias != 'runs' and k in L.BY:
                    reason = ('What a wave keeps at each stage is free, and the drawing allows any share. ' if s.id.startswith('share_') else 'It is what is left of two large amounts, and nothing in the drawing ties one to the other. ' if s.id.startswith('left_') else 'Written in by hand. ') + ("The bias that would tie its two halves isn't shown here." if bias == 'open' else 'The bias that would tie its two halves has no place here.')
                o.update(why=s.why, reason=reason, setting=' against '.join(x.name for x in mine) if k == 'alpha' else ' and '.join(x.name for x in mine), trim=tr)
            if v['verdict'] == 'follows' and KIND[k] == 'follows': o['from_'] = [dbl[k[2:]]]
        if st == 'fails': o['final'] = 'no place'
        elif m.get('no_free') and o['kind'] in ('26', 'follows') and v is None: o['final'] = 'not shown'; o['if_ran'] = 'pick'                         # strings: the shape would be picked, by these very numbers, and a pick isn't calculated
        elif v is None or st == 'open': o['final'] = 'not shown'; o['if_ran'] = v['verdict'] if v else None
        elif law != 'known' and w == 'borrowed' and KIND[k] != 'exact' and not (law == 'circuits' and k in circuits.graded(crit)['reads']): o['final'] = 'not shown'; o['if_ran'] = v['verdict']       # the borrowed law is taken away: nobody has asked this kind's own drawing, or the circuits have no slot for it
        else: o['final'] = v['verdict']
        if KIND[k] == '26' and o['final'] in ('follows', 'calculate') and k in (m.get('ties') or {}): o['final'] = 'tied'; o['forbid'] = m['ties'][k]      # a count or a likeness that is named ties it: hit or miss, it's a result and no failure
        if o['final'] == 'calculate' and KIND[k] == 'exact': o['forbid'] = m['exact_by'].get(k, ONLY)
        if o['final'] == 'calculate' and k == 'x_charge' and not halves and o['forbid'] != ONLY: o['forbid'] = o['forbid'].rstrip('.') + ". That a proton's steps add up to exactly one is a told count here: on known physics one family's charges have to balance, but that takes the weak force's left halves, and those aren't shown here."
        if KIND[k] == 'follows': o['class'], o['forbid'] = L.FCLASS[k[2:]]
        if o['final'] == 'calibrate' and m['id'] == 'flashes' and k == 'dark': o['lot'] = True
        out[k] = o
    return dict(boxes=out, grade=g, base=base)

# ---------------------------------------------------------------- own values
def own_values(m, crit):
    """Each setting that isn't a unit: matched by measured numbers, a nought or one to keep, matched once a new one is set, or new.
    Measured: the 26 and the exact ones (what already follows only repeats them)."""
    g, base = computed(m, crit); ids = g['ids']; S = g['settings']; J = g['J']; meas = [i for i, k in enumerate(ids) if KIND.get(k, 'unit') in ('unit', '26', 'exact')]
    M = J[meas]; m26 = J[[i for i in meas if KIND.get(ids[i], 'unit') != 'exact']]; eye = np.eye(len(S)); res = []; new = [j for j, s in enumerate(S) if s.new]
    if not S: return res
    for j, s in enumerate(S):
        row = M[:, j] if len(M) else np.zeros(0); reads = [ids[meas[i]] for i in np.flatnonzero(np.abs(row) > 1e-9)]
        if s.si == 'x_strong': c = 'left off'                                              # color's angle: a 27th number, left off the list by choice
        elif s.id == 'throw': c = 'lot'                                                    # drawn by lot: geometry gives the spread, not the value
        elif len(m26) and W.in_span(list(m26), eye[j], 1e-6): c = 'matched'
        elif len(M) and W.in_span(list(M), eye[j], 1e-6): c = 'nought'
        elif s.new: c = 'new'
        elif new and W.in_span(list(M) + [eye[i] for i in new if i != j], eye[j], 1e-6):
            need = [i for i in new if i != j]
            for i in list(need):                                            # keep only the new numbers that it really waits for
                rest = [x for x in need if x != i]
                if W.in_span(list(M) + [eye[x] for x in rest], eye[j], 1e-6): need = rest
            c = 'matched once ' + ' and '.join(S[i].name for i in need) + (' is set' if len(need) == 1 else ' are set')
        else: c = 'new'
        k = 'alpha' if s.si == 'c' else s.si; state = meter(m, k) if k in NEED else 'runs'     # does the meter run that this setting serves?
        res.append(dict(state=state, id=s.id, name=s.name, value=s.value, unit=s.unit, why=s.why, cls=c, reads=reads[:6], limit=s.limit, reading=s.reading, source=s.source, trim=getattr(s, 'trim', None), si=s.si))
    return res
