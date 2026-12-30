"""Swap of charge and flux in one lumped part: Josephson junction with a capacitor against a phase-slip wire with a coil."""
import numpy as np
h=6.62607015e-34; e=1.602176634e-19
def count_basis(Ec,Ej,ng,N=40):
    n=np.arange(-N,N+1); return np.diag(Ec*(n-ng)**2)-Ej/2*(np.eye(2*N+1,k=1)+np.eye(2*N+1,k=-1))
def angle_basis(Ec,Ej,ng,N=40):
    M=2*N+1; th=2*np.pi*np.arange(M)/M; n=np.arange(-N,N+1); F=np.exp(1j*np.outer(th,n))/np.sqrt(M)   # the Fourier step itself
    return F@np.diag(Ec*(n-ng)**2)@F.conj().T-np.diag(Ej*np.cos(th)), F
worst=0; back=0
rng=np.random.default_rng(0)
for _ in range(50):
    Ec,Ej,ng=rng.uniform(.1,5),rng.uniform(.1,5),rng.uniform(-.5,.5)
    a=np.linalg.eigvalsh(count_basis(Ec,Ej,ng)); Hb,F=angle_basis(Ec,Ej,ng); b=np.linalg.eigvalsh(Hb)
    worst=max(worst,abs(a[:30]-b[:30]).max()); 
    back=max(back,abs(F.conj().T@Hb@F-count_basis(Ec,Ej,ng))[1:-1,1:-1].max())
print("50 junctions: lowest 30 levels in the count picture and in the angle picture agree to %.0e; there and back returns the same matrix to %.0e"%(worst,back))
# plain tank: L, C  ->  swapped tank C' = L/R^2, L' = C R^2 with R = h/(2e)^2
R=h/(2*e)**2; L,C=1e-9,1e-13; w=2*np.pi*np.linspace(1e9,3e10,7)
Z=1j*w*L+1/(1j*w*C); L2,C2=C*R**2,L/R**2; Y2=1j*w*C2+1/(1j*w*L2)
print("swapped tank: Z x Z' / R^2 =",np.round((Z*(1/Y2)/R**2).real,12)[:3],"...  R = h/4e^2 = %.1f ohm"%R)
print("unit of charge x unit of flux: 2e x h/2e / h =",2*e*(h/(2*e))/h)
f=26e9; print("at 26 GHz: voltage step h f/2e = %.2f uV, current step 2 e f = %.2f nA, their product / (h f^2) = %.12f"%(h*f/(2*e)*1e6,2*e*f*1e9,(h*f/(2*e))*(2*e*f)/(h*f*f)))
