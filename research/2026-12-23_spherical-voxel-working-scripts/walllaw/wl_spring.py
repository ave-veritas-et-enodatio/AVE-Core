"""Added after the fixed lines: the laws that hold, in joules, and what is stored where in one voxel of Kelvin's foam at rest. Light's noise with whole lines."""
from wl_other import *

out = []; F = KEL['F']; hx = F.A > .3; A6, l6, A4, l4 = F.A[hx].mean(), F.l[hx].mean(), F.A[~hx].mean(), F.l[~hx].mean()
say(out, 'a voxel has 4 six-sided walls of area %.4f that span %.4f, and 3 four-sided ones of %.4f that span %.4f; light\'s noise %.4f beats, %.0f J' % (A6, l6, A4, l4, NW, NW * BEAT))
say(out, '  k     S   favorite length   stretched at rest by (six, four)   one six-sided wall 10 per cent off that length   stored in a voxel\'s walls, beats: at the favorite length, by the stretch, sum')
for k in (4., 5., 7., 10., 15., 19., 20.):
    t = Tether(k, NW); c0, c1, c2 = t.c; l0 = -c1 / 2 / c2; low = c0 - c2 * l0 * l0; a, b = low * F.A.sum() / F.n, (F.A * c2 * (F.l - l0) ** 2).sum() / F.n
    say(out, '%4g  %5.1f    %.3f            %3.0f %% and %3.0f %%                   %5.0f J                          %+7.2f  %+6.2f  %+7.2f   %+6.0f J  %+6.0f J  %+6.0f J' % (k, t.S, l0, 100 * (l6 / l0 - 1), 100 * (l4 / l0 - 1), A6 * c2 * (.1 * l6) ** 2 * BEAT, a, b, a + b, a * BEAT, b * BEAT, (a + b) * BEAT))
for k in (8 / 3, 3., 10.):
    e = lambda v: NW * (-1 + (v - 1) / 3 + k * (v - 1) ** 2 / 2); v0 = 1 - 1 / (3 * k); say(out, 'favorite room %.2f N: it likes a room of %.3f best and is swollen by %.0f %%; stored %+.2f there and %+.2f by the swelling; a hair of a voxel costs %+.2f; a voxel with 10 per cent more room %+.2f beats, %.0f J, over rest with the noise counted in'
        % (k, v0, 100 * (1 / v0 - 1), e(v0), e(1.) - e(v0), e(0.), e(1.1) - e(1.) + NW * (1.1 ** (-1 / 3) - 1), (e(1.1) - e(1.) + NW * (1.1 ** (-1 / 3) - 1)) * BEAT))
for a in (.8, .85, .9, 1., 2., 5., 7., 8.):
    for q, tag in ((0., 'at one temperature'), (1 / 3, 'a trapped wave')):
        b = Bubble(a, q); own = b.T / q if q else None; e = NW * (a * 1.1 ** (2 / 3) + b.push(np.array(1.1)) - b.b + 1.1 ** (-1 / 3)); say(out, 'film a = %.2f, sealed vapor %-18s: the film holds %6.0f J a voxel and pulls with %.1e N/m; light\'s noise %.0f J; %s the price gives back %6.0f J; a voxel with 10 per cent more room %4.0f J over rest'
            % (a, tag, a * NW * BEAT, a * NW * BEAT / A1 / S ** 2, NW * BEAT, 'the wave holds %6.0f J;' % (own * NW * BEAT) if q else 'the vapor\'s own heat is left out;', (b.b + (own or 0)) * NW * BEAT, e * BEAT))
need = np.log(299792458. / S / (3 * 2.1843e-18)); say(out, 'a new voxel for each one in 1/(3 H0): one try in e^%.1f has to get through, at one try a beat' % need); keep(out, 'wl_spring.txt')
