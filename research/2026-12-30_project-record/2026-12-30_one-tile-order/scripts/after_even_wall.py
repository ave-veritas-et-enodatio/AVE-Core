"""After the audit, point 3. Claim to test: with walls as area over gap and coils as triangle area over seam length, LONG waves are alike in all
directions on ANY set of points: random ones, a squeezed crystal, an icosahedral order that has slid. Reason: every cell is closed, so the flux of an even
field through its walls adds up to nought; and the walls' areas times gaps add up to the volume, once for each direction. The same for seams round a link.
If that holds, the law of the links hides the direction and not the order: the parts sit in a space that is already alike all ways, and the law reads it off.
Same net builder and same reader as before (electric AND magnetic side). Read at two wave numbers, then taken to nought."""
import sys, inspect; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
src = inspect.getsource(N._from_points).replace('vol = box**3', 'vol = float(np.prod(box))').replace('def _from_points', 'def _boxed'); exec(src, N.__dict__)   # the same builder for a box with three unlike sides
def boxed(P, box, shake=1e-7, seed=0):
    box = np.array(box, float); P = np.array(P, float) + np.random.default_rng(seed).normal(0, shake * box.max(), np.shape(P)); n = N._boxed(P % box, box, 1.0, 1.0, 1.0, 'x'); n.C = np.maximum(n.C, 1e-14)
    return n, box / (box.prod() / len(P))**(1/3)
def long_waves(P, box, name, alike=False, **kw):
    net, side = boxed(P, box, **kw)
    if alike: net.C = np.ones_like(net.C); net.L = np.ones_like(net.L)
    b = Bench(net, box=side); b.pace2(); U = np.concatenate([np.eye(3), dirs(7)]); T = []
    for q in (0.04, 0.02): T.append([b.waves(u, q)[0] / q**2 for u in U])
    W = (4 * np.array(T[1]) - np.array(T[0])) / 3; m = np.trace(W, axis1=1, axis2=2).real / 2; g = np.hypot((W[:, 0, 0] - W[:, 1, 1]).real / 2, W[:, 0, 1].real)
    print(f"{name:66s} parts {net.n:4d}  pace^2 uneven by {(m.max()-m.min())/m.mean():.1e}, straight waves apart by {2*g.max()/m.mean():.1e}", flush=True)
which = sys.argv[1]
if which == 'random':
    for n, sd in ((24, 1), (48, 2)): long_waves(np.random.default_rng(sd).uniform(0, 4, (n, 3)), [4, 4, 4], f'{n} random points, never evened')
    P = np.random.default_rng(3).uniform(0, 4, (30, 3)) * [1, 1, .35]; long_waves(P, [4, 4, 4], '30 points crowded into a third of the box')
    P = np.random.default_rng(3).uniform(0, 4, (30, 3)) * [1, 1, .35]; long_waves(P, [4, 4, 4], '   the same with every link and every coil alike', alike=True)
    g = np.array([[i, j, k / 2] for i in range(3) for j in range(3) for k in range(6)], float); long_waves(g, [3, 3, 3], 'cubes squeezed to half their height', shake=1e-6)
if which == 'slid':
    for ps in (((2, 1),) * 3, ((1, 1), (2, 1), (2, 1)), ((2, 1), (2, 1), (1, 1))):
        X, w, box, S = approximant(ps); long_waves(X, box, f'icosahedral, fractions {ps}: ' + ('not slid' if len(set(ps)) == 1 else 'slid')); long_waves(X, box, '   the same with every link and every coil alike', alike=True)
