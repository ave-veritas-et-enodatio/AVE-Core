# Line 1, own sums. Levels and closed formulas only.
import numpy as np, math
c=299792458.; hb=1.054571817e-34; q=1.602176634e-19; yr=365.25*86400; a=1e-31; T=13.8e9*yr; ln2=math.log(2)
# 1. light on a cubic net: E on 3 links (walls), B on 3 squares (seams). Where does a resistor sit, and what does a long wave lose?
def net(kv,kind,g):
    d=[np.exp(1j*k)-1 for k in kv]
    C=np.array([[0,-d[2],d[1]],[d[2],0,-d[0]],[-d[1],d[0],0]])   # curl on links -> squares
    H=C.conj().T; I=np.eye(3); Z=np.zeros((3,3))
    M=np.block([[Z.astype(complex),H],[-C,Z]])
    if kind=='across the wall (leaky wall)': M[:3,:3]-=g*I
    if kind=='in series with the wall'     : M[3:,3:]-=g*C@H
    if kind=='in series with the coil'     : M[3:,3:]-=g*I
    if kind=='across the coil'             : M[:3,:3]-=g*H@C
    if kind=='voxel to ground (charge)'    :
        n=np.array(d).conj().reshape(3,1); P=(n.conj()@n.T)/(np.linalg.norm(n)**2)  # part of E that ends on charge
        P=np.array(d).reshape(3,1)@np.array(d).conj().reshape(1,3)/np.sum(np.abs(d)**2)
        M[:3,:3]-=g*P
    w=np.linalg.eigvals(M); osc=w[np.abs(w.imag)>1e-6]
    return -2*osc.real.min(), -2*osc.real.max()
u=np.array([1,2,3])/math.sqrt(14)
for kind in ['across the wall (leaky wall)','in series with the coil','in series with the wall','across the coil','voxel to ground (charge)']:
    out=[]
    for N in (50,100,200):
        k=2*math.pi/N; out.append(net(k*u,kind,1e-3)[0]/1e-3)
    p='flat' if abs(out[0]-out[2])<1e-3*abs(out[0]) else 'power of k %.2f, over k^2 %.3f'%(math.log(out[0]/out[2])/math.log(4) if out[2]>1e-9 else 0,out[2]/(2*math.pi/200)**2)
    print('%-32s share of energy lost a beat / g: %s  %s'%(kind,['%.3g'%x for x in out],p))
# 2. limits
drain=ln2*a/(c*T); print('beat %.3g s, path %.3g m; flat loss at most %.2g a beat, %.2g a second'%(a/c,c*T,drain,ln2/T))
def fr(k,D): return ln2*a/D/(k*a)**2
print('k^2 loss: 500 nm for 13.8e9 y %.2g; 400 %.2g; 700 %.2g'%tuple(fr(2*math.pi/l,c*T) for l in (500e-9,400e-9,700e-9)))
ly=c*yr
for E,D,n in ((1e15,6500,'1 PeV Crab'),(1.1e15,6500,'1.1 PeV Crab'),(3.7e15,29000,'3.7 PeV, 29,000 ly')):
    k=E*q/(hb*c); print(n,'ka %.2g'%(k*a),'k^2 loss at most %.2g'%fr(k,D*ly))
# the oldest light, stretched on the way: integral of (1+z)^2 dt
H0=67.4e3/3.0857e22; Om=.315; Or=9.2e-5; OL=1-Om-Or
x=np.linspace(0,math.log(1091),200001); z=np.exp(x)-1; H=H0*np.sqrt(Om*(1+z)**3+Or*(1+z)**4+OL)
tz=lambda f:float(np.sum((f/H)[1:]+(f/H)[:-1])/2*(x[1]-x[0]))
print('time since then %.4g y; stretched time for k^2 loss %.3g times that'%(tz(np.ones_like(z))/yr, tz((1+z)**2)/tz(np.ones_like(z))))
k0=2*math.pi/1.06e-3; print('oldest light (1.06 mm now): k^2 loss at most %.2g'%(ln2/(tz((1+z)**2)*c*a*k0**2)))
# 3. a closed world with unchanging rules: total energy exact, light still lost if there is something soft to warm
rng=np.random.default_rng(5)
def share(lo,hi,n=1500,w0=1.,g=.004):
    w=np.sort(rng.uniform(lo,hi,n)); A=np.diag(np.r_[w0,w]); A[0,1:]=A[1:,0]=g*math.sqrt(1500/n)
    e,v=np.linalg.eigh(A); return np.sum(v[0]**4), np.abs(A-A.T).max(), e
for nme,lo,hi in (('soft hidden states all round the light',0,2),('hidden states only from 10 times up',10,12)):
    s,_,e=share(lo,hi); print(nme,': all levels real, energy exact; light keeps in the long run %.4f of its energy'%s)
# 4. beats, new voxels
print('h per beat %.3g J = %.3g eV'%(2*math.pi*hb*c/a,2*math.pi*hb*c/a/q))
print('new voxels: 3H0 = %.2g a second a voxel, one in %.2g beats; light left then keeps 1/%d of its energy, all its quanta'%(3*H0,c/a/(3*H0),1091))
v=370e3; print('voxels swept past at 370 km/s: %.2g a second, visible light beats %.2g a second'%(v/a,c/500e-9))
# 5. a pole on a cube: raw turns of the six squares sum to nothing, so one square at least must turn by more than half a turn
def flux(th):  # th: 12 links of a cube, by dict
    s=0;big=0
    for d in range(3):
        e,f=(d+1)%3,(d+2)%3
        for side in (0,1):
            p=[0,0,0];p[d]=side
            L=lambda m,o:th[(m,)+tuple(o)]
            pe=p.copy();pe[e]=1;pf=p.copy();pf[f]=1
            F=L(e,p)+L(f,pe)-L(e,pf)-L(f,p)
            r=(F+math.pi)%(2*math.pi)-math.pi; s+=(1 if side else -1)*r; big=max(big,abs(F))
    return round(s/(2*math.pi)),big
links=[(m,)+tuple(o) for m in range(3) for o in np.ndindex(2,2,2) if o[m]==0]
cnt=0;mn=9
for t in range(60000):
    th={l:x for l,x in zip(links,rng.uniform(-1.3,1.3,12))}
    m,b=flux(th)
    if m: cnt+=1; mn=min(mn,b)
print('cubes with a pole',cnt,'of 60000; smallest largest turn of a square among them %.3f half turns'%(mn/math.pi))
