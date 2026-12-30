"""The opposite of "Kelvin's net has no place for a charge", tried. 2026-12-30.
Larmor 1897 (part III, section 4): cut a thin channel through a medium that resists only twisting, turn its walls, fill it and weld it shut. Its two ends stay behind as a + and a -.
Here on the net itself: balls with four neighbours, stiff bars, flywheels inside the balls (kelvin_net.py). Each ball gets a welded-in twist t along a line of width w from A to B; the net then relaxes.
Left over per ball: e = (turn of the ball) - t. Energy = sum of e^2/2, stiffness 1, bars of length 1. Small signal, at rest, lossless.
Known law to compare with: Coulomb's, e = -k(k.t)/k^2 for every wavelength, the field of the line's two ends."""
import numpy as np
from math import *
ok=[0,0]
def check(n,good,txt): ok[0]+=bool(good); ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': '+txt)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3.); X=np.array([[[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]] for a in n])
A=n[1:]-n[0]; B=2*pi*np.linalg.inv(A).T
def grid(N):
    m=np.stack(np.meshgrid(*[np.arange(N)]*3,indexing='ij'),-1).reshape(-1,3)[1:]/N; k=m@B
    G=np.array([[i,j,l] for i in (-2,-1,0,1) for j in (-2,-1,0,1) for l in (-2,-1,0,1)])@B
    best=k.copy(); b2=(k**2).sum(1)
    for g in G: q=k+g; q2=(q**2).sum(1); s=q2<b2-1e-12; best[s]=q[s]; b2[s]=q2[s]
    return best
def pieces(k):                                                        # turn of both balls from their shifts, and the four stiff bars
    f=np.exp(1j*k@n.T); I=np.eye(3); K=len(k); D=np.zeros((K,4,3,6),complex); D[:,:,:,:3]=-I; D[:,:,:,3:]=f[:,:,None,None]*I
    tA=3/8*np.einsum('iab,kibc->kac',X,D); tB=3/8*np.einsum('iab,kibc,ki->kac',X,D,f.conj()); C=np.einsum('ia,kiab->kib',n,D); return np.concatenate([tA,tB],1),C
def relax(k,t):                                                       # lowest energy over all shifts the bars allow
    M,C=pieces(k); _,_,Vh=np.linalg.svd(C); N=Vh[:,4:].conj().transpose(0,2,1); R=M@N; T=np.concatenate([t,t],1)
    U,s,_=np.linalg.svd(R,full_matrices=False); keep=(s>1e-9)[:,:,None]; p=np.einsum('kaj,kj->ka',U*keep.transpose(0,2,1),np.einsum('kaj,ka->kj',U.conj(),T)); return p-T
def line(k,d,w): z=k[:,2]; L=np.where(abs(z)<1e-12,d,2*np.sin(z*d/2)/np.where(abs(z)<1e-12,1,z)); return np.outer(L*np.exp(-(k**2).sum(1)*w*w/2),[0,0,1.])+0j
k=grid(40); vol=len(k)+1; kh=k/np.linalg.norm(k,axis=1)[:,None]
def at(k,e,r): return ((e*np.exp(1j*k@np.array(r))[:,None]).sum(0)/vol).real
print('1. THE FIELD THE WELD LEAVES BEHIND, against Coulomb\'s, 300 random directions'); rng=np.random.default_rng(1); off=[]
for lam in (30.,100.,1000.):
    u=rng.normal(size=(300,3)); u/=np.linalg.norm(u,axis=1)[:,None]; q=u*2*pi/lam; t=np.tile([0,0,1.+0j],(300,1)); e=relax(q,t); c=-u[:,2][:,None]*u
    m,g=(e[:,:3]+e[:,3:])/2,(e[:,:3]-e[:,3:])/2; off.append(np.sqrt((abs(m-c)**2).sum(1)).max()); print('  wavelength %5.0f bars: mean of the two kinds of ball off by %.1e at most, the two kinds apart by %.1e'%(lam,off[-1],np.sqrt((abs(g)**2).sum(1)).max()))
check('Coulomb\'s field, and the difference falls as the square of the wavelength',off[1]<1e-3 and abs(log(off[1]/off[2])/log(10)-2)<.02,'1 part in %.0f at 100 bars, power %.2f'%(1/off[1],log(off[1]/off[2])/log(10)))
w,d=2.,16.; t=line(k,d,w); e=relax(k,t); c=-np.einsum('ka,ka->k',kh,t)[:,None]*kh; worst=0
for r in ((6,0,0),(10,0,0),(7.07,7.07,0),(0,0,d/2+6),(0,0,d/2+10)): a,q=at(k,(e[:,:3]+e[:,3:])/2,r),at(k,c,r); worst=max(worst,np.linalg.norm(a-q)/np.linalg.norm(q))
print('  already 6 to 10 bars from a line of 16 bars the field is within %.0f %% of Coulomb\'s'%(100*worst))
def proj(k,T):                                                         # nearest turns of the two balls that the bars allow
    M,C=pieces(k); _,_,Vh=np.linalg.svd(C); N=Vh[:,4:].conj().transpose(0,2,1); R=M@N; U,s,_=np.linalg.svd(R,full_matrices=False); keep=(s>1e-9)[:,:,None]
    return np.einsum('kaj,kj->ka',U*keep.transpose(0,2,1),np.einsum('kaj,ka->kj',U.conj(),T))
print('2. THE PULL BETWEEN THE ENDS. Weld shaped to the net: each flywheel is set to the turn its own ball has when the channel wall is turned. Line 3 bars wide, energy left at each length against Coulomb\'s in the same box:')
q=k*np.array([1,1,0]); q[np.linalg.norm(q,axis=1)<1e-9]=[1e-5,0,0]; shape=proj(q,np.tile([0,0,1,0,0,1.+0j],(len(k),1))); E,cb,w=[],[],3.
for d in (4.,8.,12.,16.,20.): t=line(k,d,w); T=shape*t[:,2:3]; E.append((abs(proj(k,T)-T)**2).sum()/2/vol); cb.append((abs(np.einsum('ka,ka->k',kh,t))**2).sum()/vol); print('  %2.0f bars: %.5f, Coulomb %.5f, ratio %.4f'%(d,E[-1],cb[-1],E[-1]/cb[-1]))
worst=max(abs(a/b-1) for a,b in zip(E,cb)); check('the ends pull as + and - do, and the line itself is free',worst<.01,'worst %.1f %%, over the last 4 bars the line costs %.1e a bar more than Coulomb\'s'%(100*worst,((E[-1]-E[-2])-(cb[-1]-cb[-2]))/4))
print('   Set both kinds of ball alike instead and the line costs a little for each bar, less and less as it gets wider:'); cost=[]
for w in (1.5,3.):
    v=[]
    for d in (12.,16.): t=line(k,d,w); v.append((abs(relax(k,t))**2).sum()/2/vol-(abs(np.einsum('ka,ka->k',kh,t))**2).sum()/vol)
    cost.append((v[1]-v[0])/4); print('  width %.1f bars: %.2e a bar'%(w,cost[-1]))
p_=log(cost[0]/cost[-1])/log(2); check('that falls about as the fourth power of the width',3.5<p_<4.5,'power %.2f'%p_)
print('3. IT IS ALL OF MAXWELL, long waves: speed of the balls = magnetic, twist left over = electric, ends = charge, moving ends = current. Two lines of algebra:')
print('   density x shift\'\' = -curl(stiffness x e)/2 ; e\' = curl(shift\')/2 - t\' ; so div e = -div t is kept, and t\' is the current')
print('4. PRICES: nothing here says how big one twist is, so charge isn\'t whole. And the field is a steady twist: flywheels give in after 2 H/(stiffness x tilt), later the more spin they carry')
print('\n%d of %d checks pass'%tuple(ok))
