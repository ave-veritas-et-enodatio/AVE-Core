"""Q1856, which decides, and Q1857: two electrons, strengths of all ring moves and steps at random. Is the lowest level single, does an extra minus put in by hand lift it, and which spin has it?
Use: ht_two.py size make first last (draws first to last-1; steps at 0.3, 1 and 3 of the ring moves in turn)"""
from ht_common import *
import time
size, make, d0, d1 = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); t0 = time.time(); F = Foam(size, make).space(places(size, 2)).build(); S = F.spins() if make in 'AB' else None; rows = []
def spin(v): return float(sum(np.linalg.norm(M@v)**2 for M in S)) if S else None                       # S(S+1): 0 for spins opposite, 2 for spins alike
for d in range(d0, d1):
    rng = np.random.default_rng([1856, size, ord(make), d]); t = (.3, 1., 3.)[d % 3]; g = rng.uniform(.5, 1.5, len(F.se)); w = t*rng.uniform(.5, 1.5, len(F.w))
    e, v, e2 = first_two(F.H(g, w)); x, y, x2 = first_two(F.H(g, w, extra=True)); z = first_two(F.H(g, -w, extra=True))[0]
    rows.append(dict(draw=d, steps=t, lowest=e, next=e2, spin=spin(v), extra=x, extra_next=x2, extra_spin=spin(y), extra_other_sign=z, lift=(min(x, z)-e)/-e, lift_same_sign=(x-e)/-e))
f = lambda k: [r[k] for r in rows]; gap = [(r['next']-r['lowest'])/-r['lowest'] for r in rows]
print('%d voxels, make %s, %d states, draws %d to %d: next level up by %.3f to %.3f of the depth of the lowest; an extra minus lifts it by %.3f to %.3f, under 0.05 in %d' % (size, make, F.D, d0, d1-1, min(gap), max(gap), min(f('lift')), max(f('lift')), sum(x < .05 for x in f('lift'))), end='')
if S: print('; S(S+1) of the lowest at most %.0e; with the extra minus, by strength of steps: %s' % (max(f('spin')), {t: sorted({round(r['extra_spin'], 3) for r in rows if r['steps'] == t}) for t in (.3, 1., 3.)}), end='')
print(' | %.0f s' % (time.time()-t0), flush=True); save('two_%d%s_%d' % (size, make, d0), dict(states=F.D, rows=rows))
