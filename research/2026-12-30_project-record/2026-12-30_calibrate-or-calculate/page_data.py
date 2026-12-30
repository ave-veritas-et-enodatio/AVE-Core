"""Turns the sweep into what the page shows, with every value written out for people."""
import csv, datetime, os
from math import log10, floor
from zoneinfo import ZoneInfo
from engine import software as S
import thelist as L, regime as Re, answer as An, flow as Fl, typed as Ty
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
SAYS = {'ohms': "space's 377 ohm", 'light_weight': "light's weight", 'light_not_turned': "how far light's two hands run apart", 'turn_light_clock': "a light clock that's turned", 'electrons_ahead': 'electrons that would outrun light', 'light_ahead': 'light that would outrun electrons',
        'atoms_neutral': "a proton's and an electron's charge together", 'dark_level': "the level that space's growth shows", 'electron_weight': "an electron's weight", 'gravity_pace': "gravity's waves against light", 'fall_alike': 'titanium against platinum, falling', 'muon_life': "a muon's life",
        'z_weight': "the Z's weight", 'w_weight': "the W's weight", 'ripple_weight': "the weight of the Higgs' ripple", 'proton_weight': "a proton's weight", 'bursts_low': 'bursts of particles at lower energy', 'bursts_high': 'bursts of particles at higher energy', 'neutron_lopsided': "how lopsided a neutron's charge sits",
        'muon_electron': "a muon's weight in electrons", 'tau_electron': "a tau's weight in electrons", 'swap_long': "the neutrinos' long swap", 'swap_short': "the neutrinos' short swap"}
USED = [r for r in SAYS]                                                                               # the readings that the 26 and the exact ratios are asked at
assert set(USED) == {r for k, v in L.METER.items() if k[:2] != 'f_' for g in v for r in (g if isinstance(g, tuple) else (g,))}
EVERYWHERE = (15, 16)                                                                              # open on every kind, on known physics itself, too
SHORT = {'smooth': 'Smooth', 'links_on': 'Links laid on space', 'rows': 'Neat rows', 'ours': 'Our voxels', 'readings': 'Only readings', 'flashes': 'Flashes', 'links': 'Links, nothing under', 'strings': 'Strings',
         'waterlike': 'Like water molecules', 'swinging': "Light as swinging", 'uneven': 'Uneven foam, still', 'stretch': 'Parts that stretch',
         't1': 'Leaning', 't2': 'Pumped', 't3': 'Powered', 't4': 'Negative', 't5': 'Nonlinear', 't6': 'Hyperbolic', 't7': 'Handed', 't8': 'Long links', 't9': 'Graded', 't10': 'Squeeze-free', 't11': 'With depth', 't11b': 'Four ports', 't12': 'Rule-bound', 't13': 'Never repeating'}
# the 26 said shortly as readings of a meter, for the rows of the table. The full words stand in engine/readings.py
READ = {'alpha': "a Hall bar's step over space's ohms", 'dark': 'how fast empty space alone grows', 'me': "an electron's weight", 'bias': "a muon's life", 'weak': "the W's weight over the Z's", 'higgs': "the Higgs' weight", 'color': "a proton's weight, or bursts of particles",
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
    return dict(all=len(b), known=w('k'), borrowed=w('b'), own=w('o'), open=f('n'), none=f('x'), calculated=f('k'), tied=f('t'), follows=f('f'), pick=sum(o['f'] == 'c' and bool(o.get('p')) for o in b), would=sum(o['f'] == 'n' and o.get('if') == 'calibrate' for o in b), again=sum(o['f'] == 'n' and o.get('if') == 'calibrate' and not o.get('how') for o in b), picked=sum(o['f'] == 'n' and o.get('if') == 'pick' for o in b), empty=sum(o['f'] == 'n' and not o.get('if') for o in b),
                leaning=sum(k['boxes'][n['id']]['f'] == 'c' and not n['own_meter'] for k in out['kinds'] if k['group'] == 'kept' for n in out['numbers']), by_ids=sum(o['f'] == 'c' and o.get('w') == 'o' and (o.get('how') or [''])[0] == 'bench' for o in b))
def laws(out):
    ks = [k for k in out['kinds'] if k['group'] == 'kept']
    return {l: {f: sum(k['switch']['laws'][l][f] for k in ks) for f in ('calibrate', 'calculate', 'not shown', 'no place')} for l in ('known', 'own', 'circuits')}
def news(k, even=False): return sum(o['cls'] == 'new' for o in k['own']) + sum(o['cls'] == 'new' and not (even and o.get('deep')) for o in k['own_hand'])
def rungs(out):
    """where each kind stands: how many of the spec's readings are met there, and the sweep's own four tests of nature"""
    r = {}
    for k in out['kinds']:
        if k['group'] == 'real': continue
        g = Re.regime(k); r[k['id']] = dict(new=news(k), regime=g, near=g['out'] == list(EVERYWHERE) and not (g['part'] or g['bad']))      # near: nothing open but what is open on every kind
    return r
def fill(out):
    """what the braces in switches.py stand for, worked out from this build"""
    import switches as Sw
    sp, lw = split(out), laws(out); ks = [k for k in out['kinds'] if k['group'] == 'kept']; sz = [r for k in ks for r in (k['switch']['sizes'] or [])]; moved = [m for r in sz for m in r['moved']]
    quoted = [r for r in sz if abs(r['size']/out['criterion']['quoted_size_m'] - 1) < 1e-6]; d = {x['dims']: x for x in out['directions']}; wd = {1: 'one wave', 2: 'two waves', 3: 'three waves'}; ct = {2: 'In two', 3: 'in three', 4: 'in four'}
    ld = out['ladder']['61']; st = out['settle']; other = sorted(out['ladder'][x]['hits'] for x in out['ladder'] if x != '61')
    seen = len(Sw.STILL); span = lambda k: '%d to %d' % (min(r[k] for r in sz), max(r[k] for r in sz))
    return dict(borrowed=sp['borrowed'], others=sp['borrowed'] + sp['own'], again=sp['again'], open=sp['open'], own=lw['own']['calibrate'], known=lw['known']['calibrate'], gone=lw['known']['calibrate'] - lw['own']['calibrate'], circ=lw['circuits']['calibrate'], noise='some %d' % min(r['noise'] for r in quoted), twin=out['raw']['twin'], cg=Sw.TOP_SPEEDS, seen=seen, unseen=len(out['numbers']) - seen,
                sizes='No verdict on any of the 26 moves, on neat rows or on our voxels.' if not moved else 'These verdicts move: ' + ', '.join(sorted(set(moved))) + '.', bias=span('bias'), level=span('noise'),
                tied=sum(not r['used'] for r in ld['rows']), tested={9: 'Nine'}.get(ld['tested'], ld['tested']), worst='%.2g' % ld['worst'], spread='%.2f' % ld['spread'], dice='%.2f' % ld['dice'], bits=round(ld['bits']), luck='%.1f' % ld['luck'], other=' or '.join({0: 'no hit', 1: 'one hit'}.get(x, '%d hits' % x) for x in dict.fromkeys(other)), points=st['strength']['points'], turn=num(st['angle']['joule_full'], 2),
                three=', '.join('%s directions light has %s and the push falls with the power %d of the distance' % (ct[n], wd[d[n]['waves']], round(d[n]['power'])) for n in (2, 3, 4)) + '.')
def flows(out):
    """what stands and what runs, for the page: the comparison, the waves, the three levels and each kind that's left"""
    q = out['flow']; kept = [k for k in out['kinds'] if k['group'] == 'kept']; one = lambda p: 'r' if Fl.runs(p) else 's'
    def cell(k, f):
        o = Fl.OF[k['id']]; w = 'has' if f in o['has'] else 'law' if f in o['law'] else 'open'
        if w != 'has': return [w[0], o[w][f]]
        ps = o['has'][f]; m = ''.join(sorted({one(p) for p, _, _ in ps})); return [{'rs': 'e'}.get(m, m), '. '.join('%s: %s' % ({'s': 'Stands', 'r': 'Runs'}[one(p)], note) for p, _, note in ps)]
    nets = [x for n in out['bench'].values() for x in n]
    return dict(fields=[dict(id=f, name=v['name'], seen=v['seen'], stands=[Fl.PICTURES[p]['name'] for p in Fl.fits(f) if not Fl.runs(p)], runs=[Fl.PICTURES[p]['name'] for p in Fl.fits(f) if Fl.runs(p)], still=q['no_travel'][f]) for f, v in Fl.FIELDS.items()],
                pictures=[dict(id=p, m=one(p), struck=q['struck'][p], **{a: v[a] for a in ('name', 'more', 'level', 'keeps', 'steps', 'seen', 'source', 'parts')}) for p, v in Fl.PICTURES.items()], tests=Fl.TESTS,
                waves=[dict(v, id=w, counted=('%d for both' % q['counts'][w] if q['counts']['jelly']['waves'] == q['counts'][w] else q['counts'][w]) if w == 'light' else q['counts'].get(w) if w in Fl.WAYS and w != 'ripple' else None) for w, v in Fl.WAVES.items()], levels=q['levels'], kinds=[dict(id=k['id'], cells=[cell(k, f) for f in Fl.FIELDS], travel=list(Fl.OF[k['id']]['travel'])) for k in kept],
                bench=[dict(name=x['name'], walls=x['still']['charge']['walls'], seams=x['still']['ring']['seams'], wave=x['still']['wave'][0], power=x['ringfield']['power'], weber=x['weber'], heavy=x['heavy']['waves']) for x in nets], pushes=q['pushes'], numbers=q['numbers'], slow=q['counts']['slow'][0],
                dark={w: [min(r[w] for r in q['dark'].values()), max(r[w] for r in q['dark'].values())] for w in ('steady', 'steady_err', 'today', 'today_err')} | dict(below=[f(r['below'] for r in q['dark'].values() if r['below'] is not None) for f in (min, max)]))
def words(out, copies):
    """Sentences that are written on the page by hand, and whether this build still bears them out. The page warns about any that it doesn't."""
    import switches as Sw
    ks = out['kinds']; vac = [k for k in ks if k['group'] != 'real']; ids = [n['id'] for n in out['numbers']]; real = [k for k in ks if k['group'] == 'real']; kept = [k for k in ks if k['group'] == 'kept']; by = {k['id']: k for k in ks}
    miss = [k for k in real if any(n['hit'] is False and n['verdict'] != 'calibrate' for n in k['numbers'])]; sp = split(out); rg = rungs(out); worse = lambda f: [r['forms'][f]['worse'] for r in out['sky']['sets'].values()]
    law = lambda k: k['switch']['place']['law']; lw = laws(out)
    say = [('Wherever we have a law, the 26 numbers still have to be measured', not any(k['boxes'][i]['f'] in 'kf' for k in vac for i in ids)),
           ('None of the 26 is calculated under any of the three laws', not any(x['calculate'] for x in lw.values())),
           ('Where the law is borrowed, "calibrate" could not have come out otherwise, and it goes away with that law', lw['known']['calibrate'] - lw['own']['calibrate'] == sp['borrowed']),
           ('No set of the 26 gives another one of them', not any(k['combos']['sets_that_give_more'] for k in vac)),
           ('Eight kinds, four that are out, fourteen tricks, ten real materials', [sum(k['group'] == g for k in ks) for g in ('kept', 'out', 'trick', 'real')] == [8, 4, 14, 10]),
           ('All sets were tried on 22 of the 26 vacuums, flashes have a law for one number, strings and two that are out have none', [sum(k['combos']['sets'] == n for k in vac) for n in (2**26, 2, 1)] == [22, 1, 3]),
           ("Flashes have a law for one number only, dark energy's level", [i for i in ids if by['flashes']['boxes'][i].get('if')] == ['dark']),
           ('Four of the real materials have a miss, and of argon\'s two pure numbers one holds', [k['id'] for k in miss] == ['mgo', 'copper', 'sodium', 'argon'] and {n['id']: n['hit'] for k in real if k['id'] == 'argon' for n in k['numbers'] if n['verdict'] == 'calculate'} == {'prandtl': False, 'ratio': True}), ('Eleven claims in print', len(out['claims']) == 11), ('Twenty-one unit tests, sixteen of the sweep and five of nature', (len(out['test_names']), len(set(out['test_names']) & {'T14', 'T15', 'T17', 'T18', 'T19'})) == (21, 5)), ('Eleven assumptions', len(Sw.SWITCHES) == 11), ('Eleven assumptions, each says what turning it off can\'t show', all(s.get('cant') for s in Sw.SWITCHES)),
           ('None of the 26 is tied to others on any kind as it is drawn', not any(k['boxes'][i]['f'] == 't' for k in vac for i in ids)),
           ('With one sort of part for all, ten of the twelve weights are tied and none hits', (sum(not r['used'] for r in out['ladder']['61']['rows']), out['ladder']['61']['hits']) == (10, 0) and by['rows']['switch']['one']['tied'] == ['tau', 'up', 'down', 'strange', 'charm', 'bottom']),
           ('One component value alone never rests in between, and color\'s angle rests at nought', out['settle']['strength']['bends_up'] < 1e-9 and out['settle']['strength']['rests'] == 0 and out['settle']['angle']['rests_at'] == 0),
           ('Neat rows and our voxels are held at their size by hand, rock salt and sodium rest by themselves', [by[i]['tests']['T18'][0] for i in ('rows', 'ours', 'salt', 'sodium')] == ['hand', 'hand', 'pass', 'pass']),
           ('Known physics written out has 78 settings, 52 only rename the copies, 26 are left', (copies['count']['settings'], copies['count']['names'], copies['count']['left']) == (78, 52, 26)),
           ("Our voxels' list of new numbers goes deeper than the others', and only theirs", [k['id'] for k in kept if any(o.get('deep') for o in k['own_hand'])] == ['ours']),
           ('A smaller or larger family of copies would leave 10, 16 or 40', copies['copies'] == [10, 16, 26, 40]),
           ('Of the 26, five are read off next to nothing but a scale, six nearly so, fourteen through a law, and one isn\'t read', [sum(n['through'][0] == w for n in out['numbers']) for w in ('scale', 'nearly', 'law', 'none')] == [5, 6, 14, 1]),
           ('The 26 readings give the 26 numbers back, one for one', out['readings']['rank'] == 26 and not out['readings']['miss']),
           ('Nothing meets all 70 readings. On smooth space and on links laid on it only the two stay open that are open on every kind, and those two have no new number of their own', [k['id'] for k in kept if rg[k['id']]['near']] == ['smooth', 'links_on'] and rg['smooth']['new'] == rg['links_on']['new'] == 0 and all(set(EVERYWHERE) <= set(rg[k['id']]['regime']['out']) for k in kept) and len(out['spec']) == 70),
           ('Only neat rows and our voxels have a new number that can be read in their regime, two each, and each of the four has a reading named', {k['id']: len(rg[k['id']]['regime']['here']) for k in kept if rg[k['id']]['regime']['could']} == {'rows': 2, 'ours': 2}),
           ('Smooth space and links laid on it very likely have one number of their own that gravity at short distance would read, and no other kind has', [k['id'] for k in kept if rg[k['id']]['regime']['likely']] == ['smooth', 'links_on']),
           ("On our voxels only one reading misses, how often the Higgs' ripple is made, and the bias, the weak force and the Higgs say calibrate", rg['ours']['regime']['missed'] == ['ripple_rate'] and all(by['ours']['boxes'][i]['f'] == 'c' for i in ('bias', 'weak', 'higgs'))),
           ('Eleven of the 26 have a reading of their own among the 70. Six quarks, the lightest neutrino and the eight numbers of mixing have none', [n['id'] for n in out['numbers'] if not n['own_meter']] == ['up', 'down', 'strange', 'charm', 'bottom', 'top', 'nu1', 'q12', 'q23', 'q13', 'qd', 'n12', 'n23', 'n13', 'nd']),
           ('Turned the way a mass turns them, no pure number moves on any kind that has a law', all(k['switch']['place']['slip'] < 1e-5 for k in vac if law(k))),
           ('On neat rows nobody knows what keeps the settings in step near a mass, and on our voxels it is set by hand', (by['rows']['places']['how'], by['ours']['places']['how']) == ('open', 'hand')),
           ('A coil fits as well as a battery, a transformer a little better, and a push that goes with the pace is out', all(-6 < x < -2 for x in worse('transformer')) and min(worse('resistor')) > 200 and min(worse('square')) > 1000),
           ('Mutual inductance with a horizon or with the age fits worse', min(worse('future') + worse('past') + worse('age')) > 20),
           ('A second coil that remembers fits 6 to 12 better than a steady level, and so does the energy in it. The surveys\' own curve does 8 to 11 better', all(-12 < x < -6 for x in worse('remembers') + worse('remembers_square')) and all(-11 < x < -7.5 for x in worse('two'))),
           ("The textbook's mutual inductance is out if it's there from the oldest light on", min(worse('two_coils')) > 200 and max(worse('two_coils_late')) < 0), ('Nothing says that the two dark parts share energy', all(abs(r['forms']['shared']['dials'][0]) < 2*r['forms']['shared']['err'][0] for r in out['sky']['sets'].values())),
           ('With one kind of charged matter a strength runs to its strong end, two leave it undecided, and with three it rests in between', [r['says'] for r in out['settle']['loaded']['rows']] == ['to the strong end', 'to the strong end', 'undecided', 'in between']),
           ("In nine of the twelve boxes that were put to a kind's own drawing the free setting is one that we had put in ourselves", (sp['own'], own_put(out)) == (12, 9)),
           ("What's left of those twelve is 1/137 on neat rows and on our voxels, and color on neat rows", rest_put(out) == [('rows', 'alpha'), ('rows', 'color'), ('ours', 'alpha')]),
           ("The numbers with a reading of their own and those without weigh alike among the boxes to calibrate", sp['leaning'] == 37),
           ('No kind fails on dark matter: it is put in by hand on smooth space, on links laid on it and on our voxels, and open elsewhere', {k['id']: k['tests']['T19'][0] for k in kept} == {i: 'hand' if i in ('smooth', 'links_on', 'ours') else 'not run' for i in by if by[i]['group'] == 'kept'}),
           ("On neat rows all the open boxes but one wait for the weak force, and that one for gravity. On our voxels they wait for the weak force and for a proton", [[x[0], x[1]] for x in An.waits(by['rows'], out)] == [[11, 15], [9, 1]] and sorted(x[0] for x in An.waits(by['ours'], out)) == [11, 12]),
           ("The digits by hand on our voxels are the map's own count", sum(d for _, _, d, _ in An.TRIMS['ours']) == 196), ('A single number of the 26 gives something only if it is 1/137, the electron or dark energy', {tuple(x['need']) for x in follow_table(out) if len(x['need']) == 1} == {('alpha',), ('me',), ('dark',)}),
           ('74 boxes of 208 are to calibrate, 133 are open and one has no place. 52 are known physics itself, 10 have its law borrowed, 12 were asked of the drawing', [sp[x] for x in ('all', 'open', 'none', 'known', 'borrowed', 'own')] == [208, 133, 1, 52, 10, 12]),
           ("On our voxels known physics' law answered for nine of the eleven, the drawing for two, and for the electron we had put the setting in", (An.lists(out)['ours']['who']['borrowed'], An.lists(out)['ours']['who']['own'], An.lists(out)['ours']['who']['put']) == (9, ['1/137', "the electron's weight"], ["the electron's weight"])),
           ('Six of the eight kinds have a law for all 26, each number with a setting of its own', [k['id'] for k in kept if k['combos']['sets'] == 2**26] == ['smooth', 'links_on', 'rows', 'ours', 'readings', 'links']),
           ('A level that is switched on late does four better than a steady one', all(-4.4 < x < -4.0 for x in worse('switched'))),
           ("The second coil's level was above today's only after redshift 1.4, and near half of it at 2.5", all(1.1 < r['forms']['remembers']['above_from'] < 1.45 and 0.4 < r['forms']['remembers']['at_2_5'] < 0.6 for r in out['sky']['sets'].values())),
           ("The transformer's level was under nought before redshift 14", all(13 < r['forms']['transformer']['under_from'] < 15 for r in out['sky']['sets'].values())),
           ('Twenty pictures and nine still fields, and each fits where it was written down beforehand', (len(Fl.PICTURES), len(Fl.FIELDS), Fl.slips()) == (20, 9, [])),
           ("A plain stream fits a mass's pull and nothing else. A whirl for each charge, and energy that goes round inside a wave, fit nothing", out['flow']['plain'] == {'stream': ['pull'], 'whirls': [], 'belt': []}),
           ("A stream draws a charge's lines and fails only on how like sources push", out['flow']['struck']['stream']['charge'] == ['like']),
           ('For each of the nine fields there is a picture in which no part travels', all(out['flow']['no_travel'].values())),
           ('Two fields run whichever of a charge and a magnet does, the drag and the growth of space, if the law works the same backward. An electron\'s turning goes the other way round in the film. Of a charge and a magnet one of the two runs', (sorted(out['flow']['must']['sure']), out['flow']['must']['turning'], [list(x) for x in out['flow']['must']['one_of']]) == (['drag', 'growth'], ['spin'], [['charge', 'magnet']])),
           ('A liquid has one wave, a crystal three, light two, the W and the Z three, gravity two', [out['flow']['counts'][w] for w in ('liquid', 'crystal', 'light', 'heavy', 'gravity')] == [1, 3, 2, 3, 2]),
           ('With one charge for both fields one of them stands and one runs, in every film that obeys the law. With two charges both may stand', ([(f['held'], f['magnet']) for f in out['flow']['films']['one']], sorted((f['held'] == 1) + (f['magnet'] == 1) for f in out['flow']['films']['two'])) == ([(1, -1), (-1, 1)], [0, 1, 1, 2])),
           ('With a mirror beside the film both fields go alike', sorted((f['held'], f['magnet']) for f in out['flow']['films']['mirror']) == [(-1, -1), (1, 1)]),
           ("A net of capacitors and gyrators has light's two beats and holds both fields as strains, and run backward its gyrators have to be turned round, too", max(abs(x - 1) for x in out['flow']['counter']['beats']) < 1e-9 and out['flow']['counter']['left'] > 1 and out['flow']['counter']['turned'] < 1e-9),
           ('Two drains pull together if each keeps the push of what it swallows, and push apart a third as hard by pressure alone', abs(out['flow']['drains']['keeps'] + 1) < 1e-6 and abs(out['flow']['drains']['lets_go'] - 1/3) < 1e-3),
           ('No part has to travel for the drag or for the growth of space', all(out['flow']['no_travel'][f] for f in ('drag', 'growth'))),
           ("The field of the Earth's drag holds 3.3e19 J outside the Earth, and some 1.4e20 J with the inside", abs(out['flow']['numbers']['drag_outside']/3.3e19 - 1) < 0.02 and abs(out['flow']['numbers']['drag_all']/1.4e20 - 1) < 0.02),
           ('Two rings pull together as currents and push apart in a plain stream, whatever is held', max(out['flow']['rings']['current']) < 0 < min(out['flow']['rings']['stream'])),
           ('With hidden twins of light the standing shares of the two fields still add up to one', max(abs(x - 1) for x in out['flow']['films']['hidden']['sums']) < 1e-9),
           ("A jelly that can't be squeezed at all has light's two waves, too", out['flow']['counts']['jelly']['waves'] == 2),
           ('Our voxels have a picture for eight of the nine fields, and in two of them parts travel. Neat rows have four. No kind has all nine, and parts travel on our voxels only', (len(Fl.OF['ours']['has']), sum(any(Fl.PICTURES[p]['parts'] for p, _, _ in ps) for ps in Fl.OF['ours']['has'].values()), len(Fl.OF['rows']['has']), max(len(Fl.OF[k['id']]['has']) for k in kept), [k['id'] for k in kept if Fl.OF[k['id']]['travel'][0] == 'yes']) == (8, 2, 4, 8, ['ours'])),
           ('Every deliberate break behaved, and they were run on this version', breaks()['ok'] == breaks()['all'] and breaks()['version'] == str(out['criterion']['version'])),
           ('No test of the sweep itself failed', out['tally']['program'] == 0)]
    return [w for w, ok in say if not ok]
def _put(k, i):
    """did we put the free setting there ourselves? One for each particle: what a wave keeps at its stages, or what is left of two large amounts"""
    return any(j.startswith(('share_', 'left_')) for j in k['boxes'][i].get('by', []))
def _asked(out): return [(k, n['id']) for k in out['kinds'] if k['group'] == 'kept' for n in out['numbers'] if k['boxes'][n['id']]['f'] == 'c' and k['boxes'][n['id']].get('w') == 'o']
def own_put(out): return sum(_put(k, i) for k, i in _asked(out))
def rest_put(out): return [(k['id'], i) for k, i in _asked(out) if not _put(k, i)]
def breaks():
    """how many deliberate breaks there are, and how many of them behaved the last time all were run"""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'breaks.tsv'); rows = [r for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t')]; head, rows = rows[0], [r for r in rows[1:] if r[0] != 'nothing']; tied = [r for r in rows if r[3]]
    return dict(version=head[-1].split()[-1], all=len(rows), ok=sum(r[4:] == ['yes'] for r in rows), tied=len(tied), caught=sum(r[2] != 'none' and not r[3] for r in rows), reader=sum('check of version 7' in r[0] for r in rows), names=[[r[0], r[2]] for r in rows])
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
    nums = [dict(id=n['id'], name=n['name'], value=ALPHA(n['value']) if n['id'] == 'alpha' else 'under 0.45 eV' if n['id'] == 'nu1' else show(n['value'], n['unit']), group=n['group'], meter=n['meter'], leans=n['leans'], why=n['why'], setting=n['setting'], reason=n['reason'],
                 form=n['form'], lock=n['lock'], tr=n['through'], source=n['source'], state=n['state'], at=n['at'], short=READ[n['id']], read=rd[n['id']]['name'], rv=reading(rd[n['id']]), rs=rd[n['id']]['source']) for n in out['numbers']]
    ex = [dict(x, value=num(x['value'])) for x in out['exact']]; sm = next(k for k in out['kinds'] if k['id'] == 'smooth')['boxes']
    fo = [dict(id=f['id'], name=f['name'], value=show(f['value'], f['unit']), source=f['source'], cls=f['cls'], forbid=f['forbid'], good=100*f['good'], off=None if sm[f['id']].get('off') is None else 100*sm[f['id']]['off'], hit=sm[f['id']].get('h')) for f in out['follows']]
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
            d['lines'] = {str(i): v[0] for i, v in m['marks'].items()}; d['meters'] = {r: list(m['meters'][r]) for r in USED}; d['place'] = k['place']
            d['settings'] = {i: dict(name=s['name'], why=s['why'], reason=s['reason'], value=show(s['value'], s['unit'])) for i, s in k['settings'].items()}
            d['own'] = [dict(id=o['id'], st=o['state'][0], si=SI.get(m_si(m, o['id'])), name=o['name'], value=show(o['value'], o['unit']) or '0', cls=o['cls'], limit=o['limit'], reading=o['reading'], source=o['source'], trim=o.get('trim')) for o in k['own']]
            d['own_hand'] = k['own_hand']; d['news_as'] = m['news_as']; d['sets'] = k['combos']['sets']; d['more'] = k['combos']['sets_that_give_more']; d['independent'] = k['combos'].get('independent')
        ks.append(d)
    by = {k['id']: k for k in ks}
    for k in ks:                                                            # what a trick shares with rows is sent once
        b = 'ours' if k['id'] == 'uneven' else 'rows' if k['id'] == 'stretch' or k['group'] == 'trick' else None
        if not b: continue
        b0 = by[b]; k['base'] = b; k['settings'] = {i: s for i, s in k['settings'].items() if b0['settings'].get(i) != s}; have = [o['name'] for o in b0['own']]
        k['own'] = [o for o in k['own'] if o['name'] not in have]; k['lines'] = {i: v for i, v in k['lines'].items() if b0['lines'].get(i) != v}; k['meters'] = {r: v for r, v in k['meters'].items() if b0['meters'].get(r) != v}; k['boxes'] = {i: x for i, x in k['boxes'].items() if b0['boxes'].get(i) != x}
        for f in ('picks', 'places', 'dark'):
            if k[f] == b0[f]: k[f] = None
        k['tests'] = {t: v for t, v in k['tests'].items() if tuple(b0['tests'].get(t)) != tuple(v)}; k['place'] = None
    ave = [[c.format(me=tally(out['kinds'], 'me'), alpha=tally(out['kinds'], 'alpha'), g=tally(out['kinds'], 'f_magnet', ' from 1/137')) for c in r] for r in out['ave_core']]
    vac = [k for k in out['kinds'] if k['group'] != 'real']; ids = [n['id'] for n in out['numbers']]
    figs = dict(smooth=sum(k['f'] == 'c' for i, k in next(k for k in out['kinds'] if k['id'] == 'smooth')['boxes'].items() if i in ids), calculated=sum(k['boxes'][i]['f'] == 'k' for k in vac for i in ids),
                sets=max(k['combos']['sets'] for k in vac), tried=sum(k['combos']['sets'] == 2**len(ids) for k in vac), vacuums=len(vac), more=max(k['combos']['sets_that_give_more'] for k in vac), follow=len(out['follows']), split=split(out), laws=laws(out))
    br = fill(out); sw = [{f: s[f] if f in ('id', 'worth') else s[f].format(**br) for f in ('id', 'name', 'baked', 'off', 'finds', 'watched', 'challenge', 'worth', 'cant')} for s in Sw.SWITCHES]; settle = [[x.format(**br) for x in r] for r in Sw.SETTLE]
    sets = out['sky']['sets']; span = lambda v: [round(min(v), 1), round(max(v), 1)]
    forms = []
    for i, el, does, dials, pays in Sw.FORMS:
        v = [0.0] if i == 'coil' else [r['lumps']['with galaxies']['worse'] for r in sets.values()] if i == 'lumps' else [r['forms'][i]['worse'] for r in sets.values()]
        x = dict(id=i, name=el, does=does, dials=dials, pays=pays, worse=span(v))
        if i == 'coil_leaky': x['also'] = span([r['forms']['coil_leaky_clumps']['worse'] for r in sets.values()]); x['matter'] = span([r['forms'][i]['more_matter'] for r in sets.values()])
        if i in ('transformer', 'shared'): x['dial'] = [[r['forms'][i]['dials'][0], r['forms'][i]['err'][0]] for r in sets.values()]
        if i == 'transformer': x['under'] = span([r['forms'][i]['under_from'] for r in sets.values()])
        if i == 'switched': x['when'] = span([r['forms'][i]['dials'][0] for r in sets.values()])
        if i == 'remembers': x['above'] = span([r['forms'][i]['above_from'] for r in sets.values()]); x['then'] = [round(100*f(r['forms'][i]['at_2_5'] for r in sets.values())) for f in (min, max)]
        if i in ('remembers', 'remembers_square'): x['start'] = span([r['forms'][i]['start'] for r in sets.values()]); x['own'] = [round(f([r['forms'][i]['own_time_Gyr'] for r in sets.values()])) for f in (min, max)]; x['early'] = span([r['forms']['remembers_early']['worse'] for r in sets.values()])
        forms.append(x)
    wait = [[k['id'], *x[:3]] for k in out['kinds'] if k['group'] == 'kept' for x in An.waits(k, out)]                                       # kind, line, how many of the 26 can't open without it, how many need nothing else
    cg = out['circuits']; circ = dict(version=cg['version'], reads=cg['reads'], part=cg['part'], none=cg['none'], slots=cg['slots'], outs=[dict(name=o['name'], calc=show(o['calc'], o['unit']), value=show(o['value'], o['unit']) if o['value'] else '', verdict=o['verdict'], hit=o['hit'], off=None if o['off'] is None else 100*o['off'], n=len(o['frm'])) for o in cg['outs']])
    log = [r for r in csv.reader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'builds', 'log.tsv'), encoding='utf-8'), delimiter='\t')] if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'builds', 'log.tsv')) else []
    log = [[pacific(r[0]), r[1], r[4] if len(r) > 4 else '', r[2].replace(' marks', '').replace(' moved', ''), r[3].split()[0]] for r in log][-7:] + [[pacific(out['built']), out['fingerprint'], out['why'], out['moved'], str(len(out['fails']))]]
    sz = {k['id']: k['switch']['sizes'] for k in out['kinds'] if k['group'] == 'kept' and k['switch']['sizes']}
    return dict(answer=An.lists(out), flow=flows(out), breaks=breaks(), typed=Ty.count(), rule=An.RULE, waits=wait, patterns=Re.patterns()[0], loaded=out['settle']['loaded'], spec={r: [out['spec'][r]['line'], SAYS[r]] for r in USED}, own_meters=[sum(n['own_meter'] for n in out['numbers']), sum(not n['own_meter'] for n in out['numbers'])], fingerprint=out['fingerprint'], built=pacific(out['built']), written=pacific(out['criterion']['written']), figs=figs, stale=words(out, out['raw']), raw=out['raw'], log=log[::-1], criterion=out['criterion'], previous=out['previous'], changed=out['changed'][:60], fails=len(out['fails']), against=out['against'], tally=out['tally'], numbers=nums, exact=ex, follows=fo, calc=calc,
                table=follow_table(out), switches=sw, settle=settle, settles={k: list(v) for k, v in L.SETTLES.items()}, rest={k: v for k, v in out['settle'].items() if k in ('trough', 'metal', 'size')}, ladder=[dict(id=r['id'], n=r['count'], ratio=round(r['ratio'], 2), hit=r['hit'], used=r['used']) for r in out['ladder']['61']['rows']], through={w: sum(n['through'][0] == w for n in out['numbers']) for w in ('scale', 'nearly', 'law', 'none')}, grid=Sw.GRID, still=[list(r) for r in Sw.STILL], forms=forms, sky=[[k, v['count']] for k, v in sets.items()], matter=Sw.MATTER, circuits=circ, sizes=sz,
                units=[dict(id=u['id'], name=u['name'], value=show(u['value'], u['unit'], 9), why=u['why']) for u in out['units']], lines=LINES, claims=out['claims'], ave_core=ave, test_names=out['test_names'], kinds=ks)
