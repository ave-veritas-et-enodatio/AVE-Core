"""The sweep's T9 as it stands since version 4 (with the voltage at the charge's own place, and nothing may drive itself), against the two faults that used to slip past.
On the copy of its bench. The questions of T9 are copied from the sweep's tests.py (2026-12-30 17:20 UTC)."""
import sys, copy, multiprocessing as mp, numpy as np
sys.path.insert(0, 'bench'); import nets_copy as B
net = B.kelvin(); d = np.linalg.norm(net.vec, axis=1); six = d < 0.95*d.max()              # the 64 six-sided walls of 112, by their distance
def old_light(l): return l['waves'] == 2 and abs(l['pace']-1) < 1e-3 and l['spread'] < 1e-3
def old_push(p): return abs(p['power']-2) < 1e-2 and abs(p['strength']-1) < 1e-2
def home(p): return p['home']/B.HOME['kelvin']-1
def share(which):
    """the six-sided walls picked out by `which` carry twice the squares and not three times, at the right strength for each meter"""
    n = copy.deepcopy(net); n.C = n.C.copy(); n.C[which] *= 2/3; n.C *= np.trace(B.field_strength(net))/np.trace(B.field_strength(n)); return n
def link(a):
    """link a[0] wired to the voxel a[1] places further on"""
    n = copy.deepcopy(net); n.head = n.head.copy(); n.head[a[0]] = (n.head[a[0]]+a[1]) % n.n; l = B.light(n)
    if not old_light(l): return a, l['idle'], None                                         # the old questions catch it by light alone
    p = B.push(n); return a, l['idle'], home(p) if old_push(p) else None
def show(name, n):
    l, p = B.light(n), B.push(n); o = old_light(l) and old_push(p); new = l['idle'] < 1e-9 and abs(home(p)) < 1e-4
    print(f"{name:62s} pace {l['pace']:.6f} spread {l['spread']:.1e} idle {l['idle']:.0e} voltage at home {100*home(p):+.3f} percent | old questions: {'pass' if o else 'fail'} | the two new ones: {'pass' if new else 'fail'}")
if __name__ == '__main__':
    show("Kelvin's foam as it is", net); show('all 64 six-sided walls at 2 to 1', share(six))
    med = net.C > np.median(np.unique(np.round(net.C, 9))); print(f"  picking walls by the median of rounded values, as the sweep's own break did at 17:20 UTC, takes {med.sum()} of the {six.sum()}, because every value is shaken by 1e-7"); show('only those at 2 to 1', share(med))
    show('link 0 wired one voxel further', (lambda n: (setattr(n, 'head', np.where(np.arange(len(n.head)) == 0, (n.head+1) % n.n, n.head)), n)[1])(copy.deepcopy(net)))
    with mp.get_context('fork').Pool() as P: r = P.map(link, [(i, s) for s in (1, 5) for i in range(len(d))], 2)
    slip = [x for x in r if x[2] is not None]; idle = min(x[1] for x in r)
    print(f"every link wired wrong, one at a time, two ways each: {len(r)} faults, the old questions let {len(slip)} pass; 'nothing drives itself' reads {idle:.1f} at least on every one, so none passes now; the voltage at home alone would miss {sum(abs(x[2]) < 1e-4 for x in slip)} of the {len(slip)}")
