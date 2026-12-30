"""Channels = 1/(2 alpha) for light and for color, one-loop, known particles only.  Checks the 11:45 to 11:47 numbers."""
import math
MZ=91.1876; hbarc=0.1973269804e-15 # GeV m
a1i,a2i,a3i=59.0,29.59,1/0.118
def at(mu):
    t=math.log(mu/MZ)/(2*math.pi)
    A1=a1i-4.1*t; A2=a2i+19/6*t; A3=a3i+7*t
    return A1,A2,A3,5/3*A1+A2
for name,L in (('widest voxel 3.5e-29 m',3.5e-29),('1e-32 m',1e-32),('Planck length',1.616e-35)):
    mu=hbarc/L; A=at(mu); print(f'{name}: {mu:.2e} GeV  1/a1 {A[0]:.1f} 1/a2 {A[1]:.1f} 1/a3 {A[2]:.1f} 1/aem {A[3]:.1f}  channels light {A[3]/2:.1f} color {A[2]/2:.1f} ratio {A[3]/A[2]:.2f} (8/3={8/3:.2f})')
print('loss per doubling: six quarks %.3f, three quarks %.3f channels'%(7/(2*math.pi)*math.log(2)/2, 9/(2*math.pi)*math.log(2)/2))
# where light and color meet with the factor 8/3, and what the weak one does there
lo,hi=1e3,1e19
for _ in range(200):
    m=math.sqrt(lo*hi); A=at(m)
    if A[3]*3/8>A[2]: lo=m
    else: hi=m
A=at(m); print(f'light x 3/8 = color at {m:.2e} GeV = {hbarc/m:.2e} m: 1/a1 {A[0]:.1f} 1/a2 {A[1]:.1f} 1/a3 {A[2]:.1f}')
def meet(i,j):
    lo,hi=1e3,1e19; s=at(lo)[i]-at(lo)[j]
    for _ in range(200):
        m=math.sqrt(lo*hi); d=at(m)[i]-at(m)[j]
        if d*s>0: lo=m
        else: hi=m
    return m
for i,j,n in ((0,1,'1 and 2'),(0,2,'1 and 3'),(1,2,'2 and 3')):
    m=meet(i,j); print('forces',n,'meet at %.2e GeV = %.2e m'%(m,hbarc/m))
# color runs out: thresholds
def alphas_inv(mu):
    # one loop with thresholds going down from MZ
    inv=a3i; q=MZ
    for mth,nf in ((4.18,5),(1.27,4),(0.0,3)):
        b=(11-2*nf/3)/(2*math.pi); lowq=max(mth,mu)
        inv+=b*math.log(lowq/q); q=lowq
        if q<=mu: break
    return inv
for L in (0.05e-15,0.1e-15,0.21e-15,0.44e-15,0.84e-15):
    mu=hbarc/L; print('at %.2e m: 1/alpha_s %.2f, channels %.2f'%(L,alphas_inv(mu),alphas_inv(mu)/2))
import numpy as np
q=1.27; inv=alphas_inv(1.27); Lam=1.27*math.exp(-inv*2*math.pi/9); print('one-loop: runs out at %.2f GeV = %.2f fm; doublings from the widest voxel %.1f'%(Lam,hbarc/Lam*1e15,math.log2(hbarc/Lam/3.5e-29)))
# proton decay if a side can turn into an end by a wave of the voxel's own weight
def life(M,a): return M**4/(a**2*0.938**5)*6.582e-25/3.156e7
for L in (3.5e-29,1e-32,1.616e-35):
    M=hbarc/L; A=at(M); print('X wave at %.1e m: proton lasts about %.0e years'%(L,life(M,1/A[2])))
M=(2.4e34*3.156e7/6.582e-25*0.938**5/42**2)**0.25; print('2.4e34 years asks for M over %.1e GeV, a length under %.1e m'%(M,hbarc/M))
