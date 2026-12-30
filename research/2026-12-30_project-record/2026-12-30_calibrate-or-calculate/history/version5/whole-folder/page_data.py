"""Turns the sweep into what the page shows, with every value written out for people."""
import csv, datetime, os
from math import log10, floor
from zoneinfo import ZoneInfo
from engine import software as S
import thelist as L, regime as Re
def pacific(t):
    """2026-12-30 14:12 UTC, said in Pacific time"""
    d = datetime.datetime.strptime(t.replace(' UTC', ''), '%Y-%m-%d %H:%M').replace(tzinfo=datetime.timezone.utc).astimezone(ZoneInfo('America/Los_Angeles'))
    return '%s %d, %d, %d:%02d %s Pacific' % (d.strftime('%B'), d.day, d.year, d.hour % 12 or 12, d.minute, 'am' if d.hour < 12 else 'pm')
SUP = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
def num(v, n=4):
    if v is None: return ''
    v = float(v)
    if v == 0: return '0'
    e = floor(log10(abs(v)))
    if -4 <= e < 6:
        s = f'{v:,.{max(0, n - 1 - e)}f}'; return s.rstrip('0').rstrip('.') if '.' in s else s
    m = f'{v / 10.0**e:.{n - 1}f}'.rstrip('0').rstrip('.'); return (m + ' × ' if m not in ('1', '-1') else m[:-1]) + '10' + str(e).translate(SUP)
PRE = [(1e12, 'T'), (1e9, 'G'), (1e6, 'M'), (1e3, 'k'), (1, ''), (1e-3, 'm'), (1e-6, 'µ'), (1e-9, 'n'), (1e-12, 'p'), (1e-15, 'f')]
UNIT = {'J/m3': 'J/m³', 'm3/(kg s2)': 'm³/(kg s²)', '1/m2': 'per m²', '1/s': 'per second', 'm2': 'm²', 'ohm': 'Ω', 'degrees': '°', 'kg/m3': 'kg/m³', '1/m3': 'per m³', 'ohm m': 'Ω m', 'V2/K2': 'V²/K²'}
def show(v, unit='', n=5):
    if v is None: return ''
    if unit == 'GeV':
        v = v*1e9
        for f, p in PRE:
            if abs(v) >= f*0.9999: return num(v/f, n) + ' ' + p + 'eV'
        return num(v, n) + ' eV'
    if unit == 'rad': return num(v*180/3.141592653589793, 4) + '°'
    if unit in ('F', 'H', 'F/m', 'H/m', 's') and 1e-15 <= abs(v) < 1e3:
        for f, p in PRE:
            if abs(v) >= f*0.9999: return num(v/f, n) + ' ' + p + unit
    if unit == 'm' and 1e3 <= abs(v) < 1e7: return num(v/1e3, n) + ' km'
    return (num(v, n) + ('' if unit == 'degrees' else ' ') + UNIT.get(unit, unit)).strip()
LINES = {1: 'Lossless', 2: 'Matched, 377 ohm', 3: 'No preferred frame, one top speed', 4: 'Whole charge', 5: 'Two turns, never two alike', 6: 'Reads only differences', 7: 'Weight and motion', 8: 'Hydrogen and the magnet',
         9: 'Gravity', 10: 'Links', 11: 'The weak force', 12: 'Color', 13: 'Three families, and neutrinos', 14: 'Three directions', 15: 'The extra pull in galaxies', 16: 'More matter than antimatter'}
EVERYWHERE = (15, 16)                                                                              # open on every kind, on known physics itself, too
SHORT = {'smooth': 'Smooth', 'links_on': 'Links laid on space', 'rows': 'Neat rows', 'ours': 'Our voxels', 'readings': 'Only readings', 'flashes': 'Flashes', 'links': 'Links, nothing under', 'strings': 'Strings',
         'waterlike': 'Like water molecules', 'swinging': "Light as swinging", 'uneven': 'Uneven foam, still', 'stretch': 'Parts that stretch',
         't1': 'Leaning', 't2': 'Pumped', 't3': 'Powered', 't4': 'Negative', 't5': 'Nonlinear', 't6': 'Hyperbolic', 't7': 'Handed', 't8': 'Long links', 't9': 'Graded', 't10': 'Squeeze-free', 't11': 'With depth', 't11b': 'Four ports', 't12': 'Rule-bound', 't13': 'Never repeating'}
# the 26 said shortly as readings of a meter, for the rows of the table. The full words stand in engine/readings.py
READ = {'alpha': "a Hall bar's step over space's ohms", 'dark': 'how fast empty space alone grows', 'me': "an electron's weight", 'bias': "a muon's life", 'weak': "the W's weight over the Z's", 'higgs': "the Higgs' weight", 'color': "a proton's weight",
        'mu': "a muon's weight", 'tau': "a tau's weight", 'up': "a neutral pion's weight", 'down': 'neutral kaon less charged kaon', 'strange': "a charged kaon's weight", 'charm': "the J/psi's weight", 'bottom': "the Upsilon's weight", 'top': "the top quark's weight",
        'nu1': "where a tritium curve ends", 'nu2': "neutrinos' long swap distance", 'nu3': "neutrinos' short swap distance", 'q12': 'how often a kaon turns to a pion', 'q23': 'how often a B turns to charm', 'q13': 'how often a B turns to no charm', 'qd': 'a B against its mirror twin',
        'n12': "sun's neutrinos left unswapped", 'n23': 'most muon neutrinos that swap', 'n13': 'most reactor neutrinos that swap', 'nd': 'neutrinos against mirror twins'}
def m_si(m, i): return next((s.si for s in m['settings'] if s.id == i), None)
SI = {'c': "light's speed", 'h': "Planck's constant", 'e': "the electron's charge", 'G': "gravity's strength", 'x_strong': "color's angle"}
ALPHA = lambda v: '1/' + num(1/v, 9)
WORD = {'c': 'calibrated', 'k': 'calculated', 't': 'tied to others', 'f': 'follows', 'n': 'not worked out', 'x': 'no place for it'}
def tally(kinds, i, extra=''):
    """how the kinds that are left treat one number, in words"""
    ks = [k for k in kinds if k['group'] == 'kept']; c = {v: sum(k['boxes'][i]['f'] == v for k in ks) for v in 'cktfnx'}; n = [v for v in 'cktfnx' if c[v]]
    return ', '.join('%s%s on %d%s' % (WORD[v], extra if v == 'f' else '', c[v], ' of the %d kinds' % len(ks) if j == 0 else '') for j, v in enumerate(n))
def split(out):
    """the boxes of the kinds that are left, by verdict and by whose law answered"""
    ids = [n['id'] for n in out['numbers']]; b = [k['boxes'][i] for k in out['kinds'] if k['group'] == 'kept' for i in ids]; w = lambda x: sum(o['f'] == 'c' and o.get('w') == x for o in b); f = lambda x: sum(o['f'] == x for o in b)
    return dict(all=len(b), known=w('k'), borrowed=w('b'), own=w('o'), open=f('n'), none=f('x'), calculated=f('k'), tied=f('t'), follows=f('f'), pick=sum(o['f'] == 'c' and bool(o.get('p')) for o in b), by_ids=sum(o['f'] == 'c' and o.get('w') == 'o' and (o.get('how') or [''])[0] == 'bench' for o in b))
def laws(out):
    ks = [k for k in out['kinds'] if k['group'] == 'kept']
    return {l: {f: sum(k['switch']['laws'][l][f] for k in ks) for f in ('calibrate', 'calculate', 'not shown', 'no place')} for l in ('known', 'own', 'circuits')}
def news(k, even=False): return sum(o['cls'] == 'new' for o in k['own']) + sum(o['cls'] == 'new' and not (even and o.get('deep')) for o in k['own_hand'])
def rungs(out):
    """what holds and what doesn't on each kind: the 16 lines, nature's seven exact ratios, place to place, the dark part and whether it rests"""
    r = {}
    for k in out['kinds']:
        if k['group'] == 'real': continue
        st = {'in': 'runs', 'itself': 'runs', 'hand': 'hand', 'open': 'open', 'fails': 'fails'}; c = dict(runs=0, hand=0, open=0, fails=0)
        for v in k['marks'].values(): c[st[v]] += 1
        for x in out['exact']:
            if x['id'] != 'x_strong': c[{'k': 'runs', 'c': 'hand', 'n': 'open', 'x': 'fails'}[k['boxes'][x['id']]['f']]] += 1
        for t in ('T15', 'T17', 'T18'): c[{'pass': 'runs', 'hand': 'hand', 'not run': 'open', 'fail': 'fails'}[k['tests'][t][0]]] += 1
        ev = sum(k['marks'][str(i)] == 'open' for i in EVERYWHERE); r[k['id']] = dict(c, all=sum(c.values()), new=news(k), whole=c['open'] == 0 and c['fails'] == 0, near=c['open'] == ev and c['fails'] == 0, regime=Re.regime(k))      # near: nothing open but what is open on every kind
    return r
def checked(out):
    """the same sweep with the map's marks as the independent check would have them, read kindly and strictly. Nothing, once the map has moved"""
    import otherwise as Ow
    d = Ow.load()
    if not d: return None
    name = {n['id']: n['name'] for n in out['numbers']}; base = d['runs']['map']['boxes']; r = dict(boxes=len(d['rows']))
    for w in ('kindly', 'strictly'):
        x = d['runs'][w]; al = [v for k in x['boxes'].values() for v in k.values()]
        r[w] = dict(changed=x['changed'], fails=len(x['fails']), calibrate=al.count('c'), open=al.count('n'), none=al.count('x'), calculated=al.count('k'), could=[k for k, g in x['regimes'].items() if g['could']], moved=[[k, name[n], base[k][n], v] for k in x['boxes'] for n, v in x['boxes'][k].items() if v != base[k][n]],
                    regimes={k: dict(lines=len(g['lines']), hand=len(g['hand']), here=len(g['here']), left=g['left']) for k, g in x['regimes'].items()})
    return r
def fill(out):
    """what the braces in switches.py stand for, worked out from this build"""
    import switches as Sw
    sp, lw = split(out), laws(out); ks = [k for k in out['kinds'] if k['group'] == 'kept']; sz = [r for k in ks for r in (k['switch']['sizes'] or [])]; moved = [m for r in sz for m in r['moved']]
    quoted = [r for r in sz if abs(r['size']/out['criterion']['quoted_size_m'] - 1) < 1e-6]; d = {x['dims']: x for x in out['directions']}; wd = {1: 'one wave', 2: 'two waves', 3: 'three waves'}; ct = {2: 'In two', 3: 'in three', 4: 'in four'}
    ld = out['ladder']['61']; one = next(k['switch']['one'] for k in ks if k['id'] == 'rows'); st = out['settle']; other = sorted(out['ladder'][x]['hits'] for x in out['ladder'] if x != '61')
    seen = len(Sw.STILL); span = lambda k: '%d to %d' % (min(r[k] for r in sz), max(r[k] for r in sz))
    return dict(own=lw['own']['calibrate'], known=lw['known']['calibrate'], gone=lw['known']['calibrate'] - lw['own']['calibrate'], circ=lw['circuits']['calibrate'], noise='some %d' % min(r['noise'] for r in quoted), twin=out['raw']['twin'], cg=Sw.TOP_SPEEDS, seen=seen, unseen=len(out['numbers']) - seen,
                sizes='No verdict on any of the 26 moves, on neat rows or on our voxels.' if not moved else 'These verdicts move: ' + ', '.join(sorted(set(moved))) + '.', bias=span('bias'), level=span('noise'),
                tied=len(one['tied']), tested={9: 'Nine'}.get(ld['tested'], ld['tested']), worst='%.2g' % ld['worst'], spread='%.2f' % ld['spread'], dice='%.2f' % ld['dice'], bits=round(ld['bits']), luck='%.1f' % ld['luck'], other=' or '.join({0: 'no hit', 1: 'one hit'}.get(x, '%d hits' % x) for x in dict.fromkeys(other)), points=st['strength']['points'], turn=num(st['angle']['joule_full'], 2),
                three=', '.join('%s directions light has %s and the push falls with the power %d of the distance' % (ct[n], wd[d[n]['waves']], round(d[n]['power'])) for n in (2, 3, 4)) + '.')
def words(out, copies):
    """Sentences that are written on the page by hand, and whether this build still bears them out. The page warns about any that it doesn't."""
    import switches as Sw
    ks = out['kinds']; vac = [k for k in ks if k['group'] != 'real']; ids = [n['id'] for n in out['numbers']]; real = [k for k in ks if k['group'] == 'real']; kept = [k for k in ks if k['group'] == 'kept']; by = {k['id']: k for k in ks}
    miss = [k for k in real if any(n['hit'] is False and n['verdict'] != 'calibrate' for n in k['numbers'])]; sp = split(out); rg = rungs(out); ck = checked(out); worse = lambda f: [r['forms'][f]['worse'] for r in out['sky']['sets'].values()]
    law = lambda k: k['switch']['place']['law']; lw = laws(out)
    say = [('Wherever we have a law, the 26 numbers still have to be measured', not any(k['boxes'][i]['f'] in 'kf' for k in vac for i in ids)),
           ('None of the 26 is calculated under any of the three laws', not any(x['calculate'] for x in lw.values())),
           ('Where the law is borrowed, "calibrate" could not have come out otherwise, and it goes away with that law', lw['known']['calibrate'] - lw['own']['calibrate'] == sp['borrowed']),
           ('No set of the 26 gives another one of them', not any(k['combos']['sets_that_give_more'] for k in vac)),
           ('Eight kinds, four that are out, fourteen tricks, ten real materials', [sum(k['group'] == g for k in ks) for g in ('kept', 'out', 'trick', 'real')] == [8, 4, 14, 10]),
           ('All sets were tried on 22 of the 26 vacuums, flashes have a law for one number, strings and two that are out have none', [sum(k['combos']['sets'] == n for k in vac) for n in (2**26, 2, 1)] == [22, 1, 3]),
           ("Flashes have a law for one number only, dark energy's level", [i for i in ids if by['flashes']['boxes'][i]['f'] == 'c'] == ['dark']),
           ('Four of the real materials have a miss, and of argon\'s two pure numbers one holds', [k['id'] for k in miss] == ['mgo', 'copper', 'sodium', 'argon'] and {n['id']: n['hit'] for k in real if k['id'] == 'argon' for n in k['numbers'] if n['verdict'] == 'calculate'} == {'prandtl': False, 'ratio': True}), ('Eleven claims in print', len(out['claims']) == 11), ('Eighteen unit tests', len(out['test_names']) == 18), ('Eleven assumptions', len(Sw.SWITCHES) == 11), ('Eleven assumptions, each says what turning it off can\'t show', all(s.get('cant') for s in Sw.SWITCHES)),
           ('None of the 26 is tied to others on any kind as it is drawn', not any(k['boxes'][i]['f'] == 't' for k in vac for i in ids)),
           ('With one sort of part for all, ten of the twelve weights are tied and none hits', (len(by['rows']['switch']['one']['tied']), out['ladder']['61']['hits']) == (10, 0)),
           ('A component value never rests in between, and color\'s angle rests at nought', out['settle']['strength']['bends_up'] < 1e-9 and out['settle']['strength']['rests'] == 0 and out['settle']['angle']['rests_at'] == 0),
           ('Neat rows and our voxels are held at their size by hand, rock salt and sodium rest by themselves', [by[i]['tests']['T18'][0] for i in ('rows', 'ours', 'salt', 'sodium')] == ['hand', 'hand', 'pass', 'pass']),
           ('Known physics written out has 78 settings, 52 only rename the copies, 26 are left', (copies['count']['settings'], copies['count']['names'], copies['count']['left']) == (78, 52, 26)),
           ("Our voxels' list of new numbers goes deeper than the others', and only theirs", [k['id'] for k in kept if any(o.get('deep') for o in k['own_hand'])] == ['ours']),
           ('A smaller or larger family of copies would leave 10, 16 or 40', copies['copies'] == [10, 16, 26, 40]),
           ('Of the 26, five are read off next to nothing but a scale, six nearly so, fourteen through a law, and one isn\'t read', [sum(n['through'][0] == w for n in out['numbers']) for w in ('scale', 'nearly', 'law', 'none')] == [5, 6, 14, 1]),
           ('The 26 readings give the 26 numbers back, one for one', out['readings']['rank'] == 26 and not out['readings']['miss']),
           ('Nothing runs everything. On smooth space and on links laid on it nothing fails and only the two lines stay open that are open on every kind, and those two have no new number of their own', not any(rg[k['id']]['whole'] for k in kept) and [k['id'] for k in kept if rg[k['id']]['near']] == ['smooth', 'links_on'] and rg['smooth']['new'] == rg['links_on']['new'] == 0 and all(k['marks'][str(i)] == 'open' for k in kept for i in EVERYWHERE)),
           ('Only neat rows and our voxels have a new number that can be read in their regime, two each, and each of the four has a reading named', {k['id']: len(rg[k['id']]['regime']['here']) for k in kept if rg[k['id']]['regime']['could']} == {'rows': 2, 'ours': 2}),
           ("Our voxels' regime leaves out the weak force, 13 lines stay and nine are by hand; on neat rows 11 stay and two are by hand", [(len(rg[i]['regime']['lines']), len(rg[i]['regime']['hand'])) for i in ('ours', 'rows')] == [(13, 9), (11, 2)] and rg['ours']['regime']['left'] == [11, 15, 16]),
           ('Smooth space and links laid on it have the widest regime and very likely one number of their own in it', all(rg[i]['regime']['left'] == list(EVERYWHERE) and len(rg[i]['regime']['likely']) == 1 for i in ('smooth', 'links_on')) and all(len(rg[k['id']]['regime']['left']) > 2 for k in kept if k['id'] not in ('smooth', 'links_on'))),
           ("With the check's marks on the map, read either way, none of the 26 is calculated, no test of the sweep fails, only neat rows and our voxels could predict, and eleven boxes move, all on links with nothing under them", not ck or all(ck[w]['calculated'] == ck[w]['fails'] == 0 and ck[w]['could'] == ['rows', 'ours'] and [m[0] for m in ck[w]['moved']] == ['links']*11 for w in ('kindly', 'strictly'))),
           ("With them our voxels keep 12 lines and neat rows 10 or 9, and line 1 is what they lose", not ck or ([ck[w]['regimes'][i]['lines'] for i in ('ours', 'rows') for w in ('kindly', 'strictly')] == [12, 12, 10, 9] and all(1 in ck[w]['regimes'][i]['left'] for i in ('ours', 'rows') for w in ('kindly', 'strictly')))),
           ('Turned the way a mass turns them, no pure number moves on any kind that has a law', all(k['switch']['place']['slip'] < 1e-5 for k in vac if law(k))),
           ('On neat rows nobody knows what keeps the settings in step near a mass, and on our voxels it is set by hand', (by['rows']['places']['how'], by['ours']['places']['how']) == ('open', 'hand')),
           ('A coil fits as well as a battery, a transformer a little better, and a push that goes with the pace is out', all(-6 < x < -2 for x in worse('transformer')) and min(worse('resistor')) > 200 and min(worse('square')) > 1000),
           ('Mutual inductance with a horizon or with the age fits worse', min(worse('future') + worse('past') + worse('age')) > 20), ('A single number of the 26 gives something only if it is 1/137, the electron or dark energy', {tuple(x['need']) for x in follow_table(out) if len(x['need']) == 1} == {('alpha',), ('me',), ('dark',)}),
           ('No test of the sweep itself failed', out['tally']['program'] == 0)]
    return [w for w, ok in say if not ok]
def follow_table(out):
    """what follows from which set of inputs, smallest sets first"""
    sm = next(k for k in out['kinds'] if k['id'] == 'smooth')['boxes']; g = {}
    for f in out['follows']: g.setdefault(tuple(sm[f['id']].get('from', [])), []).append(f['id'])
    return [dict(need=list(k), get=v) for k, v in sorted(g.items(), key=lambda x: (len(x[0]), -len(x[1])))]
def data(out, kinds):
    SI.update({n['id']: n['name'] for n in out['numbers']})
    """kinds: the material objects, for the map's reasons and the settings' law values"""
    from engine import vacuum as V
    import switches as Sw
    M = {m['id']: m for m in kinds}; rd = {r['id']: r for r in out['readings']['rows']}
    def reading(r): return 'under 0.45 eV, not read yet' if r['id'] == 'nu1' else 'not settled' if r['value'] is None else show(r['value'], r['unit'], 4 if r['unit'] in ('m', '1/s') or not r['unit'] else 5)
    nums = [dict(id=n['id'], name=n['name'], value=ALPHA(n['value']) if n['id'] == 'alpha' else 'under 0.45 eV' if n['id'] == 'nu1' else show(n['value'], n['unit']), group=n['group'], line=n['line'], needs=n['needs'], why=n['why'], setting=n['setting'], reason=n['reason'],
                 form=n['form'], lock=n['lock'], tr=n['through'], source=n['source'], state=n['state'], at=n['at'], short=READ[n['id']], read=rd[n['id']]['name'], rv=reading(rd[n['id']]), rs=rd[n['id']]['source']) for n in out['numbers']]
    ex = [dict(x, value=num(x['value'])) for x in out['exact']]; sm = next(k for k in out['kinds'] if k['id'] == 'smooth')['boxes']
    fo = [dict(id=f['id'], name=f['name'], value=show(f['value'], f['unit']), lines=f['lines'], source=f['source'], cls=f['cls'], forbid=f['forbid'], good=100*f['good'], off=None if sm[f['id']].get('off') is None else 100*sm[f['id']]['off'], hit=sm[f['id']].get('h')) for f in out['follows']]
    smooth = V.smooth_law({s.id: s.value for s in M['smooth']['settings']}); calc = {}
    for f in out['follows']:
        k = f['id']; calc[k] = show(smooth[k] / V.FOLLOW_SI.get(k[2:], 1.0), f['unit'])
    ks = []; rg = rungs(out)
    for k in out['kinds']:
        d = {a: k[a] for a in ('id', 'name', 'group', 'picture', 'ee', 'drawing', 'lesson', 'energy', 'sources')}; d['short'] = SHORT.get(k['id'], k['name'])
        d['tests'] = {t: v for t, v in k['tests'].items()}
        if k['group'] == 'real':
            g = {n['id']: n for n in k['numbers']}; rows = []
            for n in k['numbers']:
                calcv = n['value'] * (1 + (n['off'] or 0)) if n['off'] is not None else None
                rows.append(dict(name=n['name'], verdict=n['verdict'], frm=[g[x]['name'] for x in (n['from_'][0] if n['from_'] else [])], measured=show(n['value'], n['unit'], 4), calculated=show(calcv, n['unit'], 4) if n['verdict'] != 'calibrate' else '', hit=n['hit'],
                                 off=None if n['off'] is None or n['verdict'] == 'calibrate' else round(100*n['off'], 2)))
            d['rows'] = rows
        else:
            m = M[k['id']]; d['boxes'] = k['boxes']; d['out_reason'] = k['out_reason']; d['picks'] = k['picks']; d['exact_note'] = k['exact_note']; d['whose'] = k['whose']; d['places'] = k['places']; d['dark'] = k['dark']; d['rung'] = rg[k['id']]
            d['left'] = {l: k['switch']['laws'][l]['calibrate'] for l in ('known', 'own', 'circuits')}
            d['lines'] = {str(i): list(v) for i, v in m['marks'].items()}; d['place'] = k['place']
            d['settings'] = {i: dict(name=s['name'], why=s['why'], reason=s['reason'], value=show(s['value'], s['unit'])) for i, s in k['settings'].items()}
            d['own'] = [dict(id=o['id'], st=o['state'][0], si=SI.get(m_si(m, o['id'])), name=o['name'], value=show(o['value'], o['unit']) or '0', cls=o['cls'], limit=o['limit'], reading=o['reading'], source=o['source'], trim=o.get('trim')) for o in k['own']]
            d['own_hand'] = k['own_hand']; d['news_as'] = m['news_as']; d['sets'] = k['combos']['sets']; d['more'] = k['combos']['sets_that_give_more']; d['independent'] = k['combos'].get('independent')
        ks.append(d)
    by = {k['id']: k for k in ks}
    for k in ks:                                                            # what a trick shares with rows is sent once
        b = 'ours' if k['id'] == 'uneven' else 'rows' if k['id'] == 'stretch' or k['group'] == 'trick' else None
        if not b: continue
        b0 = by[b]; k['base'] = b; k['settings'] = {i: s for i, s in k['settings'].items() if b0['settings'].get(i) != s}; have = [o['name'] for o in b0['own']]
        k['own'] = [o for o in k['own'] if o['name'] not in have]; k['lines'] = {i: v for i, v in k['lines'].items() if b0['lines'].get(i) != v}; k['boxes'] = {i: x for i, x in k['boxes'].items() if b0['boxes'].get(i) != x}
        for f in ('picks', 'places', 'dark'):
            if k[f] == b0[f]: k[f] = None
        k['tests'] = {t: v for t, v in k['tests'].items() if tuple(b0['tests'].get(t)) != tuple(v)}; k['place'] = None
    ave = [[c.format(me=tally(out['kinds'], 'me'), alpha=tally(out['kinds'], 'alpha'), g=tally(out['kinds'], 'f_magnet', ' from 1/137')) for c in r] for r in out['ave_core']]
    vac = [k for k in out['kinds'] if k['group'] != 'real']; ids = [n['id'] for n in out['numbers']]
    figs = dict(smooth=sum(k['f'] == 'c' for i, k in next(k for k in out['kinds'] if k['id'] == 'smooth')['boxes'].items() if i in ids), calculated=sum(k['boxes'][i]['f'] == 'k' for k in vac for i in ids),
                sets=max(k['combos']['sets'] for k in vac), tried=sum(k['combos']['sets'] == 2**len(ids) for k in vac), vacuums=len(vac), more=max(k['combos']['sets_that_give_more'] for k in vac), follow=len(out['follows']), split=split(out), laws=laws(out))
    br = fill(out); sw = [dict(id=s['id'], name=s['name'], baked=s['baked'], off=s['off'], finds=s['finds'].format(**br), watched=s['watched'].format(**br), challenge=s['challenge'], worth=s['worth'], cant=s['cant']) for s in Sw.SWITCHES]; settle = [[x.format(**br) for x in r] for r in Sw.SETTLE]
    sets = out['sky']['sets']; span = lambda v: [round(min(v), 1), round(max(v), 1)]
    forms = []
    for i, el, does, dials, pays in Sw.FORMS:
        v = [0.0] if i == 'coil' else [r['lumps']['with galaxies']['worse'] for r in sets.values()] if i == 'lumps' else [r['forms'][i]['worse'] for r in sets.values()]
        x = dict(id=i, name=el, does=does, dials=dials, pays=pays, worse=span(v))
        if i == 'coil_leaky': x['also'] = span([r['forms']['coil_leaky_clumps']['worse'] for r in sets.values()]); x['matter'] = span([r['forms'][i]['more_matter'] for r in sets.values()])
        if i == 'transformer': x['dial'] = [[r['forms'][i]['dials'][0], r['forms'][i]['err'][0]] for r in sets.values()]
        forms.append(x)
    cg = out['circuits']; circ = dict(version=cg['version'], reads=cg['reads'], part=cg['part'], none=cg['none'], slots=cg['slots'], outs=[dict(name=o['name'], calc=show(o['calc'], o['unit']), value=show(o['value'], o['unit']) if o['value'] else '', verdict=o['verdict'], hit=o['hit'], off=None if o['off'] is None else 100*o['off'], n=len(o['frm'])) for o in cg['outs']])
    log = [r for r in csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'builds', 'log.tsv'), encoding='utf-8'), delimiter='\t')] if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'builds', 'log.tsv')) else []
    log = [[pacific(r[0]), r[1], r[4] if len(r) > 4 else '', r[2].replace(' marks', '').replace(' moved', ''), r[3].split()[0]] for r in log][-7:] + [[pacific(out['built']), out['fingerprint'], out['why'], out['moved'], str(len(out['fails']))]]
    sz = {k['id']: k['switch']['sizes'] for k in out['kinds'] if k['group'] == 'kept' and k['switch']['sizes']}
    return dict(checked=checked(out), fingerprint=out['fingerprint'], built=pacific(out['built']), written=pacific(out['criterion']['written']), figs=figs, stale=words(out, out['raw']), raw=out['raw'], log=log[::-1], criterion=out['criterion'], previous=out['previous'], changed=out['changed'][:60], fails=len(out['fails']), against=out['against'], tally=out['tally'], numbers=nums, exact=ex, follows=fo, calc=calc,
                table=follow_table(out), switches=sw, settle=settle, settles={k: list(v) for k, v in L.SETTLES.items()}, rest={k: v for k, v in out['settle'].items() if k in ('trough', 'metal', 'size')}, ladder=[dict(id=r['id'], n=r['count'], ratio=round(r['ratio'], 2), hit=r['hit'], used=r['used']) for r in out['ladder']['61']['rows']], through={w: sum(n['through'][0] == w for n in out['numbers']) for w in ('scale', 'nearly', 'law', 'none')}, grid=Sw.GRID, still=[list(r) for r in Sw.STILL], forms=forms, sky=[[k, v['count']] for k, v in sets.items()], matter=Sw.MATTER, circuits=circ, sizes=sz,
                units=[dict(id=u['id'], name=u['name'], value=show(u['value'], u['unit'], 9), why=u['why']) for u in out['units']], lines=LINES, claims=out['claims'], ave_core=ave, test_names=out['test_names'], kinds=ks)
