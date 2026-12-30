"""Two sums behind sheet 16c that the sheet itself doesn't show: the pull along other directions, and the same parts in three directions (a slip part at every seam)"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from marks_slip import *
def tilted(vec,C=CW,Vc=VC,m=6):
    """two ends vec apart on a big flat sheet, cut m steps from the string. The unit is first laid along a staircase, then left to find its rest"""
    v=np.array(vec,float); L=np.hypot(*v); t=v/L; n=np.array([-t[1],t[0]]); B=range(-m-2,max(vec)+m+3)
    N=Net('rows',[(x,y) for x in B for y in B if -m<=x*t[0]+y*t[1]<=L+m and abs(x*n[0]+y*n[1])<=m]); way=[(0,0)]
    while way[-1]!=tuple(vec):
        x,y=way[-1]; way.append((x+1,y) if y==vec[1] or (x<vec[0] and abs((x+1)*n[0]+y*n[1])<=abs(x*n[0]+(y+1)*n[1])) else (x,y+1))
    Q=np.zeros((len(N.w),1)); N.road(way,[1.],Q); return rest(N,Q,C,Vc)[0],L
def deep(n,C,Vc,a=9,m=3):
    """cubes, a x a x (n + 1 + 2m), two ends n apart on the middle line. One ring charge on every seam of the three kinds; a slip part in every ring"""
    S=(a,a,n+1+2*m); I=lambda x,y,z:(x*S[1]+y)*S[2]+z; N=S[0]*S[1]*S[2]; e=np.eye(3,dtype=int); r,c,v=[],[],[]; k=0
    ok=lambda p:all(0<=q<s for q,s in zip(p,S))
    for ax in range(3):                                       # seam along ax: the ring goes round in the two other directions
        u,w=(ax+1)%3,(ax+2)%3
        for p in np.ndindex(*S):
            p=np.array(p); q=[p,p+e[u],p+e[u]+e[w],p+e[w]]
            if not all(ok(x) for x in q): continue
            for f,g,s in((q[0],u,1),(q[1],w,1),(q[3],u,-1),(q[0],w,-1)): r.append(3*I(*f)+g); c.append(k); v.append(float(s))
            k+=1
    D=sp.csr_matrix((v,(r,c)),shape=(3*N,k)); Q0=np.zeros(3*N); h=a//2
    for z in range(m,m+n): Q0[3*I(h,h,z)+2]+=1
    def f(q): Q=Q0+D@q; return (Q@Q)/2/C+Vc/P2*(1-np.cos(P2*q)).sum(),D.T@Q/C+Vc*np.sin(P2*q)
    x=np.zeros(k)
    for _ in range(3): o=minimize(f,x,jac=True,method='L-BFGS-B',options=dict(maxiter=20000,maxfun=40000,ftol=1e-15,gtol=1e-7)); x=o.x
    return o.fun
if __name__=='__main__':
    P=lambda a,b:(lambda A,B:(B[0]-A[0])/(B[1]-A[1]))(tilted(a),tilted(b)); r=P((8,0),(14,0))
    print('flat: pull along a row %.2f MeV a step; over it, along 1:1 %.4f, 2:1 %.4f, 3:1 %.4f, 3:2 %.4f'%(r,P((6,6),(10,10))/r,P((8,4),(12,6))/r,P((9,3),(12,4))/r,P((6,4),(12,8))/r))
    # three directions: the same depth; the values that give the same pull have to be found anew, here only the steadiness counts
    for Vc in(VC,0.):
        E=[deep(n,CW,Vc) for n in range(1,8)]; print('three directions, Vc %.0f: joules'%Vc,np.round(E,1),'pull',np.round(np.diff(E),2))
