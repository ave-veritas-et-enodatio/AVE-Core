"""The bulk hand of the one-shape order on a 16-cube-wide block, a few directions at a time. Also the mirror test: the
same block and the same strengths seen in a mirror must give the opposite hand."""
import sys, json, time; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from chair_light import *
if __name__ == '__main__':
    seed, m, part, of = map(int, sys.argv[1:5]); mirror = len(sys.argv) > 5
    r = np.random.default_rng(seed); cap = 2.0**r.uniform(-1, 1, (7, 6)); coil = 2.0**r.uniform(-1, 1, (7, 12)); t0 = time.time()
    a, p, _ = labels(m, seed_cell=int(r.integers(7)), seed_turn=int(r.integers(24))); b = build(a, p, cap, coil, 'x')
    if mirror:                                                            # reflect x -> -x: same links and coils, places mirrored
        net = b.net; net.vec = net.vec * np.array([-1, 1, 1]); net.shift = net.shift * np.array([-1, 1, 1])
        net.loops = [[(l, s, np.array(q) * np.array([-1, 1, 1])) for l, s, q in lp] for lp in net.loops]; b = Bench(net, box=b.box, at=b.x * np.array([-1, 1, 1]))
    b.lift = 1.0; U = dirs(8, 7)
    for i, u in enumerate(U):
        if i % of != part: continue
        if mirror: u = u * np.array([-1, 1, 1])
        t1 = time.time(); x = tensor(b, U=[u])[0]; W = x[:3]; g = np.hypot((W[0] - W[1]) / 2, W[2]); mean = (W[0] + W[1]) / 2
        print(json.dumps(dict(seed=seed, m=m, mirror=mirror, i=i, pace2=float(mean), split0=float(2 * g / mean), hand=float(x[3] / mean / 2), sec=round(time.time() - t1, 1))), flush=True)
