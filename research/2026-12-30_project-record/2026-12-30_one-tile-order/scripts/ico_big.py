"""The same reading for a larger icosahedral box, a few directions at a time (so that it runs in parallel).
Pace at long waves is exactly 1 by the wall rule, so two wave numbers give the (ks)^2 and (ks)^4 parts."""
import sys, json, time; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts')
from nets3d import *
import pickle, os
t = (1 + 5**.5) / 2
D = {'2-fold x': (1, 0, 0), '2-fold y': (0, 1, 0), '2-fold z': (0, 0, 1), '5-fold': (0, 1, t), '5-fold b': (1, t, 0), '3-fold': (1, 1, 1), '3-fold b': (0, 1 / t, t), '2-fold skew': (t, 1 / t, 1), 'edge': (1, 1, 0), 'edge b': (1, -1, 0), 'any a': (1, 2, 3), 'any b': (3, -1, 2)}
if __name__ == '__main__':
    p, q, win, part, of = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    f = f'/tmp/work/out/ico_{p}{q}{win}.pkl'
    if not os.path.exists(f):
        X, w, box, S = approximant(((p, q),) * 3, *(('brick',) if win == 'brick' else ('ball', 1.17))); net = from_points(X, box[0], 'x'); pickle.dump(net, open(f + str(part), 'wb')); os.replace(f + str(part), f)
    net = pickle.load(open(f, 'rb')); b = Bench(net); b.lift = 1.0; s = b.s; side = b.box.max() / s; top = min(0.24, 1.6 / side)
    for i, (nm, u) in enumerate(D.items()):
        if i % of != part: continue
        t0 = time.time(); u = np.array(u) / np.linalg.norm(u); r = []
        for x in (top / 2, top): m, sp_, h = read(b.waves(u, x / s)[0], x / s, s); r.append(((1 - m) / x**2, sp_ / x**2, h / x))
        B = (4 * r[0][0] - r[1][0]) / 3; S2 = (4 * r[0][1] - r[1][1]) / 3
        print(json.dumps(dict(net=f'{p}/{q} {win}', parts=net.n, links=len(net.tail), dir=nm, u=list(map(float, u)), B=B, split=S2, hand=r[1][2], fourth=(r[0][0] - r[1][0]) / (0.75 * top**2), sec=round(time.time() - t0, 1))), flush=True)
