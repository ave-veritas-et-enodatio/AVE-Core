"""The still bench (version 8): hold a charge still, hold a ring of current still, send a wave, and read off what stands and what runs.

A net is links with a capacitor each and loops with a coil each (engine/nets.py). Its law: C dv/dt = - K+ i + (current from outside), L di/dt = K v, with K the wiring of links into loops.
Nobody knows from the law which of the two is the spring. Read one way the voltage is the strain (a wall holds a charge that stands aside) and the current is the motion.
Read the other way round the voltage is the motion (a wheel in each wall that turns) and the current is the strain (a spring round each seam). The bench does both.
  shares()   one place in the space of waves: the energy of a held charge, a held ring and a wave, and does each come home when it's run backward
  ring()     the field of one ring of current, by distance and direction (what push() does for a charge)
  weber()    Weber and Kohlrausch on a net: a still charge, a still ring and a wave give one number, and it has to be 1
  pushes()   do two like sources push apart? Once if the lines are a strain (or a spin), once if they are a stream, and both again by what crosses the plane between them
  rings()    two rings alike, once as currents and once as whirls in a plain stream (Kelvin's paradox), each with either of its two amounts held
  gyrators() the counter-case of the pair rule: every coil taken out, and a gyrator with a second capacitor put in its place
  heavy()    the same net with a level at its parts that costs something to turn from place to place (what the 174 GeV does to the W and the Z): how many waves, with which rest beat, at which pace
  bends()    six ways to stretch space, if only bending it costs something (gravity's waves): how many cost nothing, how many less than nothing, how many are left
"""
import numpy as np
from math import pi, sqrt
from engine import nets as N
LOSS = 0.0                                                                                  # share of a current that a seam burns in one unit of time. Nought on every net here
class Fault(Exception): pass                                                                # a net that this bench can't do, and why

def _grad(net, ph):
    D = np.zeros((len(net.tail), net.n), complex); l = np.arange(len(net.tail))
    np.add.at(D, (l, net.tail), -1); np.add.at(D, (l, net.head), np.exp(1j*net.shift @ ph)); return D
def _held(net, K, D):
    """one charge on part 0 and one ring round loop 0, both held: their voltages, their currents, and the current from outside that keeps the ring up"""
    src = np.zeros(net.n, complex); src[0] = 1
    v = D @ np.linalg.solve(D.conj().T @ (net.C[:, None]*D), src)                            # the voltage is a slope of one level, so round any loop it adds up to nought
    J = K.conj().T[:, 0]; CD = net.C[:, None]*D
    a = np.linalg.solve(K.conj().T @ (K/net.L[:, None]) + CD @ CD.conj().T, J)              # the second part only lifts out what renames the phases. J has none of it
    return v, (K @ a)/net.L, J, a
def _steps(fastest, t):
    """as many steps as the net's own fastest beat asks for (a fifth of a radian each, and from two on they blow up), and at least 1,500 (after the one-tile thread, whose walls without area beat too fast for a fixed number)"""
    n = max(1500, int(np.ceil(5*fastest*t)))
    if n > 20000: raise Fault("its fastest beat is %.0f times light's pace over one part's width, too fast to be stepped here. So some wall has next to no area. Move the parts a little, or take that wall out" % fastest)
    return n
def _go(net, K, v, i, J, t, steps):
    """step the net's own law for a time t, currents and voltages by turns. Loss included, if there's any"""
    h = t/steps; Kd = K.conj().T
    v = v + h/2*(J - Kd @ i)/net.C
    for s in range(steps):
        i = (i + h*(K @ v)/net.L)*(1 - LOSS*h); v = v + (h if s < steps - 1 else h/2)*(J - Kd @ i)/net.C
    return v, i
def shares(net, k=(0.7, -0.4, 0.9), t=3.0):
    """All energies as shares. walls: in the capacitors, seams: in the coils. starts: how strongly a held charge sets a current going, over what the same voltages would do if they went round. keeps: how much
    of the outside current a held ring leaves over to charge the walls. home: how far a stirred net is from its start after it has run for a time, been turned and run back, with the currents turned and with the voltages turned.
    other: the same held charge and held ring read the other way round, stepped as wheels and springs: the share that runs, and how far the wheel or the spring is from where it should be"""
    ph = np.array(k, float); K = N.curl(net, ph); D = _grad(net, ph); Kd = K.conj().T
    walls = lambda v: float(np.sum(net.C*np.abs(v)**2))/2; seams = lambda i: float(np.sum(net.L*np.abs(i)**2))/2
    w = 1/np.sqrt(net.C); A = (w[:, None]*(Kd @ (K/net.L[:, None])))*w[None]; b2, U = np.linalg.eigh(A); steps = _steps(sqrt(b2[-1]), t); v, i, J, a = _held(net, K, D)
    starts = float(np.linalg.norm(K @ v)/(np.linalg.norm(np.abs(K) @ np.abs(v)))); keeps = float(np.linalg.norm(J - Kd @ i)/np.linalg.norm(J))
    v1, i1 = _go(net, K, v, np.zeros(len(net.L), complex), 0, t, steps); v2, i2 = _go(net, K, np.zeros(len(net.C), complex), i, J, t, steps)       # let both run for a while: nothing may change
    charge = dict(walls=walls(v1)/(walls(v1) + seams(i1)), seams=seams(i1)/(walls(v1) + seams(i1)), starts=starts, moved=float(np.linalg.norm(v1 - v)/np.linalg.norm(v)))
    ring = dict(walls=walls(v2)/(walls(v2) + seams(i2)), seams=seams(i2)/(walls(v2) + seams(i2)), keeps=keeps, moved=float(np.linalg.norm(i2 - i)/np.linalg.norm(i)))
    wave = []
    for q in (net.n, net.n + 1):                                                             # the first n cost nothing, the next two are light
        u = w*U[:, q]; c = (K @ u)/net.L/(1j*sqrt(b2[q])); wave.append(walls(u)/(walls(u) + seams(c)))
    g = np.random.default_rng(5); r = lambda n: g.normal(size=n) + 1j*g.normal(size=n); v0, i0 = r(len(net.C)), r(len(net.L)); home = []
    size = sqrt(walls(v0) + seams(i0))
    for sv, si in ((1, -1), (-1, 1)):
        x, y = _go(net, K, v0, i0, 0, t, steps); x, y = _go(net, K, sv*x, si*y, 0, t, steps); x, y = sv*x, si*y; home.append(sqrt(walls(x - v0) + seams(y - i0))/size)
    # the same net with the names traded: a wheel of inertia C in each wall, turned by an angle, and a spring of stiffness 1/L round each seam that feels how far the wheels round it are turned
    def wheels(q, p, push):
        h = t/steps
        for _ in range(steps):
            p = p + h/2*(push - Kd @ ((K @ q)/net.L)); q = q + h*p/net.C; p = p + h/2*(push - Kd @ ((K @ q)/net.L))
        return q, p
    e = lambda q, p: (float(np.sum(np.abs(p)**2/net.C))/2, float(np.sum(np.abs(K @ q)**2/net.L))/2)
    q, p = wheels(np.zeros_like(v), net.C*v, 0); m, s = e(q, p); c2 = dict(runs=m/(m + s), energy=(m + s)/walls(v), off=float(np.linalg.norm(q - t*v)/np.linalg.norm(t*v)))      # held charge: the wheels turn steadily, and no spring feels it
    q, p = wheels(a, np.zeros_like(a), J); m, s = e(q, p); r2 = dict(runs=m/(m + s), energy=(m + s)/seams(i), off=float(np.linalg.norm(q - a)/np.linalg.norm(a)))                 # held ring: the wheels stand, turned a little further from wall to wall
    return dict(charge=charge, ring=ring, wave=wave, home=home, other=dict(charge=c2, ring=r2))

def window(net):
    """How far out a ring's field is read, in parts' widths. Close by a net still shows its directions, by as much as its short waves lag differently from one to the next, and that fades as one over distance squared.
    So from 9 on for a net as uneven as neat cubes, from nearer or further by the root of it for others, never from nearer than 3 and never from further than 12. The net's name has no say (the one-tile thread's find)"""
    q = 18*N.uneven(net); return round(min(12.0, max(3.0, 9*sqrt(q))), 1) if np.isfinite(q) else 3.0
def ring(net, reach=None, near=None, far=None):
    """One ring of current round loop 0, and the flux through every other loop from the coils alone. Read from `near` to twice as far, and the box is laid side by side until it's about eight times as wide.
    Returns the power with which the field falls, the strength over what a small ring gives, (coil strength/4 pi)(3(m r)r - m)/r^3, and how much of the field this pattern leaves over."""
    near = near or window(net); far = far or 2*near; reach = reach or 8*near
    box = N._cell(net); n = max(4, int(np.ceil(reach/box.max()/2))*2); k1 = 2*pi*np.arange(n)/n; m, loops = len(net.tail), len(net.loops)
    ks = np.stack(np.meshgrid(k1, k1, k1, indexing='ij'), -1).reshape(-1, 3); F = np.zeros((n**3, loops), complex)
    L = np.array([(r, l, sg) + tuple(s) for r, lp in enumerate(net.loops) for l, sg, s in lp], float); r_, l_ = L[:, 0].astype(int), L[:, 1].astype(int)
    half = np.array([i for i, k in enumerate(np.ndindex(n, n, n)) if k <= tuple((-np.array(k)) % n)])                                     # the other half is its mirror image
    pair = np.array([(a, b, x*y/net.L[r]) + tuple(np.asarray(t) - np.asarray(s)) for r, lp in enumerate(net.loops) for a, x, s in lp for b, y, t in lp], float); at = (pair[:, 0]*m + pair[:, 1]).astype(int)      # what each loop ties together: two of its links at a time
    end = [[(l, -1.0, np.zeros(3, int)) for l in np.flatnonzero(net.tail == p)] + [(l, 1.0, net.shift[l]) for l in np.flatnonzero(net.head == p)] for p in range(net.n)]
    more = np.array([(a, b, x*y*net.C[a]*net.C[b]) + tuple(s - t) for q in end for a, x, s in q for b, y, t in q], float); pair = np.concatenate([pair, more]); at = np.concatenate([at, (more[:, 0]*m + more[:, 1]).astype(int)])      # and what lifts out the patterns that only rename the phases, part by part
    order = np.argsort(at, kind='stable'); pair, at = pair[order], at[order]; first = np.flatnonzero(np.r_[True, at[1:] != at[:-1]]); spots = at[first]; source = net.loops[0]
    batch = 256 if m < 200 else 32
    for a in range(0, len(half), batch):
        h = half[a:a + batch]; k = ks[h]; A = np.zeros((len(k), m*m), complex); A[:, spots] = np.add.reduceat(pair[:, 2]*np.exp(1j*k @ pair[:, 3:].T), first, axis=1); A = A.reshape(len(k), m, m)
        J = np.zeros((len(k), m, 1), complex)
        for l, sg, s in source: J[:, l, 0] += sg*np.exp(-1j*k @ np.asarray(s))
        zero = np.all(k == 0, 1)
        if zero.any(): A[zero] += np.einsum('lx,mx->lm', net.C[:, None]*net.vec, net.C[:, None]*net.vec)*1.0                                  # an even voltage turns no loop: lift it out, too
        F[h] = np.add.reduceat((L[:, 2]*np.exp(1j*k @ L[:, 3:].T))*np.linalg.solve(A, J)[:, l_, 0], np.flatnonzero(np.r_[True, r_[1:] != r_[:-1]]), axis=1)
    idx = np.array(np.unravel_index(half, (n, n, n))).T; F[np.ravel_multi_index(tuple(((-idx) % n).T), (n, n, n))] = F[half].conj()
    f = np.fft.ifftn(F.reshape(n, n, n, loops), axes=(0, 1, 2)).real; big = n*box; c = N.corners(net)
    S = N.areas(net); mid = np.array([q.mean(0) for q in c]); dip = S[0]
    R = np.stack(np.meshgrid(*[np.arange(n)]*3, indexing='ij'), -1)[:, :, :, None]*box + mid - mid[0]; R -= big*np.round(R/big); r = np.sqrt((R**2).sum(-1)); room = (net.volume/net.n)**(1/3)
    mu = N._coil(net); f = f + 2/3*mu*(S @ dip)/big.prod()                                                                                 # the box's own mirror images: rows of like rings with no flux on the average
    ok = (r > near*room*(1 + 1e-9)) & (r < far*room*(1 - 1e-9)); u = R[ok]/r[ok][:, None]; T = np.broadcast_to(S, R.shape)[ok]; pat = (3*(u @ dip)*np.sum(u*T, 1) - T @ dip)/(4*pi); f, r = f[ok], r[ok]
    edge = np.linspace(near*room, far*room, 7)*(1 - 1e-9); at = [(r >= p) & (r < q) for p, q in zip(edge, edge[1:])]; g = [float(np.sum(f[b]*pat[b])/np.sum(pat[b]**2)) for b in at]; rr = [float(np.exp(np.mean(np.log(r[b])))) for b in at]
    # the edges sit a hair aside, because on neat cubes many loops lie exactly on them and rounding would choose. Inside a shell the field still falls, so each shell is read at the distance that the cube law itself would give it. Then the power is what's left
    rr = [float((np.sum(pat[b]**2/r[b]**3)/np.sum(pat[b]**2))**(-1/3)) for b in at]
    pw = float(-np.polyfit(np.log(rr), np.log(np.abs(g)), 1)[0]); P = pat/r**3; raw = float(np.sum(f*P)/np.sum(P**2)); left = float(np.linalg.norm(f - raw*P)/np.linalg.norm(f))
    return dict(power=pw, strength=raw/mu, raw=raw, left=left, places=int(ok.sum()), near=near, far=far)
def weber(net, push=None, light=None, rg=None):
    """a still charge gives one over 4 pi eps, a still ring gives mu over 4 pi, a wave gives its pace. The second over the first, times the pace squared, is 1 or the net isn't one medium"""
    p = push or N.push(net); q = light or N.light(net); g = rg or ring(net); eps = float(np.trace(N.field_strength(net)))/3
    return g['raw']/(p['strength']/eps)*q['pace']**2                                                                                       # both carry the same 1/4 pi
def pushes(net=None, d=10):
    """Two like sources on cubes, d and d + 1 parts apart. The energy of their common field falls with the distance. What the lines ARE decides, and not who holds them up. strain: the lines are a shift that every wall resists,
    or a spin, so the sources go downhill, and the push is what the energy loses. stream: the lines are a pace, so the push is what the energy gains (Lagrange's rule for energy of motion). Both in units of the inverse square law.
    plane: the same two by what crosses the plane half way between them, which knows nothing of energy: along a strained line there's a pull and across it a push, in a stream it's a push along and a pull across.
    (Two squeezed spots in an endless even jelly don't push each other, though they keep their amounts: beside a squeezed spot such a jelly isn't squeezed. So it takes a shift that is itself resisted.)"""
    net = net or N.cubes(); n = 96; k1 = 2*pi*np.arange(n)/n; w = 2 - 2*np.cos(k1); G = net.C[0]*w[:, None, None] + net.C[1]*w[None, :, None] + net.C[2]*w[None, None, :]; G[0, 0, 0] = np.inf
    u = np.fft.ifftn(1/G).real; a = net.vec[0, 0]; eps = float(np.trace(N.field_strength(net)))/3; mid = (d + 0.5)*a; drop = (u[d, 0, 0] - u[d + 1, 0, 0])/a + mid/(3*eps*net.volume*n**3)*1.0      # less the even background that a box needs
    law = 1/(4*pi*eps*mid**2); R = np.concatenate([[0], np.geomspace(1e-4, 1e4, 200001)]); h = 0.5; E = 2*R/(4*pi*(R*R + h*h)**1.5)                                                       # sources one apart: along the plane, for a unit source and a unit of strength
    across = float(np.sum((E**2*pi*R)[1:]*np.diff(R)/2 + (E**2*pi*R)[:-1]*np.diff(R)/2)); return dict(strain=float(drop/law), stream=float(-drop/law), plane_strain=across*4*pi, plane_stream=-across*4*pi)
def drains(small=0.01, n=4000):
    """Two drains alike in a liquid without friction, one apart, by all that crosses a small ball round one of them. In units of the inverse square law, plus: they push apart. keeps: the pressure and the push of what flows in, so
    the drain keeps the push of what it swallows. lets_go: the pressure alone, as if that push were gone with what's swallowed (after the reader who settled the text, 2026-12-30)"""
    c = (np.arange(n) + 0.5)*2/n - 1; s = np.sqrt(1 - c*c); out = np.stack([s, c]); at = small*out - np.array([[0.0], [1.0]]); far = np.sqrt((at**2).sum(0))                       # round the axis everything is the same: across it and along it. The other drain sits one up
    own, other = -out/(4*pi*small**2), -at/(4*pi*far**3); pace = own + other; push = -0.5*(pace**2).sum(0); ball = lambda f: float((f*2*pi*small**2*2/n).sum())                       # density 1, each swallows 1
    bare = -ball((push + 0.5*(own**2).sum(0))*out[1]); flow = -ball(pace[1]*(pace*out).sum(0) - own[1]*(own*out).sum(0)); return dict(keeps=-(bare + flow)*4*pi, lets_go=-bare*4*pi)
def rings(apart=1.0, h=1e-4):
    """Two rings alike, face to face and one radius apart, thin wires. Plus: they push apart. As currents: energy of motion, with the current as the pace and the flux as what lasts. In a plain stream the same energy, but there the turning is what lasts
    (nobody can stop a whirl without friction) and what streams through is the pace. Each once with the pace held and once with the other. What's held changes nothing (after a reader of the independent check, 2026-12-30)"""
    w = 2*pi*(np.arange(4000) + 0.5)/4000; M = lambda d: float(np.mean(np.cos(w)/np.sqrt(d*d + 2 - 2*np.cos(w))))*pi; own = np.log(8/0.05) - 2; m = M(apart); slope = (M(apart + h) - M(apart - h))/(2*h)      # Neumann's sum for two circles, in units of the coil's own constant
    held = lambda a: ((own + m)**2/(own + M(apart + h)) - (own + m)**2/(own + M(apart - h)))/(2*h)                                                      # how the energy at a given flux (or stream) changes with the distance
    return dict(current=[slope, -float(held(apart))], stream=[-slope, float(held(apart))])
def gyrators(net=None, k=(0.3, -0.2, 0.25), t=2.3):
    """The counter-case of the pair rule (the independent check, 2026-12-30). Every coil goes, and a gyrator with a second capacitor behind it comes. Then both fields are charges that sit in capacitors, and nothing runs. Gives light's two beats
    over the ordinary net's, and how far a stirred net is from its start if the film is turned and it runs on: once with the gyrators left as they are, once with them turned round as well. (In the film a strain stays, so the state is the same)"""
    net = net or N.cubes(); K = N.curl(net, np.array(k, float)); m, n = len(net.C), len(net.L); A = np.block([[np.zeros((m, m)), -K.conj().T], [K, np.zeros((n, n))]]); s = 1/np.sqrt(np.concatenate([net.C, net.L]))
    b, U = np.linalg.eigh(1j*(s[:, None]*A)*s[None]); go = lambda x, t: U @ (np.exp(-1j*b*t)*(U.conj().T @ x)); x = np.random.default_rng(1).normal(size=m + n) + 0j; y = go(x, t)
    c = 1/np.sqrt(net.C); own = np.sqrt(np.sort(np.linalg.eigvalsh((c[:, None]*(K.conj().T @ (K/net.L[:, None])))*c[None]))[net.n:net.n + 2]); mine = np.sort(b[b > 1e-9])[:2]
    return dict(beats=[float(q) for q in mine/own], left=float(np.linalg.norm(go(y, t) - x)/np.linalg.norm(x)), turned=float(np.linalg.norm(go(y, -t) - x)/np.linalg.norm(x)))
def heavy(net, beat=0.1, level=1.0, k=(0.6, -0.48, 0.64)):
    """Each part carries a level with a phase. Turning the phase from one part to the next costs something, and light's own voltage counts as such a turn. Nothing else is added.
    beat: the rest beat that comes out, for light's pace 1. level: the level's own pace over light's, a setting of its own. Gives the beats of the lowest waves at rest over that beat, their paces for long waves, and where the next wave sits"""
    k = np.array(k)/np.linalg.norm(k); far = np.linalg.norm(net.vec, axis=1); own = np.zeros(net.n); np.add.at(own, net.tail, net.C*far**2/6); np.add.at(own, net.head, net.C*far**2/6)     # each part's room, from its own walls
    def beats(q):
        ph = q*k*N._cell(net); K = N.curl(net, ph); D = _grad(net, ph); CD = net.C[:, None]*D; M = np.diag(net.C) - CD @ np.linalg.solve(D.conj().T @ CD + beat**2*np.diag(own)/level**2, CD.conj().T); P = K.conj().T @ (K/net.L[:, None]) + beat**2*np.diag(net.C)
        w = np.linalg.inv(np.linalg.cholesky(P)); return np.sort(1/np.linalg.eigvalsh(w @ M @ w.conj().T))                  # beats squared
    rest, q = beats(1e-9), 0.02; run = beats(q); n = int(np.sum(np.abs(rest/beat**2 - 1) < 1e-6)); return dict(waves=n, rest=[float(np.sqrt(x)/beat) for x in rest[:n]], paces=[float(np.sqrt(max(x - beat**2, 0))/q) for x in run[:n]], next=float(np.sqrt(rest[n])/beat) if len(rest) > n else None)
def bends(k=(0.6, -0.48, 0.64)):
    """Space as a stuff whose state is its distances and that minds nothing but being bent. A wave along k stretches it by a small amount h, six numbers. What that costs is the curvature to second order, known physics' own."""
    k = np.array(k)/np.linalg.norm(k); six = [np.outer(np.eye(3)[a], np.eye(3)[b]) for a in range(3) for b in range(a, 3)]; six = [(x + x.T)/np.linalg.norm(x + x.T) for x in six]
    cost = lambda g, h: 0.25*np.sum(g*h) - 0.5*(g @ k) @ (h @ k) + 0.25*((k @ g @ k)*np.trace(h) + (k @ h @ k)*np.trace(g)) - 0.25*np.trace(g)*np.trace(h)
    e = np.linalg.eigvalsh(np.array([[cost(g, h) for h in six] for g in six])); return dict(free=int(np.sum(np.abs(e) < 1e-9)), under=int(np.sum(e < -1e-9)), waves=int(np.sum(e > 1e-9)), cost=[float(x) for x in e])
