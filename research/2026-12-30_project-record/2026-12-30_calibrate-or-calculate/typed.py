#!/usr/bin/env python3
"""Everything that is typed by hand, held against the list as somebody else last read it (since version 8).
The reader of version 7 typed in 30 wrong values and 18 of them slipped through. A program can't tell that a typed value is wrong, unless it says something else somewhere.
What it can tell is that a value was changed. So all of them stand in a list, typed.tsv: every number and every short word that stands in a kind's file, in the lists or in a table of the program, as they stood when they were read.
Whatever differs from it has to be named in typed-changes.tsv, with a reason, or test T1 fails. It says that something was changed and why. It doesn't say which of the two is right.
    python3 typed.py                       what differs and isn't named yet
    python3 typed.py name 'why' [path]     names it: all of it, or what begins with that path
    python3 typed.py read 'by whom'        after somebody else has read everything: today's values become the list"""
import csv, datetime, hashlib, importlib, os, re, sys, types
ON = True                                                                                         # trybreaks.py turns it off, because there the other tests have to notice by themselves
HERE = os.path.dirname(os.path.abspath(__file__)); LIST, NAMED = os.path.join(HERE, 'typed.tsv'), os.path.join(HERE, 'typed-changes.tsv')
MODULES = ('thelist', 'atrest', 'regime', 'switches', 'golden', 'flow', 'claims', 'answer', 'recount', 'tests', 'materials.common', 'engine.nets', 'engine.readings', 'engine.circuits', 'engine.settle', 'engine.software', 'engine.vacuum', 'engine.assume', 'engine.ladder', 'engine.judge')
THEIRS = {'HERE', 'MAP', 'MAPS', 'FILE', 'COPY', 'SPEC', 'WHY', 'COUNT', 'DIGITS', 'GROUPS', 'NEED', 'GOLDEN', 'BY', 'XBY', 'FBY', 'IDS', 'BY_FORM', 'KIND'}     # read from the map, or the same things in another order
FROM_THE_MAP = {'marks', 'meters', 'law', 'make', 'make_law', 'numbers', 'given', 'bench', 'check'}
def sign(x):
    """what counts in one entry: a number, a short word as a whole, and of a sentence its numbers only. So a wording may change, and a number in it may not"""
    if x is None or isinstance(x, bool): return str(x)
    if isinstance(x, (int, float)): return '%.6g' % x
    s = str(x).strip(); return s if s and ' ' not in s else ' '.join(re.findall(r'\d+(?:[.,]\d+)*(?:e-?\d+)?', s))
def _key(v, i, seen):
    """a list's entries go by their own name where they have one, so that a new entry in the middle doesn't move all the others"""
    k = v.get('id') or v.get('name') or v.get('effect') if isinstance(v, dict) else getattr(v, 'id', None) or (v[0] if isinstance(v, (tuple, list)) and v and isinstance(v[0], str) else None); k = str(k)[:60] if k else '%d' % i
    n = seen[k] = seen.get(k, 0) + 1; return k if n == 1 else '%s (%d)' % (k, n)
def walk(x, at):
    if isinstance(x, (types.FunctionType, types.BuiltinFunctionType, types.ModuleType, type)) or callable(x): return
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, '%s/%s' % (at, k))
    elif isinstance(x, (set, frozenset)): yield at, ' '.join(sorted(map(str, x)))
    elif isinstance(x, (list, tuple)):
        seen = {}
        for i, v in enumerate(x): yield from walk(v, '%s/%s' % (at, _key(v, i, seen)))
    elif hasattr(x, '__dict__'): yield from walk({k: v for k, v in vars(x).items() if not k.startswith('_')}, at)
    elif hasattr(x, 'tolist'): yield from walk(x.tolist(), at)
    else:
        s = sign(x)
        if s: yield at, s
def _all(m): real = m['group'] == 'real'; return dict(walk({k: v for k, v in m.items() if k not in FROM_THE_MAP or (real and k == 'numbers')}, m['id']))
_rows = None
def of(m):
    """one kind's own entries. A trick stands on neat rows, so only what it changes there is its own"""
    global _rows
    if m['group'] != 'trick': return _all(m)
    if _rows is None: from kinds import KINDS; _rows = {k[len('rows'):]: v for k, v in _all(next(x for x in KINDS if x['id'] == 'rows')).items()}
    mine = {k[len(m['id']):]: v for k, v in _all(m).items()}; return {m['id'] + k: mine.get(k, '(not here)') for k in {**mine, **_rows} if mine.get(k) != _rows.get(k)}
def shared():
    """the lists and tables that all kinds share"""
    out = {}; done = set()
    for name in MODULES:
        try: mod = importlib.import_module(name)
        except ImportError: continue                                        # older versions had fewer
        for k, v in sorted(vars(mod).items()):
            if re.fullmatch(r'[A-Z][A-Z0-9_]*', k) and k not in THEIRS and not (isinstance(v, dict) and v.get('group') == 'real') and not (isinstance(v, (dict, list, tuple)) and id(v) in done): done.add(id(v)); out.update(walk(v, '%s.%s' % (name, k)))      # a table that another file borrows is listed once
    return out
def everything(mats=None):
    if mats is None: from kinds import GOLDEN, VACUUMS; mats = GOLDEN + VACUUMS
    out = shared()
    for m in mats: out.update(of(m))
    return out
_was = None
def was():
    """the list as it was read, with the changes that have been named since"""
    global _was
    if _was is None:
        rows = lambda f: list(csv.reader(open(f, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:] if os.path.exists(f) else []
        _was = {r[0]: r[1] for r in rows(LIST)}
        for r in rows(NAMED):
            if r[2] == '(gone)': _was.pop(r[0], None)
            else: _was[r[0]] = r[2]
    return _was
def odd(now, which):
    """what differs from the list without being named, among the entries that which() picks"""
    w = {k: v for k, v in was().items() if which(k)}; return ['%s: %s, and the list has %s' % (k, now.get(k, 'gone')[:40], w.get(k, 'nothing there')[:40]) for k in sorted(set(now) | set(w)) if now.get(k) != w.get(k)]
_shared = None
def slips(m):
    """for test T1: this kind's own entries, and the shared lists"""
    global _shared
    if not ON: return []
    if _shared is None: _shared = odd(shared(), lambda k: '.' in k.split('/')[0])
    return odd(of(m), lambda k: k.split('/')[0] == m['id']) + _shared
def count():
    """for the page: how many entries there are, how many somebody else has read, how many were changed since, each with its reason"""
    n = lambda f: sum(1 for _ in open(f, encoding='utf-8')) - 1; return dict(now=len(was()), read=n(LIST), named=n(NAMED), who=open(LIST, encoding='utf-8').readline().split('read by: ')[-1].strip())
if __name__ == '__main__':
    sys.path.insert(0, HERE); now = everything(); clean = lambda s: s.replace('\t', ' ').replace('\n', ' '); a = sys.argv[1:]
    if a[:1] == ['read']:
        with open(LIST, 'w', encoding='utf-8') as f: f.write('where\twhat stands there, as read by: %s\n' % clean(a[1])); f.writelines('%s\t%s\n' % (clean(k), clean(v)) for k, v in sorted(now.items()))
        open(NAMED, 'w', encoding='utf-8').write('where\twas\tis\twhy\twhen\n'); print(len(now), 'entries')
    else:
        w = was(); diff = [(k, w.get(k, '(nothing)'), now.get(k, '(gone)')) for k in sorted(set(now) | set(w)) if now.get(k) != w.get(k)]
        if a[:1] == ['name']:
            diff = [d for d in diff if d[0].startswith(a[2] if len(a) > 2 else '')]; t = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
            with open(NAMED, 'a', encoding='utf-8') as f: f.writelines('\t'.join([k, o, n, clean(a[1]), t]) + '\n' for k, o, n in diff)
            print(len(diff), 'named')
        else:
            for d in diff: print('%s: %s -> %s' % d)
            print(len(now), 'entries,', len(diff), 'differ and are not named')
