"""Q2526, dust: a hair of a new voxel at a corner of Kelvin's foam (box of 16), light with whole lines, soap-film laws that pay each voxel for existing."""
from wl_lib import *
from wl_run import LAWS

out = []; X, L = hd.bcc(2); F = hd.Foam(X, np.zeros(16), L); ks = hd.grid(2, L)
y = F.y[np.argmin(np.linalg.norm(F.y - L.sum(0) / 2, axis=1))]; R2 = min(((F.P - y) ** 2).sum(1))
E0 = F.lightw(ks, tol=1e-8)
say(out, 'corner %s, %.4f from its four voxels; noise of the box %.4f' % (np.round(y, 3), np.sqrt(R2), E0))
say(out, ' width   room      walls   seams   noise | cost of the new voxel under', *['%-24s' % k for k in list(LAWS)[2:]])
for t in (.002, .005, .01, .02, .035, .05, .07, .1, .15, .2, .3, .4, .5):
    G = hd.Foam(np.vstack([X, y]), np.r_[np.zeros(16), -R2 + t], L); e = G.lightw(ks, tol=1e-8) - E0
    dA, dl = G.A.sum() - F.A.sum(), G.le.sum() - F.le.sum()
    say(out, '%.4f  %.2e  %+.4f %+.4f %+.3f |' % (G.V[-1] ** (1 / 3), G.V[-1], dA, dl, e), *['%-24.2f' % (N0 * (a * dA / A1 + l * dl / L1 - b) + e) for B, a, l, b in list(LAWS.values())[2:]])
keep(out, 'wl_dust.txt')
