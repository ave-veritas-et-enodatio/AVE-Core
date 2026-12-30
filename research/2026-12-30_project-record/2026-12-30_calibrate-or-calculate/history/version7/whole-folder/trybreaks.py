#!/usr/bin/env python3
"""Break the sweep on purpose, on a copy in memory, and see whether a unit test notices. Nothing on disk changes.
Four of the breaks are the audit's (they passed all thirteen tests of version 1 on smooth space), three on the bench come from the thread that reviewed the sphere packing proofs, one from the thread that reviewed the gas proof,
nine from the audit's check of version 5 and six from its check of version 6, where the eighteen tests of those versions let them through."""
import copy, json, os, sys, multiprocessing as mp
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')                                          # four workers with four threads each on four cores get in each other's way
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from engine import vacuum as V, judge as Jd, assume as As, sweep as W, software as S, nets
import tests as Te, thelist as L, atrest as Ar, golden as Go, regime as Re
from kinds import KINDS
crit = json.load(open(os.path.join(HERE, 'criterion.json'))); K = {m['id']: m for m in KINDS}; out0 = V.out
TIE = 'One factor between color and the weak force, by name'
def tied(factor=1.0): return lambda c, h, e, G, z, x, s: out0(c, h, e, G, dict(z, g3=factor*z['g2']*V.Z0['g3']/V.Z0['g2']), x, s)
def wire(net, what):
    n = copy.deepcopy(net)
    if what == 'link': n.head = n.head.copy(); n.head[0] = (n.head[0] + 1) % n.n
    d = np.linalg.norm(n.vec, axis=1); six = d < 0.95*d.max()                              # Kelvin's six-sided walls, told apart by their distance
    if what == 'share': n.C = np.where(six, 2/3, 1)*n.C; n.C = n.C*np.trace(nets.field_strength(net))/np.trace(nets.field_strength(n))      # they get twice the squares and not three times, at the right strength for each meter
    if what == 'coils':                                                                    # the seams of one sort get twice the coil of the other, at the right pace (a wall with six sides always joins a corner of the cubes to a middle)
        side = np.full(n.n, -1); side[0] = 0
        while (side < 0).any():
            for i, j in zip(n.tail[six], n.head[six]):
                if side[i] >= 0: side[j] = 1 - side[i]
                elif side[j] >= 0: side[i] = 1 - side[j]
        n.L = np.where([sum(side[n.tail[l]] + side[n.head[l]] for l, _, _ in lp) > 3 for lp in n.loops], 2, 1)*n.L; n.L = n.L*nets.light(n)['pace']**2
    if what == 'coil': n.L = n.L.copy(); n.L[0] *= 1.01
    if what == 'hundred': n.L = 100*n.L; n.C = n.C/100
    if what == 'capacitor': n.C = n.C.copy(); n.C[0] *= 1.001
    if what == 'bare': n.loops = n.loops[:1]; n.L = n.L[:1]                                # coils round one sort of square only
    return n
def go(a):
    name, kid, what = a; m = dict(K[kid]) if kid in K else dict(next(x for x in Go.GOLDEN if x['id'] == kid)); Jd._memo.clear(); As._memo.clear(); Te._bench.clear()
    if what == 'electron typed in': V.out = lambda c, h, e, G, z, x, s: out0(c, h, e, G, dict(z, y_me=V.Z0['y_me']), x, s)
    if what == 'color tied': V.out = tied()
    if what == 'color tied, named': V.out = tied(); m['ties'] = {'color': TIE, 'weak': TIE}
    if what == 'one sort': m = As.one_material(m)[0]
    if what == 'steepness typed in': V.out = lambda c, h, e, G, z, x, s: out0(c, h, e, G, dict(z, lam=V.Z0['lam']), x, s)
    if what == 'higgs from top': V.out = lambda c, h, e, G, z, x, s: (lambda r: dict(r, higgs=r['top']*L.BY['higgs']['value']/L.BY['top']['value']))(out0(c, h, e, G, z, x, s))
    if what in ('link', 'share', 'coils', 'coil', 'bare', 'hundred', 'capacitor'): where = {'coil': 'foam', 'bare': 'cubes', 'hundred': 'cubes', 'capacitor': 'cubes'}.get(what, 'kelvin'); f = getattr(nets, where); setattr(nets, where, lambda *p, **k: wire(f(*p, **k), what))
    if what == 'crab': f = nets.crab; nets.crab = lambda lag, hop='any': f(lag/2, hop)     # as if light lagged half as much
    if what == 'rests': Ar.REST[kid] = ('pass', 'said to rest')
    if what == 'trims': m['settings'] = [copy.copy(s) for s in m['settings']]; [setattr(s, 'value', 1.01) for s in m['settings'] if getattr(s, 'trim', None)]
    if what == 'leaning': asked = {k: ['electron_weight'] for k in L.BY if k not in L.OWN_METER}; L.METER.update(asked); Jd.GROUPS.update({k: [('electron_weight',)] for k in asked})
    if what == 'no reading': L.METER['dark'] = []; Jd.GROUPS['dark'] = []
    if what == 'swaps met': m['meters'] = dict(m['meters'], swap_long=('in', 'typed in'), swap_short=('in', 'typed in'))
    if what == 'flash read': Re.READ_AT['distance between flashes'] = ['electron_weight'] if m['meters']['electron_weight'][0] in Re.MET else [next(r for r in Re.SPEC if m['meters'][r][0] in Re.MET)]
    if what == 'misses stay in': Re.MET = tuple(Re.MET) + ('fails',)
    if what == 'trims dropped': Re.MET = tuple(x for x in Re.MET if x != 'trim')
    if what == 'typed pass': Ar.REST[kid] = ('pass', 'said to rest')
    if what == 'typed hand': Ar.REST[kid] = ('hand', 'said to be held')
    if what == 'upside down': Ar.lowest = lambda f, at, by=(0.98, 1.02): all(f(at*b) < f(at) for b in by)
    if what == 'typed asked': m['asked'] = dict(m['asked'], mu=('paper', 'typed in', 'nobody did it'))
    if what == 'metal off': Go._REST = 1.5*Go._REST
    if what == 'shape off': Go._M = 1.3*Go._M
    if what == 'mark': m['marks'] = dict(m['marks']); m['marks'][9] = ('failed', 'a misspelt mark')
    if what == 'expect': m['expect'] = dict(m['expect'], sound='calculate')
    if what == 'payer': m['energy'] = dict(m['energy'], payer='')
    if what == 'unread': m['own'] = m['own'] + [dict(m['own'][0], name='a number nobody asked about', cls='new')]
    if what == 'line gone': Te._lb = {k: v for k, v in Te.localbulk().items() if k != (m['kind'], 16)}
    if m['group'] == 'real': brute = None
    else: g, _ = Jd.computed(m, crit); brute = W.all_sets(Jd.sheet(m, g))
    t = Te.run(m, crit, brute=brute, fresh=True); fails = [k for k, v in t.items() if v[0] == 'fail' and k not in Te.NATURE] + [k for k, v in t.items() if v[0] == 'fail' and k == 'T18']; tie = ''
    if m['group'] != 'real': b = Jd.judge(m, crit)['boxes']; tie = ', '.join('%s is tied, a %s' % (L.BY[k]['name'], 'hit' if b[k]['hit'] else 'miss') for k in L.BY if b[k]['final'] == 'tied')
    return name, m['name'], fails, tie, [t[f][1][:160] for f in fails]
JOBS = [('nothing', 'smooth', ''), ('nothing', 'rows', ''), ('nothing', 'ours', ''),
        ("the electron's tie typed in (audit)", 'smooth', 'electron typed in'), ("the electron's tie typed in (audit)", 'rows', 'electron typed in'), ('color tied to the weak force, no name given (audit)', 'smooth', 'color tied'), ('color tied to the weak force, no name given (audit)', 'readings', 'color tied'),
        ("the trough's steepness typed in (audit)", 'smooth', 'steepness typed in'), ('the Higgs from the top by a factor (audit)', 'smooth', 'higgs from top'),
        ('a link wired to the wrong voxel (sphere packing)', 'ours', 'link'), ('walls of the wrong share (sphere packing)', 'ours', 'share'), ('coils of the wrong share (sphere packing)', 'ours', 'coils'), ('one coil of the random foam one percent off', 'ours', 'coil'), ("the Crab's limit on the width taken with half of light's lag", 'rows', 'crab'), ('coils on one sort of square only (gas proof)', 'rows', 'bare'), ('neat rows said to rest', 'rows', 'rests'), ('a misspelt mark on the map', 'rows', 'mark'), ('no payer named', 'rows', 'payer'), ('a new number with no word on where it can be read', 'rows', 'unread'), ('a line missing in the sort into local and bulk', 'rows', 'line gone'), ("water's sound expected as calculated", 'water', 'expect'),
        ("the flashes' spacing said to be readable, so that they could predict (audit)", 'flashes', 'flash read'), ('readings that miss counted as met (audit)', 'links', 'misses stay in'), ('readings met by hand counted as open (audit)', 'ours', 'trims dropped'),
        ('strings typed as resting, and nobody says who found it (audit)', 'strings', 'typed pass'), ('links typed as held by hand, and nobody says by what (audit)', 'links', 'typed hand'), ('the highest place taken for the lowest (audit)', 'salt', 'upside down'), ('the muon said to be asked of our voxels (audit)', 'ours', 'typed asked'),
        ("sodium's spacing half as wide again (audit)", 'sodium', 'metal off'), ("magnesium oxide's sum over all charges 30 percent off (audit)", 'mgo', 'shape off'),
        ('every trim one percent off (audit)', 'ours', 'trims'), ('all coils of the cubes a hundred times too large, all capacitors a hundredth (audit)', 'rows', 'hundred'), ('the capacitors of one direction 0.1 percent off (audit)', 'rows', 'capacitor'),
        ("the fifteen numbers without a reading of their own asked at the electron's weight (audit)", 'ours', 'leaning'), ('dark energy asked at no reading at all (audit)', 'smooth', 'no reading'), ('two swaps of neutrinos marked as met on neat rows (audit)', 'rows', 'swaps met'),
        ('A FIND: color tied to the weak force, with a name', 'smooth', 'color tied, named'), ('NAMED TIES THAT MISS: one sort of part for all particles', 'rows', 'one sort')]
if __name__ == '__main__':
    if len(sys.argv) > 1: JOBS = [j for j in JOBS if any(a in j[2] for a in sys.argv[1:])]      # only some of them
    with mp.get_context('fork').Pool(4, maxtasksperchild=1) as p: res = p.map(go, JOBS, 1)
    lines = ['what was done\ton\ttests that notice\ttied']; bad = []
    for (name, kind, fails, tie, why), (_, _, w) in zip(res, JOBS):
        should = w not in ('', 'color tied, named', 'one sort'); ok = bool(fails) == should and bool(tie) == (w in ('color tied, named', 'one sort')); bad += [] if ok else [name]
        lines.append('\t'.join([name, kind, ', '.join(fails) or 'none', tie])); print('%-4s %-55s %-28s %s %s' % ('ok' if ok else 'BAD', name, kind, ', '.join(fails) or 'none', tie), why[:1])
    (len(sys.argv) > 1) or open(os.path.join(HERE, 'breaks.tsv'), 'w').write('\n'.join(lines) + '\n'); print('all as they should be' if not bad else 'LOOK AT: ' + '; '.join(bad))
