"""The counter-case, tried before any verdict: can a proof that fixes the SHAPE of a net fix light's strength (the bench's 1/137)?
On a copy of the sweep's bench. Units: light's strength = 1/(eps x pace) up to the charge squared over 4 pi hbar, which goes in by hand. Linear, lossless, long waves.
Only changes of the strength are read here, never its value, and nothing is compared with a measured number (so no try is spent)."""
import sys, numpy as np
from math import pi, sqrt
sys.path.insert(0, 'bench'); import nets_copy as B
from ours import R
def strength(net): e = np.trace(B.field_strength(net))/3; return 1/(e*B.light(net)['pace']), e, B.light(net)['pace']
print('A. Wall capacitor = area over gap (the bench\'s foams). Turn the SHAPE only:')
s0 = strength(B.cubes())[0]
for name, net in (('cubes', B.cubes()), ('cubes stretched 1 : 1.2 : 0.8', B.cubes(stretch=(1, 1.2, 0.8))), ("Kelvin's foam (shape fixed by a proof)", B.kelvin()), ('random foam', B.foam()), ('another random foam', B.foam(seed=5)), ('evened foam', B.foam(n=48, seed=2, even=4))):
    s, e, c = strength(net); print(f'  {name:42s} light\'s strength {s/s0:.6f}   capacitance per meter {e:.6f}   pace {c:.6f}')
print("B. Kelvin's foam with its shape held by the proof. Turn the two overall STRENGTHS (every coil up by x, every capacitor down by x):")
for x in (0, 0.01, 0.1, 1.0):
    s, e, c = strength(B.kelvin(coil=1+x, cap=1/(1+x))); print(f'  x = {x:4.2f}: pace {c:.6f}   light\'s strength {s/s0:.6f}')
print('C. Nets whose links all have the SAME capacitor c. Here the share does come in: capacitance per meter = ports x share / pi x c / step')
for n in ('srs', 'diamond', 'cubes', 'bcc', 'fcc'):
    r = R[n]; z = next(iter(r['contacts'])); e = r['n']*z/2*r['d']**2/3/r['V']*r['d']; print(f"  {n:8s} counted {e:.9f}   ports x share / pi {z*r['share']/pi:.9f}")
print('D. The densest-packing question itself does not see an overall strength: six conductances of fcc, all doubled')
from circuit_min import share, FCC; print('  share', share(FCC), ' doubled', share([2*x for x in FCC]))
print('E. Kelvin\'s foam by a second program (a shifted lattice with 8 hexagon walls and 6 square walls, nothing taken from the bench)')
a = 2**(1/3); s = a*sqrt(2)/4; hexa = 3*sqrt(3)/2*s*s; sq = s*s; v1 = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])*a/2; v2 = np.concatenate([np.eye(3), -np.eye(3)])*a
c1, c2 = hexa/(a*sqrt(3)/2), sq/a; prim = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]])*a/2; rec = 2*pi*np.linalg.inv(prim)
def held(N):
    k = (np.arange(N)+0.5)/N; g = 0
    for x in k:
        K = np.stack(np.meshgrid([x], k, k, indexing='ij'), -1).reshape(-1, 3)@rec.T; g += (1/(c1*(1-np.cos(K@v1.T)).sum(1)+c2*(1-np.cos(K@v2.T)).sum(1))).sum()
    return g/N**3
Ns = (40, 80, 160); g = np.linalg.solve(np.array([[1, 1/N, 1/N**3] for N in Ns]), [held(N) for N in Ns])[0]
eps = (c1*(v1**2).sum()+c2*(v2**2).sum())/6; print(f'  walls {4*hexa*2/2+3*sq*2/2:.9f} (one voxel\'s share of wall, times two = {8*hexa+6*sq:.9f}), hexagon over square capacitor {c1/c2:.6f}, eps {eps:.9f}')
print(f'  voltage on a held unit x eps x width = {g*eps:.8f};  field energy round one held unit = {2*pi*g*eps:.6f} x alpha hbar c / width')
