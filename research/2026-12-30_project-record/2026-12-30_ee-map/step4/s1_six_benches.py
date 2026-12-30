"""Step 4, S1. Six small lossless circuits, one for each way to make a weight. Do they all obey beat^2 = rest^2 + (pace x wavenumber)^2 ?
Everything in units of the rest beat and of light's pace. Small signal, lossless. Nothing here is the vacuum: these are bench circuits.
Written 2026-12-30. numpy only."""
import numpy as np, json
np.set_printoptions(precision=5, suppress=True)
k = np.linspace(0, 3, 13); law = np.sqrt(1+k*k); out = {}
def show(name, w, note=''):
    w = np.array(w); dev = np.max(np.abs(w/law-1)); out[name] = w.tolist()
    print('%-34s largest distance from the law up to k = 3: %8.1e   %s' % (name, dev, note))
# 1 THE BIAS: two halves that run opposite ways, tied by tap x bias (a constant reactance)
def h1(q, tap, bias): return np.array([[q, tap*bias], [tap*bias, -q]])
show('1 the bias itself', [np.linalg.eigvalsh(h1(q, 2.935e-6, 1/2.935e-6))[-1] for q in k], 'tap x bias = 1')
# 2 A LINE THAT LOADS ITSELF: the tie isn't put in, it's solved for. M = G x average of M/E over the waves up to a top rate (three directions)
def gap(G, top, n=20000):
    q = (np.arange(n)+.5)*top/n; dq = top/n; M = top*.5
    for _ in range(4000):
        new = G*np.sum(q*q*M/np.sqrt(q*q+M*M))*dq
        if abs(new-M) < 1e-13*top: break
        M = new
    return M
top = 40.; # pick the strength so that the gap comes out as 1 in units of the rest beat; the threshold is at G = 2/top^2
lo, hi = 2/top**2*1.0000001, 2/top**2*1.5
for _ in range(60):
    mid = (lo+hi)/2; q = (np.arange(20000)+.5)*top/20000; f = mid*np.sum(q*q/np.sqrt(q*q+1))*top/20000
    if f < 1: lo = mid
    else: hi = mid
M = gap(mid, top); show('2 a line that loads itself', np.sqrt((k*M)**2+M**2)/M, 'gap solved for: %.6f, strength %.5f of the threshold' % (M, mid*top**2/2))
# 3 A ROW OF STAGES: left half on stage 0, right half at the far end; N stages of weight S, neighbors tied by S*q. Lowest mode against k
def row(q, N, S, step, tapbias):
    # chain of N heavy pairs (weight S) between a left half and a right half, links step*S
    n = N+1; m = np.zeros((n, n))        # rows: right halves R0..RN ; cols: left halves L0..LN ; m[R_i, L_j]
    for i in range(N): m[i, i+1] = S; m[i, i] = step*S     # heavy pair i: R_i with L_{i+1}, linked back to L_i
    m[N, N] = tapbias                    # the last link hangs on the bias
    H = np.block([[-q*np.eye(n), m], [m.T, q*np.eye(n)]]); e = np.linalg.eigvalsh(H); return e[e > 0]
N, step = 8, 10**(-5/20); S = 1e5; sv = row(0, N, S, step, 1.)[0]; tb = 1/sv
w3 = [row(q, N, S, step, tb)[0] for q in k]; show('3 a row of stages', w3, '%d stages of 5 dB; the next beat up is at %.0f times the rest beat' % (N, row(0, N, S, step, tb)[1]))
# 4 A LINE WITH A CUTOFF: a guide of width a, waves pinned at both walls (finite differences across), first mode
n = 400; a = np.pi; h = a/(n+1); D = (np.diag(2*np.ones(n))-np.diag(np.ones(n-1), 1)-np.diag(np.ones(n-1), -1))/h**2; ev = np.linalg.eigvalsh(D)
show('4 a line with a cutoff', [np.sqrt(ev[0]+q*q) for q in k], 'next beats up at rest: %.2f, %.2f, %.2f times' % tuple(np.sqrt(ev[1:4]/ev[0])))
# 5 TWO UNLIKE HALVES: neighbors along a row differ by +-D. Period two cells, carrier far faster than the rest beat
def dimer(q, t, D): 
    b = 2*t*np.sin(q/2/t/1.) ; return np.sqrt(D*D+b*b)
t = 200.; show('5 two unlike halves', [dimer(q, t, 1.) for q in k], 'unlike by 1 part in %.0f of the carrier' % t)
# 5b its far end: a light half tied to a very heavy one
def seesaw(tie, H): return np.linalg.eigvalsh(np.array([[0, tie], [tie, H]]))
H = 1e6; tie = np.sqrt(H); e = seesaw(tie, H); print('   its far end: tie %.0f, heavy %.0e -> light one %.6f = tie^2/heavy; 1 %% more tie gives %.2f %% more weight' % (tie, H, abs(e[0]), 100*(abs(seesaw(1.01*tie, H)[0])/abs(e[0])-1)))
# 6 A LUMP ON A NONLINEAR LINE: a flux quantum on a row of Josephson junctions. Let it run, read energy and momentum
def kink(v, dx=0.05, L=60., T=12.):
    x = np.arange(-L/2, L/2, dx); g = 1/np.sqrt(1-v*v); ph = 4*np.arctan(np.exp(g*(x+v*T/2))); dt = dx/2
    ph0 = 4*np.arctan(np.exp(g*(x+v*T/2+v*dt)))          # one step earlier
    def lap(p): 
        l = np.zeros_like(p); l[1:-1] = (p[2:]-2*p[1:-1]+p[:-2])/dx**2; return l
    steps = int(T/dt)
    for _ in range(steps): ph, ph0 = 2*ph-ph0+dt*dt*(lap(ph)-np.sin(ph)), ph
    mid = (ph[1:]+ph[:-1])/2; m0 = (ph0[1:]+ph0[:-1])/2
    pt = (ph-ph0)/dt; px = (((ph+ph0)/2)[1:]-((ph+ph0)/2)[:-1])/dx; pa = (ph+ph0)/2
    E = dx*np.sum(pt**2/2)+dx*np.sum(px**2/2)+dx*np.sum(1-np.cos(pa)); P = -dx*np.sum((pt[1:]+pt[:-1])/2*px)
    c = np.interp(np.pi, pa, x); return E, P, c
E0 = kink(0.)[0]; ks, ws = [], []
for v in (0, .3, .5, .7, .8, .9): E, P, c = kink(v); ks.append(P/E0); ws.append(E/E0)
ks, ws = np.array(ks), np.array(ws); print('%-34s largest distance from the law up to k = %.1f: %8.1e   rest energy %.4f (8 on a smooth line)' % ('6 a lump on a nonlinear line', ks[-1], np.max(np.abs(ws/np.sqrt(1+ks**2)-1)), E0))
json.dump({'k': k.tolist(), 'law': law.tolist(), 'ways': out, 'lump_k': ks.tolist(), 'lump_w': ws.tolist()}, open('/tmp/s4/s1.json', 'w'))
