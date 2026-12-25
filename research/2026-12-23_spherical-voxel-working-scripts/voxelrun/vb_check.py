"""The stepper against known answers, on a block of a few voxels, before any of the five runs."""
import time
from vb_block import *

out = {}
rng = np.random.default_rng(2226)
mu, c = 0.1, light_speed(0.1)
S = voxel(mu)
b = Block((4, 3, 5))
N = b.N
# 1. a plane wave of any wave number and any sixteen numbers: one tick by vb_step.c against section 9HA's own table
M = np.array([[1, -1, 2]]); k = 2 * np.pi * M / b.len
v = rng.normal(size=(1, 16)) + 1j * rng.normal(size=(1, 16)); v /= np.linalg.norm(v)
R = Run(b, mu, c); R.put(*b.waves(M, v, np.zeros(3)))
f = np.array([0.013, -0.021, 0.008])                                          # with an even push: the wave number moves by -(th along the port)
R.even[:] = N4 @ f
R.electron_tick()
want = b.waves(M, (hops(k - f, S)[0] @ v[0])[None], np.zeros(3))
out['one_tick_against_the_table'] = float(max(abs(R.w2[q] - want[q]).max() for q in (0, 1)) / abs(want[0]).max())
# 2. any wave in any light: turning every voxel's phase at will, and the contacts with it, changes nothing
w = [rng.normal(size=(16, N)) for _ in (0, 1)]; nn = np.sqrt(sum((q ** 2).sum() for q in w)); w = [q / nn for q in w]
th = rng.normal(size=(4, N)); ca, cb = rng.normal(size=(2, N)) * 2
turn = lambda q, x: (lambda z: np.stack([z.real, z.imag], 1).reshape(16, N))((q.reshape(8, 2, N)[:, 0] + 1j * q.reshape(8, 2, N)[:, 1]) * np.exp(1j * x))
R1, R2 = Run(b, mu, c), Run(b, mu, c)
R1.put(w[0].copy(), w[1].copy()); R1.own[0][:] = th; R1.electron_tick()
R2.put(turn(w[0], ca).copy(), turn(w[1], cb).copy()); R2.own[0][:] = th + np.stack([cb[b.nb[j]] - ca for j in range(4)]); R2.electron_tick()
out['free_choice_of_phase'] = float(max(abs(turn(R1.w2[0], ca) - R2.w2[0]).max(), abs(turn(R1.w2[1], cb) - R2.w2[1]).max(), abs(R1.J - R2.J).max()))
# 3. strength kept; what crosses the contacts is what each voxel loses
R1.look(); n0a, n0b = R1.na.copy(), R1.nb.copy()
da, db = b.out_of(R1.J)
R1.w = R1.w2; tot = R1.look()[0]
out['strength_kept'] = float(abs(tot - 1)); out['what_crosses_is_what_a_voxel_loses'] = float(max(abs(R1.na - n0a + da).max(), abs(R1.nb - n0b + db).max()))
# 4. light alone, any field: its energy is kept; its beats are the closed form of section 9YA at several wave numbers
L1 = Run(b, mu, c); L1.J[:] = 0
q = L1.own; q[0][:] = rng.normal(size=(4, N)); q[1][:] = rng.normal(size=(4, N)); q[2][:] = b.rings(q[0] + q[1])
F2 = (q[1] ** 2).sum(); W = []
for _ in range(200):
    r = L1.light_tick(q, L1.g); W.append(F2 + L1.kr * r[1]); F2 = r[0]
out['light_alone_keeps_its_energy'] = float(abs(np.array(W) / W[0] - 1).max())
worst = 0
for m in ([1, 0, 0], [1, 1, 0], [2, 1, -1], [0, 1, 3]):
    k = 2 * np.pi * np.array(m) / b.len
    a_, b_, c_ = 2 * k / np.sqrt(3)
    want = np.sqrt(0.75 * (3 - np.cos(a_) * np.cos(b_) - np.cos(b_) * np.cos(c_) - np.cos(c_) * np.cos(a_))) * c
    x = np.zeros((4, N), complex)                                             # K'K on a wave: its two beats that are not nought
    T = np.zeros((4, 4), complex)
    for j in range(4):
        e = np.zeros((4, N), complex); e[j] = np.exp(1j * b.xa @ k)
        y = b.rings_back(b.rings(e.real)) + 1j * b.rings_back(b.rings(e.imag))
        T[:, j] = (y * np.exp(-1j * b.xa @ k)).mean(1)
    ev = np.sort(np.linalg.eigvals(T * L1.kr).real)                            # beats squared
    worst = max(worst, abs(ev[2:] / want ** 2 - 1).max(), abs(ev[:2]).max())
out['light_beats_against_the_closed_form'] = float(worst)
# the tick in C is the same light: a pulse stepped 60 ticks against its formula
b2 = Block((30, 2, 2)); L2 = Run(b2, mu, c); lam = c / mu
q = L2.pulse
q[0][:] = b2.light_pulse(0.5, c, lam, 0.01, 30.0); q[1][:] = -(q[0] - b2.light_pulse(-0.5, c, lam, 0.01, 30.0)); q[2][:] = b2.rings(b2.light_pulse(-0.5, c, lam, 0.01, 30.0))
for _ in range(60):
    L2.light_tick(q, 0.0)
out['pulse_stepped_against_its_formula'] = float(abs(q[0] - b2.light_pulse(60.5, c, lam, 0.01, 30.0)).max() / 0.01)
# 5. both together, anything: charge and field stay tied at every voxel; what light loses is what it does on the current
R = Run(b, mu, c); R.put(w[0].copy(), w[1].copy()); R.look()
R.own[1][:] = b.coulomb(R.na, R.nb, R.g); R.own[0][:] = -0.5 * R.own[1]
tie, led = 0, 0
F2, Wold = (R.own[1] ** 2).sum(), None
for _ in range(50):
    R.electron_tick(); r = R.light_tick(R.own, R.g)
    Wt = (F2 + R.kr * r[1]) / (2 * R.g)
    if Wold is not None:
        led = max(led, abs(Wt - Wold + jf) / Wt)
    Wold, jf, F2 = Wt, r[2], r[0]
    R.w, R.w2 = R.w2, R.w; R.look()
    sa, sb = b.out_of(R.own[1])
    tie = max(tie, abs(sa - R.g * (R.na - .5 / N)).max() / R.g, abs(sb - R.g * (R.nb - .5 / N)).max() / R.g)
out['field_ends_on_the_charge'] = float(tie); out['light_pays_what_it_does'] = float(led)
# 6. a cloud under an even push, fifty ticks, against the product of tables wave by wave (no light)
b3 = Block((10, 9, 8)); lam = c / mu
M, k, _, psi, _ = cloud_waves(mu, c, b3.cells, cut=5.)
R = Run(b3, mu, c); R.put(*b3.waves(M, psi, b3.len / 2))
F = 0.004 * np.array([1, 0.5, -0.3]); a = np.zeros(3); x = psi.copy()
for t in range(50):
    a = a - F
    R.even[:] = N4 @ a; R.electron_tick(); R.w, R.w2 = R.w2, R.w
    x = np.einsum('kab,kb->ka', hops(k - a, S), x)
want = b3.waves(M, x, b3.len / 2)
out['fifty_ticks_under_a_push_against_the_tables'] = float(max(abs(R.w[q] - want[q]).max() for q in (0, 1)) / abs(want[0]).max())
# 7. the fields put in at the start: one voxel's charge, and a steady current
x = rng.random(N); y = rng.random(N); m = (x.sum() + y.sum()) / 2 / N
sa, sb = b.out_of(b.coulomb(x, y, 1.0))
out['field_at_the_start'] = float(max(abs(sa - x + m).max(), abs(sb - y + m).max()))
J = rng.normal(size=(4, N)); th = b.magnet(J, 1.0, 1.0)
rest = J - b.rings_back(b.rings(th))                                          # what is left must be all slope: no ring sees it. The even part of a current has no steady field
out['steady_field_of_a_current'] = float(abs(b.rings(rest)).max())
print(json.dumps(out, indent=1))
save('check.json', out)
assert max(out.values()) < 1e-9
