"""The stepper against cases with known answers, before any run of the block."""
import time
from fr_lib import *

rng = np.random.default_rng(3)
out = {}


def say(name, value, limit):
    ok = bool(value < limit)
    out[name] = dict(value=float(value), limit=limit, ok=ok)
    print(('ok   ' if ok else 'FAIL ') + f'{name}: {value:.2e} (under {limit:g})')


# 1. with four walls alike it has to be the first run's stepper, to the last digits: random waves, random Park angles, ten ticks
import vb_block as vb                                                          # noqa: E402
B = vb.Block((3, 2, 2))
N = B.N


class Net:
    pass


f = Net()
f.N, f.W, f.S = 2 * N, 4 * N, 0
f.a = np.tile(np.arange(N), 4).astype(np.int32)
f.b = (B.nb.reshape(-1) + N).astype(np.int32)
f.dir = np.repeat(vb.N4, N, axis=0).copy()
f.way = f.dir.copy()
f.area = np.ones(f.W)
v = np.concatenate([f.a, f.b]); o = np.argsort(v, kind='stable')
f.ptr = np.concatenate([[0], np.cumsum(np.bincount(v, minlength=f.N))]).astype(np.int64)
f.wl = np.tile(np.arange(f.W, dtype=np.int32), 2)[o]
f.sd = np.repeat(np.array([1, -1], np.int8), f.W)[o]
at = np.empty(2 * f.W, np.int32); at[o] = np.arange(2 * f.W, dtype=np.int32)
f.ha, f.hb = at[:f.W].copy(), at[f.W:].copy()
f.tw = np.empty(2 * f.W, np.int32); f.tw[f.ha], f.tw[f.hb] = f.hb, f.ha
f.rA, f.rS = np.ones(f.W), np.full(f.N, .5)
r = Run(f, 0.17, 0.36, light=False)
old = vb.Run(B, 0.17, 0.36)
wa, wb = rng.standard_normal((2, 16, N))
old.put(wa.copy(), wb.copy())
th, even = rng.standard_normal((4, N)), rng.standard_normal(3)
old.own[0][:] = th; old.even[:] = vb.N4 @ even
w = np.empty((2 * f.W, 4)); w[f.ha] = wa.reshape(4, 4, N).transpose(0, 2, 1).reshape(-1, 4)
for j in range(4):
    w[f.hb[j * N:(j + 1) * N]] = wb.reshape(4, 4, N)[j][:, B.nb[j]].T
w = np.ascontiguousarray(w.reshape(-1)); w2 = np.empty_like(w)
r.even[:] = even
r.own = [th.reshape(-1).copy()]; r.pulse = None
r.park()
for _ in range(10):
    s = old.electron_tick(); old.w, old.w2 = old.w2, old.w
    r.electron(w, w2); step = r.crossed(); w, w2 = w2, w
back = w.reshape(-1, 4)[f.ha].reshape(4, N, 4).transpose(0, 2, 1).reshape(16, N)
say('same as the first stepper, waves', abs(back - old.w[0]).max(), 1e-11)
say('same as the first stepper, what crossed', max(abs(r.J.reshape(4, N) - old.J).max(), abs(step - vb.N4.T @ s).max()), 1e-11)

# 2. a foam
n = 40000
L = np.full(3, n ** (1 / 3))
f = Foam(thrown(n, L, 11), L)
t = f.tests()
say('walls close every voxel', t['closed'], 1e-11)
say('walls times gaps fill the box evenly in all directions', max(t['even'], abs(t['room'] - 1)), 1e-11)
mu = 15 / 118
c0 = 2 * np.prod(L) / f.surface.sum()
c = c0 * 1.11
r = Run(f, mu, c)
v, w_ = plane(r, [0, 0, 0], c)
w, w2 = v.copy(), np.empty_like(v)
for _ in range(30):
    r.electron(w, w2); w, w2 = w2, w
say('at rest it turns by mu a tick, on any foam', abs(w.view(complex) - v.view(complex) * np.exp(-30j * mu)).max() / abs(v).max(), 1e-12)

# 3. strewn waves, strewn Park angles: charge stays whole, and voxel by voxel; a change of every voxel's zero of phase changes nothing
w = rng.standard_normal(4 * r.H); w /= np.sqrt(w @ w)
r.own[0][:] = rng.standard_normal(f.W); r.even[:] = 0
z = rng.standard_normal(f.N) * 9
ph = np.repeat(np.exp(1j * z[f.of]), 2)
g = (w.view(complex) * ph).view(float)
n0, _ = r.shares(w)
r.park(); r.electron(w, w2); r.crossed()
n1, sh = r.shares(w2)
say('charge whole', abs(sh[0] - 1), 1e-13)
say('charge booked voxel by voxel', abs(n1 - n0 + r.out_of(r.J)).max() * f.N, 1e-11)
keep = r.own[0].copy()
r.own[0] += z[f.b] - z[f.a]
r.park(); g2 = np.empty_like(g); r.electron(g, g2)
say('zero of phase is free', abs(g2.view(complex) - w2.view(complex) * ph).max() / abs(w2).max(), 1e-12)
r.own[0][:] = keep

# 4. light: its lines end only on charge, its energy and the work it does close the books, strewn or not
r.own = [np.zeros(f.W), np.zeros(f.W), np.zeros(f.S)]
w = v.copy() + 0.5 * rng.standard_normal(4 * r.H) * abs(v).max(); w /= np.sqrt(w @ w)
n0, _ = r.shares(w)
r.own[1] = r.coulomb(n0)
r.own[0] = -0.5 * r.own[1] + rng.standard_normal(f.W) * 1e-3
r.own[2] = r.rings(r.own[0] + r.own[1] / NSUB)
r.g, keepg = r.g * 50, r.g                                                     # fifty times the charge, so that a slip would show
r.own[1] *= 50; r.own[0] *= 50; r.own[2] *= 50
r.own[2] = r.rings(r.own[0] + r.own[1] / NSUB)
D0 = r.out_of(r.own[1] * r.cap)
E, work = [r.held(r.own)], 0.0
for k in range(41):
    r.park(); r.electron(w, w2); r.crossed(); w, w2 = w2, w
    e, j = r.light(r.own, r.J); E.append(e + work + j); work += j
n1, _ = r.shares(w)
say('lines end on charge after 41 ticks', abs(r.out_of(r.own[1] * r.cap) - r.g * (n1 - 1 / f.N)).max() / (r.g / f.N), 1e-8)
say('light and work close the books', np.ptp(E) / max(E), 1e-11)
r.g = keepg

# 5. a long flat wave of light runs at c: one wavelength in the box, along x, along y with the other polarization, and along a space diagonal
for k, e in (([1, 0, 0], [0, 1, 0]), ([0, 1, 0], [1, 0, 0]), ([1, 1, 1], [1, -1, 0])):
    k = np.array(k) * 2 * np.pi / L; e = np.array(e) / np.linalg.norm(e)
    k1 = np.linalg.norm(k)
    mid = f.x[f.a] + f.way / 2
    wave = lambda t: (f.way @ e) * np.cos(mid @ k - c * k1 * t) * np.sinc((f.way @ k) / 2 / np.pi)
    q = [wave(0.5), None, None]
    q[1] = -(wave(0.5) - wave(0.5 - 1 / NSUB)) * NSUB
    q[1] = r.cleaned(q[1] * r.cap) * r.cw
    q[2] = r.rings(wave(0.5 - 1 / NSUB))
    ref_c, ref_s = (f.way @ e) * r.cap * np.cos(mid @ k), (f.way @ e) * r.cap * np.sin(mid @ k)
    ph = []
    T = int(round(2 * np.pi / (c * k1) / 2))
    for t in range(T):
        ph.append(np.angle(complex(ref_c @ q[1], ref_s @ q[1])))
        r.light(q)
    ph = np.unwrap(ph)
    say('light runs at c, wave ' + str(np.round(k / k1, 2)), abs(np.polyfit(np.arange(T), ph, 1)[0] / (c * k1) - 1), 4e-3)
out['raised'] = r.raised
print('walls given a little more capacitor: %.1f %% of them, %.1e of the whole' % (100 * r.raised[0], r.raised[1]))
json.dump(out, open(os.path.join(HERE, 'out', 'check.json'), 'w'), indent=1)
assert all(q['ok'] for k, q in out.items() if isinstance(q, dict))
