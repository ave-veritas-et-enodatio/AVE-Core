"""After the second reading, 2026-12-30: what exactly makes long waves alike all ways on any points, and does it stay so for shorter ones?
Same points, three laws for a wall: its area over the distance between the two middles (one even stuff filling all the room), its area alone (slits of one thickness),
and all walls alike. Read off: the capacitance for each meter as a 3 by 3 table, its spread over directions. Then one step on: how far short waves differ by direction."""
import sys, numpy as np; sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
r = np.random.default_rng(11); P = r.random((24, 3)); P2 = r.random((48, 3)); P3 = np.concatenate([r.random((20, 3)) * [1, 1, .33], r.random((10, 3))])
def spread(net): e = np.linalg.eigvalsh(N.field_strength(net)); return (e.max() - e.min()) / e.mean()
for nm, p in (('24 at random', P), ('48 at random', P2), ('30, most in a third of the box', P3)):
    n = from_points(p, 1.0, 'x'); C = n.C.copy(); d = np.linalg.norm(n.vec, axis=1); out = []
    for law, c in (('area over distance', C), ('area alone (slits of one thickness)', C * d), ('all alike', np.where(C > 1e-9, 1.0, 1e-14))): n.C = c; out.append(f'{law} {spread(n):.1e}')
    n.C = C; g = np.einsum('l,li,lj->ij', C, n.vec, n.vec) / n.volume; print(f'{nm:32s} uneven by: ' + ', '.join(out) + f'   sum of strength x link x link over the volume misses 1 by {np.abs(g - np.eye(3)).max():.0e}', flush=True)
if len(sys.argv) > 1: study(from_points(P, 1.0, 'x'), '24 at random', qs=np.array([.1, .2, .3]), nd=10)
print("light's pace squared at long waves (k = 0.01 over the box), over 10 directions and both of its straight waves: (largest - smallest) / mean")
for nm, p in (('24 at random', P), ('48 at random', P2), ('30, most in a third of the box', P3)):
    n = from_points(p, 1.0, 'x'); C = n.C.copy(); d = np.linalg.norm(n.vec, axis=1); out = []
    for law, c in (('area over distance', C), ('area alone', C * d)):
        n.C = c; b = Bench(n); b.pace2(); w = []
        for u in dirs(10): W, _ = b.waves(u, 1e-2 / b.box.max()); w.append(np.linalg.eigvalsh((W + W.conj().T) / 2) * (b.box.max() / 1e-2)**2)
        w = np.array(w); out.append(f'{law}: all {np.ptp(w) / w.mean():.1e}, mean of the two waves {np.ptp(w.mean(1)) / w.mean():.1e}')
    print(f'   {nm:32s}', ' | '.join(out), flush=True)
