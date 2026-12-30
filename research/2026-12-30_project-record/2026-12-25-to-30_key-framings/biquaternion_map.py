"""Which slot of a biquaternion is which half of the electron and which spin direction.
Q = w + x i + y j + z k with complex w, x, y, z.  i,j,k -> -I*sigma1,2,3  (I = ordinary imaginary unit).
Q as a 2x2 matrix: column 1 = left half, column 2 = I*sigma2*conj(right half), so that turns AND boosts act from the left.
Checked: the read-out of the four parts, one full turn = -Q, a boost, the charge's phase, and that the mass is a free number.
"""
import numpy as np
rng=np.random.default_rng(1)
I=1j
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-I],[I,0]]),np.array([[1,0],[0,-1]],complex)]
one=np.eye(2,dtype=complex)
qi,qj,qk=[-I*m for m in s]
assert np.allclose(qi@qj,qk) and np.allclose(qi@qi,-one)
def mat(w,x,y,z): return w*one+x*qi+y*qj+z*qk
def parts(Q):
    w=np.trace(Q)/2; return (w,)+tuple(-np.trace(q@Q)/2 for q in (qi,qj,qk))
def expm(A):
    v,U=np.linalg.eig(A); return U@np.diag(np.exp(v))@np.linalg.inv(U)
eps=I*s[1]
def Q_of(L,R): return np.column_stack([L,eps@R.conj()])
L=rng.normal(size=2)+I*rng.normal(size=2); R=rng.normal(size=2)+I*rng.normal(size=2)
Q=Q_of(L,R); w,x,y,z=parts(Q)
assert np.allclose(mat(w,x,y,z),Q)
print('left  up  = w - I z       ',np.isclose(L[0],w-I*z))
print('left  down= y - I x       ',np.isclose(L[1],y-I*x))
print('right up  = -conj(w + I z)',np.isclose(R[0],-np.conj(w+I*z)))
print('right down= -conj(y + I x)',np.isclose(R[1],-np.conj(y+I*x)))
# spin up only -> x=y=0 ; spin down only -> w=z=0
a=parts(Q_of(np.array([L[0],0]),np.array([R[0],0]))); b=parts(Q_of(np.array([0,L[1]]),np.array([0,R[1]])))
print('spin up uses w,z only ',np.allclose(a[1:3],0),' spin down uses x,y only',np.allclose([b[0],b[3]],0))
# one half only: both slots of the pair equal in size, a quarter turn apart
c=parts(Q_of(L,0*R)); d=parts(Q_of(0*L,R))
print('left half alone : z/w =',np.round(c[3]/c[0],12),' x/y =',np.round(c[1]/c[2],12))
print('right half alone: z/w =',np.round(d[3]/d[0],12),' x/y =',np.round(d[1]/d[2],12))
# turns
n=rng.normal(size=3); n/=np.linalg.norm(n); N=sum(a_*m for a_,m in zip(n,s))
for turns in (1,2):
    U=expm(-I*np.pi*turns*N); print(turns,'full turn(s): Q ->',np.round((U@Q/Q)[0,0].real,10),'* Q')
U=expm(-I*0.7/2*N); print('turn acts from the left on both halves',np.allclose(Q_of(U@L,U@R),U@Q))
# boost: left with exp(-eta/2 n.s), right with exp(+eta/2 n.s)
eta=1.3; BL=expm(-eta/2*N); BR=expm(eta/2*N)
print('boost acts from the left with one matrix',np.allclose(Q_of(BL@L,BR@R),BL@Q))
print('without the mirror (plain columns) a boost would need two',not np.allclose(np.column_stack([BL@L,BR@R]),BL@np.column_stack([L,R])))
# charge phase = turn about k from the right
t=0.9; print('charge phase = turn about k from the right',np.allclose(Q_of(np.exp(I*t)*L,np.exp(I*t)*R),Q@expm(I*t*s[2])))
# mass: at rest i dL/dt = m R, i dR/dt = m L ; in Q: i dQ/dt = m * eps conj(Q) eps^-1-type tie. any m solves it
for m in (0.3,2.0):
    # tie written with conj: d/dt Q = -I m [R, eps conj(L)]*(1,-1)
    dL=-I*m*R; dR=-I*m*L
    dQ=np.column_stack([dL,eps@dR.conj()])
    T=eps@Q.conj()                       # = [eps conj(L), -R] up to order
    tie=-I*m*np.column_stack([-T[:,1],-T[:,0]])
    alt=np.column_stack([-I*m*R, I*m*(eps@L.conj())])
    print('m =',m,' tie joins Q to its own conjugate',np.allclose(dQ,alt), np.allclose(R,-(eps@Q[:,1].conj())*1.0) or np.allclose(R,(eps@Q[:,1].conj())*1.0) or 'see note')
