# Two more rows for "What could still be measured": noise in space itself, and a lone magnetic pole.
# Simple sums only. SI units.
import math
import numpy as np
c=2.99792458e8; G=6.67430e-11; hbar=1.054571817e-34; h=2*math.pi*hbar
e=1.602176634e-19; mu0=1.25663706212e-6; eps0=8.8541878128e-12; alpha=e*e/(4*math.pi*eps0*hbar*c)
lP=math.sqrt(hbar*G/c**3); tP=lP/c

print('1. NOISE IN SPACE ITSELF')
# (a) voxels that differ or jitter each by itself: a beam of area A averages over A/a^2 rows of voxels.
#     path error of the whole beam = d * sqrt(a^3 L / A)
for a,name in ((3.5e-29,'3.5e-29 m'),(1e-31,'1e-31 m'),(9*lP,'9 Planck lengths')):
    L=40.0; A=1e-4
    print('  voxels %-17s that differ by 17 %% each by itself: rows across 1 cm2 %.0e, one row is off by %.1e m, the beam by %.1e m'%(name,A/a**2,0.17*math.sqrt(L*a),0.17*math.sqrt(a**3*L/A)))
# (b) what the Holometer leaves if all rows across the beam jitter in step, with a memory of one crossing of the arm
for f in (0.10,0.25):
    h2=f*tP; L=40.0; Sx=h2*L*L; d2a=Sx/(2*(L/c)*L)
    print('  Holometer h^2 < %.2f Planck times: %.1e m per root Hz; in step across the beam: d^2*width < %.3f Planck lengths; at 1e-31 m d < %.2f %%'%(f,math.sqrt(Sx),d2a/lP,100*math.sqrt(d2a/1e-31)))

print('2. A LONE MAGNETIC POLE')
g=h/e
print('  one count of flux h/e = %.4e Wb; in units of the electron charge %.1f'%(g,1/(2*alpha)))
# (a) simple cubic grid of voxels, width a
G0=0.2527310098586630
Ea=0.5*g*g/mu0*G0
print('  simple cubic grid: energy*width = %.3e J m = %.1f hbar c'%(Ea,Ea/(hbar*c)))
# (b) Kelvin's foam: corners are the sodalite net, all seams alike. Laplacian integral over the zone.
ac=1.0
C=[(1/4,0,1/2),(3/4,0,1/2),(1/2,1/4,0),(1/2,3/4,0),(0,1/2,1/4),(0,1/2,3/4),
   (1/4,1/2,0),(3/4,1/2,0),(0,1/4,1/2),(0,3/4,1/2),(1/2,0,1/4),(1/2,0,3/4)]
C=np.array(C); n=len(C); ell=1/(2*math.sqrt(2))
bonds=[]
for i in range(n):
    for j in range(n):
        for sx in (-1,0,1):
            for sy in (-1,0,1):
                for sz in (-1,0,1):
                    d=C[j]+np.array((sx,sy,sz))-C[i]
                    if abs(np.linalg.norm(d)-ell)<1e-9: bonds.append((i,j,d))
cnt=[sum(1 for b in bonds if b[0]==i) for i in range(n)]
assert cnt==[4]*12, cnt
# check: the four seams at a corner add up to nothing, and conductivity = G/ac
for i in range(n):
    assert np.allclose(sum(b[2] for b in bonds if b[0]==i),0)
sig=sum(np.outer(b[2],b[2]) for b in bonds)/2
print('  conductivity of the seam net for one unit a seam:',np.round(np.diag(sig),6))
def R(N):
    k=(np.arange(N)+0.5)/N*2*math.pi
    tot=0.0
    kx,ky,kz=np.meshgrid(k,k,k,indexing='ij'); K=np.stack([kx.ravel(),ky.ravel(),kz.ravel()],1)
    H=np.zeros((len(K),n,n),complex)
    for i in range(n): H[:,i,i]=4
    for (i,j,d) in bonds: H[:,i,j]-=np.exp(1j*(K@d))
    inv=np.linalg.inv(H)
    return np.mean(np.real(np.einsum('kii->k',inv)))/n
r=[(N,R(N)) for N in (8,12,16,24)]
# error of the shifted grid goes as 1/N
x=np.array([1/a for a,_ in r]); y=np.array([b for _,b in r])
p=np.polyfit(x,y,2); Rinf=p[-1]
print('  pull of one corner to far away, one unit a seam:',[round(b,5) for _,b in r],'-> %.5f'%Rinf)
w=1/2**(1/3)     # width = cube root of a voxel's room, in units of the cell
EK=0.5*g*g/mu0*Rinf*w
print("  Kelvin's foam: energy*width = %.3e J m = %.1f hbar c"%(EK,EK/(hbar*c)))
for a,name in ((3.5e-29,'3.5e-29 m'),(1e-31,'1e-31 m'),(12.2*lP,'12.2 lP'),(7.3*lP,'7.3 lP')):
    for E,nm in ((Ea/a,'cubic'),(EK/a,'Kelvin')):
        print('  voxels %-10s %-6s: a pole holds %.2e J = %.1e GeV = %.2e kg, horizon radius/width %.2f'%(name,nm,E,E/e/1e9,E/c**2,2*G*E/c**4/a))
F=1.4e-16*1e4; v=1e-3*c; nn=4*math.pi*F/v
a=1e-31; corners=6/a**3
print('  MACRO: fewer than %.1e poles a cubic meter at 1e-3 c, one in a cube %.0f km wide, one corner in %.0e'%(nn,(1/nn)**(1/3)/1e3,corners/nn))
