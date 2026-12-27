"""Q2522: walls that keep their tension on a fixed number of voxels that are stretched, put to the surveys of section 9UA (grow/gr_survey.py):
13 distances of DESI's second release and three numbers of the early sky. Such a level goes as (1+z)^1, w = -2/3. Also a steady level with a share of it."""
from wl_lib import *
sys.path.insert(0, os.path.join(HERE, '..', 'grow'))
import gr_survey as gs                                                                                        # noqa: E402

old = gs.total


def total(a_inv, om, orad, make, par):
    if make != 'share': return old(a_inv, om, orad, make, par)
    y = np.asarray(a_inv, float); ol = 1 - om - orad
    return om * y ** 3 + orad * y ** 4 + ol * (1 - par + par * y)


gs.total = total
gs.RDFIX = 147.09 / gs.rd_check()
out = []; three = [[0.30, 0.68, 0.0224]]
base, x0, e0, _ = gs.fit(('steady',), three)
say(out, 'steady level: chi2 %.2f for 16 numbers and 3 dials; matter %.4f, h %.4f' % (base, x0[0], x0[1]))
skin, x1, e1, _ = gs.fit(('power', 1.0), three)
say(out, 'Q2522 stretched walls, w = -2/3: chi2 %.2f, worse by %.1f; matter %.4f, h %.4f' % (skin, skin - base, x1[0], x1[1]))
c, x, e, _ = gs.fit(('power',), [[0.30, 0.68, 0.0224, 0.0]])
say(out, 'one constant w: %.3f +- %.3f, chi2 less steady\'s %.2f; w = -2/3 is %.1f errors away' % (-1 + x[3] / 3, e[3] / 3, c - base, (1 - 2 / 3 - x[3] / 3) / (e[3] / 3)))
cs, xs, es, _ = gs.fit(('share',), [[0.30, 0.68, 0.0224, 0.0]])
say(out, 'steady level with a share f of stretched walls today: f = %.3f +- %.3f, chi2 less steady\'s %.2f' % (xs[3], es[3], cs - base))
for name, ref in (('chi2 four above a steady level', base), ('chi2 four above the best share', cs)):
    a, b = max(xs[3], 0.), 1.
    for _ in range(22):
        m = (a + b) / 2
        a, b = (m, b) if gs.fit(('share', m), three)[0] - ref < 4 else (a, m)
    say(out, 'Q2522 largest share of today\'s level, %s: %.3f' % (name, a))
keep(out, 'wl_survey.txt')
