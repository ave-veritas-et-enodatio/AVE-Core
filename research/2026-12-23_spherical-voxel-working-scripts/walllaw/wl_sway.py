"""Added after the fixed lines, for line three: how fast do the foam's own longest waves run, if each voxel drags along MASS of light's noise (section 9WC)? Rows of 24 layers along
the cube's edge, face diagonal and corner line; sizes free. That inertia is the one of a voxel that moves alone. All voxels alike have none, so long waves run faster still.
A thing that is slower than all of these waves can shed none of them."""
from wl_grip import *

out = []; B = {n: Springs(n) for n in ('edge24', 'face24', 'corner24')}
def laws():
    yield 'light alone', {'light': 1.}
    for m, n in ((9, 7), (12, 6)): yield 'grip (%g, %g)' % (m, n), grip_parts(m, n)
    for k in (5., 10., 15., 20.): t = Tether(k); yield 'springy wall k = %g' % k, {'light': 1., 'skin': t.c[0], 'p-1': t.c[1], 'p-2': t.c[2]}
    for k in (3., 10.): yield 'favorite room, %g N' % k, {'light': 1., 'room': N0 * k}
    for a in (1., 2., 5., 7.): yield 'film %g, sealed vapor' % a, {'light': 1., 'skin': N0 * a / A1, 'room': N0 * (2 * a - 1) / 3}
say(out, 'speeds of the longest wave in each row over the pace of light: two sideways, one pushing; and the lowest beat of all waves with a wave number under 1/12 of a turn a layer')
for name, parts in laws():
    row = []
    for z in B.values():
        q2 = (z.q ** 2).sum(1); i = q2.argmin(); D = z.total(parts); D = .5 * (D + np.swapaxes(D.conj(), 1, 2)); K = D[:, :3, :3] - np.einsum('qa,qb->qab', D[:, :3, 3], D[:, 3, :3]) / D[:, 3, 3].real[:, None, None]
        c = np.sqrt(np.maximum(np.linalg.eigvalsh(K[i]) / MASS / q2[i], 0)); row.append((np.sqrt(q2[i]), *c))
    say(out, '%-22s' % name, *['| q %.3f: %5.2f %5.2f %6.2f ' % r for r in row], '| slowest %.2f' % min(r[1] for r in row))
keep(out, 'wl_sway.txt')
