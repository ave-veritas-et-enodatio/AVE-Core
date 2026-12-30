"""The numbers for the marks of sheets 16c and 16d, without any circuit: the lowest energy of a net of voxels whose walls are ordinary capacitors (q^2/2C) and whose corners carry slip parts
(volts = Vc sin(2 pi q), so Vc/2pi (1 - cos 2 pi q) joules; q = charge that has gone round the corner). A minimum over the charge round each corner, exact gradient. No price anywhere."""
import numpy as np, scipy.sparse as sp
from scipy.optimize import minimize
P2=2*np.pi; VC,CW=176.,1.32e-3                                                                 # sheet 16c: MeV for a unit of flux, units of flux. They give a pull of 180 a step and flux that falls to 1/e in 0.175 fm (calib.py)
VC6,CW6=35.7,.749e-3                                                                            # sheet 16d, six walls: the same pull and depth
class Net:
    """kind 'rows': square voxels, four walls, a corner = four voxels. kind 'six': six walls, a corner = three voxels. A wall that ends on the rim has half its capacitor, as in the circuit"""
    def __init__(s,kind,voxels):
        s.kind=kind; s.p=sorted(voxels); have=set(s.p); s.w={}
        for i,j in s.p:
            for a,b in ([(1,0),(0,1)] if kind=='rows' else [(1,0),(0,1),(-1,1)]):
                if (i+a,j+b) in have: s.w[((i,j),(i+a,j+b))]=len(s.w)
        r,c,v=[],[],[]; s.corner=[]
        for i,j in sorted(have|{(i-1,j) for i,j in s.p}|{(i,j-1) for i,j in s.p}|{(i-1,j-1) for i,j in s.p}):
            for R in ([[(0,0),(1,0),(1,1),(0,1)]] if kind=='rows' else [[(0,0),(1,0),(0,1)],[(1,0),(1,1),(0,1)]]):
                q=[(i+x,j+y) for x,y in R]
                if any(x not in have for x in q): continue
                for x,y in zip(q,q[1:]+q[:1]): f=(x,y) in s.w; r.append(s.w[(x,y) if f else (y,x)]); v.append(1. if f else -1.); c.append(len(s.corner))
                s.corner.append(q)
        s.D=sp.csr_matrix((v,(r,c)),shape=(len(s.w),len(s.corner))); s.half=np.maximum(np.asarray(abs(s.D).sum(1)).ravel()/2,.5)     # 1 inside, 1/2 on the rim
    def at(s,i,j): return (float(i),float(j)) if s.kind=='rows' else (i+j/2,j*3**.5/2)
    def road(s,way,unit,Q):
        for x,y in zip(way,way[1:]): Q[s.w[(x,y)] if (x,y) in s.w else s.w[(y,x)]]+=np.asarray(unit)*(1 if (x,y) in s.w else -1)
COLOR=np.array([[np.cos(P2*k/3),np.sin(P2*k/3)] for k in range(3)])                              # one unit of each color
PAIR=np.array([COLOR[0]-COLOR[1],COLOR[1]-COLOR[2],COLOR[2]-COLOR[0]])*2/3                      # what the slip part between two colors counts: 1, -1 or 0 for one unit of a color
def rest(net,Q0,C=CW,Vc=VC):
    n=Q0.shape[1]; K=len(net.corner); A=PAIR if n==2 else np.ones((1,1)); c=(C*net.half)[:,None]
    def f(z):
        q=z.reshape(K,n); Q=Q0+net.D@q; x=q@A.T; return (Q**2/c).sum()/2+Vc/P2*(1-np.cos(P2*x)).sum(),(net.D.T@(Q/c)+Vc*np.sin(P2*x)@A).ravel()
    z=np.zeros(K*n)
    for _ in range(3): r=minimize(f,z,jac=True,method='L-BFGS-B',options=dict(maxiter=50000,maxfun=100000,ftol=1e-16,gtol=1e-8,maxcor=40)); z=r.x
    q=z.reshape(K,n); return r.fun,Q0+net.D@q,q
def patch(n,Vc=VC,C=CW,W=13,H=9,first=3):
    """sheet 16c: W x H voxels, one end at (first, middle), the other n steps on. Returns joules, share of the flux that passes the five middle rows halfway (between the third and the fourth step)"""
    N=Net('rows',[(i,j) for i in range(W) for j in range(H)]); Q=np.zeros((len(N.w),1)); m=H//2; N.road([(first+k,m) for k in range(n+1)],[1.],Q); E,Q,q=rest(N,Q,C,Vc)
    k=(n-1)//2; return E,sum(Q[N.w[((first+k,m+d),(first+k+1,m+d))],0] for d in(-2,-1,0,1,2)),N,Q,q
def hexes(R): return [(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if abs(i+j)<=R]
ARM=[(1,0),(-1,1),(0,-1)]
def star(n,R=6,Vc=VC6,C=CW6,two=False):
    """sheet 16d: 127 voxels. Three ends n steps from the middle, or two ends n steps from it on either side"""
    N=Net('six',hexes(R)); Q=np.zeros((len(N.w),2))
    if two: N.road([(k,0) for k in range(-n,n+1)],COLOR[0],Q)
    else:
        for c,(a,b) in enumerate(ARM): N.road([(a*k,b*k) for k in range(n,-1,-1)],COLOR[c],Q)
    E,Q,q=rest(N,Q,C,Vc); return E,N,Q,q
def inarms(N,Q,q,n,C=CW6,Vc=VC6):
    """share of all joules in the voxels of the arms, and with their neighbors. A wall's joules go half to each voxel, a corner's in three"""
    vox=dict.fromkeys(N.p,0.)
    for (a,b),i in N.w.items():
        for v in (a,b): vox[v]+=(Q[i]**2).sum()/2/C/N.half[i]/2
    e=Vc/P2*(1-np.cos(P2*q@PAIR.T)).sum(1)
    for x,k in zip(e,N.corner):
        for v in k: vox[v]+=x/3
    on={(a*k,b*k) for a,b in ARM for k in range(n+1)}; near=on|{(i+a,j+b) for i,j in on for a,b in((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))}; T=sum(vox.values())
    return sum(vox[v] for v in on)/T,sum(vox.get(v,0) for v in near)/T
if __name__=='__main__':
    for Vc in(VC,0.):
        r=[patch(n,Vc) for n in range(1,7)]; E=[x[0] for x in r]; print('16c, Vc %.1f: joules'%Vc,np.round(E,2),'pull',np.round(np.diff(E),2),'flux in the five middle rows, halfway:',np.round([x[1] for x in r],4))
    S={n:star(n) for n in(1,2,3,4)}; T={n:star(n,two=True) for n in(1,2,3,4)}
    print('16d: star',{n:round(x[0],2) for n,x in S.items()},'pull on an arm',np.round(np.diff([S[n][0] for n in(1,2,3,4)])/3,2)); print('     two ends 2n apart',{n:round(x[0],2) for n,x in T.items()},'pull',np.round(np.diff([T[n][0] for n in(1,2,3,4)])/2,2))
    for n in(2,3,4): print('     arms %d: joules in the arms\' voxels %.3f, with their neighbors %.3f'%((n,)+inarms(*S[n][1:],n)))
