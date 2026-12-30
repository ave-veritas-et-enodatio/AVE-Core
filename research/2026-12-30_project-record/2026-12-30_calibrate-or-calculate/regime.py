"""The regime of a kind: what's left of known physics once everything is taken out that is open or missed there (version 5), counted in the spec's meter readings since version 6,
and which of the kind's own new numbers have a reading inside it. Only there could the kind make a prediction with a new number. An effect with a sign or a pattern needs no reading first (PATTERNS).
Since version 7 check() holds it against the map's own counts and against what was written down beforehand (T20), since version 8 also each trim's digits against the map's own words, and the names and classes of a kind's own values."""
import re
from materials.common import SPEC, MET, LIKE, DIGITS, _tsv
# The readings that have to be met on a kind before one of its new numbers can be read there. In brackets: any one will do.
# None: nothing we know of reads it, nobody can name the reading, or its only reading is one of the 26 themselves and is used up
_width, _pair = [('electrons_ahead', 'light_ahead'), 'electron_weight'], ['one_pace_colors']
READ_AT = {
    'distance from one row to the next': _width, "a voxel's width": _width,                                                          # a fast electron that misses light's pace
    'what making a pair costs, over a step': _pair, 'what making a pair at a corner costs, over a step': _pair,                      # light's own pace for short waves
    "how stiff a voxel's walls are": None, 'what a footprint costs a corner': None, 'what a full turn costs a corner': None,
    'what a wave keeps at each of the stages that hold the halves apart': None,                                                      # heavier copies of a wave, far too heavy to see
    'smallest step of area': ['one_pace_colors'], 'how strongly matter feels the grain of space': None,                              # dark energy's level is matched by it, one for one
    'distance between flashes': None, 'how the dice fell': None,                                                                     # these two together are matched by dark energy's level
    'how far back a wave or a particle listens': ['lone_electron'],
    'how strongly the parts at the edge pull on each other': None,
    'how strongly gravity minds sharp bends': ['fall_alike', 'directions_near']}                                                     # very likely a number of its own on smooth space and on links laid on it: gravity at short distance
NATURE = ('T14', 'T15', 'T17', 'T18', 'T19')
def nameless(names): return [n for n in names if n not in READ_AT]
def regime(k):
    """k: a kind as the build writes it down (meters, tests, own, own_hand)"""
    m = k['meters']; ok = [r for r in SPEC if m[r] in MET]; miss = [r for r in SPEC if m[r] == 'fails']; at = lambda i: [r for r in SPEC if SPEC[r]['line'] == i]
    run = lambda n: READ_AT.get(n) and all(any(r in ok for r in (g if isinstance(g, tuple) else (g,))) for g in READ_AT[n]); lines = range(1, 17)
    new = [o['name'] for o in k['own'] + k['own_hand'] if o['cls'] == 'new']; here = [n for n in new if run(n)]; clash = [t for t in NATURE if k['tests'][t][0] == 'fail']
    return dict(met=len(ok), of=len(SPEC), trims=sum(m[r] == 'trim' for r in SPEC), digits='none' if not any(m[r] == 'trim' for r in SPEC) and k['id'] in OTHERWISE else DIGITS.get(LIKE.get(k['id'], k['id']), 'not worked out'), sets=sum(SPEC[r]['sets'] for r in ok), missed=miss, open=len(SPEC) - len(ok) - len(miss),
                full=[i for i in lines if all(r in ok for r in at(i))], part=[i for i in lines if any(r in ok for r in at(i)) and not all(r in ok for r in at(i)) and not any(r in miss for r in at(i))],
                bad=[i for i in lines if any(r in miss for r in at(i))], out=[i for i in lines if all(m[r] not in MET + ('fails',) for r in at(i))],
                new=len(new), here=here, blind=[n for n in new if READ_AT.get(n) is None], likely=[o['name'] for o in k['own_hand'] if o['cls'] == 'likely' and run(o['name'])],
                clash=clash, could=bool(here) and not clash and k['group'] != 'out')      # a kind that's out makes no prediction: a reading has already spoken
# Written down beforehand (2026-12-30, before version 7 was built): the new numbers that each kind can read inside its regime. A slip in READ_AT or a mark that moves shows as a difference
READS = {'smooth': (), 'links_on': (), 'rows': ('distance from one row to the next', 'what making a pair costs, over a step'), 'ours': ("a voxel's width", 'what making a pair at a corner costs, over a step'), 'readings': (), 'flashes': (), 'links': (), 'strings': ()}
# Each kind's own values and what they are, written down a second time (2026-12-30, version 8), because a reader dropped one of the five strengths, called another a sum, and no test noticed
VALUES = {
    'smooth': {'how strongly gravity minds sharp bends': 'likely', 'how stiff space is against bending': 'fixed'}, 'links_on': {'how strongly gravity minds sharp bends': 'likely'},
    'rows': {'distance from one row to the next': 'new', 'what making a pair costs, over a step': 'new', 'what leans the links, so that the Earth can turn a gyroscope': 'sum', "what turns the trough's steepness up again at one part": 'later', "light's own noise for each cube": 'fixed'},
    'ours': {"a voxel's width": 'new', 'what making a pair at a corner costs, over a step': 'new', "how stiff a voxel's walls are": 'new', 'what a wave keeps at each of the stages that hold the halves apart': 'new', 'what a footprint costs a corner': 'new', 'what a full turn costs a corner': 'new',
             "an electron's top speed over light's, as set by its step": 'nought', "the pace of gravity's waves over light's": 'nought', 'whether everything in a voxel slows alike near a mass': 'nought', 'how cleanly a moving voxel hands light on': 'nought',
             'what the W and the Higgs add to the charge limit': 'sum', "an electron's pace on voxels that move": 'sum', "light's own noise for each voxel": 'fixed'},
    'readings': {'smallest step of area': 'new', 'how strongly matter feels the grain of space': 'new'}, 'flashes': {'distance between flashes': 'new', 'how the dice fell': 'lot', 'how far back a wave or a particle listens': 'new', 'how hard a flash jolts what crosses it': 'fixed'},
    'links': {'how strongly the parts at the edge pull on each other': 'new', 'how far apart the edge is, over the size of a link': 'fixed'}, 'strings': {'how long a string is': 'sum'}}
OTHERWISE = {'links_on': {'dark_level': ('trim', "links laid on a space that's there answer to changes only, so the noise that smooth space trims away drops out")}}      # readings that a kind's own file marks otherwise than the map does for the kind it stands in for: the map's mark, and why
def said(why):
    """the digits that the map itself writes beside a trimmed reading: 'one setting ..., 19 digits', or 'some 10^108 times'. What a reading would take on its own, if it were built otherwise, doesn't count"""
    return [int(x) for x in re.findall(r'(\d+) digits(?! of its own)', why) + re.findall(r'10\^(\d+) times', why)]
WHY = {(LIKE.get(k, k), r['reading']): r['why'] for r in _tsv('marks-by-reading.tsv') for k in (r['kind'],) if r['mark'] == 'trim'}
COUNT = {r['kind']: r for r in _tsv('counts.tsv')}                                                 # what the map itself counts
def check(k):
    """the regime against the map's own counts, the trims against its digits, and the readable numbers against what was written down. k as for regime()"""
    import answer as An
    c = COUNT.get(LIKE.get(k['id'], k['id'])) if k['group'] == 'kept' else None
    if not c: return None, "the map counts the eight kinds, and this isn't one of them"
    other = OTHERWISE.get(k['id'], {}); k = dict(k, meters={**k['meters'], **{r: v for r, (v, _) in other.items()}}); g = regime(k); m = k['meters']; at = lambda i: [r for r in SPEC if SPEC[r]['line'] == i]; tr = An.TRIMS.get(LIKE.get(k['id'], k['id']), []); mine = {r for rs, _, _, _ in tr for r in rs}; trimmed = {r for r in SPEC if m[r] == 'trim'}
    pairs = [('readings met', g['met'], c['readings_met']), ('readings that only set a number', g['sets'], c['of_them_only_set_a_number']), ('readings open', g['open'], c['readings_open']), ('readings missed', len(g['missed']), c['readings_missed']),
             ('lines met in full', sum(not any(m[r] == 'trim' for r in at(i)) for i in g['full']), c['met']), ('lines met by a trim', sum(any(m[r] == 'trim' for r in at(i)) for i in g['full']), c['trimmed']), ('lines met in part', len(g['part']), c['in part']), ('lines missed', len(g['bad']), c['missed']), ('lines open', len(g['out']), c['open'])]
    off = ['%s: %s here, %s on the map' % (w, a, b) for w, a, b in pairs if int(b) != a]
    if trimmed != mine: off.append('trims that nobody has put a name to: ' + ', '.join(sorted(trimmed ^ mine)))
    if trimmed and c['digits_trimmed'].isdigit() and sum(d for _, _, d, _ in tr) != int(c['digits_trimmed']): off.append('the digits by hand add up to %d, and the map has %s' % (sum(d for _, _, d, _ in tr), c['digits_trimmed']))
    like = LIKE.get(k['id'], k['id']); wrong = [w for rs, w, d, _ in tr if {x for r in rs for x in said(WHY.get((like, r), ''))} != {d}]
    if wrong: off.append("digits that aren't the map's own: " + ', '.join(wrong))
    have = {o['name']: o['cls'] for o in k['own'] + k['own_hand'] if o['cls'] in ('new', 'likely', 'later', 'nought', 'sum', 'fixed', 'lot', 'pick')}; want = VALUES[k['id']]; odd = sorted(x for x in set(have.items()) ^ set(want.items()) if not (k.get('ties') and x[1] == 'new' and x[0] in have))      # a tie that has a name leaves a setting over, and that's a new number then
    if odd: off.append('own values that are not as written down a second time: ' + ', '.join('%s (%s)' % x for x in odd))
    if set(g['here']) != set(READS[k['id']]): off.append('numbers that can be read here, and not as written down beforehand: ' + ', '.join(sorted(set(g['here']) ^ set(READS[k['id']]))))
    return not off, '; '.join(off) if off else "%d readings met, %d open, %d missed, as the map counts them itself%s. %sNew numbers that can be read here, as written down beforehand: %s" % (g['met'], g['open'], len(g['missed']), ', and its %s digits by hand add up, each trim with the digits that the map writes beside it' % c['digits_trimmed'] if trimmed and not other else '', ''.join('On one reading its own file says otherwise than the map does for smooth space: %s. ' % w for _, w in other.values()), ', '.join(g['here']) or 'none')
PATTERNS = [  # effects with a sign or a pattern: they could be wrong without any new number read first. kind, effect, pattern, how large, what stands in the way
    ('Smooth space', 'Two paces of light in a strong magnet', "Light that swings along the magnet's field lags more than light that swings across it, as 7 to 4. The law is from 1936.", 'The two part by 2.5 parts in 10^23 in a magnet of 2.5 tesla. The best lab reading so far is 12 with an error of 17 on the same scale, so seven times too rough (arXiv 2005.12913)', "It's no property of a kind: whoever keeps known physics' law inherits it."),
    ('Neat rows', 'Short light lags', 'Along an edge of the cubes, across a face and through a corner as 12 to 9 to 8 by the law they run on now, which is taken from a grid of four like directions. As 6 to 3 to 2 if their clock simply runs. Both waves alike.', "{cube} of light's pace along an edge for a gamma ray of a million electron volts, on rows 1e-31 m apart", 'It holds if only nearest parts touch. A lag that both waves share shows only in when a burst arrives, and that leaves it far out of reach.'),
    ('Our voxels, if all are alike and in order', 'The two waves of short light run apart', "On Kelvin's foam they lag as 7 to 5 along the face diagonals, and alike along edges and corners. So light that swings one way gets ahead of light that swings the other way.", "{kelvin} of light's pace for the same gamma ray, on voxels 1e-31 m wide. On the way from a burst at redshift 1 that puts the two out of step by {turn} of a radian at 250,000 electron volts, and by {turn4} at four times that", "One burst can't tell, because light that swings along one of the two waves stays as it is over any distance. Many sources could. Six blazars in X-rays leave voxels of up to some 1e-26 m, if the foam keeps one direction all the way (another Claude's sum, good to a factor of two), so at 1e-31 m nothing measured speaks for it or against it. And a foam that's uneven or on the move should average it out, and ours is both.")]
def patterns():
    """the same with the sums filled in"""
    import numpy as np
    from engine import nets
    HC = 1.973269804e-7; w = 1e-31; a = w*2**(1/3); five, seven = nets.LAG["Kelvin's foam"][1]; part = seven - five            # two voxels in each cube of Kelvin's foam that repeats
    z = np.linspace(0, 1, 2001); f = (1 + z)**2/np.sqrt(0.315*(1 + z)**3 + 0.685); way = 299792458/(67.4e3/3.0857e22)*float(np.sum((f[1:] + f[:-1])/2*np.diff(z)))   # m: each stretch counted with the cube of how much shorter the wave was there
    s, again = 1.0, 0.0                                                                             # the same once more by another road, walked back in time step by step (a wrong power of 1 + z slipped past every test up to version 8)
    while s > 0.5: h = 1e-4*s; again += h/((s - h/2)*(67.4e3/3.0857e22)*np.sqrt(0.315/(s - h/2)**3 + 0.685))*299792458/(s - h/2)**3; s -= h
    assert abs(again/way - 1) < 1e-3, 'the way of short light, summed over redshift and over time, comes out differently: %.4g and %.4g m' % (way, again)
    turn = lambda ev: (ev/HC)*way*(ev*a/HC)**2*part/2                                               # paces lag by half of what beats squared do
    q = dict(cube='%.0e' % ((1e6*w/HC)**2*nets.stepped()['lag'][0]/2), kelvin='%.0e' % ((1e6*a/HC)**2*part/2), turn='%.2f' % turn(2.5e5), turn4='%.1f' % turn(1e6))
    return [[x.format(**q) if '{' in x else x for x in r] for r in PATTERNS], dict(way=way, turn_250keV=turn(2.5e5), turn_1MeV=turn(1e6))
