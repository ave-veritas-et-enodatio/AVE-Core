"""Is a magnetic gear between flywheels the mechanical twin of a wall between voxels?
Voxel i has a phase t_i (rotor angle). A wall between i and j couples as -K cos(t_i - t_j) (a one-to-one magnetic gear).
A voxel stores its count by (1/2) J w^2. Map (charge q=e, one count n, action hbar):
 angle = phase, speed w = (e/hbar) V, torque = (hbar/e) I, inertia J = (hbar/e)^2 C, stiffness K = (hbar/e)^2 / L
"""
import numpy as np
hbar=1.054571817e-34; e=1.602176634e-19
k=hbar/e
C=3e-15; L=2e-10; V=1.1e-6; I=2.2e-9
J=k*k*C; K=k*k/L; w=V/k; T=k*I
print('energy of the capacitor / flywheel  %.6f'%((.5*C*V*V)/(.5*J*w*w)))
phi=I*L; th=phi/k
print('energy of the coil / twisted spring %.6f'%((.5*L*I*I)/(.5*K*th*th)))
print('power VI / torque times speed       %.6f'%((V*I)/(T*w)))
print('hunting rate sqrt(K/J) / 1/sqrt(LC) %.6f'%(np.sqrt(K/J)*np.sqrt(L*C)))
print('wave impedance sqrt(L/C) from sqrt(1/(JK)) k^2: %.6f'%((k*k/np.sqrt(J*K))/np.sqrt(L/C)))
print('one count of charge = angular momentum in units of hbar: %.6f'%(J*(k**-1)*(e/C)/hbar))
print('one full slip carries flux h/e: %.4e Wb, and h/2e for a pair: %.4e'%(2*np.pi*k,np.pi*k))
# rings of magnetic gears: ordinary (they couple side by side, so they counter-rotate) against walls (they want equal phase)
def lowest(n,sign):
    # energy per wall, 1 - cos(t_i - sign*t_j); search from many starts
    rng=np.random.default_rng(0); best=9
    from math import pi
    for _ in range(300):
        t=rng.uniform(-pi,pi,n)
        for _ in range(400):
            g=np.zeros(n)
            for i in range(n):
                j=(i+1)%n; d=t[i]-sign*t[j]; g[i]+=np.sin(d); g[j]+=-sign*np.sin(d)
            t-=0.2*g
        E=sum(1-np.cos(t[i]-sign*t[(i+1)%n]) for i in range(n))/n
        best=min(best,E)
    return best
def spin(n,sign):
    # can all n turn steadily in mesh?  w_i = sign*w_{i+1}
    A=np.zeros((n,n))
    for i in range(n): A[i,i]=1; A[i,(i+1)%n]-=sign
    return n-np.linalg.matrix_rank(A)
for n in (3,4,5,6):
    print('ring of %d: counter-turning gears, steady turning modes %d; equal-phase walls %d'%(n,spin(n,-1),spin(n,1)))
# "opposite neighbours" as a rest preference: energy left at rest in a ring where each wall wants a half turn between its two
def af(n):
    rng=np.random.default_rng(1); best=9
    for _ in range(200):
        t=rng.uniform(-np.pi,np.pi,n)
        for _ in range(500):
            g=np.zeros(n)
            for i in range(n):
                j=(i+1)%n; d=t[i]-t[j]; g[i]-=np.sin(d); g[j]+=np.sin(d)
            t-=0.2*g
        best=min(best,sum(1+np.cos(t[i]-t[(i+1)%n]) for i in range(n))/n)
    return best
for n in (3,4,5,6): print('ring of %d where every wall wants half a turn: least strain per wall %.4f'%(n,af(n)))
