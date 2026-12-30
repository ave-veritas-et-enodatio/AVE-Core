# How hard a quantum has to be to see a given size, and the count argument for a state of rest.
import math, itertools, random
hbar=1.054571817e-34; c=299792458.0; e=1.602176634e-19; G=6.67430e-11
hc=hbar*c
lp=math.sqrt(hbar*G/c**3)
cosmic=51.0            # J, hardest cosmic ray
lhc=6.8e12*e           # J, one proton at the LHC
print(f'Planck length {lp:.3e} m')
for name,L in [('voxel 1e-31 m',1e-31),('3 Planck lengths',3*lp),('1 Planck length',lp),('cubic rows at their limit 2e-27 m',2e-27),('rolled-up direction 30 um',30e-6),('rolled-up direction 1 um',1e-6)]:
    E=hc/L
    print(f'{name:36s} E = hbar c / L = {E:.3g} J = {E/e:.3g} eV ; over the hardest cosmic ray {E/cosmic:.3g} ; over an LHC proton {E/lhc:.3g}')
# count argument: n(u) = J.u must be equal for all unit timelike u -> J = 0. Rank of differences u-u'
def boost(v):
    g=1/math.sqrt(1-sum(x*x for x in v)); return [g]+[g*x for x in v]
us=[boost(v) for v in [(0,0,0),(.5,0,0),(0,.5,0),(0,0,.5),(-.5,0,0)]]
rows=[[a-b for a,b in zip(u,us[0])] for u in us[1:]]
def rank(M):
    M=[r[:] for r in M]; rk=0
    for col in range(4):
        p=max(range(rk,len(M)),key=lambda i:abs(M[i][col]),default=None)
        if p is None or abs(M[p][col])<1e-12: continue
        M[rk],M[p]=M[p],M[rk]
        for i in range(len(M)):
            if i!=rk:
                f=M[i][col]/M[rk][col]; M[i]=[x-f*y for x,y in zip(M[i],M[rk])]
        rk+=1
        if rk==len(M): break
    return rk
print('rank of the differences of five steady observers:',rank(rows),'of 4, so only J = 0 looks alike to all')
for beta in (0.1,0.5,0.9):
    g=1/math.sqrt(1-beta*beta); print(f'at {beta} c an observer counts {g:.3f} times as many lasting voxels in a cubic meter')
# drift energy in flashes: 0.1 eV over 13.8e9 years
t=13.8e9*365.25*86400
print(f'0.1 eV = {0.1*e:.2e} J a particle over {t:.2e} s = {0.1*e/t:.1e} W a particle')
