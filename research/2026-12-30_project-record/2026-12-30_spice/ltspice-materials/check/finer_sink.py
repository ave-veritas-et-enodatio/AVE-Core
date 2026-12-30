"""Sheet M9 cut finer, by sums, without a circuit: which share runs through the middle, and which along each rim?
The sheet has 15 squares of 1 cm. Water, a liquid without friction and jelly obey one equation here, so each line holds for all three.
Last line: the smooth sheet, a tap and a drain as points, with mirror images for the closed walls."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def net(n):                                     # n x n squares to each centimeter, n odd. The tap and the drain each fill one square centimeter
    nx,ny=5*n,3*n; q=lambda i,j:j*nx+i; E=[(q(i,j),q(i+a,j+b)) for j in range(ny) for i in range(nx) for a,b in((1,0),(0,1)) if i+a<nx and j+b<ny]; I,J=np.array(E).T; N=nx*ny
    A=sp.coo_matrix((np.ones(2*len(I)),(np.r_[I,J],np.r_[J,I])),(N,N)).tocsr(); L=sp.diags(np.asarray(A.sum(1)).ravel())-A; r=np.zeros(N)
    for c,s in((1,1.),(3,-1.)):
        for a in range(n):
            for b in range(n): r[q(c*n+a,n+b)]+=s/n/n
    v=np.zeros(N); v[1:]=sl.spsolve(L[1:,1:].tocsc(),r[1:]); m=2*n+n//2                    # m: the middle column
    f=np.array([(v[q(m-1,j)]-v[q(m+1,j)])/2 for j in range(ny)]); return f[n:2*n].sum(),f[:n].sum()
def smooth(a,b,M=60,n=40):                      # what crosses the middle line between the heights a and b (cm)
    m=np.arange(-M,M+1); X,Y=np.meshgrid(10.*m,6.*m); t,w=np.polynomial.legendre.leggauss(n); s=0
    for y,k in zip((a+b)/2+(b-a)/2*t,w*(b-a)/2):
        for x0,q in((1.5,1.),(3.5,-1.)):
            for sx in(1,-1):
                for sy in(1,-1): dx=2.5-X-sx*x0; dy=y-Y-sy*1.5; s+=k*q*(dx/(dx*dx+dy*dy)).sum()/(2*np.pi)
    return s
if __name__=='__main__':
    for n in(1,3,5,9,15,25): print('%5d squares: %.3f through the middle, %.3f along each rim'%((15*n*n,)+net(n)))
    print('smooth sheet: %.3f through the middle, %.3f along each rim'%(smooth(1,2),smooth(0,1)))
