"""The numbers for sheet 16's marks, from a convex solver (scipy, exact gradient), without any circuit: price on a voxel with rounding q0 and the ordinary part 1 F a wall"""
import numpy as np, sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from star import net,at,RGB
from scipy.optimize import minimize
import scipy.sparse as sp
V0=180.
def solve(P,W,ends,law='voxel',price=V0,q0=.003,C=1.,full=0,nc=1):
    """walls carry Q (nc parts). Only fluxes that balance at every voxel: Q = particular + loops (null space)"""
    n,m=len(P),len(W); a,b=np.array(W).T; k=np.arange(m); B=np.zeros((n,m)); B[a,k]=1; B[b,k]=-1; q=np.zeros((n,nc))
    for i,w in ends.items(): q[i]+=np.atleast_1d(w)
    Qp=np.linalg.lstsq(B,q,rcond=None)[0]; u,s,vt=np.linalg.svd(B); Z=vt[(s>1e-9).sum():].T                                                  # loops
    h=(P[b]-P[a])/2; Mx=np.zeros((n,m)); My=np.zeros((n,m)); Mx[a,k]+=h[:,0]; Mx[b,k]+=h[:,0]; My[a,k]+=h[:,1]; My[b,k]+=h[:,1]
    def f(z):
        Q=Qp+Z@z.reshape(-1,nc); E=(Q**2).sum()/2/C; g=Q/C
        if price:
            if law=='voxel':
                X,Y=Mx@Q,My@Q; S=(X**2).sum(1)+(Y**2).sum(1)+q0**2
                if full: det=X[:,0]*Y[:,1]-X[:,1]*Y[:,0]; r=np.sqrt(det**2+q0**4); S=S+2*full*r; sg=full*det/r
                R=np.sqrt(S); E+=price*(R-R.min()*0).sum()-price*n*np.sqrt(q0**2+(2*full*q0**2)); gx=X/R[:,None]; gy=Y/R[:,None]
                if full: gx=gx+np.c_[sg*Y[:,1],-sg*Y[:,0]]/R[:,None]; gy=gy+np.c_[-sg*X[:,1],sg*X[:,0]]/R[:,None]
                g=g+price*(Mx.T@gx+My.T@gy)
            else: R=np.sqrt((Q**2).sum(1)+q0**2); E+=price*(R-q0).sum(); g=g+price*Q/R[:,None]
        return E,(Z.T@g).ravel()
    z=np.zeros(Z.shape[1]*nc)
    for it in range(6): r=minimize(f,z,jac=True,method='L-BFGS-B',options=dict(maxiter=20000,maxfun=40000,ftol=1e-15,gtol=1e-7,maxcor=60)); z=r.x
    return r.fun,Qp+Z@z.reshape(-1,nc)
if __name__=='__main__':
    P,W=net('rows',lambda x,y:0<=x<=6 and 0<=y<=4); P=np.array(P); w={x:i for i,x in enumerate(W)}; I=lambda x,y:at(P,x,y)[0]; wall=lambda p,q:w.get((I(*p),I(*q)))
    for nm,kw in (('voxel',{}),('wall',dict(law='wall')),('ordinary',dict(price=0))):
        E={}
        for e in((2,2),(4,2),(6,2),(2,4)): E[e],Q=solve(P,W,{I(0,2):1.,I(*e):-1.},**kw); 
        E6,Q=solve(P,W,{I(0,2):1.,I(6,2):-1.},**kw); sh=Q[wall((2,2),(3,2)),0]; ln=[Q[wall((2,j),(3,j)),0] for j in range(5)]
        print('%-9s E(0.4,0.8,1.2 fm) = %.2f %.2f %.2f  slope %.2f MeV/fm; diagonal %.2f, pull over the row\'s %.4f; middle row carries %.4f, rows %s; E ratio %.5f'%(nm,E[(2,2)],E[(4,2)],E[(6,2)],(E[(6,2)]-E[(2,2)])/.8,E[(2,4)],E[(2,4)]/np.sqrt(8)/(E[(6,2)]/6),sh,np.round(ln,3),E[(6,2)]/E[(2,2)]))
