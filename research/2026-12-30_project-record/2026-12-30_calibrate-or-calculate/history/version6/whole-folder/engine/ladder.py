"""One sort of part for all particles (A10). On neat rows every particle had a share of its own at each stage, and we put it there.
Here all twelve share ONE loss at each stage, and only a whole count of stages tells them apart: what is left = (1 - w^2) w^count, times the amount at one part.
The step is 6 dB, as it stood in the first version. It is not turned to make anything fit, because that would be a search.
Known physics has the same ladder without parts: powers of one small number with whole counts (Froggatt and Nielsen, 1979)."""
from math import log, log10, sqrt
from engine import vacuum as V, software as S
import thelist as L
def counts(a=1e-31, keep=0.5, first=61):
    """whole counts of stages: the electron's as in the first version, the others at the rung next to what's read"""
    am = V.local(a)['amount']; return {k: first + round(log(am[k]/am['me'])/log(keep)) for k in S.WEIGHTS}
def solve(n, two=('me', 'mu')):
    """two weights set the two numbers that are left, the loss at a stage and the size of a part. Everything else then has to come out"""
    a, w = 1e-31, 0.5
    for _ in range(60):
        am = V.local(a)['amount']; w = (am[two[1]]/am[two[0]])**(1/(n[two[1]] - n[two[0]])); left = (1 - w*w)*w**n[two[0]]
        b = a*left/am[two[0]]; a, old = sqrt(a*b), a
        if abs(a/old - 1) < 1e-12: break
    return a, w
_memo = {}
def table(first=61):
    """what the ladder gives for each weight, next to what's read"""
    if first in _memo: return _memo[first]
    n = counts(first=first); a, w = solve(n); n = counts(a, w, first); am = V.local(a)['amount']; rung = -log(w); rows = []         # two counts at 6 dB set the loss, then every other weight goes to its nearest rung
    for k in S.WEIGHTS:
        give = (1 - w*w)*w**n[k]/am[k]; q = L.BY[k]; err = q['err']/q['value'] if q['state'] == 'measured' or k in ('nu2', 'nu3') else None
        rows.append(dict(id=k, count=n[k], ratio=give, rungs=log(give)/rung, used=k in ('me', 'mu'), hit=None if k in ('me', 'mu') or k == 'nu1' else bool(abs(give - 1) <= 3*err), luck=None if err is None or k in ('me', 'mu') else min(1.0, 6*err/rung)))
    free = [r for r in rows if not r['used'] and r['id'] != 'nu1']; span = max(n.values()) - min(n.values()) + 1
    _memo[first] = dict(size=a, loss_dB=-20*log10(w), keep=w, rows=rows, spread=sqrt(sum(r['rungs']**2 for r in free)/len(free)), dice=1/sqrt(12), worst=max(max(r['ratio'], 1/r['ratio']) for r in free), hits=sum(bool(r['hit']) for r in free), luck=sum(r['luck'] for r in free), tested=len(free), span=span, bits=len(rows)*log(span, 2)); return _memo[first]
if __name__ == '__main__':
    t = table()
    for r in t['rows']: print('%-8s %3d stages  gives %.3f of what is read  %+.2f rungs  hit %s' % (r['id'], r['count'], r['ratio'], r['rungs'], r['hit']))
    print({k: v for k, v in t.items() if k != 'rows'})
