"""What the rule should give on this block, worked from its levels alone, before anything is stepped.

A steady push only moves every wave number along. So a cloud's energy and speed are averages over its waves of the
net's own level and of its slope. Beside them stands Einstein's law for the same cloud: E^2 = (pc)^2 + (mc^2)^2.
Not in here: the electron's own field, the light that it gives off, and whatever a push that is not slow may shake loose.
"""
from vb_lib import *

out = {}
for name, B in BLOCKS.items():
    mu = B['mu']
    c = light_speed(mu)
    S = voxel(mu)
    lam = c / mu
    M, k, w, psi, L = cloud_waves(mu, c, B['cells'])
    wt = (abs(psi) ** 2).sum(1)
    F = push(mu, c)
    r = dict(mu=mu, light_speed=c, over_a_third=3 * c, inertia_over_rest_with_one_third=inertia_over_rest(mu), electron_length_in_contacts=lam,
             contact_in_m=HBARC / (MEC2 / 1e3) / lam, tick_in_s=mu * 1.054571817e-34 / (MEC2 * 1e3 * 1.602176634e-19), voxels=int(8 * np.prod(B['cells'])),
             block_in_electron_lengths=(L / lam).tolist(), waves=len(k), ticks=len(F) - 1, hardest_push_V_per_m=F.max() * c / mu ** 2 * EC)
    # light on the same contacts, along a cube axis, stepped by leapfrog
    q = PULSE_K / lam
    sec = 2 / np.sqrt(3)
    Om = 2 * c / sec * np.sin(q * sec / 2)
    r['light_pulse_over_long_wave_speed'] = np.cos(q * sec / 2) / np.sqrt(1 - Om ** 2 / 4)
    for way, u in (('axis', np.array([1., 0, 0])), ('contact', np.ones(3) / np.sqrt(3))):
        K = np.concatenate([[0], np.cumsum(F)[:-1]]) + F / 2                  # handed over up to the middle of the tick
        Ks = np.linspace(0, K.max(), 25)
        lev, slo, guess, last = [], [], w.copy(), None
        E0 = np.sqrt(mu ** 2 + (k ** 2).sum(1) * c * c)
        for i, a in enumerate(Ks):
            kk = k + a * u
            ide = np.sqrt(mu ** 2 + (kk ** 2).sum(1) * c * c)
            g = guess if last is None else 2 * guess - last if i > 1 else guess + (ide - np.sqrt(mu ** 2 + ((k + Ks[i - 1] * u) ** 2).sum(1) * c * c))
            w0, V = electron_level(kk, S, g)
            last, guess = guess, w0
            h = 1e-3
            wp = electron_level(kk + h * u, S, w0)[0]; wm = electron_level(kk - h * u, S, w0)[0]
            v = (wp - wm) / (2 * h)
            Pc, Ph = common(4), half(N4)
            sh = [sum((abs(np.einsum('ab,kac->kbc', X.conj(), V[:, s:s + 8])) ** 2).sum((1, 2)) for s in (0, 8)) / 2 for X in (Pc, Ph)]
            vi = (kk @ u) * c * c / ide
            lev.append([a * c / mu, wt @ w0 / mu, wt @ ide / mu, wt @ v / c, wt @ vi / c, 1 - wt @ sh[0] - wt @ sh[1], mu * (wt @ sh[0] - wt @ sh[1]) / mu])
        lev = np.array(lev)
        p = K * c / mu
        at = lambda col: np.interp(p, lev[:, 0], lev[:, col])
        x, xi = np.cumsum(at(3)) * c, np.cumsum(at(4)) * c
        p0 = 0.
        q_ = lambda col: np.sqrt(lev[:, col] ** 2 - lev[:, 0] ** 2)
        r[way] = dict(columns='momentum in mc, energy net and Einstein in mc^2, speed net and Einstein in c, share of the numbers an electron does not use, energy in the tie in mc^2', table=lev[::4].tolist(),
                      end=dict(energy=lev[-1, 1], energy_einstein=lev[-1, 2], speed=lev[-1, 3], speed_einstein=lev[-1, 4], unused=lev[-1, 5], unused_at_rest=lev[0, 5], tie=lev[-1, 6]),
                      way_in_contacts=float(x[-1]), way_einstein=float(xi[-1]), way_in_lengths=float(x[-1] / lam), handed_over=lev[-1, 1] - lev[0, 1],
                      reactive_part=dict(start=q_(1)[0], least=q_(1).min(), most=q_(1).max(), einstein_start=q_(2)[0], einstein_least=q_(2).min(), einstein_most=q_(2).max()))
    # the cloud at rest: its width after the run, by the slopes of the levels
    h = 1e-3
    sp = [((electron_level(k + h * e, S, w)[0] - electron_level(k - h * e, S, w)[0]) / (2 * h)) for e in np.eye(3)]
    n = len(F) - 1
    r['rest'] = dict(energy=wt @ w / mu, energy_einstein=wt @ np.sqrt(1 + (k ** 2).sum(1) * lam ** 2), width_start_in_lengths=CLOUD,
                     width_end_in_lengths=[float(np.sqrt(CLOUD ** 2 + (wt @ s ** 2 - (wt @ s) ** 2) * n ** 2 / lam ** 2)) for s in sp])
    # light given off by a pushed charge, Larmor's rule along the way (in mc^2): 2/3 alpha f^2 for each hbar/mc^2
    f = F * c / mu ** 2
    r['given_off_by_larmor'] = float(2 / 3 * ALPHA * (f ** 2).sum() * mu)
    r['own_field_of_the_cloud_at_start'] = float(ALPHA / (2 * np.sqrt(np.pi) * CLOUD))
    out[name] = r
print(json.dumps(out, indent=1, default=float))
save('paper.json', out)
