"""The unit tests, the same eighteen for every material. Each gives ('pass' | 'hand' | 'not run' | 'fail', why).
T1 to T13 and T16 ask whether the sweep was done right on a material. T14, T15, T17 and T18 hold the material itself against nature, and 'hand' means that it holds because something is set by hand."""
import csv, json, os, re
from math import pi, log
import numpy as np
from engine import sweep as W, grade as Gr, judge as Jd, nets, raw, stack, vacuum as V, assume as As, software as S
import thelist as L, atrest as Ar, regime as Re
from materials.common import MAP, FIELDS, SPEC, line_mark
NAMES = {'T1': 'Same form', 'T2': 'Rulers', 'T3': 'Schematic stays', 'T4': 'It moves or it doesn\'t', 'T5': 'All combinations', 'T6': 'Round trip', 'T7': 'New is new', 'T8': 'The map agrees',
         'T9': "Light's bench", 'T10': 'Energy', 'T11': 'Local or bulk', 'T12': 'No hidden picks', 'T13': 'Fresh',
         'T14': "Nature's exact ratios", 'T15': 'Place to place', 'T16': 'Whose law', 'T17': 'The dark part', 'T18': 'At rest'}
NATURE = ('T14', 'T15', 'T17', 'T18')                                             # these hold the material against nature, the others hold the sweep against itself
OK = lambda c, note: ('pass' if c else 'fail', note)
SKIP = lambda note: ('not run', note)
HAND = lambda note: ('hand', note)
def guard(m, t):
    """does this test guard the program only? Then it can't fail on a material, whatever its file says"""
    return t in ('T8', 'T13') or (t == 'T3' and bool(m.get('net'))) or (t == 'T9' and m['id'] in ('smooth', 'links_on'))
_sky = None
def sky():
    global _sky
    if _sky is None:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sky', 'fits.json'); q = json.load(open(p))['sets']; _sky = {}
        for f in next(iter(q.values()))['forms']: _sky[f] = [r['forms'][f]['worse'] for r in q.values()]
        _sky['coil'] = [0.0 for _ in q]; _sky['lumps'] = [r['lumps']['with galaxies']['worse'] for r in q.values()]          # the coil's law is the battery's, by algebra
    return _sky
_noise = {}
def noise(kind):
    if kind not in _noise: _noise[kind] = nets.noise(nets.cubes() if kind == 'cubes' else nets.kelvin())*S.HB*S.C/1e-31
    return _noise[kind]
_bench = {}
def bench(kind):
    if kind not in _bench:
        if kind == 'cubes': ns = [nets.cubes()]
        elif kind == 'foam': ns = [nets.kelvin(), nets.foam(48, 3, even=3)]
        _bench[kind] = [dict(name=n.name, push=nets.push(n), lag=nets.lag(n), shape=0.0 if n.name == 'cubes' else nets.shape(n), **nets.wired(n), **nets.light(n), **nets.counts(n)) for n in ns]
    return _bench[kind]
def on_bench(x):
    """What a net did on the bench, and what's wrong with it. The waves are counted on the wiring alone. Three faults on purpose slipped past the pace (a link to the wrong voxel,
    walls and then coils of the wrong share), so the bench reads the voltage at home and the lag, too, and holds every wall and seam against its own shape."""
    home, late = nets.HOME.get(x['name']), nets.LAG.get(x['name']); foam = x['name'] != 'cubes'
    off = ['%s (%s)' % (w, x['name']) for w, ok in (('the number of waves', x['waves'] == 2), ('a pattern that rests and is no charge', x['rests'] == 0), ('a third wave nearly as slow', not x['third'] <= 5), ('the pace', abs(x['pace'] - 1) < 1e-3), ('being alike in all directions', x['spread'] < 1e-3), ('something that drives itself', x['idle'] < 1e-9),
           ("how a charge's push falls", abs(x['push']['power'] - 2) < 1e-2 and abs(x['push']['strength'] - 1) < 1e-2), ('the voltage at home', home is None or abs(x['push']['home']/home - 1) < 1e-4),
           ('the lag of short waves', late is None or all(abs(p/q - 1) < 1e-4 for a, c in zip(x['lag'], late) for p, q in zip(a, c))), ('a wall or a seam against its own shape', x['shape'] < 1e-6)) if not ok]
    good = ([] if off or not home else ['the voltage at home and the lag of short waves are the exact ones']) + ([] if off or not foam else ['every wall and seam is what its own shape says, by another program'])
    return ', '.join(['%s: %d waves, pace %.6f, alike in all directions to %.0e, a push that falls as one over distance to the power %.4f' % (x['name'], x['waves'], x['pace'], x['spread'], x['push']['power'])] + good), off
def raw_count():
    """known physics written out in full: how many settings, how many only rename the copies, how many numbers are left"""
    if 'raw' not in _raw: _raw['raw'] = dict(count=raw.count(3), at=raw.check(), copies=[raw.count(n)['left'] for n in (1, 2, 3, 4)], twin=raw.count(3, twin=True)['left'])
    return _raw['raw']
_raw = {}
def smooth_waves(k=np.array([0.3, -0.5, 0.8])):
    """light on smooth space: k x (k x E) = -(beat over c)^2 E"""
    K = np.cross(np.eye(3), k); w = np.linalg.eigvalsh(K @ K.T); return int(np.sum(w > 1e-9)), float(np.ptp(w[1:]) / w[-1])
_lb = None
def localbulk():
    global _lb
    if _lb is None:
        _lb = {}
        for r in csv.DictReader(open(os.path.join(MAP, 'local-bulk.tsv'), encoding='utf-8'), delimiter='\t'): _lb[(r['kind'], int(r['line']))] = (r['local_or_bulk'], r['putin_or_comesout'], r['reason'])
    return _lb

def run(m, crit, brute=None, fresh=None):
    real = m['group'] == 'real'; t = {}; need = ('id', 'name', 'group', 'picture', 'ee', 'drawing', 'settings', 'law', 'numbers', 'energy', 'lesson') if real else FIELDS
    empty = [f for f in need if f not in m or m[f] in ('', None)] + ['drawing.' + k for k, v in m['drawing'].items() if not v] + ['energy.' + k for k, v in m['energy'].items() if not v] + ([] if real else ['line %s has a mark nobody knows: %s' % (i, v[0]) for i, v in m['marks'].items() if v[0] not in ('in', 'itself', 'hand', 'open', 'fails')] + ['the reading %s has a mark nobody knows: %s' % (r, v[0]) for r, v in m['meters'].items() if v[0] not in ('in', 'itself', 'trim', 'open', 'fails') and not re.fullmatch(r'wait \d+', v[0])] + ['no word on where this new number can be read: ' + n for n in Re.nameless([x.name for x in m['settings'] if getattr(x, 'new', False)] + [o['name'] for o in m['own'] if o['cls'] in ('new', 'likely')])])
    t['T1'] = OK(not empty, 'every field filled in' if not empty else 'empty: ' + ', '.join(empty))
    ok, note = Gr.rulers(m); t['T2'] = OK(ok, 'meter, second, kilogram and coulomb changed: ' + note)
    if real: g = Gr.grade(m, crit); boxes = {k: dict(v, final=v['verdict'], kind='26') for k, v in g['verdicts'].items()}
    else: r = Jd.judge(m, crit); g, boxes = r['grade'], r['boxes']
    # T3
    if m.get('net'):
        f = dict(cubes=lambda **k: nets.cubes(**k), foam=lambda **k: nets.kelvin(**k))[m['net']]; a = f(); same = all(f(**{k: 1.1}).fingerprint() == a.fingerprint() for k in ('size', 'cap', 'coil'))
        t['T3'] = OK(same, 'size, capacitors and coils turned by a tenth: neighbors and loops as before (%s)' % a.name)
    elif m['id'] in ('ring', 'hall'):
        d = {s.id: s.value for s in m['settings']}; key = 'flux' if m['id'] == 'ring' else 'step'; b0 = m['law'](d)[key]
        t['T3'] = OK(all(m['law'](dict(d, **{s.id: s.value*1.1}))[key] == b0 for s in m['settings'] if s.id not in m.get('given', [])), 'each setting turned by a tenth: the whole count stays')
    elif m['id'] in ('smooth', 'links_on'):
        q = raw_count(); c = q['count']; ok = c['left'] == len(L.N) and all(x['own'] == len(L.N) and x['names'] == c['names'] for x in q['at'])
        t['T3'] = OK(ok, '%d raw settings, at %d random places and at the measured one: %d only rename the copies, and %d numbers are left every time' % (c['settings'], sum(x['at'] == 'random' for x in q['at']), c['names'], c['left']))
    else: t['T3'] = SKIP('no net to draw on the bench, the drawing is words')
    # T4
    bad = [k for k, o in boxes.items() if (o.get('final') == 'calibrate' and not o.get('movers')) or (o.get('final') == 'calculate' and o.get('movers'))]
    off_tie = {k for k, o in boxes.items() if o.get('final') == 'tied' and o.get('hit') is False}; along = {k for k, o in boxes.items() if o.get('final') == 'follows' and o.get('from_') and set(o['from_'][0]) & off_tie}      # what follows from a named tie that misses, misses along with it
    miss = [k for k, o in boxes.items() if o.get('final') in ('calculate', 'follows') and o.get('hit') is False and k not in along]
    if real: want = m.get('expect_hit', True); t['T4'] = OK(not bad and (not miss) == want, ('misses, as it should: ' if miss else 'all calculated ones hit') + ', '.join(miss))
    if real:                                                                       # what was written down beforehand, number by number
        same = lambda k, w: boxes[k]['verdict'] == w if isinstance(w, str) else boxes[k]['verdict'] == 'follows' and set(boxes[k]['from_'][0]) == set(w)
        off = [k for k, w in m['expect'].items() if not same(k, w)] + [n.id for n in m['numbers'] if n.id not in m['expect']]
        if off: t['T4'] = ('fail', 'not as written down beforehand: ' + ', '.join(off))
    else:
        bad += [k for k, o in boxes.items() if o['final'] == 'calibrate' and not o.get('by')]; t['T4'] = OK(not bad and not miss, 'every calibrated one has a setting of its own that moves it, no calculated one has, and none misses' if not bad and not miss else 'look at ' + ', '.join(bad + miss))
    # T5
    rows = [i for i, k in enumerate(g['ids']) if (k in L.BY if not real else True)]; M = Gr.clean(g)[rows] if real else Jd.sheet(m, g)
    if not len(rows): t['T5'] = SKIP('no law gives any of the 26 here')
    else:
        smp = W.sample_sets(M, 400); wrong = [S for S, n in smp.items() if W.one_set(M, list(S)) != n]
        if brute is None and len(rows) > 16: t['T5'] = ('fail', 'brute force missing')
        else:
            b = brute if brute else W.all_sets(M); full = W.rank(M) == len(rows); agree = (b['sets_that_give_more'] == 0) == full
            t['T5'] = OK(not wrong and agree and (real or b['sets_that_give_more'] == 0 or bool(m.get('ties'))), 'brute force over %s sets: in %s of them others follow; rank says %d independent of %d; %d sets checked both ways' % (f"{b['sets']:,}", f"{b['sets_that_give_more']:,}", W.rank(M), len(rows), len(smp)))
    # T6
    if real: t['T6'] = OK(all(o['off'] is None or abs(o['off']) < 2e-2 for k, o in boxes.items() if o['verdict'] == 'calibrate'), 'the calibrated numbers come back from their settings')
    else:
        off = [(k, abs(o['off'])) for k, o in boxes.items() if o['kind'] == '26' and o.get('off') is not None and not (k in (m.get('ties') or {}) and o['verdict'] == 'follows')]; far = [k for k, v in off if v > 1e-6]
        hit = [k for k, o in boxes.items() if o['kind'] == 'follows' and o.get('hit') is False and k not in along]
        t['T6'] = SKIP('no number of the 26 has a law here') if not off else OK(not far and not hit, '%d of the 26 come back to %.0e, %d derived numbers inside their readings' % (len(off), max(v for _, v in off) + 1e-16, sum(o.get('hit') is True for o in boxes.values() if o['kind'] == 'follows')))
    # T7
    news = [s for s in m['settings'] if s.new]
    if real: t['T7'] = SKIP('all its numbers are measured')
    elif m.get('make') is None: t['T7'] = SKIP('its own new numbers have no law yet, so there is nothing to turn' if m['own'] else 'it has no number of its own')
    else:
        base = g['base']; slips = []; more = ''
        if any(s.id == 'pair' for s in news):
            q = stack.check([s.value for s in m['settings'] if s.id.startswith('share')], next(s.value for s in news if s.id == 'pair')); slips.append(q['slip'] if q['corner'] > 0.1 else 1.0)
            more = ". What a pair costs was turned on a stack of %d stages, worked out directly: no light wave's weight moves, and the copies at the corners stay at least %.2f of a step heavy" % (q['stages'], q['corner'])
        for nm in ['size'] + (['full'] if any(s.id == 'full' for s in news) else []):
            if nm == 'size': S2 = m['make'](1.3e-31)
            else:
                S2 = m['make'](1e-31)
                for s in S2: s.value = s.value*1.3 if s.id == 'full' else s.value/1.3 if s.id.startswith('left_') else s.value
            b2 = m['make_law']()({s.id: s.value for s in S2}); slips.append(max(abs(b2[k]/v - 1) if v else abs(b2[k]) for k, v in base.items() if v is not None))
        t['T7'] = OK(max(slips) < 1e-6, 'new numbers turned by a third, the others following: nothing measured moves by more than %.0e' % max(slips) + more)
    # T8
    if real: t['T8'] = SKIP('real materials are not on the map')
    else:
        bad = [k for k, o in boxes.items() if o['state'] != 'runs' and o['final'] in ('calibrate', 'calculate', 'follows')]; odd = [i for i in range(1, 17) if line_mark([v[0] for r, v in m['meters'].items() if SPEC[r]['line'] == i]) != m['marks'][i][0]]      # the map's two files belong to one grading
        t['T8'] = OK(not bad and not odd, 'nothing is calibrated where its own meter is open or misses, and each line has the mark that its readings give' if not bad and not odd else ', '.join(bad + ["line %d doesn't have the mark of its readings" % i for i in odd]))
    # T9
    if m['group'] == 'trick' and not m.get('bench'): t['T9'] = SKIP("light doesn't run on plain cubes with this trick, and its own net isn't built here")
    elif m.get('net'):
        r = [on_bench(x) for x in bench(m['net'])]; t['T9'] = OK(not any(off for _, off in r), ''.join('NOT RIGHT on %s. ' % ', '.join(off) for _, off in r if off) + '; '.join(w for w, _ in r))
    elif m['id'] in ('smooth', 'links_on', 'readings', 'links'):
        n, sp = smooth_waves(); t['T9'] = OK(n == 2 and sp < 1e-12, '%d waves by hand, the third has no beat, and a push that spreads over a ball, so it falls as one over distance squared' % n) if m['id'] in ('smooth', 'links_on') else SKIP('no net of its own to put on the bench: how light runs on it is open' if m['id'] == 'readings' else 'its light lives at the edge, not on a net we can build')
    else: t['T9'] = SKIP('light is not what this material is made of' if real else 'no net of its own to put on the bench')
    e = m['energy']; sums = []; pay = 'In: %s. Pays: %s' % (e['put_in'], e['payer'])
    if e.get('noise_J'): x = noise('cubes' if m.get('net') == 'cubes' else 'kelvin'); sums.append(("light's noise in each part, worked out again on the bench: %s J" % f'{x:,.0f}', abs(x/e['noise_J'] - 1) < 0.02))
    if e.get('jolt'): sums.append(('jolts of %.1e eV a second are %.1e W' % (e['jolt'][0], e['jolt'][0]*S.E), abs(e['jolt'][0]*S.E/e['jolt'][1] - 1) < 0.02))
    if not real and m['dark']['form'] in ('battery', 'coil') and m['group'] == 'kept' and m['dark']['level'] in ('part', 'start'):
        lv = L.BY['dark']['value']; then = lv/1.5**3; v = np.linspace(1/1.5**3, 1, 2001); work = float(np.sum((lv*np.ones(2001))[1:]*np.diff(v))); sums.append(("dark energy in a cubic meter of today: %.2e J were there at redshift 0.5, its pull has put %.2e J in since, %.2e J are stored" % (then, work, lv), abs(then + work - lv) < 1e-3*lv))
    t['T10'] = OK(all(ok for _, ok in sums), '; '.join(w for w, _ in sums) + '. ' + pay) if sums else SKIP('nothing to add up, the ledger is words. ' + pay)
    # T11
    lk = {'uneven': 'ours', 'stretch': 'rows'}.get(m['id'], m.get('kind'))
    if real or lk in ('waterlike', 'swinging'): t['T11'] = SKIP('no marks for it')
    else:
        lb = localbulk(); miss = [i for i in range(1, 17) if (lk, i) not in lb]; un = [i for i in range(1, 17) if (lk, i) in lb and lb[(lk, i)][0] == 'open']; odd = [i for i in un if m['marks'][i][0] != 'open']; more = [i for i in range(1, 17) if (lk, i) in lb and i not in un and m['marks'][i][0] == 'open']; say = lambda x: ', '.join(map(str, x))
        t['T11'] = OK(not miss, 'all 16 lines have both marks' + ('. Open: ' + say(un) if un else '') + ('. The map runs line %s and this sort leaves it open' % say(odd) if odd else '') + ('. The map leaves line %s open and this sort places it' % say(more) if more else '') if not miss else 'missing: ' + say(miss))
    # T12
    c26 = [k for k, o in boxes.items() if o.get('kind') == '26' and o['final'] in ('calculate', 'follows') and k not in (m.get('ties') or {})]
    if real: t['T12'] = SKIP('no picks in it')
    else:
        blind = [p['name'] for p in m['picks'] if not p['offer'] or not p['chose']]
        tied = [k for k, o in boxes.items() if o['final'] == 'tied']; t['T12'] = OK(not c26 and not blind, ('%d of the 26 are tied to others by something that is named, %d of them hit. ' % (len(tied), sum(bool(boxes[k]['hit']) for k in tied)) if tied else 'none of the 26 is called calculated, and none follows from others. ') + '%d picks, each says how many were on offer and what chose it: %d by a reading, so that reading is used up, %d by hand' % (len(m['picks']), sum(p['fitted'] for p in m['picks']), sum(not p['fitted'] for p in m['picks'])) if not c26 and not blind else 'look at ' + ', '.join(c26 + blind))
    t['T13'] = OK(fresh is not False, 'built from the sources and the criterion with this fingerprint') if fresh is not None else SKIP('run from build.py')
    # T14: nature's exact ratios, seven of them (color's angle isn't exact by any reason we know)
    if real: t['T14'] = OK(True, 'its one step is exact: only the units are left in it') if m['id'] in ('ring', 'hall') else SKIP('it has none of its own')
    else:
        ex = {x['id']: boxes[x['id']] for x in L.EXACT if x['id'] != 'x_strong'}; f = lambda w: [k for k, o in ex.items() if o['final'] == w]; nm = lambda ks: ', '.join(L.XBY[k]['name'] for k in ks)
        ok, hand, out_, op = f('calculate'), f('calibrate'), f('no place'), f('not shown'); bare = [k for k in ok if ex[k]['forbid'] == Jd.ONLY]
        note = '; '.join(x for x in ['%d come out by themselves' % len(ok) if ok else '', ', '.join('%s set by hand to %s digits' % (L.XBY[k]['name'], ex[k].get('trim')) for k in hand), 'fails: ' + nm(out_) if out_ else '', 'open: ' + nm(op) if op else '', 'on this drawing only, nothing named that forbids a change: ' + nm(bare) if bare else ''] if x)
        t['T14'] = ('fail' if out_ else 'hand' if hand else 'not run' if op else 'pass', note)
    # T15: place to place
    if real: t['T15'] = SKIP('asked of vacuums only')
    else:
        p = As.place(m); keep = m['places']
        if not p['law']: t['T15'] = SKIP('no pure number has a law here, so there is nothing to compare')
        elif p['slip'] > 1e-5 or abs(p['units']['c'] + 2) > 1e-6: t['T15'] = ('fail', 'turned the way a mass turns them, pure numbers move by %.1e' % p['slip'])
        else: t['T15'] = ({'itself': 'pass', 'told': 'hand', 'hand': 'hand', 'open': 'not run', 'none': 'not run'}[keep['how']], "all settings turned the way a mass turns them: light slower by twice the depth, and no pure number moves (%.0e at most, rounding). Who keeps them in step: %s. %s" % (p['slip'], keep['keeps'], keep['why']))
    # T16: whose law
    if real: t['T16'] = OK(True, 'its own law, and its readings are known')
    elif m['whose'] == 'known': t['T16'] = OK(True, "known physics itself, so its own law")
    elif not m['asked']: t['T16'] = SKIP("nobody has asked this kind's own drawing for any of the 26")
    else:
        blue = [k for k in m['asked'] if boxes[k]['final'] == 'calibrate']; bad = []
        if any(m['asked'][k][0] == 'bench' and 'nets' in m['asked'][k][2] for k in m['asked']):
            b = bench(m['net']); bad += [x['name'] for x in b if abs(x['push']['strength'] - 1) > 1e-2 or abs(x['pace'] - 1) > 1e-3]
        if any('stack' in m['asked'][k][2] for k in m['asked']):
            q = stack.check([s.value for s in m['settings'] if s.id.startswith('share')], next(s.value for s in m['settings'] if s.id == 'pair')); bad += ['stack'] if q['off_by_hand'] > 0.05 else []
        bad += [k for k, w in m['asked'].items() if not w[2]]; borrowed = sum(o['final'] == 'calibrate' and o['whose'] == 'borrowed' for k, o in boxes.items() if k in L.BY)
        t['T16'] = SKIP('its own drawing was asked for %s, and the meter for that is open here' % ' and '.join(L.BY[k]['name'] for k in m['asked'])) if not bad and not blue and not borrowed else OK(not bad, "asked of its own drawing: %d of the 26 (%s). %s" % (len(blue), ', '.join('%d %s' % (sum(m['asked'][k][0] == w for k in blue), n) for w, n in (('bench', 'on the bench, run again now'), ('paper', 'worked out on paper'), ('print', 'in print')) if any(m['asked'][k][0] == w for k in blue)), "For %d more known physics' law answered" % borrowed if borrowed else 'None was answered by a borrowed law') if not bad else 'look at ' + ', '.join(bad))
    # T17: the dark part
    if real: t['T17'] = SKIP('asked of vacuums only')
    else:
        d = m['dark']; w = max(sky().get(d['form'], [0.0]))
        if d['how'] == 'fails' or d['form'] == 'throw' or w > 25: t['T17'] = ('fail', d['why'])
        elif d['how'] == 'open' or d['form'] == 'none': t['T17'] = SKIP('open. ' + d['why'])
        elif d['how'] == 'put in': t['T17'] = HAND('it fits, because the level is put in. ' + d['why'])
        else: t['T17'] = OK(True, 'it fits as well as a steady level. The number is still measured, as a value at the start. ' + d['why'])
    # T18: is the size it was drawn with a place where it stays?
    r = Ar.of(m); ok, note = Ar.check(m); t['T18'] = (r[0], r[1] + (' Worked out: %s.' % note if note else '')) if r and ok else ('fail', 'it is said to rest, and the sum says no: ' + note if r else 'no answer written down')
    # a tie with a name is a result, hit or miss, so it never fails T4, T5 or T12. A tie without one does
    return t
