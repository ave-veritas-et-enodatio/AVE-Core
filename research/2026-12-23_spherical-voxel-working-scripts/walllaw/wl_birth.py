"""Q2532 and after: how a new voxel gets in under a law with a favorite size. Kelvin's foam, box of 16; the box may grow.
corner  it swells in at a corner. Its room is held at each step exactly (its size number is worked out so), everything else slides downhill.
split   a voxel parts into two halves of one size. The way between their middles is held at each step, everything else slides downhill.
Cost against the 16 voxels alone. Whole lines on the walls all the way: the quick noise comes out far too low where several tiny walls sit together.
Each step may move the others by a quarter of a spacing at most, so that the foam stays Kelvin's and does not slide into another one.
held    the same with nobody giving way: an upper limit, and all that can be said where the foam itself gives way under the law.
usage: wl_birth.py corner|split LAW | wl_birth.py held"""
import time
from wl_other import *

K0 = np.array([.25, .25, .25])


def unpack(p, X0, w0, L0):
    n = len(X0); u, w, e = p[:3 * n].reshape(n, 3), w0 + p[3 * n:4 * n], p[4 * n:]
    M = np.eye(3) + np.array([[e[0], e[3], e[4]], [e[3], e[1], e[5]], [e[4], e[5], e[2]]]); return (X0 + u) @ M, w, L0 @ M, M


def with_room(X, w, L, room):
    """the cut in which the last voxel has just this room: its size number by Newton's way on the cube root of the room, between bounds that close in"""
    w = w.copy(); lo, hi = -np.inf, np.inf
    for _ in range(60):
        try: F = hd.Foam(X, w, L); v = F.V[-1]
        except (AssertionError, KeyError, ValueError, IndexError, np.linalg.LinAlgError): v = 0.
        if v > 0 and abs(v / room - 1) < 1e-7: return F
        lo, hi = (max(lo, w[-1]), hi) if v < room else (lo, min(hi, w[-1]))
        if v > 1e-9: q = np.zeros(len(X)); q[-1] = 1.; d = slopes(F, EV=q)[1][-1]; new = w[-1] + 3 * v ** (2 / 3) * (room ** (1 / 3) - v ** (1 / 3)) / max(d, 1e-12)
        else: new = w[-1] + .004
        new = np.clip(new, w[-1] - .1, w[-1] + .1)
        if not lo < new < hi: new = .5 * (lo + hi) if np.isfinite(lo + hi) else (lo + .004 if np.isfinite(lo) else hi - .004)
        w[-1] = new
    raise ValueError('no cut with that room')


def relax(law, X0, w0, L0, room=None, way=None, it=25, z0=None, inch=.03):
    """downhill in places, sizes and box. room: that of the last voxel is held; way: the step from the voxel before the last to the last is held (a vector)"""
    n = len(X0); last = {}; state = dict(w=w0[-1], z=z0)
    def f(q):
        p = inch * q
        if way is not None: p = p.copy(); p[3 * n - 3:3 * n] = p[3 * n - 6:3 * n - 3]          # the last voxel rides along with the one before it
        try:
            X, w, L, M = unpack(p, X0, w0, L0)
            if room is not None: w[-1] = state['w']; F = with_room(X, w, L, room)
            else: F = hd.Foam(X, w, L)
        except (AssertionError, KeyError, ValueError, IndexError, QhullError, np.linalg.LinAlgError): return 1e9, np.zeros_like(p)
        if F.V.min() < 1e-9: return 1e9, np.zeros_like(p)
        E, dlC, EK, z = noise(F, K0 @ (2 * np.pi * np.linalg.inv(F.L))[None], tol=1e-7, z0=state['z']); E += law.cost(F); part = law.parts(F); C = np.maximum(F.A / F.l, 1e-10)
        EC = dlC * (F.A / F.l > 1e-10); gX, gw, T = slopes(F, EA=EC / F.l + part.get('EA', 0), El=-EC * F.A / F.l ** 2 + part.get('El', 0), Ele=EK / F.ar, Ear=-EK * F.le / F.ar ** 2, EV=part.get('EV'), box=True)
        if room is not None:
            h = np.zeros(n); h[-1] = 1.; hX, hw, hT = slopes(F, EV=h, box=True); lam = gw[-1] / hw[-1]; gX, gw, T = gX - lam * hX, gw - lam * hw, T - lam * hT; state['w'] = F.w[-1]
        inv = np.linalg.inv(M); T = inv.T @ T; T = .5 * (T + T.T); gX = gX @ M.T; state['z'] = z
        if way is not None: gX[-2] += gX[-1]; gX[-1] = 0.
        if E < last.get('E', 1e99): last.update(F=F, E=E, z=z)
        return E, inch * np.r_[gX.ravel(), gw, T[0, 0], T[1, 1], T[2, 2], 2 * T[0, 1], 2 * T[0, 2], 2 * T[1, 2]]
    far = [(-.25 / inch, .25 / inch)] * (3 * n) + [(-.3 / inch, .3 / inch)] * n + [(-.08 / inch, .08 / inch)] * 6
    minimize(f, np.zeros(4 * n + 6), jac=True, method='L-BFGS-B', bounds=far, options=dict(maxiter=it, maxfun=it, maxcor=20)); return last['E'], last['F'], last['z']


def whole(F, law): return noise(F, hd.grid(2, F.L), tol=1e-7)[0] + law.cost(F)


def held_table():
    out = []; X, L = hd.bcc(2); F0 = hd.Foam(X, np.zeros(16), L); y = F0.y[np.argmin(np.linalg.norm(F0.y - L.sum(0) / 2, axis=1))]; R2 = min(((F0.P - y) ** 2).sum(1)); names = ('grip86', 'grip97', 'spring5', 'spring10', 'spring20', 'room3', 'room10')
    n0 = noise(F0, hd.grid(2, L), tol=1e-8)[0]; say(out, 'a new voxel at a corner, nobody gives way: noise and cost in beats\n width   room     noise  |', *['%-9s' % k for k in names]); top = np.full(len(names), -1e9)
    for t in (.001, .003, .007, .012, .02, .03, .04, .055, .075, .1, .15, .2, .25, .3, .35, .4, .5):
        F = hd.Foam(np.vstack([X, y]), np.r_[np.zeros(16), -R2 + t], L); e = noise(F, hd.grid(2, L), tol=1e-7)[0] - n0; c = np.array([e + LAW[k].cost(F) - LAW[k].cost(F0) for k in names]); top = np.maximum(top, c)
        say(out, '%.4f  %.2e %+6.2f |' % (F.V[-1] ** (1 / 3), F.V[-1], e), *['%+9.2f' % x for x in c])
    say(out, 'highest               |', *['%+9.2f' % x for x in top]); keep(out, 'wl_birth_held.txt')


if __name__ == '__main__' and sys.argv[1] == 'held': held_table()
elif __name__ == '__main__':
    kind, name = sys.argv[1:3]; law = LAW[name]; out = []; X, L = hd.bcc(2); F0 = hd.Foam(X, np.zeros(16), L); base = whole(F0, law); one = noise(F0, K0 @ (2 * np.pi * np.linalg.inv(L))[None], tol=1e-8)[0] + law.cost(F0)
    say(out, '%s, %s: the 16 voxels alone cost %.3f beats with 8 wave numbers, %.3f with one' % (name, kind, base, one)); path = area = 0.; old = z = None; top = (-1e9, None); t0 = time.time(); e_old = None; more = {}
    if kind == 'corner':
        y = F0.y[np.argmin(np.linalg.norm(F0.y - L.sum(0) / 2, axis=1))]; R2 = min(((F0.P - y) ** 2).sum(1)); Xs, ws, Ls = np.vstack([X, y]), np.r_[np.zeros(16), -R2 + .002], L; steps = (2e-6, 1.5e-5, 4e-5, 1e-4, 3e-4, 1e-3, 3e-3, .01, .025, .045, .07, .1, .14, .19, .24, .3, .37, .45, .55, .7, .85, 1., None)
    else:
        d = np.array([.011, -.007, .004]) + np.ones(3) / 3 ** .5; d /= np.linalg.norm(d); Xs, ws, Ls = np.vstack([np.delete(X, 8, 0), X[8] - .01 * d, X[8] + .01 * d]), np.zeros(17), L; steps = (.02, .05, .1, .2, .3, .45, .6, .75, None)
    for s in steps:
        if kind == 'corner':
            if s is not None: more['room'] = s
            else: more = {}
            if s is not None: held = whole(with_room(Xs, ws, Ls, s), law) - base            # before anybody gives way
        else:
            more = {} if s is None else dict(way=d)
            if s is not None: m = .5 * (Xs[-1] + Xs[-2]); Xs = Xs.copy(); Xs[-2], Xs[-1] = m - .5 * s * d, m + .5 * s * d; held = whole(hd.Foam(Xs, ws, Ls), law) - base
        E, F, z = relax(law, Xs, ws, Ls, z0=None, it=80 if s is None else 25, **more); e = whole(F, law) - base; q = E - one; Xs, ws, Ls = F.X, F.w - F.w[:-2].mean(), F.L
        if old is not None:                                                      # how far the voxels have to move, and the share of the way under the rim
            du = F.X @ np.linalg.inv(F.L) - old.X @ np.linalg.inv(old.L); du -= np.round(du); du = du @ F.L; ds = np.sqrt((du[:16] ** 2).sum()); path += ds; area += ds * np.sqrt(2 * MASS * max(.5 * (e + e_old), 0.))
        old, e_old = F, e; top = max(top, (e, s)) if s is not None else top; mine = (F.i == F.n - 1) | (F.j == F.n - 1); X16 = F.X[:16] @ np.linalg.inv(F.L) @ L - X; X16 -= L[0, 0] * np.round(X16 / L[0, 0]); X16 -= X16.mean(0)
        say(out, '%s %-6s cost %+7.2f beats (one wave number %+7.2f, before the others give way %+7.2f): noise %+7.2f, law %+7.2f; its room %.5f, %d walls over 0.01, nearest %.3f; whole room %.3f; farthest of the others %.3f from its place; %.0f s'
            % ('its room' if kind == 'corner' else 'middles apart', s, e, q, held, e - law.cost(F) + law.cost(F0), law.cost(F) - law.cost(F0), F.V[-1], (F.A[mine] > .01).sum(), F.l[mine].min(), F.V.sum(), np.linalg.norm(X16, axis=1).max(), time.time() - t0))
    say(out, 'rim %.1f beats, %.0f J, at %s; at the end %+.2f beats; way under the rim 2 x %.2f' % (top[0], top[0] * BEAT, top[1], e, area)); keep(out, 'wl_birth_%s_%s.txt' % (kind, name))
