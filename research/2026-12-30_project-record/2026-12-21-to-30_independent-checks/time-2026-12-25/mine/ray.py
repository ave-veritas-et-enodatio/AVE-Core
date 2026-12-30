# 25 Dec 2026, second reader's own. Vacuum Cherenkov of a bundle on a net: light E=k(1-cg (kd)^2), constituents E=k(1-cq (kd)^2)
# u = sum over constituents of <z^3>. A nucleus: one quantum may carry y<=n/A of the push (n nucleons' worth). d in m.
import numpy as np
HC,MN,LP=1.973269804e-7,0.93827209e9,1.616255e-35
U=0.039
def dmax(E,A,cg,cq,cap,recoil='nucleus'):
    if recoil=='nucleon': E,A,cap=E/A,1,1
    y=np.linspace(1e-6,.9999*min(cap,1),200001); gain=cg*y**3-cq*U/A**2*(1-(1-y)**3); need=(A*MN)**2/(2*E**2)*y/(1-y); ok=gain>0
    return HC/E*np.sqrt((need[ok]/gain[ok]).min()) if ok.any() else np.inf
cases={'8 equal grips, edge':1/12,'8 equal grips, body':1/18,'cubes, smooth time, edge':1/24,'Kelvin, smooth time, edge':.00205,'foam thrown':.0100,'foam evened':.0065,'foam evened + equal grip on own past':.0065+1/24}
E=3.2e20
print('largest spacing in Planck lengths, ray of 3.2e20 eV, quarks slowed as light')
for n,c in cases.items():
    r=[dmax(E,1,c,c,1),dmax(E,56,c,c,1),dmax(E,56,c,c,1/56),dmax(E,56,c,c,1,'nucleon'),dmax(E,56,c,c,5/56)]
    print(f'{n:38s} cg {c:.4f} proton {r[0]/LP:.4f} | iron as in the note {r[1]/LP:.3f} | iron, a quantum of one nucleon at most {r[2]/LP:.2f} to {r[3]/LP:.2f} | five nucleons worth {r[4]/LP:.2f}')
print('proton as ONE thing not slowed at all:',dmax(E,1,1/12,0,1)/LP,' as a bundle:',dmax(E,1,1/12,1/12,1)/LP)
print('quarks slowed r times as much as light, proton, 8 grips edge:',{r:round(dmax(E,1,1/12,r/12,1)/LP,5) for r in (1,4,8,16,20,24,25.5,26)})
print('protons surely there: 2.5e18 eV',{n:round(dmax(2.5e18,1,c,c,1)/LP,2) for n,c in cases.items()})
# rate: nucleon in its rest frame alpha*m, slowed by gamma
g=E/56/MN; G=MN/137/g; print('rate for a nucleon of',E/56,'eV: about %.1e per s; ways of 30 million light years last %.1e s'%(G/6.582e-16,30e6*3.156e7))
# scalar theorem: lowest branch never faster than its long-wave slope with positive ties and smooth time: random nets
rng=np.random.default_rng(0); worst=-9
from scipy.linalg import eigh
for t in range(200):
    n=8; X=rng.random((n,3)); H=[]
    import itertools
    sh=np.array(list(itertools.product((-1,0,1),repeat=3))); pr=[]
    for i in range(n):
        D=X+sh[:,None]-X[i]; r=np.linalg.norm(D,axis=2); 
        for s in range(27):
            for j in range(n):
                if 0<r[s,j]<.75: pr.append((i,j,D[s,j],rng.random()**3))
    m=rng.random(n)+.1; q=rng.normal(size=3); q/=np.linalg.norm(q)
    def lev(k):
        K=np.zeros((n,n),complex)
        for i,j,d,c in pr:
            K[i,i]+=c; K[j,j]+=c; ph=np.exp(1j*k*(q@d)); K[i,j]-=c*ph; K[j,i]-=c*np.conj(ph)
        return np.sqrt(abs(eigh(K,np.diag(m),eigvals_only=True)[0]))/k
    v0=lev(1e-3); worst=max(worst,max(lev(k)/v0-1 for k in (.1,.5,1,2,3)))
print('200 random nets with positive ties: the lowest wave over its long-wave pace minus one, largest',worst)
