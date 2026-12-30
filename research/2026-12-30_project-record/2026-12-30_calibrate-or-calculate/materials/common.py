"""What every kind of vacuum has in common: the same questions, the same form, the marks of the hardware map read live."""
import csv, os
from engine import software as S, vacuum as V
from engine.sweep import Setting as Set, Number as Num
import thelist as L
MAP = os.environ.get('HARDWARE_MAP', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'laws', 'hardware-map'))      # the copy that snapshot.py takes
DIM = {'z0': (2,-1,1,-2), 'eps0': (-3,2,-1,2), 'mu0': (1,0,1,-2), 'rydberg': (2,-2,1,0), 'bohr': (1,0,0,0), 'wave': (1,0,0,0), 'pairfield': (1,-2,1,-1), 'thomson': (2,0,0,0),
       'magnet': (0,)*4, 'w': (2,-2,1,0), 'z': (2,-2,1,0), 'muonlife': (0,1,0,0), 'proton': (2,-2,1,0), 'pushpull': (0,)*4, 'growth': (0,-1,0,0), 'fluxquantum': (2,-1,1,-1), 'hall': (2,-1,1,-2)}
UDIM = {'c': (1,-1,0,0), 'h': (2,-1,1,0), 'e': (0,0,0,1), 'G': (3,-2,-1,0)}

def questions():
    """The same list for every kind: four units, the 26, the exact ones, what already follows."""
    q = [Num(i, n, v, 0.0, u, UDIM[i], source='sets a unit', form=w, kind='unit') for i, n, v, u, w in L.UNITS]
    for n in L.N:
        pure = V.PURE[n['id']]; rel = n['err'] / n['value'] if n['unit'] == 'GeV' or n['id'] == 'dark' else None
        q.append(Num(n['id'], n['name'], pure, rel * pure if rel is not None else n['err'], '', add=n['unit'] == 'rad', source=n['source'], form=n['form'], kind='26'))
    for x in L.EXACT: q.append(Num(x['id'], x['name'], x['value'], x['num'], '', add=True, source=x['source'], form=x['form'], kind='exact'))
    for i, n, u, v, e, good, src in L.FOLLOWS:
        k = V.FOLLOW_SI.get(i, 1.0); q.append(Num('f_' + i, n, v * k, (e or 0) * k, u, DIM[i], good=good, source=src, kind='follows'))
    return q

_marks = None
def marks(kind):
    """line -> (mark, reason), read from the map every time the sweep is built"""
    global _marks
    if _marks is None:
        _marks = {}
        for r in csv.DictReader(open(os.path.join(MAP, 'cells.tsv'), encoding='utf-8'), delimiter='\t'):
            _marks.setdefault(r['kind'], {})[int(r['line'])] = (r['mark'], r['reason'])
    return {k: v for k, v in _marks[kind].items()}
def _tsv(name): return list(csv.DictReader(open(os.path.join(MAP, name), encoding='utf-8'), delimiter='\t'))
SPEC = {r['id']: dict(line=int(r['line']), what=r['reading'], value=r['value'], unit=r['unit'].strip('1') if r['unit'] == '1' else r['unit'], sets=r['only_sets'] == 'yes') for r in _tsv('lines-as-measured.tsv')}      # the spec's readings, in its order
MET = ('in', 'itself', 'trim')                                                                      # met because it's put in, by itself, or by a setting that sits dead on
LIKE = {'links_on': 'smooth', 'uneven': 'ours', 'stretch': 'rows'}                                  # kinds of ours that the map doesn't grade by themselves
DIGITS = {r['kind']: r['digits_trimmed'] for r in _tsv('counts.tsv')}                              # how many digits the map's trims take on a kind, or 'not worked out' where the lines are open that would show one
_by = None
def meters(kind, lines):
    """What each of the spec's readings says on a kind: (mark, why). 'wait 9' is open, and says which line it waits for.
    Where a kind's own file changes a line (a trick, a kind that's out), the line's mark stands for all of its readings."""
    global _by
    if _by is None:
        _by = {}
        for r in _tsv('marks-by-reading.tsv'): _by.setdefault(r['kind'], {})[r['reading']] = (r['mark'], r['why'])
    k = LIKE.get(kind, kind); have = _by.get(k, {}); base = marks(k) if have else {}
    return {r: have[r] if r in have and lines[x['line']][0] == base[x['line']][0] else ({'hand': 'in'}.get(lines[x['line']][0], lines[x['line']][0]), lines[x['line']][1]) for r, x in SPEC.items()}
def line_mark(ms):
    """a line's mark from the marks of its readings, by the map's own rule (R7 of its RULE.md)"""
    n = sum(m in MET for m in ms)
    return 'fails' if 'fails' in ms else 'open' if not n else 'hand' if n < len(ms) or 'trim' in ms else 'in' if 'in' in ms else 'itself'

FIELDS = ('id', 'name', 'group', 'picture', 'ee', 'drawing', 'settings', 'law', 'whose', 'asked', 'places', 'dark', 'marks', 'picks', 'own', 'exact_by', 'exact_note', 'energy', 'lesson', 'sources')
WHOSE = {'known': 'known physics itself', 'borrowed': "known physics' law, carried down to this kind", 'own': "the kind's own drawing", 'none': 'no law at all'}
def vacuum(**k):
    """The same form for every kind. A missing field stops the build (test T1)."""
    miss = [f for f in FIELDS if f not in k]; assert not miss, (k.get('id'), 'missing', miss)
    assert set(k['drawing']) == {'touch', 'alike', 'counts', 'same'} and set(k['energy']) - {'noise_J', 'steps_J', 'jolt'} == {'put_in', 'stored', 'out', 'payer'}, k['id']
    assert set(k['exact_by']) <= set(BY_FORM), (k['id'], 'exact_by')
    assert k['whose'] in WHOSE and set(k['asked']) <= set(L.BY) and set(k['places']) == {'how', 'keeps', 'why', 'time', 'time_why', 'three', 'three_why'} and set(k['dark']) == {'form', 'how', 'level', 'why', 'payer', 'matter', 'source', 'stuff', 'promise'}, (k['id'], 'whose, asked, places, dark')
    said = {r: k['marks'].pop(r) for r in list(k['marks']) if isinstance(r, str)}; assert set(k['marks']) == set(range(1, 17)) and set(said) <= set(SPEC), (k['id'], 'a line has no mark, or nobody knows that reading')
    k['meters'] = {**meters(k['kind'], k['marks']), **said}                                          # a kind's own file may also mark a single reading, and its line follows
    for i in {SPEC[r]['line'] for r in said}: k['marks'][i] = (line_mark([v[0] for r, v in k['meters'].items() if SPEC[r]['line'] == i]), ' '.join(dict.fromkeys(w for r, (_, w) in said.items() if SPEC[r]['line'] == i)))
    m14 = k['marks'][14]; k['places'] = dict(k['places'], three={'in': 'told', 'itself': 'itself', 'hand': 'hand', 'open': 'open', 'fails': 'none'}[m14[0]], three_why=m14[1])      # one source for this: line 14 of the map
    k.setdefault('numbers', questions()); k.setdefault('given', ['h', 'e', 'G']); k.setdefault('out_reason', ''); k.setdefault('net', None); k.setdefault('no_law', '')
    k.setdefault('news_as', None)                                                                   # (words, why) where a plain count of new numbers would claim too much
    return k

def own(name, value, cls, reading, limit, source, note='', deep=False):
    """An own value that no known law ties to a measured number yet. cls: new, likely (very likely new), later (new if an open line closes the way its best candidate says), pick, nought, sum, fixed.
    deep: it came up only because this kind has been worked out further than the others."""
    assert cls in ('new', 'likely', 'pick', 'nought', 'sum', 'fixed', 'later'), cls
    return dict(name=name, value=value, cls=cls, reading=reading, limit=limit, source=source, note=note, deep=deep)
def pick(name, value, why, source='', offer='', chose='', fitted=False):
    """A whole number or a pattern that is chosen. offer: how many were on offer. chose: which reading chose it, or by hand. fitted: that reading can't count as a hit any more"""
    assert offer and chose, ('a pick says how many were on offer and what chose it', name)
    return dict(name=name, value=value, why=why, source=source, offer=offer, chose=chose, fitted=fitted)
BY_FORM = {x['id']: x['form'] for x in L.EXACT if x['id'] != 'x_strong'}                         # what forbids it on the drawing that known physics is written on
ONLY = 'on this drawing only'                                                                       # no likeness or count of this kind's own drawing is named yet
def trim(id, name, moves, limit, digits, reason, source, value=1.0, why='strength'):
    """A setting that has to be trimmed by hand so that an exact number stays exact. digits: how many"""
    s = Set(id, name, value, '', why, reason, add=True, new=False, limit=limit, reading=L.XBY[moves]['name'], source=source)
    s.trim, s.moves = digits, moves; return s
def places(how, keeps, why, time='told', time_why='That the settings never change is put in.', three='told', three_why='Put in: the drawing has three directions.'):
    """who keeps every pure number the same from place to place, and over time, and who says that there are three directions. how, time, three: itself, told, hand, open"""
    assert {how, time, three} <= {'itself', 'told', 'hand', 'open', 'none'}, how
    return dict(how=how, keeps=keeps, why=why, time=time, time_why=time_why, three=three, three_why=three_why)
def dark(form, how, level, why, payer, matter, source, stuff='open', promise=''):
    """the dark part on this kind. form: a circuit element from dark.py. how: comes, put in, open, fails. level: where its number sits: part, start, throw, locked, none.
    matter: what the kind has to say on dark matter. stuff: can matter that's there by itself be put in and pull as it should ('put in'), is that open ('open'), or does it fail ('fails')?
    promise: what the kind says it can do without a stuff, and how that goes. If it fails, the promise fails and not the kind"""
    assert how in ('comes', 'put in', 'open', 'fails') and level in ('part', 'start', 'throw', 'locked', 'none') and stuff in ('put in', 'open', 'fails'), (how, level, stuff)
    return dict(form=form, how=how, level=level, why=why, payer=payer, matter=matter, source=source, stuff=stuff, promise=promise)
WEIGHTS = ['me', 'mu', 'tau', 'up', 'down', 'strange', 'charm', 'bottom', 'top', 'nu1', 'nu2', 'nu3']
