"""The short answer, one kind at a time (since version 7): what has to be measured, what the drawing gives, what has to be trimmed by hand, and what's picked.
Nothing here is judged. Every line is put together from the kind's own boxes, own values and picks and from the map's trims, so it can't say something else than the sweep does.
    python3 answer.py [kind]     prints it from out/sweep.json"""
import json, os, re, sys
from materials.common import DIGITS, LIKE, SPEC
from engine import nets, software as S
import thelist as L
from regime import READ_AT
RULE = 'Geometry fixes what can be counted, what a symmetry forbids, and shares. So far nobody has shown it to fix a size, a strength, a mixing angle or a level.'
SHORT = {'me': 'electron', 'mu': 'muon', 'tau': 'tau', 'up': 'up', 'down': 'down', 'strange': 'strange', 'charm': 'charm', 'bottom': 'bottom', 'top': 'top', 'nu1': 'lightest neutrino', 'nu2': 'second neutrino', 'nu3': 'third neutrino'}
WHY = {'size': 'A drawing has no size. The same one works at any width.', 'strength': "Geometry says that the part is there, not how strong it is.", 'angle': 'Nothing in the drawing lines two patterns up.', 'level': 'Only differences count, so nothing marks the zero.', 'shape': 'It stretches without changing what touches what.'}
OWN_WHY = {'smallest step of area': 'size', 'distance between flashes': 'size', 'how far back a wave or a particle listens': 'size'}      # own numbers written down by hand carry no class: all the others are strengths
TRIMS = {  # what the map's trimmed readings stand for, and how many digits each takes. Several readings can hang on one trim. The sum has to be the map's own count (T20)
    'ours': [(('turn_electrons', 'electrons_ahead', 'light_ahead', 'fast_ions', 'fast_muons'), 'One top speed for light and electrons', 19, "An electron steps along the seams, light runs on the walls. Two rules, and nothing ties their top speeds."),
             (('gravity_pace',), "Gravity's waves at light's pace", 15, "Bending is set by the walls' pull, light by their capacitor and coil."),
             (('gravity_rest_2',), "Gravity doesn't show who's at rest", 9, 'Voxels that last have a state of rest, and the price on an uneven beat has to be nought.'),
             (('electron_weight', 'muon_electron', 'tau_electron'), "An electron's weight against a voxel's size", 19, "Light's force feeds a voxel's size into it. One setting cancels that, and it serves all three copies if they're built alike."),
             (('muon_life',), "The 174 GeV against a voxel's size", 26, "Heavy things feed a voxel's size into it, too."),
             (('dark_level',), "The level of empty space against the voxels' own noise", 108, "Light's noise alone is that much larger than what shows.")],
    'smooth': [(('dark_level',), "The level of empty space against the known particles' own noise", 55, 'That noise is so much larger than the level that shows.')]}
def names(ks): return ks[0] if len(ks) == 1 else ', '.join(ks[:-1]) + ' and ' + ks[-1]
def low(s): return s if re.match(r'(Kelvin|W |Z |Higgs|I |An? [A-Z])', s) else s[0].lower() + s[1:]
_share = {}
def share(kind):
    """pure numbers of the net itself: the voltage at a held charge, in charge over (capacitance for each meter times one part's width)"""
    return nets.HOME['cubes' if kind == 'cubes' else "Kelvin's foam"]
def of(k, out):
    """k: one kind as the build writes it down. Gives {'measure', 'calculate', 'trim', 'picks', 'wait'}, each a list of [what, why]"""
    N = {n['id']: n for n in out['numbers']}; X = {x['id']: x for x in out['exact']}; b = k['boxes']; ids = list(N); cal = [i for i in ids if b[i]['f'] == 'c']; m, c, t = [], [], []; foam = k['id'] in ('ours', 'uneven'); net = foam or k['id'] in ('rows', 'stretch') or k['group'] == 'trick'
    # ---------------- measure
    links = k['id'] == 'links_on'
    m.append(["Four units: light's speed, Planck's constant, the electron's charge and " + ('how many links cross a square meter, which sets how strongly things pull' if links else "gravity's strength"), 'A drawing has no meter, no second, no kilogram and no coulomb.'])
    own = [(o['name'], o['why'], True) for o in k['own'] if o['cls'] == 'new'] + [(o['name'], OWN_WHY.get(o['name'], 'strength'), False) for o in k['own_hand'] if o['cls'] == 'new']
    limit = {o['name']: o['limit'] for o in k['own'] + k['own_hand']}
    for why in ('size', 'strength', 'angle', 'level', 'shape'):
        q = [n for n, w, _ in own if w == why]
        far = ' ' + S_up(limit[q[0]].split('. ')[0].rstrip('.')) + '.' if why == 'size' and len(q) == 1 and limit.get(q[0], '')[:2] == 'at' else ''; can = [x for x in q if READ_AT.get(x)]
        some = '' if len(q) < 2 or why == 'size' or len(can) == len(q) else ' Nothing that we know of reads any of them.' if not can else ' Only %s has a reading that we know of.' % names([low(x).replace(', over a step', '') for x in can])
        if q: m.append([S_up(names([low(x) for x in q])) if why == 'size' or len(q) == 1 else '%s strengths of its own: %s' % (S_up(NUM.get(len(q), str(len(q)))), names([low(x).replace(', over a step', ' next to a step') for x in q])), WHY[why] + (' Each is a new number.' if len(q) > 1 else ' A new number.') + far + some])
    lot = [o['name'] for o in k['own'] if o['cls'] == 'lot']
    if lot: m.append([S_up(names(lot)), "It's drawn by lot. Geometry gives the spread and not the value."])
    if 'alpha' in cal: m.append(['1/137', "It's %s, the root of coil over capacitor, next to 2h/e². The drawing allows any ratio." % ("the net's impedance" if net else "space's 377 ohms")])
    w = [i for i in cal if i in SHORT]
    if w: m.append([('The weights of %d particles: ' % len(w) if len(w) > 1 else 'The weight of the ') + names([SHORT[i] for i in w]), (('' if len(w) < 2 else 'Each particle has a setting of its own. ' if k['whose'] == 'known' else 'We gave each particle a setting of its own. ')) + 'How firmly its two halves are tied is a strength, and any strength fits the drawing.'])
    for why, head in (('strength', None), ('size', None), ('angle', None), ('level', None)):
        q = [i for i in cal if i not in SHORT and i != 'alpha' and N[i]['why'] == why]
        if not q: continue
        if why == 'angle': m.append(['%d angles of mixing: %d for quarks, %d for neutrinos' % (len(q), sum(i[0] == 'q' for i in q), sum(i[0] == 'n' for i in q)), WHY[why]])
        else: m.append([S_up(names([N[i]['name'] for i in q])), WHY[why]])
    if k['id'] == 'strings': m.append(['Which shape the hidden directions have', "A pick out of some 10^500, made by the 26 themselves. Whole counts would hold every size of the shape, so then nothing is left to turn. But a pick isn't calculated, and the one sum in print of quarks' weights runs along a setting that's still free (arXiv 2402.01615)."])
    # ---------------- calculate
    if net:
        s = share('kelvin' if foam else 'cubes'); c.append(["Each %s's capacitor and each %s's coil" % (('wall', 'seam') if foam else ('link', 'square')), "Once the net is picked and light's speed, 1/137 and the width are in. The shape gives each one's share."])
        c.append(["The net's pure shares", "A charge that's held on one part sits at %.4f of its charge over what a part-wide stretch of space can hold%s. And short light lags in a pattern: %s." % (s, " (on Kelvin's foam, where all voxels are alike)" if foam else '', "along a foam's face diagonals its two waves split as 7 to 5" if foam else 'along edge, face and corner as 12 to 9 to 8, by a law taken from a grid of four like directions' if k['id'] == 'rows' else 'along edge, face and corner as 6 to 3 to 2')])
    ex = [i for i in X if b[i]['f'] == 'k']
    say = {'x_light': 'Light has no weight', 'x_pace': 'One top speed for light and electrons', 'x_way': "One pace of light in all directions" + (' (waves much longer than a part)' if net else ''), 'x_hands': "Light's two hands run alike", 'x_charge': 'Charge comes in whole steps', 'x_gravity': "Gravity's waves run at light's pace", 'x_fall': 'Everything falls alike'}
    for i in ex:
        if i in say: f = b[i].get('fb') or ''; c.append([say[i], 'On this drawing only: nobody has named what forbids a part that would change it.' if f == 'on this drawing only' else f])
    if foam and 'x_charge' not in ex: c.append([say['x_charge'], 'A full turn of the phase is no turn. It holds as long as a full turn costs a corner little enough, or charges hang on strings. That a proton\'s steps add up to exactly one waits for a proton.'])
    if net or k['id'] in ('smooth', 'links_on'): c.append(["Light has two waves, and a charge's push falls as one over distance squared", 'Three directions, and a pattern that rests holds one steady field for each of them. Two of those become waves, the third is the charge\'s own push.' if net else 'Three directions, and a push that spreads over a ball.'])
    f = [i for i in b if i[:2] == 'f_' and b[i]['f'] in 'fk']
    if f: c.append(['%d other numbers that follow, such as %s' % (len(f), names([next(x['name'] for x in out['follows'] if x['id'] == i) for i in [j for j in ('f_rydberg', 'f_magnet', 'f_growth', 'f_z0') if j in f][:2]])), 'Once their inputs are measured. Most say those over again in other units.'])
    fix = [o for o in k['own_hand'] if o['cls'] == 'fixed']
    for o in fix: c.append([S_up(o['name']), S_up(o['value']) + ('. ' + S_up(o['limit']) if o['limit'] else '') + '.' if o['value'] else S_up(o['limit'])])
    # ---------------- trim
    tr = TRIMS.get({'uneven': 'ours'}.get(k['id'], k['id']), [])                                    # links laid on a space that's there need none for the level: their law answers to changes only
    for rs, what, d, why in tr: t.append(['%s: %d digits' % (what, d), why])
    done = {'x_pace', 'x_gravity'} if tr else set()
    for i in X:
        if b[i].get('t') and b[i]['f'] == 'c' and i not in done: o = next((o for o in k['own'] if o.get('trim') and o['name'] and o['id'] in b[i].get('by', [])), None); t.append(['%s: %d digits' % (S_up(o['name'] if o else X[i]['name']), b[i]['t']), k['settings'][b[i]['by'][0]]['reason'] if b[i].get('by') else ''])
    for o in k['own_hand']:
        if o['cls'] == 'nought': t.append([S_up(o['name']), S_up(o['limit']) + '.'])
    wait = [i for i in ids if b[i]['f'] == 'n']; need = waits(k, out); sz = next((r for r in (k.get('switch') or {}).get('sizes') or [] if abs(r['size']/out['criterion']['quoted_size_m'] - 1) < 1e-6), None)
    none = '' if t else ("None has come up so far. The lines where one would show, gravity and the weak force, are open here." + (" If they ran, the level of empty space would take %d digits and the 174 GeV %d, for parts 1e-31 m wide." % (sz['noise'], sz['bias']) if sz else '')) if wait else 'None.'
    twice = [i for i in cal if N[i]['own_meter'] and any(r in rs for g in N[i]['meter'] for r in g for rs, _, _, _ in tr)]                 # one knob in two lists
    if twice: none = 'A calibration copies a reading, and a trim nulls one. ' + ('%s in both lists, because one knob does both.' % (S_up(names([N[i]['name'] for i in twice])) + (' stand' if len(twice) > 1 else ' stands')))
    who = dict(borrowed=sum(b[i].get('w') == 'b' for i in cal), own=[N[i]['name'] for i in cal if b[i].get('w') == 'o'], put=[N[i]['name'] for i in cal if b[i].get('p')])
    return dict(who=who, measure=m, calculate=c, trim=t, picks=[[p['name'], str(p['value']), p['chose']] for p in k['picks']], wait=len(wait), none=sum(b[i]['f'] == 'x' for i in ids), cal=len(cal), digits=sum(d for _, _, d, _ in tr), needs=need, no_trim=none)
def S_up(s): return s if not s or s[1:2] in tuple('⁰¹²³⁴⁵⁶⁷⁸⁹/') else s[0].upper() + s[1:]                       # a formula keeps its small letter
NUM = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six'}
RUNS = ('in', 'itself', 'trim')
def root(k, r):
    """the line of the spec that a reading really waits for: 'wait 11' says it itself, an open one waits for its own line"""
    v = k['meters'][r]; v = v if isinstance(v, str) else v[0]; return int(v.split()[1]) if v.startswith('wait') else SPEC[r]['line']
def waits(k, out):
    """What the open boxes of a kind wait for: for each line of the spec how many of its open boxes can't open without it, and how many need nothing else.
    Opening a box says that the number can be asked there. It doesn't calculate it."""
    get = lambda r: k['meters'][r] if isinstance(k['meters'][r], str) else k['meters'][r][0]; by = {}
    for n in out['numbers']:
        if k['boxes'][n['id']]['f'] != 'n': continue
        need = set()
        for g in n['meter']:
            if not any(get(r) in RUNS for r in g): need.add(min(root(k, r) for r in g))
        for i in need: by.setdefault(i, []).append((n['id'], len(need) == 1))
    return [[i, len(v), sum(a for _, a in v), [x for x, _ in v]] for i, v in sorted(by.items(), key=lambda q: -len(q[1]))]
def real(k):
    """the same three lists for a real material whose answers are known"""
    g = {n['id']: n for n in k['numbers']}; r = lambda n: names([g[x]['name'] for x in n['from_'][0]]) if n['from_'] and n['from_'][0] else ''
    return dict(measure=[[S_up(n['name']), ''] for n in k['numbers'] if n['verdict'] == 'calibrate'], calculate=[[S_up(n['name']), ('Nothing on the drawing moves it' if n['verdict'] == 'calculate' else 'Follows from ' + r(n)) + ('. A hit.' if n['hit'] else '. A MISS, by %.2g percent: the drawing leaves something out.' % abs(100*n['off']))] for n in k['numbers'] if n['verdict'] != 'calibrate'], trim=[], picks=[], wait=0, none=0, cal=sum(n['verdict'] == 'calibrate' for n in k['numbers']), digits=0, needs=[], no_trim='None.')
def lists(out): return {k['id']: real(k) if k['group'] == 'real' else of(k, out) for k in out['kinds'] if k['group'] in ('kept', 'real')}
if __name__ == '__main__':
    o = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'sweep.json'))); q = lists(o)
    for i in sys.argv[1:] or q:
        a = q[i]; print('\n== %s: %d of the 26 to calibrate, %d not worked out, %d no place, %d digits by hand' % (i, a['cal'], a['wait'], a['none'], a['digits']))
        for w in ('measure', 'calculate', 'trim', 'picks'):
            print('  ' + w.upper())
            for x in a[w]: print('     ', ' | '.join(x))
        print('   WAITS FOR', [x[:3] for x in a['needs']])
