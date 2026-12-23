#!/usr/bin/env python3
"""
toy5_followup.py -- AFTER-THE-FACT checks on the three expected numbers that the wave toy did not meet.

NOT part of the frozen run. Written after the results were seen, to test my explanation of each miss.
The frozen expectations (toy5_expectations.txt) and the run's own outputs are left as they were.

  python3 toy5_followup.py
"""
import json
import time
import numpy as np
import toy5_wave as W

PI = np.pi
res = {}
t0 = time.time()

# -----------------------------------------------------------------------------------------------
W.banner("F1. Tail depth in the wall at frequency 0.09 (frozen test T3 expected 22.95 grains; the run gave 26.72).\n"
         "    Explanation tested: the packet holds a spread of frequencies, and those nearer the wall's rest\n"
         "    frequency (0.1) reach deeper. Here the tail is rebuilt by algebra from the packet's own wave numbers\n"
         "    (exact matching at the step, no time stepping) and fitted over the same range as in the run.")
mu1, mu2 = 0.02, 0.1


def tail_depth(w, wf=0.09, N=2 ** 18, n0=0):
    q0 = float(np.arcsin(np.sqrt(wf * wf - mu1 * mu1)))
    j = np.arange(N // 2)
    q = 2 * PI * j / N - PI / 2
    g = np.exp(-((q - q0) ** 2) * w * w)
    keep = g > 1e-9 * g.max()
    q, g = q[keep], g[keep]
    g = g / np.sqrt(np.sum(g * g))
    E = W.E_of(q, mu1)
    kap = np.arcsinh(np.sqrt(np.maximum(mu2 * mu2 - E * E, 0.0)))
    inside = E < mu2

    def mode(qv, mu_, eps, Ev):
        a, b = 1.0 + 0j, (Ev - eps) / mu_
        nrm = np.sqrt(abs(a) ** 2 + abs(b) ** 2)
        return a / nrm, b / nrm

    tamp, a2s, b2s = [], [], []
    for qi, Ei, ki, ins in zip(q, E, kap, inside):
        ai, bi = mode(qi, mu1, np.sin(qi), Ei)
        ar, br = mode(-qi, mu1, -np.sin(qi), Ei)
        if ins:
            q2, eps2 = 1j * ki, 1j * np.sinh(ki)
        else:
            q2 = np.arcsin(np.sqrt(Ei * Ei - mu2 * mu2)) + 0j
            eps2 = np.sin(q2)
        at, bt = mode(q2, mu2, eps2, Ei)
        val = lambda a, b, qq: np.array([(a - b) * np.exp(-1j * (PI / 2 + qq)), (a + b)])
        inc, ref, tr = val(ai, bi, qi), val(ar, br, -qi), val(at, bt, q2)
        M = np.array([[ref[0], -tr[0]], [ref[1], -tr[1]]])
        r, t = np.linalg.solve(M, -inc)
        tamp.append(t)
        a2s.append(at)
        b2s.append(bt)
    tamp, a2s, b2s = np.array(tamp), np.array(a2s), np.array(b2s)
    q2c = np.where(inside, 1j * kap, np.arcsin(np.sqrt(np.maximum(E * E - mu2 * mu2, 0.0))) + 0j)
    x = np.arange(0, 400)
    dist = 7.0 * w                                   # the packet starts this far from the wall
    v0 = float(np.sum(g * g * W.v_of(q, mu1)))
    best, best_d = 0.0, None
    for t in np.linspace(0.6 * dist / v0, 1.6 * dist / v0, 81):
        coef = g * tamp * np.exp(1j * (PI / 2 + q) * dist) * np.exp(-1j * E * t)
        field = ((a2s[:, None] + ((-1.0) ** x)[None, :] * b2s[:, None])
                 * np.exp(1j * (PI / 2 + q2c)[:, None] * x[None, :]) * coef[:, None]).sum(axis=0)
        d = np.abs(field) ** 2
        if d.sum() > best:
            best, best_d = d.sum(), d
    Emean = float(np.sum(g * g * E))
    depth_e = 1 / np.arcsinh(np.sqrt(mu2 * mu2 - Emean ** 2))
    pairs = best_d.reshape(-1, 2).sum(axis=1)
    xx = np.arange(len(pairs)) * 2.0
    m = (xx >= 2) & (xx <= 6 * depth_e)
    slope = np.polyfit(xx[m], np.log(pairs[m]), 1)[0]
    return -2.0 / slope, depth_e, float(np.sqrt(np.sum(g * g * (E - Emean) ** 2)))


print("   packet width | spread of its frequencies | tail depth rebuilt from its own wave numbers | single-frequency figure")
rows = []
for w in [200.0, 800.0, 3200.0]:
    dm, de, sp = tail_depth(w)
    rows.append([w, sp, dm, de])
    print(f"      {w:6.0f}    |        {sp:.5f}            |          {dm:7.2f}                             |     {de:7.2f}")
print("   The run's packet was 200 wide and gave 26.72.")
res["F1"] = rows

# -----------------------------------------------------------------------------------------------
W.banner("F2. Push from rest at own length L = 80 (frozen test T4; the run's ratios were off by up to 1.5 per cent).\n"
         "    Explanation tested: after a push that starts suddenly the centre trembles at twice the rest frequency\n"
         "    (acceleration = (F/m)(1 - cos 2 mu t)), and the run's 2,000-long window held only 8 of those cycles.\n"
         "    Here the window is 8,000, the same number of cycles as the L = 20 rows had. Nothing else is changed.")
print("      L     w/L     w   | ratio: measured, own wave numbers, leading | inside the frozen limit?")
rows, ok_all = [], True
L = 80.0
mu = 1.0 / L
for wl in [0.5, 1, 2, 4, 8, 16]:
    w = wl * L
    N = 2 ** 16
    pk = W.Packet(N, mu, 0.0, w, N // 2)
    T, dt = 8000.0, 1.0
    F = 0.02 * mu / T
    E0 = pk.energy()
    ts, Xs, sig, low, en = W.run_push(pk, F, T, dt, 40)
    c = np.polyfit(ts, Xs, 4)
    ratio = (F / (2 * c[2])) / E0
    r_own = 1.0 / (W.weighted(W.Epp_of(pk.q, mu), pk) * W.weighted(W.E_of(pk.q, mu), pk))
    r_lead = 1 + L * L / (4 * w * w)
    ok = abs(ratio - r_lead) < 0.003 if wl >= 4 else (ratio > 1 and abs(ratio / r_own - 1) < 0.01)
    ok_all &= ok
    rows.append([wl, ratio, r_own, r_lead, bool(ok)])
    print(f"   {L:5.0f}  {wl:5.1f}  {w:6.0f} |   {ratio:9.5f}   {r_own:9.5f}   {r_lead:9.5f}         | {'yes' if ok else 'no'}")
res["F2"] = dict(rows=rows, all_inside=bool(ok_all))

# the tremble itself, on the widest packet with the run's own 2,000 window
pk = W.Packet(2 ** 16, mu, 0.0, 16 * L, 2 ** 15)
T = 2000.0
F = 0.02 * mu / T
ts, Xs, sig, low, en = W.run_push(pk, F, T, 1.0, 5)
meff = 1.0 / W.weighted(W.Epp_of(pk.q, mu), pk)
smooth = 0.5 * (F / meff) * ts ** 2
formula = smooth - (F / (4 * mu ** 3)) * (1 - np.cos(2 * mu * ts))
print(f"   widest packet, window 2,000: displacement at the end {Xs[-1]-Xs[0]:.4f} grains; "
      f"steady-acceleration law {smooth[-1]:.4f}; with the tremble term {formula[-1]:.4f}")
print(f"   largest gap over the whole window: to the steady law {np.max(np.abs(Xs-Xs[0]-smooth)):.4f} grains, "
      f"to the law with the tremble {np.max(np.abs(Xs-Xs[0]-formula)):.5f} grains (tremble size F/(4 mu^3) = {F/(4*mu**3):.4f})")
res["F2_tremble"] = dict(end=float(Xs[-1] - Xs[0]), steady=float(smooth[-1]), with_tremble=float(formula[-1]),
                         gap_steady=float(np.max(np.abs(Xs - Xs[0] - smooth))),
                         gap_tremble=float(np.max(np.abs(Xs - Xs[0] - formula))))

# -----------------------------------------------------------------------------------------------
W.banner("F3. Carrier rate of a packet at rest (frozen test T7 expected mu within 0.1 per cent; the run gave 1.00385 mu).\n"
         "    Explanation tested: a packet of width w is not a wave of one frequency. At its centre the carrier\n"
         "    runs fast by the factor 1 + L^2/(4 w^2), the same factor as in the push ratio.")
print("   width (L = 100) | carrier rate / mu at the centre | 1 + L^2/(4 w^2)")
mu, N = 0.01, 2 ** 18
rows = []
for w in [800.0, 1600.0, 3200.0]:
    pk = W.Packet(N, mu, 0.0, w, N // 4)
    E = W.E_of(pk.q, mu)
    a0, b0 = pk.a.copy(), pk.b.copy()
    ts = np.arange(0.0, 2000.0 + 1e-9, 5.0)
    ph = []
    for t in ts:
        pk.a, pk.b = a0 * np.exp(-1j * E * t), b0 * np.exp(-1j * E * t)
        B = pk.envelope_a()
        ph.append(np.angle(B[N // 4]))
    rate = -np.polyfit(ts, np.unwrap(np.array(ph)), 1)[0]
    rows.append([w, rate / mu, 1 + (1 / mu) ** 2 / (4 * w * w)])
    print(f"      {w:6.0f}       |        {rate/mu:.6f}               |   {1 + (1/mu)**2/(4*w*w):.6f}")
res["F3"] = rows

# -----------------------------------------------------------------------------------------------
W.banner("F4. Push at gamma = 6 (frozen test T5 expected 1.21 +- 0.04; the run gave 1.1485).\n"
         "    My frozen figure was a slip in hand arithmetic. From the frequency relation itself:")
mu, gam = 0.01, 6.0
q = np.arcsin(mu * np.sqrt(gam * gam - 1))
val = (mu ** 2 / W.E_of(q, mu) ** 3) / W.Epp_of(q, mu)
print(f"   (smooth-medium inertia along the motion) / (the line's own) at gamma = 6: {1/val:.4f}; so the ratio is {val:.4f}")
res["F4"] = float(val)

print(f"\nrun time {time.time()-t0:.0f} s")
with open("toy5_followup_results.json", "w") as fh:
    json.dump(res, fh, indent=1, default=float)
