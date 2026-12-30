#!/usr/bin/env python3
"""Break the sweep on purpose, on a copy in memory, and see whether a unit test notices. Nothing on disk changes.
Four of the breaks are the audit's (they passed all thirteen tests of version 1 on smooth space), three on the bench come from the thread that reviewed the sphere packing proofs, one from the thread that reviewed the gas proof,
nine from the audit's check of version 5 and six from its check of version 6, where the eighteen tests of those versions let them through.
Version 8 adds twelve for its new question (what stands and what runs), ten out of the thirty wrong values that the reader of version 7 typed in, and two for the bench itself."""
import copy, json, os, sys, multiprocessing as mp
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')                                          # four workers with four threads each on four cores get in each other's way
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from engine import vacuum as V, judge as Jd, assume as As, sweep as W, software as S, nets
from engine import still as St
import tests as Te, thelist as L, atrest as Ar, golden as Go, regime as Re, flow as Fl, answer as An, typed as Ty
Ty.ON = False                                                                                        # the list of what's typed would notice nearly all of these by itself. Here the other tests have to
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
    # ---- what stands and what runs (version 8)
    if what == 'a loss in the seams': St.LOSS = 0.02
    if what == 'a stream like a charge': Fl.PICTURES['stream']['like'] = 'shift'
    if what == 'nobody pays for travel': Fl.OF['ours'] = dict(Fl.OF['ours'], travel=('yes', Fl.OF['ours']['travel'][1], '', Fl.OF['ours']['travel'][3]))
    if what == 'the drag marked as met': m['meters'] = dict(m['meters'], dragged_gyro=('in', 'typed in'))
    if what == 'a stream for a charge': Fl.OF['rows'] = dict(Fl.OF['rows'], has=dict(Fl.OF['rows']['has'], charge=(('stream', 'nobody', 'typed in'),)))
    if what == 'both run': Fl.OF['rows'] = dict(Fl.OF['rows'], has=dict(Fl.OF['rows']['has'], charge=(('rates', 'bench', 'typed in'),), magnet=(('seams', 'bench', 'typed in'),)))
    if what == 'nothing travels, and voxels do': Fl.OF['ours'] = dict(Fl.OF['ours'], travel=('no', 'Nothing travels.', '', 'Typed in.'))
    if what == 'water like a crystal': Fl.REAL['water']['want'] = dict(Fl.REAL['water']['want'], waves=3)
    if what == 'a level with a pace of its own': f = St.heavy; St.heavy = lambda n, **k: f(n, **{'level': 0.9, **k})
    if what == 'a magnet with one pole': Fl.FIELDS['magnet']['ends'] = 'sources'
    if what == 'two charges': Fl.ONE_CHARGE = False
    if what == 'a mirror that changes nothing': f = Fl.films; Fl.films = lambda one=None, mirror=False: f(one, False)
    if what == 'rings by what is held': f = St.rings; St.rings = lambda *p, **k: (lambda q: dict(q, stream=(q['stream'][0], q['current'][1])))(f(*p, **k))
    if what == 'drains that let go': f = St.drains; St.drains = lambda *p, **k: (lambda q: dict(keeps=q['lets_go'], lets_go=q['keeps']))(f(*p, **k))
    if what == 'energy inside a wave reaching outside': Fl.PICTURES['belt']['spread'] = 'wide'
    if what == 'the bench goes by the name': f = nets.uneven; nets.uneven = lambda n, **k: f(n, **k) if n.name in ('cubes', "Kelvin's foam", 'foam') else 0.0
    if what == 'as many steps for every net': St._steps = lambda fastest, t: 1500
    if what == 'a pump called a charge': f = St.pushes; St.pushes = lambda *p, **k: (lambda q: dict(q, strain=q['stream'], stream=q['strain'], plane_strain=q['plane_stream'], plane_stream=q['plane_strain']))(f(*p, **k))
    # ---- wrong values that a reader typed into version 7, and no test saw
    if what in ('digits 19 and 15 swapped', 'digits 19 and 26 swapped'): i, j = (0, 1) if '15' in what else (3, 4); q = [list(x) for x in An.TRIMS['ours']]; q[i][2], q[j][2] = q[j][2], q[i][2]; An.TRIMS['ours'] = [tuple(x) for x in q]
    if what == 'one strength dropped': m['own'] = [o for o in m['own'] if o['name'] != 'what a full turn costs a corner']
    if what == 'a new number called a sum': m['own'] = [dict(o, cls='sum') if o['name'] == 'what a footprint costs a corner' else o for o in m['own']]
    if what == 'a miss booked as open': f = Jd.meter; Jd.meter = lambda m, k: 'open' if f(m, k) == 'fails' else f(m, k)
    if what == 'any one reading opens it': f = Jd.meter; Jd.meter = lambda m, k: 'runs' if any(Jd.met(m, r) for g in Jd.GROUPS.get(k, []) for r in g) else f(m, k)
    if what == 'borrowed booked as own': f = Jd.whose; Jd.whose = lambda m, k, c: ('own', ('paper', 'typed in', 'nobody')) if m['id'] == 'ours' and k in ('mu', 'tau') else f(m, k, c)
    if what == 'a fit changed by hand': q = copy.deepcopy(Te.fits()); q['sets']['no supernovae']['forms']['remembers']['worse'] -= 3; Te._fits = q
    if what == 'a trim of two digits': m['settings'] = [copy.copy(s) for s in m['settings']]; [setattr(s, 'trim', 2) for s in m['settings'] if s.id == 'onepace']
    if what == 'the plainest hop twice as wide': f = nets.crab; nets.crab = lambda lag, hop='any': f(lag, hop)*(2 if hop == 'plain' else 1)
    if what == 'the top pulls three times as hard': f = S._slope; S._slope = lambda y: (lambda d: (*d[:3], d[3] - 4*3*(y[4][0]*y[4][0].conj()).real.sum()**2/(16*np.pi**2), d[4]))(f(y)); V._cache.clear(); m['settings'], m['law'] = m['make'](), m['make_law']()      # its count in the trough's law, 6 where 2 belongs, and the settings worked out anew with it, as a build would
    # ---- and the list itself
    if what == 'a width typed anew': Ty.ON = True; m['settings'] = [copy.copy(s) for s in m['settings']]; [setattr(s, 'limit', s.limit.replace('3.5e-29', '3.5e-28')) for s in m['settings'] if s.id == 'size']
    if what == 'a quark typed anew': Ty.ON = True; L.BY['strange']['value'] = 99.2e-3
    if m['group'] == 'real': brute = None
    else: g, _ = Jd.computed(m, crit); brute = W.all_sets(Jd.sheet(m, g))
    t = Te.run(m, crit, brute=brute, fresh=True); fails = [k for k, v in t.items() if v[0] == 'fail' and (k not in Te.NATURE or k == 'T18' or 'changed after they were made' in v[1])]; tie = ''
    if m['group'] != 'real': b = Jd.judge(m, crit)['boxes']; tie = ', '.join('%s is tied, a %s' % (L.BY[k]['name'], 'hit' if b[k]['hit'] else 'miss') for k in L.BY if b[k]['final'] == 'tied')
    return name, m['name'], fails, tie, [t[f][1][:260] for f in fails]
JOBS = [('nothing', 'smooth', ''), ('nothing', 'rows', ''), ('nothing', 'ours', ''),
        ("the electron's tie typed in (audit)", 'smooth', 'electron typed in'), ("the electron's tie typed in (audit)", 'rows', 'electron typed in'), ('color tied to the weak force, no name given (audit)', 'smooth', 'color tied'), ('color tied to the weak force, no name given (audit)', 'readings', 'color tied'),
        ("the trough's steepness typed in (audit)", 'smooth', 'steepness typed in'), ('the Higgs from the top by a factor (audit)', 'smooth', 'higgs from top'),
        ('a link wired to the wrong voxel (sphere packing)', 'ours', 'link'), ('walls of the wrong share (sphere packing)', 'ours', 'share'), ('coils of the wrong share (sphere packing)', 'ours', 'coils'), ('one coil of the random foam one percent off', 'ours', 'coil'), ("the Crab's limit on the width taken with half of light's lag", 'rows', 'crab'), ('coils on one sort of square only (gas proof)', 'rows', 'bare'), ('neat rows said to rest', 'rows', 'rests'), ('a misspelt mark on the map', 'rows', 'mark'), ('no payer named', 'rows', 'payer'), ('a new number with no word on where it can be read', 'rows', 'unread'), ('a line missing in the sort into local and bulk', 'rows', 'line gone'), ("water's sound expected as calculated", 'water', 'expect'),
        ("the flashes' spacing said to be readable, so that they could predict (audit)", 'flashes', 'flash read'), ('readings that miss counted as met (audit)', 'links', 'misses stay in'), ('readings met by hand counted as open (audit)', 'ours', 'trims dropped'),
        ('strings typed as resting, and nobody says who found it (audit)', 'strings', 'typed pass'), ('links typed as held by hand, and nobody says by what (audit)', 'links', 'typed hand'), ('the highest place taken for the lowest (audit)', 'salt', 'upside down'), ('the muon said to be asked of our voxels (audit)', 'ours', 'typed asked'),
        ("sodium's spacing half as wide again (audit)", 'sodium', 'metal off'), ("magnesium oxide's sum over all charges 30 percent off (audit)", 'mgo', 'shape off'),
        ('every trim one percent off (audit)', 'ours', 'trims'), ('all coils of the cubes a hundred times too large, all capacitors a hundredth (audit)', 'rows', 'hundred'), ('the capacitors of one direction 0.1 percent off (audit)', 'rows', 'capacitor'),
        ("the fifteen numbers without a reading of their own asked at the electron's weight (audit)", 'ours', 'leaning'), ('dark energy asked at no reading at all (audit)', 'smooth', 'no reading'), ('two swaps of neutrinos marked as met on neat rows (audit)', 'rows', 'swaps met'),
        ('every seam loses 2 percent of its current', 'rows', 'a loss in the seams'), ("a stream like the sink's said to push like a charge", 'rows', 'a stream like a charge'), ('voxels travel, and nobody says who pays', 'ours', 'nobody pays for travel'), ('the Earth turning a gyroscope marked as met on neat rows', 'rows', 'the drag marked as met'),
        ("a charge's field said to be a stream", 'rows', 'a stream for a charge'), ("a charge's and a magnet's field both said to run", 'rows', 'both run'), ('voxels said to stand still while a picture hands them on', 'ours', 'nothing travels, and voxels do'), ('water said to have the three waves of a crystal', 'water', 'water like a crystal'),
        ('the level behind the W and the Z with a pace of its own', 'rows', 'a level with a pace of its own'), ('a magnet with one pole typed in', 'smooth', 'a magnet with one pole'), ('a mirror beside the film that changes nothing', 'rows', 'a mirror that changes nothing'), ('two rings in a stream said to push by what is held', 'rows', 'rings by what is held'), ('two drains said to pull together by pressure alone', 'rows', 'drains that let go'), ('a bench that goes by the name of a net (the one-tile thread)', 'rows', 'the bench goes by the name'), ('a bench that takes as many steps for every net (the one-tile thread)', 'ours', 'as many steps for every net'), ("energy that goes round inside an electron's wave said to hold the field outside", 'rows', 'energy inside a wave reaching outside'), ('a pump and a charge traded', 'rows', 'a pump called a charge'), ('a particle let in that is pushed like an electron and bent like a positron', 'rows', 'two charges'),
        ('digits of two trims swapped, 19 and 15 (check of version 7)', 'ours', 'digits 19 and 15 swapped'), ('digits of two trims swapped, 19 and 26 (check of version 7)', 'ours', 'digits 19 and 26 swapped'), ('one of the five strengths dropped (check of version 7)', 'ours', 'one strength dropped'), ('a new number called a sum (check of version 7)', 'ours', 'a new number called a sum'),
        ('a missed reading booked as open (check of version 7)', 'links', 'a miss booked as open'), ('any one reading opens a number (check of version 7)', 'ours', 'any one reading opens it'), ("a borrowed law booked as the drawing's own (check of version 7)", 'ours', 'borrowed booked as own'), ("the second coil's 6.3 typed as 9.3 (check of version 7)", 'smooth', 'a fit changed by hand'),
        ('a trim of 12 digits typed as 2 (check of version 7)', 'ours', 'a trim of two digits'), ("the plainest hop's width doubled (check of version 7)", 'rows', 'the plainest hop twice as wide'),
        ("the top quark's count in the trough's law, 6 where 2 belongs (check of version 7)", 'ours', 'the top pulls three times as hard'), ('the widest voxel typed as 3.5e-28 m, and nobody names the change (check of version 7)', 'ours', 'a width typed anew'), ("the strange quark's weight typed as 99.2 MeV, and nobody names the change (check of version 7)", 'smooth', 'a quark typed anew'),
        ('A FIND: color tied to the weak force, with a name', 'smooth', 'color tied, named'), ('NAMED TIES THAT MISS: one sort of part for all particles', 'rows', 'one sort')]
if __name__ == '__main__':
    if len(sys.argv) > 1: JOBS = [j for j in JOBS if any(a in j[2] for a in sys.argv[1:])]      # only some of them
    [Te.bench(k) for k in {K[j[1]].get('net') for j in JOBS if j[1] in K} if k]; Te.drawn_twice()            # the untouched nets once, for all. A net or a program that a break changes is worked out anew (tests.did)
    with mp.get_context('fork').Pool(4, maxtasksperchild=1) as p: res = p.map(go, JOBS, 1)
    lines = ['what was done\ton\ttests that notice\ttied\tas it should be, version %d' % json.load(open(os.path.join(HERE, 'criterion.json')))['version']]; bad = []
    for (name, kind, fails, tie, why), (_, _, w) in zip(res, JOBS):
        should = w not in ('', 'color tied, named', 'one sort'); ok = bool(fails) == should and bool(tie) == (w in ('color tied, named', 'one sort')); bad += [] if ok else [name]
        lines.append('\t'.join([name, kind, ', '.join(fails) or 'none', tie, 'yes' if ok else 'NO'])); print('%-4s %-55s %-28s %s %s' % ('ok' if ok else 'BAD', name, kind, ', '.join(fails) or 'none', tie), why[:1] if ok else why)
    (len(sys.argv) > 1) or open(os.path.join(HERE, 'breaks.tsv'), 'w').write('\n'.join(lines) + '\n'); print('all as they should be' if not bad else 'LOOK AT: ' + '; '.join(bad))
