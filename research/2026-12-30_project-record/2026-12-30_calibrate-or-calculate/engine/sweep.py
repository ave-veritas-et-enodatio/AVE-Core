"""The tester. It knows nothing about any material. It gets settings, a law and measured numbers,
turns every setting, and says which numbers have to be calibrated and which can be calculated."""
import ctypes, hashlib, itertools, json, os, subprocess, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
WHY = {'size': 'A drawing has no size.', 'strength': "The drawing says that it may be there. It doesn't say how strong it is.",
       'angle': 'Two patterns lie across each other, and nothing lines them up.', 'level': 'Only differences count, so nothing in the drawing marks the zero.',
       'shape': 'It can be stretched without changing what touches what.'}

class Setting:
    """One thing that can still be turned while the drawing stays as it is."""
    def __init__(s, id, name, value, unit='', why='strength', reason='', dim=(0, 0, 0, 0), add=False, step=None, where='each part', new=False, limit='', reading='', source='', si=None, shown=True, scale=1.0):
        assert why in WHY, why
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'})
class Number:
    def __init__(s, id, name, value=None, err=0.0, unit='', dim=(0, 0, 0, 0), add=False, good=0.0, source='', form='', kind='number'):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'})

def table(settings, law, ids, eps=1e-4):
    """How much each number moves when each setting is turned. Shares for shares, plain amounts for what can be nought."""
    d0 = {s.id: s.value for s in settings}; base = law(d0); J = np.zeros((len(ids), len(settings)))
    addn = {k for k in ids if k.startswith('x_') or k in ('qd', 'nd', 'q12', 'q23', 'q13', 'n12', 'n23', 'n13')}
    for j, s in enumerate(settings):
        h = s.step or eps; up, dn = dict(d0), dict(d0)
        h = h * s.scale if s.add else h
        if s.add: up[s.id] += h; dn[s.id] -= h
        else: up[s.id] *= np.exp(h); dn[s.id] *= np.exp(-h)
        a, b = law(up), law(dn)
        for i, k in enumerate(ids):
            if base.get(k) is None: J[i, j] = np.nan; continue
            J[i, j] = ((a[k] - b[k]) / (2*h) if (k in addn or base[k] == 0) else (np.log(abs(a[k])) - np.log(abs(b[k]))) / (2*h)) * (s.scale if s.add else 1.0)
    J[np.abs(J) < 1e-9] = 0
    return base, J

def movers(row, settings, grade):
    """settings that move a number: doubling one (or turning an angle by a radian) moves it by more than the grade"""
    return [s.id for s, x in zip(settings, row) if abs(x) * (1.0 if s.add else np.log(2)) > grade]
def grade_table(J, settings, grade):
    F = J.copy(); w = np.array([1.0 if s.add else np.log(2) for s in settings]); F[np.abs(F) * w <= grade] = 0
    return F
def in_span(rows, target, tol=1e-7):
    if np.abs(target).max() == 0: return True
    if len(rows) == 0: return False
    A = np.array(rows).T; n = np.linalg.norm(A, axis=0); A = A[:, n > 0] / n[n > 0]
    if A.shape[1] == 0: return False
    x, *_ = np.linalg.lstsq(A, target, rcond=1e-11)
    return np.linalg.norm(A @ x - target) < tol * max(1.0, np.linalg.norm(target))
def rank(M):
    if M.size == 0: return 0
    n = np.linalg.norm(M, axis=1, keepdims=True); n[n == 0] = 1; c = M / n
    m = np.abs(c).max(0); m[m == 0] = 1
    return int(np.linalg.matrix_rank(c / m, tol=1e-8))

def leftover(rows, target, w):
    """what the rows can't give of the target: the largest move left when any one setting is doubled (or an angle turned by a radian)"""
    t = target*w
    if len(rows) == 0: return float(np.abs(t).max()) if len(t) else 0.0
    A = (np.array(rows)*w).T; n = np.linalg.norm(A, axis=0); A = A[:, n > 0]/n[n > 0]
    if A.shape[1] == 0: return float(np.abs(t).max())
    x, *_ = np.linalg.lstsq(A, t, rcond=1e-11); return float(np.abs(A @ x - t).max())
def depends_on(rows, target):
    """The target as a mix of the rows: how much it moves when one row's number moves alone (shares for shares)."""
    A = np.array(rows).T; n = np.linalg.norm(A, axis=0); ok = n > 0; x = np.zeros(A.shape[1])
    y, *_ = np.linalg.lstsq(A[:, ok]/n[ok], target, rcond=1e-11); x[ok] = y/n[ok]; return x

# ---------------------------------------------------------------- all sets of up to 26 numbers, by brute force
_lib = None
def _c():
    global _lib
    if _lib is None:
        src = os.path.join(HERE, 'combos.c'); so = os.path.join(tempfile.gettempdir(), 'combos_%s.so' % hashlib.sha1(open(src, 'rb').read()).hexdigest()[:10])
        if not os.path.exists(so): subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', '-shared', '-fPIC', '-o', so, src, '-lm'])
        _lib = ctypes.CDLL(so)
    return _lib
def all_sets(M):
    """M: numbers by settings. For every one of the 2^n sets: how many further numbers follow? Returns totals.
    The cache only spares the same table from being counted twice."""
    n, m = M.shape
    if n == 0: return dict(sets=1, sets_that_give_more=0, by_size=[0], follows_most=0, seconds=0.0)
    nrm = np.linalg.norm(M, axis=1, keepdims=True); nrm[nrm == 0] = 1; A = M / nrm; mx = np.abs(A).max(0); keep = mx > 0; A = (A[:, keep] / mx[keep]).astype(np.float64); m = A.shape[1]
    if m == 0: A = np.zeros((n, 1)); m = 1
    key = hashlib.sha1(np.round(A, 9).tobytes() + bytes([n, m]) + open(os.path.join(HERE, 'combos.c'), 'rb').read()).hexdigest()
    cdir = os.path.join(tempfile.gettempdir(), 'combos_cache'); os.makedirs(cdir, exist_ok=True); f = os.path.join(cdir, key + '.json')
    if os.path.exists(f): return json.load(open(f))
    out = (ctypes.c_longlong * (2 + 64))(); sec = ctypes.c_double()
    A = np.ascontiguousarray(A)
    _c().sweep(A.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), n, m, out, ctypes.byref(sec))
    r = dict(sets=2**n, sets_that_give_more=int(out[0]), follows_most=int(out[1]), by_size=[int(x) for x in out[2:2+n+1]], seconds=float(sec.value))
    json.dump(r, open(f, 'w')); return r
def sample_sets(M, count=3000, seed=5):
    """The same question by rank, for all single numbers, all pairs, all sets that leave one or two out, and random ones."""
    n = len(M); rng = np.random.default_rng(seed)
    sets = [()] + [(i,) for i in range(n)] + list(itertools.combinations(range(n), 2))
    sets += [tuple(j for j in range(n) if j not in q) for q in [()] + [(i,) for i in range(n)] + list(itertools.combinations(range(n), 2))]
    sets = [s for s in dict.fromkeys(sets)]; exact = len(sets)
    if 2**n > count: sets += [tuple(np.flatnonzero(rng.random(n) < rng.random())) for _ in range(count)]
    res = {}
    for S in dict.fromkeys(sets):
        r = rank(M[list(S)]); more = sum(1 for k in range(n) if k not in S and rank(M[list(S) + [k]]) == r); res[S] = more
    return res
def one_set(M, S):
    """The brute force's answer for one set, to hold against the rank."""
    A = M.copy(); nrm = np.linalg.norm(A, axis=1, keepdims=True); nrm[nrm == 0] = 1; A = A / nrm; used = set()
    for i in S:
        j = int(np.argmax(np.abs(A[i])));
        if abs(A[i, j]) < 1e-7: continue
        A -= np.outer(A[:, j] / A[i, j], A[i])
    return sum(1 for k in range(len(A)) if k not in S and np.abs(A[k]).max() < 1e-7)
def smallest_sets(M, target, names, biggest=4, limit=6, tol=1e-7):
    """Smallest sets of numbers that give the target."""
    found = []; idx = [i for i in range(len(M))]
    # only numbers that share a setting with the target (directly or through others) can help
    need = np.abs(target) > 0; pool = set(); grow = True
    while grow:
        grow = False
        for i in idx:
            if i not in pool and np.any(np.abs(M[i][need]) > 0): pool.add(i); need = need | (np.abs(M[i]) > 0); grow = True
    pool = sorted(pool)
    if np.abs(target).max() == 0: return [()]
    for r in range(1, biggest + 1):
        for S in itertools.combinations(pool, r):
            if any(set(f) <= set(S) for f in found): continue
            if in_span([M[i] for i in S], target, tol):
                found.append(S)
                if len(found) >= limit: return [tuple(names[i] for i in f) for f in found]
        if len(pool) > 24 and r >= 3: break
    return [tuple(names[i] for i in f) for f in found]
