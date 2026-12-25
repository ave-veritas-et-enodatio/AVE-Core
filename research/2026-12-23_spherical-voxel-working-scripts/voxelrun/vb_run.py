"""The five runs. usage: vb_run.py block scene [folder for the pictures' data]

Every tick: the electron's tick, the two light fields' ticks, and the books. Energies in mc^2, lengths in contacts, momenta in mc.
"""
import time
from vb_block import *


def run(name, scene, pics=None, every=3):
    t0 = time.time()
    B = BLOCKS[name]
    mu, c = B['mu'], light_speed(B['mu'])
    lam = c / mu
    b = Block(B['cells'])
    N = b.N
    R = Run(b, mu, c)
    start = np.array([START * lam, b.len[1] / 2, b.len[2] / 2])
    M, k, w, psi, _ = cloud_waves(mu, c, B['cells'])
    R.put(*b.waves(M, psi, start))
    n = int(round(T_END / mu))
    way = dict(rest=np.zeros(3), axis=np.array([1., 0, 0]), contact=np.ones(3) / np.sqrt(3))[scene]
    F = push(mu, c) * (scene != 'rest')
    light = scene == 'axis'
    # what is there at the start: the charge's own field, the steady field of its spin, and the pulse
    sh = R.look()
    R.electron_tick()                                                         # a look at the current only; nothing is kept but J
    th0 = b.magnet(R.J, R.kr, R.g)
    R.own[1][:] = b.coulomb(R.na, R.nb, R.g)
    R.own[2][:] = b.rings(th0)
    R.own[0][:] = th0 - 0.5 * R.own[1]
    a0k = PULSE_A * mu / c
    if light:
        before = b.light_pulse(-0.5, c, lam, a0k, start[0])
        R.pulse[0][:] = b.light_pulse(0.5, c, lam, a0k, start[0])
        R.pulse[1][:] = before - R.pulse[0]
        R.pulse[2][:] = b.rings(before)
    e2 = 1 / (2 * R.g * mu)                                                   # field sums to mc^2
    rel = lambda x, m: (x - m + b.len / 2) % b.len - b.len / 2
    keep = {q: [] for q in ('norm', 'instep', 'follow', 'c_re', 'c_im', 'c2_re', 'c2_im', 'dx', 'work_push', 'work_pulse', 'work_own', 'W_own', 'W_pulse', 'tie_worst',
                            'at', 'walk', 'middle', 'width', 'light_middle', 'largest_field')}
    mids = [b.xa + N4[j] / 2 for j in range(4)]
    a = 0.0
    F2o, F2p = (R.own[1] ** 2).sum(), (R.pulse[1] ** 2).sum()
    walk = np.zeros(3)
    snaps = []
    for t in range(n + 1):
        sh = R.look()
        keep['norm'].append(sh[0]); keep['instep'].append(sh[1] / sh[0]); keep['follow'].append(sh[2] / sh[0])
        keep['walk'].append(walk.tolist())
        now = t % round(0.5 / mu) == 0
        if now:                                                                # the slow part of the books, twice in each unit of time
            keep['at'].append(t)
            m = start + walk
            da, db = rel(b.xa, m), rel(b.xb, m)
            mean = (R.na @ da + R.nb @ db) / sh[0]
            keep['middle'].append((walk + mean).tolist())
            keep['width'].append(np.sqrt((R.na @ da ** 2 + R.nb @ db ** 2) / sh[0] - mean ** 2).tolist())
            sa, sb = b.out_of(R.own[1])
            keep['tie_worst'].append(max(abs(sa - R.g * (R.na - .5 / N)).max(), abs(sb - R.g * (R.nb - .5 / N)).max()) / R.g)
            keep['largest_field'].append(abs(R.own[1]).max() * c / mu ** 2)
        if now and light:
            en = R.pulse[1] ** 2
            ang = [np.exp(2j * np.pi * q[:, 0] / b.len[0]) for q in mids]
            z = sum((en[j] * ang[j]).sum() for j in range(4))
            keep['light_middle'].append(float(np.angle(z) / 2 / np.pi * b.len[0] % b.len[0]))
        if pics and t % every == 0:
            snaps.append((t, R.na.astype(np.float32), R.nb.astype(np.float32), R.pulse[1].astype(np.float32) if light else None, R.own[1].astype(np.float32)))
        if t == n:
            break
        a -= F[t]                                                             # the push acts at whole ticks, as light does
        R.even[:] = N4 @ way * a
        s = R.electron_tick()
        step = N4.T @ s
        walk = walk + step
        ro = R.light_tick(R.own, R.g)
        keep['W_own'].append((F2o + R.kr * ro[1]) * e2); F2o = ro[0]
        keep['work_own'].append(ro[2] / mu)
        if light:
            rp = R.light_tick(R.pulse, 0.0)
            keep['W_pulse'].append((F2p + R.kr * rp[1]) * e2); F2p = rp[0]
            keep['work_pulse'].append(rp[2] / mu)
        keep['dx'].append(step.tolist())
        keep['work_push'].append(float(step @ way) * 0.5 * (F[t] + F[min(t + 1, n)]) / mu)
        o = R.overlap(R.w, R.w2); keep['c_re'].append(o[0]); keep['c_im'].append(o[1])
        if t:
            o = R.overlap(R.w0, R.w2); keep['c2_re'].append(o[0]); keep['c2_im'].append(o[1])
        R.w0, R.w, R.w2 = R.w, R.w2, R.w0
    # one tick more, to have the turning rate and light's energy at the last whole tick
    R.even[:] = N4 @ way * a
    R.electron_tick()
    o = R.overlap(R.w, R.w2); keep['c_im'].append(o[1]); o = R.overlap(R.w0, R.w2); keep['c2_im'].append(o[1])
    ro = R.light_tick(R.own, R.g); keep['W_own'].append((F2o + R.kr * ro[1]) * e2)
    if light:
        rp = R.light_tick(R.pulse, 0.0); keep['W_pulse'].append((F2p + R.kr * rp[1]) * e2)
    ci, c2 = -np.array(keep['c_im']), -np.array(keep['c2_im'])                 # sines of the turn in one tick and in two
    S_ = np.full(n + 1, np.nan)
    S_[1:] = (4 * (ci[:-1] + ci[1:]) - c2) / 6 / mu
    # the first whole tick has no tick before it: from the wave itself, put in without any push
    S_[0] = float((abs(psi) ** 2).sum(1) @ w / mu)
    out = dict(block=name, scene=scene, mu=mu, c=c, lam=lam, ticks=n, voxels=2 * N, seconds=time.time() - t0, energy=S_.tolist(), force=(F * c / mu ** 2).tolist(),
               momentum=np.concatenate([[0], np.cumsum(F)[:-1] + 0]).tolist(), start=start.tolist(), sides=b.len.tolist(), **keep)
    save(f'{name}_{scene}.json', out)
    if pics:
        os.makedirs(pics, exist_ok=True)
        np.savez(os.path.join(pics, f'{name}_{scene}.npz'), t=[q[0] for q in snaps], na=np.array([q[1] for q in snaps]), nb=np.array([q[2] for q in snaps]),
                 pulse=np.array([q[3] for q in snaps]) if light else np.zeros(1), own=np.array([q[4] for q in snaps]))
    return out


if __name__ == '__main__':
    r = run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    S_ = np.array(r['energy'])
    n = r['ticks']
    wp, wl, wo = (np.concatenate([[0], np.cumsum(r[q])]) if r[q] else np.zeros(n + 1) for q in ('work_push', 'work_pulse', 'work_own'))
    gap = wp + wl - (S_ - S_[0]) - (np.array(r['W_own']) - r['W_own'][0])
    print(r['block'], r['scene'], '%.1f s' % r['seconds'], 'voxels', r['voxels'], 'lam %.3f' % r['lam'])
    for i, t in enumerate(r['at']):
        if i % 2 == 0:
            print('t %3d S %.5f in push %.5f pulse %.6f own field %.6f gap %.2e | way %8.3f %7.3f %7.3f middle %8.3f %7.3f %7.3f width %s | in step %.5f follow %.5f rest %.5f norm-1 %.1e tie %.1e %s'
                  % (t, S_[t], wp[t], wl[t], r['W_own'][t], gap[t], *r['walk'][t], *r['middle'][i], np.round(np.array(r['width'][i]) / r['lam'], 3), r['instep'][t], r['follow'][t],
                     1 - r['instep'][t] - r['follow'][t], r['norm'][t] - 1, r['tie_worst'][i], '%.2f' % r['light_middle'][i] if r['light_middle'] else ''))
