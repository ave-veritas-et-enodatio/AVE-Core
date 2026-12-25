"""The runs on a foam. usage: fr_run.py foam|finer scene[,scene...] [folder for the pictures' data]

Every tick: the electron's tick, light's short steps for the electron's own field and for the flash, and the books. Energies in mc^2, lengths in the mean spacing."""
import time
from fr_paper import DIRS
from fr_lib import *

from scipy.ndimage import map_coordinates                                     # noqa: E402

SEED = dict(foam=101, finer=102)


def cloud(r, start):
    """the first run's cloud: waves e^{-k^2/4 s^2}, spin up along z, no positron in them; made on an even grid and read off at the voxels' middles"""
    f, mu, c = r.f, r.mu, r.c
    lam = c / mu
    m = [int(np.ceil(q / lam * 5 / 2)) * 2 for q in f.L]
    k = np.stack(np.meshgrid(*[2 * np.pi * np.fft.fftfreq(q, s / q) for q, s in zip(m, f.L)], indexing='ij'), -1)
    k2 = (k ** 2).sum(-1)
    w = np.sqrt(mu * mu + c * c * k2)
    sk = 1 / (2 * CLOUD * lam)
    g = np.exp(-k2 / (4 * sk * sk)) * np.exp(-1j * (k @ start))
    at = (f.x / f.L * m).T
    p = ((abs(g) * (w + mu) / (2 * w)) ** 2 + (abs(g) ** 2 * c * c * k2 / (4 * w * w))).ravel()
    turn = float((p * w.ravel()).sum() / p.sum())

    def read(G):
        q = np.fft.ifftn(G) * np.prod(m)
        return map_coordinates(q.real, at, order=5, mode='grid-wrap') + 1j * map_coordinates(q.imag, at, order=5, mode='grid-wrap')
    a = np.zeros((f.N, 2), complex); b = np.zeros((f.N, 2), complex)
    a[:, 0] = read(g * (w + mu) / (2 * w))
    b[:, 0] = read(-c * g * k[..., 2] / (2 * w))
    b[:, 1] = read(-c * g * (k[..., 0] + 1j * k[..., 1]) / (2 * w))
    return r.enter(a, b, turn), turn / mu


def flash(r, x0):
    """a flat flash that runs along x, its field along y: Park angles from the smooth wave, taken along each step from middle to middle"""
    f, c, lam = r.f, r.c, r.c / r.mu
    K, s, L = PULSE_K / lam, PULSE_S * lam, f.L[0]
    a0k = PULSE_A * r.mu / c
    env = lambda x: sum(np.exp(-(x + j * L) ** 2 / (2 * s * s)) * np.cos(K * (x + j * L)) for j in (-1, 0, 1))
    xa, wx, wy = f.x[f.a, 0], f.way[:, 0], f.way[:, 1]
    gl, gw = np.polynomial.legendre.leggauss(3)
    th = lambda t: a0k * wy * sum(v / 2 * env((xa + wx * (1 + u) / 2 - x0 - c * t + L / 2) % L - L / 2) for u, v in zip(gl, gw))
    now, before = th(0.5), th(0.5 - 1 / NSUB)
    F = r.cleaned((before - now) * NSUB * r.cap) * r.cw
    return [now, F, r.rings(now + F / NSUB)]


def astray(r, w, P, reach=5.0, top=2.6):
    """how much of the electron is on smooth waves far from where the push has brought it. P: what the push handed over (it stands in the Park angles, so the
    waves as they are stored lie round nought). Looked at: all waves whose true momentum is under `top`; far: more than `reach` cloud widths off"""
    f, lam = r.f, r.c / r.mu
    n, sh, ab = r.shares(w, True)
    ab = ab * (f.rS * f.room / np.prod(f.L))[:, None]
    z = ab[:, 0::2] + 1j * ab[:, 1::2]
    top, P = top / lam, np.asarray(P, float)
    m = [np.arange(int(np.floor(-(top + abs(p)) * q / 2 / np.pi)), int(np.ceil((top + abs(p)) * q / 2 / np.pi)) + 1) for p, q in zip(P, f.L)]
    M = np.stack(np.meshgrid(*m, indexing='ij'), -1).reshape(-1, 3)
    k = 2 * np.pi * M / f.L
    keep = ((k + P) ** 2).sum(1) < top * top
    M, k = M[keep], k[keep]
    amp = np.zeros((len(k), 4), complex)
    for s in range(0, f.N, 4000):
        e = [np.exp(-2j * np.pi * np.outer(f.x[s:s + 4000, d] / f.L[d], m[d])) for d in range(3)]
        E = e[0][:, M[:, 0] - m[0][0]] * e[1][:, M[:, 1] - m[1][0]] * e[2][:, M[:, 2] - m[2][0]]
        amp += E.T @ z[s:s + 4000]
    q = (abs(amp) ** 2).sum(1) * f.surface.sum()                              # a smooth wave a, b carries (a^2 + b^2) times the surface of all voxels
    far = np.linalg.norm(k, axis=1) > reach / (2 * CLOUD * lam)
    return dict(on_smooth_waves=float(q.sum()), astray=float(q[far].sum()), momentum=((q[~far] @ (k + P)[~far]) / q[~far].sum() * lam).tolist(), waves_looked_at=int(len(k)))


def run(f, name, mu, c, scene, pics=None):
    t0 = time.time()
    lam = c / mu
    r = Run(f, mu, c)
    start = np.array([START * lam, f.L[1] / 2, f.L[2] / 2])
    way = np.zeros(3) if scene == 'rest' else DIRS[scene]
    n = int(round(T_END / mu))
    F = push(mu, c) * (scene != 'rest')
    w, S0 = cloud(r, start)
    w2, w0 = np.empty_like(w), np.empty_like(w)
    # what is there at the start: the charge's own field, the steady field of its spin, and the flash
    na, sh = r.shares(w)
    r.park(own=False)
    r.electron(w, w2); r.crossed()                                            # a look at the current only; nothing is kept but what crossed
    th0, its = r.magnet(r.J, 1e-4)
    r.own[1] = r.coulomb(na)
    r.own[0] = th0 - 0.5 * r.own[1]
    r.own[2] = r.rings(th0 - (0.5 - 1 / NSUB) * r.own[1])
    light = scene == 'x' and name == 'foam'
    if light:
        r.pulse = flash(r, start[0])
    first = astray(r, w, np.zeros(3))
    keep = {q: [] for q in ('norm', 'instep', 'follow', 'c1', 'c2', 'work_push', 'work_pulse', 'work_own', 'walk', 'at', 'middle', 'width', 'lines_worst', 'largest_field', 'light_middle', 'light_even')}
    keep['W_own'], keep['W_pulse'] = [r.held(r.own)], [r.held(r.pulse)] if light else []
    rel = lambda m: (f.x - m + f.L / 2) % f.L - f.L / 2
    mid = (f.x[f.a, 0] + f.way[:, 0] / 2)
    km = 2 * np.pi / f.L[0] * np.arange(1, int(2.5 / lam * f.L[0] / 2 / np.pi) + 1)
    a, walk, snaps, every = 0.0, np.zeros(3), [], 2
    slow = max(1, int(round(0.5 / mu)))
    for t in range(n + 1):
        na, sh = r.shares(w)
        keep['norm'].append(sh[0]); keep['instep'].append(sh[1] / sh[0]); keep['follow'].append(sh[2] / sh[0]); keep['walk'].append(walk.tolist())
        if t % slow == 0 or t == n:
            keep['at'].append(t)
            m = start + walk
            d = rel(m)
            mean = na @ d / sh[0]
            keep['middle'].append((walk + mean).tolist())
            keep['width'].append(np.sqrt(na @ d ** 2 / sh[0] - mean ** 2).tolist())
            keep['lines_worst'].append(float(abs(r.out_of(r.own[1] * r.cap) - r.g * (na - 1 / f.N)).max() / r.g))
            keep['largest_field'].append(float(abs(r.own[1] / f.gap).max() * c / mu ** 2))
            if light:
                en = r.pulse[1] ** 2 * r.cap
                z = (en * np.exp(2j * np.pi * mid / f.L[0])).sum()
                keep['light_middle'].append(float(np.angle(z) / 2 / np.pi * f.L[0] % f.L[0]))
                D = f.area * f.dir[:, 1] * r.pulse[1]
                keep['light_even'].append(float(sum(2 * abs(D @ np.exp(1j * q * mid)) ** 2 for q in km) / np.prod(f.L) / en.sum()))
        if pics and t % every == 0:
            Ey = None
            if light:
                q = f.area * f.dir[:, 1] * r.pulse[1] / 2
                Ey = ((np.bincount(f.a, q, f.N) + np.bincount(f.b, q, f.N)) / f.room).astype(np.float32)
            snaps.append((t, na.astype(np.float32), Ey))
        if t == n:
            break
        a -= F[t]
        r.even[:] = way * a
        r.park()
        r.electron(w, w2)
        step = r.crossed()
        walk = walk + step
        e, j = r.light(r.own, r.J)
        keep['W_own'].append(e); keep['work_own'].append(j / mu)
        if light:                                                             # the flash is not changed by the electron; what it lends is booked
            before = r.J @ r.pulse[1]
            e, _ = r.light(r.pulse, np.zeros_like(r.J))
            keep['W_pulse'].append(e); keep['work_pulse'].append(0.5 * (before + r.J @ (r.after)) / mu)
        keep['work_push'].append(float(step @ way) * 0.5 * (F[t] + F[min(t + 1, n)]) / mu)
        keep['c1'].append(-r.overlap(w, w2).imag)
        if t:
            keep['c2'].append(-r.overlap(w0, w2).imag)
        w0, w, w2 = w, w2, w0
    fog = [first, astray(r, w, way * P_END / lam)]
    r.even[:] = way * a
    r.park(); r.electron(w, w2)
    keep['c1'].append(-r.overlap(w, w2).imag); keep['c2'].append(-r.overlap(w0, w2).imag)
    c1, c2 = np.array(keep.pop('c1')), np.array(keep.pop('c2'))
    S = np.empty(n + 1)
    S[1:] = (4 * (c1[:-1] + c1[1:]) - c2) / 6 / mu
    S[0] = (8 * c1[0] - c2[0]) / 6 / mu
    for q in ('W_own', 'W_pulse'):
        keep[q] = (np.array(keep[q]) / mu).tolist()
    out = dict(foam=name, scene=scene, way=way.tolist(), mu=mu, c=c, lam=lam, ticks=n, voxels=f.N, seconds=time.time() - t0, energy=S.tolist(), energy_smooth_start=S0, force=(F * c / mu ** 2).tolist(),
               start=start.tolist(), sides=f.L.tolist(), fog=fog, raised=r.raised, **keep)
    json.dump(out, open(os.path.join(HERE, 'out', f'{name}_{scene}.json'), 'w'), indent=1, default=float)
    if pics:
        np.savez(os.path.join(pics, f'{name}_{scene}.npz'), t=[q[0] for q in snaps], n=np.array([q[1] for q in snaps]), E=np.array([q[2] for q in snaps]) if light else np.zeros(1))
    return out


def tell(o):
    S, n = np.array(o['energy']), o['ticks']
    wp, wl, wo = (np.concatenate([[0], np.cumsum(o[q])]) if o[q] else np.zeros(n + 1) for q in ('work_push', 'work_pulse', 'work_own'))
    gap = wp + wl - (S - S[0]) - (np.array(o['W_own']) - o['W_own'][0])
    print(o['foam'], o['scene'], '%.0f s' % o['seconds'], 'voxels', o['voxels'], 'length %.3f' % o['lam'], 'start energy %.6f (smooth %.6f)' % (S[0], o['energy_smooth_start']), 'fog', o['fog'])
    for i, t in enumerate(o['at']):
        if i % 3 == 0 or t == n:
            print('t %3d S %.5f in push %.5f flash %.6f own field %.6f gap %.1e | way %s middle %s width/length %s | in step %.4f follow %.4f rest %.4f whole %.0e lines %.0e %s' % (
                t, S[t], wp[t], wl[t], o['W_own'][t], gap[t], np.round(np.array(o['walk'][t]), 3), np.round(o['middle'][i], 3), np.round(np.array(o['width'][i]) / o['lam'], 3),
                o['instep'][t], o['follow'][t], 1 - o['instep'][t] - o['follow'][t], o['norm'][t] - 1, o['lines_worst'][i],
                '%.2f even %.4f' % (o['light_middle'][i], o['light_even'][i]) if o['light_middle'] else ''))
    return gap


if __name__ == '__main__':
    name, scenes, pics = sys.argv[1], sys.argv[2].split(','), sys.argv[3] if len(sys.argv) > 3 else None
    P = json.load(open(os.path.join(HERE, 'out', 'paper.json')))[name]
    vol = np.prod(SIDES)
    L = SIDES * (P['voxels'] / vol) ** (1 / 3)
    t = time.time()
    f = Foam(thrown(P['voxels'], L, SEED[name]), L)
    print(name, 'foam %.0f s' % (time.time() - t), f.tests(), flush=True)
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    if pics:
        os.makedirs(pics, exist_ok=True)
        np.savez(os.path.join(pics, f'{name}_net.npz'), x=f.x, L=f.L, a=f.a, b=f.b, way=f.way, area=f.area)
    for s in scenes:
        tell(run(f, name, P['mu'], P['c'], s, pics)); sys.stdout.flush()
