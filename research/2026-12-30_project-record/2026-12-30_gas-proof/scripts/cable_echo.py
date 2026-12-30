"""S3. A ladder of coils and capacitors, nothing in it that loses. A source switches 1 volt onto it through nothing.
It should draw current like a resistor of sqrt(L/C) until the echo from the far end is back. Then flip all currents and watch the energy come back.
Units: 377 ohm line, one stage = one time unit sqrt(LC). Leapfrog steps: they run backwards exactly, up to rounding."""
import numpy as np
Z0 = 376.730313412; N = 400; tau = 1.0; L = Z0*tau; C = tau/Z0; dt = 0.02
def run(steps, R=0.0, flip=None, ramp=20.0):
    """i[k]: current through coil k (from node k to k+1), v[k]: volts on capacitor k (nodes 1..N). Source at node 0, far end open."""
    i = np.zeros(N); v = np.zeros(N); T, I, Ein, Est = [], [], [], []; e_in = 0.0; sgn = 1.0
    src = lambda t: 0.5*(1 - np.cos(np.pi*min(max(t/ramp, 0), 1)))       # volts of the source: a soft switch-on
    for s in range(steps):
        t = (s + 0.5)*dt
        if flip is not None and s >= flip: t = (2*flip - s - 0.5)*dt       # the source is run back as well
        if flip is not None and s == flip: i = -i
        vs = src(t); a = dt*R/(2*L)
        left = np.concatenate([[vs], v[:-1]])
        # half step of volts, full step of current, half step of volts: the same read backwards
        dv = np.concatenate([i[:-1] - i[1:], [i[-1]]]); v1 = v + 0.5*dt/C*dv
        left = np.concatenate([[vs], v1[:-1]]); i_new = ((1 - a)*i + dt/L*(left - v1))/(1 + a)
        dv = np.concatenate([i_new[:-1] - i_new[1:], [i_new[-1]]]); v = v1 + 0.5*dt/C*dv
        e_in += vs*0.5*(i[0] + i_new[0])*dt; i = i_new
        T.append((s + 1)*dt); I.append(i[0]); Ein.append(e_in); Est.append(0.5*L*np.sum(i**2) + 0.5*C*np.sum(v**2))
    return map(np.array, (T, I, Ein, Est))
steps = int(2.3*N/dt); T, I, Ein, Est = run(steps)
mid = (T > 60) & (T < 2*N - 40); Rlook = 1.0/np.mean(I[mid])
print("lossless ladder, %d stages of L = %.0f, C = %.5f (sqrt(L/C) = %.2f ohm)" % (N, L, C, Z0))
print("  looks like %.2f ohm from time 60 to %d (one stage = 1), current steady to %.1e of itself" % (Rlook, 2*N - 40, np.std(I[mid])/np.mean(I[mid])))
print("  energy sent in by time %d: %.6e J, stored in the ladder: %.6e J, gap %.1e of it" % (2*N - 40, Ein[mid][-1], Est[mid][-1], abs(Ein[mid][-1]/Est[mid][-1] - 1)))
late = T > 2*N + 60; print("  after the echo (time %d on): current %.3f of what it was" % (2*N + 60, np.mean(I[late & (T < 2*N + 110)])/np.mean(I[mid])))
half = int(1.5*N/dt)
for R, nm in ((0.0, "lossless"), (0.002*Z0, "0.2 percent of 377 ohm in each stage")):
    T2, I2, E2, S2 = run(2*half, R=R, flip=half); top = E2[half - 1]
    print("  flip all currents at time %d, %-38s: sent in %.4e J, still out there at the end %.2e of it, given back %.4f of it" % (half*dt, nm, top, S2[-1]/top, (top - E2[-1])/top))
np.savez('/tmp/cable.npz', T=T, I=I, Ein=Ein, Est=Est)
import json; k = np.arange(0, len(T), int(10/dt)); json.dump(dict(t=[round(float(x), 1) for x in T[k]], amps=[float(x) for x in I[k]*Z0], sent=[float(x) for x in Ein[k]], stored=[float(x) for x in Est[k]]), open('cable.json', 'w'))
