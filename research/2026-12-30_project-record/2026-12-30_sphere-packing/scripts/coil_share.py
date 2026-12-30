"""Is there a fault that only light's lag sees? Yes: coils in the wrong shares, at the right strength for each meter.
Kelvin's foam has seams of two sorts (round two corners and one middle of the cubes, or the other way round), alike by symmetry, so their coils have to be equal.
Here one sort's coils are f times the other's, and all are scaled until light's pace is right again. On the copy of the sweep's bench."""
import sys, copy, io, contextlib, numpy as np
sys.path.insert(0, 'bench'); import nets_copy as B
with contextlib.redirect_stdout(io.StringIO()): from lag_on_bench import lags, ex, step, six
net = B.kelvin(); sort = np.full(net.n, -1); sort[0] = 0                                  # corner or middle: a link through a six-sided wall always joins one of each
while (sort < 0).any():
    for i, j in zip(net.tail[six], net.head[six]):
        if sort[i] >= 0 and sort[j] < 0: sort[j] = 1-sort[i]
        if sort[j] >= 0 and sort[i] < 0: sort[i] = 1-sort[j]
one = np.array([sum(int(sort[net.tail[l]])+int(sort[net.head[l]]) for l, _, _ in lp) > 3 for lp in net.loops]); print('voxels of each sort', np.bincount(sort), ' seams of each sort', np.bincount(one.astype(int)))
def coils(f): n = copy.deepcopy(net); n.L = net.L*np.where(one, f, 1.0); n.L = n.L*B.light(n)['pace']**2; return n
print('one sort over the other   waves  pace      spread   idle    voltage at home   noise            lag, worst of three directions')
for f in (1.0, 1.1, 1.3, 2.0, 3.0):
    n = coils(f); l = B.light(n); p = B.push(n); w = []
    for d, e in ex['3:1'].items(): c2, a = lags(n, step, d); w += [q/r-1 for q, r in zip(sorted(a), sorted(e))]
    print(f"{f:23.1f}   {l['waves']}      {l['pace']:.6f}  {l['spread']:.0e}    {l['idle']:.0e}   {100*(p['home']/B.HOME['kelvin']-1):+.3f} percent    {100*(B.noise(n)/B.noise(net)-1):+.2f} percent   {100*max(w, key=abs):+.2f} percent")
