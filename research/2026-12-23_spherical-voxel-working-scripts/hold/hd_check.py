"""The library against the known numbers (sections 9UC, 9WC and the independent check), and its slopes against differences."""
from hd_lib import *
import time
P, L = bcc(2); n = len(P); ks = grid(2, L); F = Foam(P, np.zeros(n), L)
print('Kelvin box of 16: walls %d, seams %d, rooms %.6f to %.6f, wave numbers %d' % (F.m, F.nt, F.V.min(), F.V.max(), len(ks)))
fs = dict(light=lambda F, g=False: F.light(ks, grad=g), lightw=lambda F, g=False: F.lightw(ks, grad=g), plain=lambda F, g=False: F.plain(ks, grad=g),
          directA=lambda F, g=False: F.sea(ks, 'A', grad=g), directG=lambda F, g=False: F.sea(ks, 'G', grad=g),
          rowA=lambda F, g=False: F.sea(ks, 'A', row=ROW, grad=g), rowG=lambda F, g=False: F.sea(ks, 'G', row=ROW, grad=g), G1=lambda F, g=False: F.sea(ks, 'G', 1., grad=g))
d = .03
for k, f in fs.items():
    t = time.time(); e0 = f(F); e = [f(Foam(P + np.outer(np.eye(n)[0], (x, 0, 0)), np.zeros(n), L)) for x in (d, -d)]
    print('%-8s a voxel %8.3f   spring on one voxel, rooms as they come %8.2f   (%.2f s)' % (k, e0 / n, (e[0] + e[1] - 2 * e0) / d ** 2, time.time() - t))
r = np.random.default_rng(3); X = P + .06 * r.normal(size=P.shape); w = .05 * r.normal(size=n); F = Foam(X, w, L)
dX = r.normal(size=P.shape); dw = r.normal(size=n); h = 1e-5
print('slopes by formula against differences, on a shaken foam with unlike rooms (%.2f to %.2f):' % (F.V.min(), F.V.max()))
for k, f in fs.items():
    t = time.time(); E, (gX, gw) = f(F, True); t = time.time() - t
    num = (f(Foam(X + h * dX, w + h * dw, L)) - f(Foam(X - h * dX, w - h * dw, L))) / (2 * h); ana = (gX * dX).sum() + (gw * dw).sum()
    print('%-8s %.8f %.8f  sum of slopes by w %.1e, by place %.1e  (%.0f ms)' % (k, num, ana, gw.sum(), abs(gX.sum(0)).max(), 1e3 * t))
F2 = rooms(X, w, L, np.ones(n)); print('rooms made alike: %.1e off' % abs(F2.V - 1).max())
a, b = F.dV(); h = 1e-6; num = (Foam(X + h * dX, w + h * dw, L).V - Foam(X - h * dX, w - h * dw, L).V) / (2 * h)
print('slopes of rooms: off by %.1e' % abs(num - (np.einsum('ijk,jk->i', a, dX) + b @ dw)).max())
