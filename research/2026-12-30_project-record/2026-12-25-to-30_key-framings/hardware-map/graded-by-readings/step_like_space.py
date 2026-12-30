"""Neat rows whose rule treats time like the three directions: does the step run forward in time, how far do the grips reach, and what's left of the grid?
By hand and by computer, nobody has checked it. No light on the links here (free), except in the bound (B), which holds with any light on.
Net: plain electrons (r = 1) with a stack behind each place (depth direction s), steps of one row in time.
Known form (Luscher 1977 for the plain electron): the step is positive if  B = 1 - (all hops but the one in time)/(2 M)  is positive, M = the number that stands at each place.
"""
import numpy as np
# (B) positive step: at each place stands 5 - m5 (r = 1, three directions, one of depth, one of time); each hop has norm <= 1/2 and there are two per direction
for m5 in (0.5, 0.9, 1.0, 1.5):
    M = 5 - m5
    B = 1 - (3 + 1) / M            # 4 directions beside time, 2 hops each, each at most 1/2, with any light on the links (a phase has size 1)
    print(f"stack with m5 = {m5}: smallest B = {B:+.3f}", 'positive' if B > 1e-12 else 'not shown this way')
# (P) paces: the pole of the free step.  light: 4 sinh^2(E/2) = sum 4 sin^2(p/2).  electron on the stack's wall: massless wall mode, naive kinetic part i sin p with the wall's weight W(p)
def light(p): return 2*np.arcsinh(np.sqrt(sum(np.sin(x/2)**2 for x in p)))
def wall(p, m5):
    # massless wall mode of an endless stack: poles of  sum sin^2(p_mu) + ... = 0 with p4 = iE;  the wall mode sits where sum_mu sin^2 p_mu = 0  (Kaplan, Shamir), as long as |1 - m5 + sum(1-cos p_mu)| < 1
    s = sum(np.sin(x)**2 for x in p); E = np.arcsinh(np.sqrt(s))
    b = 1 - m5 + sum(1-np.cos(x) for x in p) + (1-np.cosh(E))
    return E, abs(b) < 1
print('wave (radians per row)   light E/p    electron on the wall E/p   there?')
for q in (0.3, 0.1, 0.03, 0.01, 0.003):
    for d in ((1,0,0),(1,1,1)):
        n = np.array(d)/np.linalg.norm(d); p = q*n
        e, ok = wall(p, 0.9); print(f"{q:7} {d}   {light(p)/q:.9f}   {e/q:.9f}   {ok}")
# (S) size of the rows so that what's left stays under the Crab's 1.1e-19: along a row both miss by (a p)^2 times 1/24 (light) and 1/3 (electron with plain sin)
hc = 1.973269804e-7   # eV m
for name, lim, E in (('electrons faster than light', 1.1e-19, 1.1e15), ('light faster than electrons', 4.2e-19, 1.12e15)):
    for c in (1/24, 1/3):
        a = np.sqrt(lim/c)*hc/E; print(f"{name}: with share {c:.3f} the rows have to be finer than {a:.1e} m")
# (G) how far the grips reach: H = log of the step for one light wave, back in space (one direction): E(p) as a row of grips
N = 4096; p = 2*np.pi*np.fft.fftfreq(N); E2 = (2*np.arcsinh(np.abs(np.sin(p/2))))**2
g = np.real(np.fft.ifft(E2)); print('grips for the square of the beat, by distance in rows:', ', '.join(f'{x:+.4f}' for x in g[:8]))
