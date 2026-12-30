"""Exact numbers from the packing and lattice papers, tried as unit tests on a COPY of the sweep's bench (engine/nets.py, 2026-12-30 14:41 UTC).
Nothing in the sweep's folder is changed. Each test is also run on a bench broken on purpose, to see whether it can fail at all."""
import sys, numpy as np, copy
from math import pi, sqrt
sys.path.insert(0, 'bench')      # bench/nets_copy.py is a plain copy of calibrate-or-calculate/engine/nets.py
import nets_copy as B
KELVIN_AREA = 3*(1+2*sqrt(3))/4**(2/3); HELD_CUBES = 0.252731009859; NOISE_CUBES = 2.38760224; DODECA = 0.7546973993374058; FCC = pi/sqrt(18)
def kmat(net, k):
    D = np.zeros((len(net.tail), net.n), complex); l = np.arange(len(net.tail))
    np.add.at(D, (l, net.tail), -1); np.add.at(D, (l, net.head), np.exp(1j*net.shift@k)); return D
def one_link(net, N=12):
    """sum over links of conductance x resistance between its ends, for each part. Foster says exactly 1 on an endless net, whatever the strengths"""
    ks = 2*pi*(np.arange(N)+0.5)/N; tot = 0
    for a in ks:
        for b in ks:
            for c in ks:
                D = kmat(net, np.array([a, b, c])); G = D.conj().T@(net.C[:, None]*D); tot += np.einsum('l,li,ij,lj->', net.C, D, np.linalg.inv(G), D.conj()).real
    return tot/N**3/net.n
def held(net, Ns=(8, 16, 32)):
    """voltage on a part that holds one unit, times strength of space times width of a part, endless net"""
    out = []
    for N in Ns:
        k1 = 2*pi*(np.arange(N)+0.5)/N; K = np.stack(np.meshgrid(k1, k1, k1, indexing='ij'), -1).reshape(-1, 3); g = 0; l = np.arange(len(net.tail))
        for a in range(0, len(K), 1024):
            k = K[a:a+1024]; D = np.zeros((len(k), len(net.tail), net.n), complex); np.add.at(D, (slice(None), l, net.tail), -1); np.add.at(D, (slice(None), l, net.head), np.exp(1j*k@net.shift.T))
            G = np.einsum('kli,l,klj->kij', D.conj(), net.C, D, optimize=True); g += np.trace(np.linalg.inv(G), axis1=1, axis2=2).real.sum()/net.n
        out.append(g/N**3)
    g = np.linalg.solve(np.array([[1, 1/N, 1/N**3] for N in Ns]), out)[0]; eps = np.trace(B.field_strength(net))/3; return g*eps*(net.volume/net.n)**(1/3), g
def area(net): return 2*net.area.sum()/net.n/(net.volume/net.n)**(2/3)
def own_share(net):
    """largest share a part's own ball (half way to its nearest neighbor) takes of its own room; and the share of equal balls overall"""
    d = np.linalg.norm(net.vec, axis=1); near = np.full(net.n, np.inf); np.minimum.at(near, net.tail, d); np.minimum.at(near, net.head, d); A = getattr(net, 'area', None)
    room = np.zeros(net.n); np.add.at(room, net.tail, A*d/6); np.add.at(room, net.head, A*d/6); return (pi/6*near**3/room).max(), net.n*pi/6*near.min()**3/net.volume, room.sum()/net.volume
cub, kel, rnd, ev = B.cubes(), B.kelvin(), B.foam(), B.foam(n=48, seed=2, even=4)
print('ON THE BENCH AS IT IS'); names = {'cubes': cub, "Kelvin's foam": kel, 'random foam': rnd, 'evened foam': ev}
print('  each part, links added up (Foster: 1)      ', {k: round(one_link(v, 10 if v.n == 1 else 2), 12) for k, v in names.items()})
h = {k: held(v, (16, 32, 64) if v.n == 1 else (4, 8, 16)) for k, v in names.items()}
print('  voltage on a held unit x eps x width       ', {k: round(float(x[0]), 6) for k, x in h.items()}, ' cubes should be', HELD_CUBES, 'off by %.1e' % (h['cubes'][0]/HELD_CUBES-1))
print("  walls for each voxel, Kelvin's should be %.8f:" % KELVIN_AREA, {k: round(area(v), 8) for k, v in names.items() if v.n > 1})
print("  Kelvin's counts", B.counts(kel), ' corners round a wall', round(3*len(kel.loops)*2/(2*len(kel.tail)), 4))
print("  light's noise on cubes, should be %.6f: grid of 6 %.6f, grid of 24 %.6f" % (NOISE_CUBES, B.noise(cub), B.noise(cub, 24)))
for k, v in names.items():
    if v.n > 1: a, b, c = own_share(v); print(f"  {k:14s} own ball in own room at most {a:.4f} (never over {DODECA:.4f}); equal balls {b:.4f} (never over {FCC:.4f}); rooms add up to {c:.9f} of the box")
print('BROKEN ON PURPOSE: does the test see it?')
def broken(net, what):
    n = copy.deepcopy(net)
    if what == 'one capacitor doubled': n.C = n.C.copy(); n.C[0] *= 2
    if what == 'a wall missing':
        keep = np.arange(1, len(n.tail)); n.tail, n.head, n.vec, n.shift, n.C, n.area = n.tail[keep], n.head[keep], n.vec[keep], n.shift[keep], n.C[keep], n.area[keep]
    if what == 'all capacitors 1 percent up': n.C = n.C*1.01
    if what == 'capacitor as area, not area over gap': n.C = n.area*1.0
    if what == 'a link wired to the wrong part': n.head = n.head.copy(); n.head[0] = (n.head[0]+1) % n.n
    if what == 'all walls 1 percent larger': n.area = n.area*1.01
    return n
print(f"  {'':40s} links add to 1   held unit     walls 5.3147   push (bench's own T9: strength 1, power 2)")
base = held(kel, (4, 8, 16))[0]
for w in ('nothing', 'one capacitor doubled', 'a wall missing', 'all capacitors 1 percent up', 'capacitor as area, not area over gap', 'a link wired to the wrong part', 'all walls 1 percent larger'):
    n = broken(kel, w); p = B.push(n, reach=24, far=8)
    print(f"  {w:40s} {one_link(n, 2):.9f}    {held(n, (4, 8, 16))[0]/base-1:+.2e}    {area(n)/KELVIN_AREA-1:+.1e}      {p['strength']:.4f}, {p['power']:.4f}")
print("  Kelvin's foam, voltage on a held unit x eps x width = %.6f (a second program, counter_case.py part E, gives 0.28429792)" % base)
