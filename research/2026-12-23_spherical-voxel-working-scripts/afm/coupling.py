"""Q1669, Q1670: how strongly opposite neighbors have to be preferred, and what a contact could supply.  Reads the outputs of the loop step."""
import os, re, sys, itertools
import numpy as np
from scipy.special import erfc
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..', 'sponge')); L = os.path.join(here, '..', 'loop', 'out')
from waves import sponge                                                      # noqa: E402

area = open(f'{L}/area.txt').read(); F = {}
for n, a, c in re.findall(r'sponge (\w+): area of unlike walls ([\d.]+) s\^2.*?energy goes as (-[\d.]+) x\^2', area, re.S): F[n] = (float(a), -float(c))

def attraction(name):
    """energy of opposite whole charges on the voxels, in alpha beats a voxel (lattice sum after Ewald)"""
    A, P, Q = sponge(name); R = np.vstack([P, Q]); q = np.r_[np.ones(len(P)), -np.ones(len(Q))]; V = abs(np.linalg.det(A)); eta = 1.8/V**(1/3)
    B = 2*np.pi*np.linalg.inv(A).T; T = np.array(list(itertools.product(range(-4, 5), repeat=3))); E = 0
    for i in range(len(q)):
        for j in range(len(q)):
            d = np.linalg.norm(R[j] - R[i] + T @ A, axis=1); d = d[d > 1e-9]; E += q[i]*q[j]*(erfc(eta*d)/d).sum()/2
    G = T[np.any(T != 0, 1)] @ B; G2 = (G**2).sum(1); S = np.exp(1j*G @ R.T) @ q
    return (E + (2*np.pi/V*np.exp(-G2/4/eta**2)/G2*np.abs(S)**2).sum() - eta/np.sqrt(np.pi)*len(q))/len(q)

width = {}                                                                    # wall 2.5 steps wide in sea_gain.py
for f in ('K1_7', 'K1_9', 'D_7', 'K2_7', 'G_7'):
    n, N = f.split('_'); A, P, Q = sponge(n); w = 2.5*abs(np.linalg.det(A))**(1/3)/int(N); a, c = F[n]; row = []
    for block in re.split(r'\n\s+(?=[\d.]+ depths)', open(f'{L}/sea_gain_{f}.txt').read())[1:]:
        m = float(block.split()[0]); loss = -float(re.search(r'that is (-[\d.]+) x\^2', block)[1]); one = -float(re.search(r'lies (-[\d.]+) from', block)[1])
        row.append(f"{m:g}: {loss/(a*c):.2f} beats/s^2, c = {loss/(a*c)*w/m**2:.3f} (to beat one sign everywhere {one/a:.2f}, c = {one/a*w/m**2:.3f})")
    print(f"order {n}, grid {N}^3, wall {w:.2f} s thick, area {a} s^2 a voxel: at depths " + "; ".join(row))
print("\nelectric attraction of opposite whole charges on neighbors (1/137)")
al = 1/137.036
for n in ('K1', 'K2', 'D', 'G'):
    e = -attraction(n)*al; a = F[n][0]; c = .5
    print(f"  {n}: {e:.5f} beats a voxel ({e/al:.4f} alpha), {e/a:.5f} beats per s^2 of wall; needed at one depth, wall one spacing thick: {c:.2f}, that is {c/(e/a):.0f} times as much; holds mixes under {np.sqrt(e/a/c):.3f} depths; charges needed at one depth {np.sqrt(c/(e/a)):.0f}")
print("\nexchange of hops between two voxels that hold one wave each: J = (sqrt(U^2 + 16 t^2) - U)/2 with a hop t of one beat, U what a second wave on a voxel costs")
for U in (2, 4, 8, 16): print(f"  U = {U} hops: {(np.sqrt(U*U+16)-U)/2:.2f} beats a window", end=';')
print()
for n, win in (('K1', 3*np.sqrt(3)/2*(2/np.sqrt(3)/(2*np.sqrt(2)))**2), ('D', F['D'][0]/2)):
    for J in (.5, .25): print(f"  {n}: window {win:.3f} s^2: {J} beats a window hold mixes up to {np.sqrt(J/win/.5):.2f} depths (wall one spacing thick)")
beat = 5.64e12*1.602176634e-10; print(f"\none beat at 3.5e-29 m = {beat:.0f} J; needed at one depth {0.5*F['K1'][0]*beat:.0f} J a voxel (K1), at three {4.5*F['K1'][0]*beat:.0f}")
