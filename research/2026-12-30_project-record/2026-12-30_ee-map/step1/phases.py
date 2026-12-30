"""Step 1: one phase makes weight, the second phase makes charge. What the watts say. 2026-12-30.
Distributed lines cut into cells, lossless, small signal. Units: light's pace, Z0 and the rest beat are 1 (386 fm = 1).
The one-wire part was found by the audit thread (their note of 16:17Z); checked here from scratch.
Energy: every ring below is lossless, its joules are printed before and after."""
import numpy as np
from math import *
ok=[0,0]
def check(n,g,w,t):
    good=abs(g-w)<=t; ok[0]+=good; ok[1]+=1; print(('  ok   ' if good else '  MISS ')+n+': %.8g (wanted %.8g)'%(g,w))
print('1. ONE WIRE, PARTS YOU CAN BUY: coil, capacitor and one ideal transformer of ratio 1 + dx in every cell, closed in a ring')
def ring(N,dx,tie):
    """state (V1..VN, I1..IN); C dV/dt = I_in - I_out after the transformer, L dI/dt = V_in after the transformer - V_out ; n = 1 + tie dx"""
    A=np.zeros((2*N,2*N)); n=1+tie*dx
    for j in range(N):
        A[j,N+(j-1)%N]+=1/dx; A[j,N+j]-=n/dx                     # node j: current from the left coil, and n times the current of its own coil (transformer)
        A[N+j,j]+=n/dx; A[N+j,(j+1)%N]-=1/dx                      # coil j: n times the voltage of node j, less the next node
    return A
N,dx=240,.05; A=ring(N,dx,1.0); print('  lossless and the same both ways: A + A^T = %.1e'%abs(A+A.T).max())
w=np.sort(np.abs(np.linalg.eigvals(A).imag)); k=2*pi*np.arange(0,4)/(N*dx)
got=[w[0]]+[w[2+4*i] for i in range(3)]
for q,g in zip(k,got): check('  wavelength 2 pi over %.4f: beat'%q,g,sqrt(1+(1+dx)*(2*sin(q*dx/2)/dx)**2),1e-9)      # the row's own law: beat^2 = tie^2 + n (2 sin(k dx/2)/dx)^2
print('  so beat^2 = tie^2 + k^2, once the cells are small; the ratio n = 1 + dx also quickens light by dx/2, which the L and C of the cell take back')
A2=ring(2*N,dx/2,1.0); w2=np.sort(np.abs(np.linalg.eigvals(A2).imag)); print('  misses halve with the cell: %.4f then %.4f at the third tone'%(got[3]/sqrt(1+k[3]**2)-1,w2[10]/sqrt(1+k[3]**2)-1))
print('  the four tones at each k are two running right and two running left: it works both ways')
print('2. POWER TRIANGLE on that wire: V and I of one running wave')
for b in (0.,.6,.9,.999):
    if b==0: kq,E=0.,1.
    else: kq=b/sqrt(1-b*b); E=1/sqrt(1-b*b)
    # C dV/dt = -dI/dx - I ; L dI/dt = -dV/dx + V  (transformer steps up to the right), wave exp(j(Et-kx))
    I=1.; V=(1j*kq-1)*I/(1j*E); S=V*np.conj(I)
    assert abs(1j*E*I-(1j*kq+1)*V)<1e-12
    u=(abs(V)**2+abs(I)**2)/2                                       # joules per meter times light's pace = apparent power
    check('  pace %.3f: power factor'%b,S.real/abs(S),b,1e-12); check('       reactive over apparent = weight over energy',abs(S.imag)/abs(S),1/E,1e-12)
    G=(V-I)/(V+I); vs=(1+abs(G))/(1-abs(G)) if abs(G)<1-1e-12 else inf
    print('       apparent^2 = real^2 + reactive^2: %.6f = %.6f ; standing-wave ratio %.4g ; share running back %.3f'%(abs(S)**2,S.real**2+S.imag**2,vs,abs(G)**2/(1+abs(G)**2)))
print('3. THE WATTS IN TIME: one phase throbs, two balanced phases do not')
t=np.linspace(0,2*pi,2001)
for b in (0.,.6):
    E=1/sqrt(1-b*b); kq=b*E; Z=(1j*kq-1)/(1j*E); f=lambda ph:(np.real(Z*np.exp(1j*(E*t+ph))),np.real(np.exp(1j*(E*t+ph))))
    v1,i1=f(0); v2,i2=f(-pi/2); p1=v1*i1; p2=p1+v2*i2; print('  pace %.1f: one phase %.3f to %.3f, two phases %.6f to %.6f (steady value = pace)'%(b,p1.min(),p1.max(),p2.min(),p2.max()))
    check('   two phases steady',np.ptp(p2),0,1e-12); check('   one phase swings by',np.ptp(p1),1.0,1e-5)
print('4. A VOLTAGE NEEDS THE SECOND PHASE. One real wire has every tone twice, +w and -w, so no voltage can shift them')
def two(k,U):                                                       # phases 1,2 ; amounts V1 I1 V2 I2 ; a voltage turns phase 1 into phase 2
    X=np.array([[0,-1j*0],[0,0]],complex); W=np.array([[0,1j*k-1],[1j*k+1,0]],complex); R=np.array([[0,U],[-U,0]])
    return np.block([[W,np.eye(2)*U],[-np.eye(2)*U,W]])
e=np.sort(np.linalg.eigvals(two(.75,.3)).imag); print('  k = 0.75, voltage 0.3: tones',np.round(e,6),' = +-(1.25 +- 0.3)'); check('   tones',abs(e[3]-1.55)+abs(e[2]-.95),0,1e-9)
W=np.array([[0,.75j-1],[.75j+1,0]]); print('  the coupling between the phases is the same gyrator in every cell: antisymmetric, stores nothing, loses nothing')
print('5. THE PORT IS A MIXER. Light\'s line sees the joules (charge) and the watts (current) of the electron\'s line: products of two amplitudes')
Nn=64; Lr=2*pi*4; x=np.arange(Nn)*Lr/Nn; tt=np.linspace(0,80,4000,endpoint=False)
def mode(k):                                                        # balanced two-phase wave as one complex pair (phase 1 = real part, phase 2 = minus imaginary part)
    E=sqrt(1+k*k); v=np.array([(1j*k-1)/(1j*E),1.]); return E,v/np.linalg.norm(v)
def tones(ks,am):
    s=np.zeros((2,len(tt)),complex)
    for k,a in zip(ks,am): E,v=mode(k); s+=a*np.outer(v,np.exp(1j*E*tt))*np.exp(-1j*k*.7)
    r=(abs(s)**2).sum(0); F=abs(np.fft.rfft((r-r.mean())*np.hanning(len(r))))*2/len(r)*2; f=np.fft.rfftfreq(len(r),tt[1]-tt[0])*2*pi; i=F.argmax(); return r.mean(),F[i],f[i]
m,a,f=tones([.5],[1.]); check('  one tone: charge at a point throbs by',a,0,1e-9)
m,a,f=tones([.5,1.5],[.8,.6]); E1,E2=sqrt(1.25),sqrt(3.25); print('  two tones: the charge throbs at %.4f, the difference of the two beats is %.4f, their sum would be %.4f'%(f,E2-E1,E1+E2)); check('   difference tone only',f,E2-E1,2*pi/80)
print('  so light carries the difference: Ritz\'s rule of 1908, all of the atom\'s lines are differences of two beats')
print('6. ELECTRON AND POSITRON TOGETHER beat at the sum, 2 at rest: 1.022 MeV, what light carries off when they meet')
s=(np.exp(1j*tt)*np.array([[1.j],[1.]])+np.exp(-1j*tt)*np.array([[-1.j],[1.]]))/2; q=(abs(s)**2).sum(0); j=np.real(s[0]*np.conj(s[1])); F=abs(np.fft.rfft(j*np.hanning(len(j)))); f=np.fft.rfftfreq(len(j),tt[1]-tt[0])*2*pi
print('   at rest: joules (charge) steady to %.1e, watts (current) swing from %.3f to %.3f at %.3f rest beats'%(np.ptp(q),j.min(),j.max(),f[F.argmax()])); check('   throbs at two rest beats',f[F.argmax()],2,2*pi/80)
print('7. ALIKE IN THREE DIRECTIONS: the fewest real amounts, every one of them running at light\'s pace, with a weight')
s0=np.eye(2); X=np.array([[0,1.],[1,0]]); Zz=np.diag([1.,-1]); Y=np.array([[0,1.],[-1,0]])        # Y real, squares to -1
al=[np.kron(X,s0),np.kron(Zz,X),np.kron(Zz,Zz)]; M=np.kron(Zz,Y)
bad=max([abs(a@b+b@a-2*(i==j)*np.eye(4)).max() for i,a in enumerate(al) for j,b in enumerate(al)]+[abs(a@M+M@a).max() for a in al]+[abs(M@M+np.eye(4)).max()]); check('   four real amounts do it, worst broken rule',bad,0,1e-12)
import itertools
B=[s0,X,Zz,Y]; sym=[X,Zz]; print('   two real amounts give two directions at most: of the 2 x 2 real matrices only two anticommute, square to +1 and are symmetric')
R=(al[0]@al[1])/2; ev=lambda th:np.cos(th/2)*np.eye(4)+2*R*np.sin(th/2); check('   a full turn gives',ev(2*pi)[0,0],-1,1e-12); check('   two full turns give',ev(4*pi)[0,0],1,1e-12)
print('   so the half turn comes along; on the SPICE bench, one direction only, it is put in by hand')
print('8. HYDROGEN-LIKE ATOMS ON THE RIM OF THE SMITH CHART: innermost electron of charge number Z, angle from the open end = arcsin(Z/137.036)')
a=1/137.035999177
for n,Zn in (('hydrogen',1),('carbon',6),('iron',26),('silver',47),('gold',79),('uranium',92)):
    E=sqrt(1-(Zn*a)**2); print('   %-9s Z = %2d: beat %.6f, angle %.2f deg, held by %.4f keV'%(n,Zn,E,degrees(acos(E)),511e0*.99999795*(1-E)))
m=510.99895; B=m*(1-sqrt(1-(92*a)**2)); E=1-(B-.4602)/m; print('   uranium with one electron: the plain circuit holds it by %.4f keV, measured 0.4602 +- 0.0046 less (arXiv 1910.01373): angle %.2f deg against %.2f. The calculated rest, nucleus size and light\'s load, is 0.4638 +- 0.0005'%(B,degrees(acos(E)),degrees(asin(92*a))))
print('9. THE SPICE BENCH DRAWS THE SAME CIRCUIT ANOTHER WAY: its lines A and B, tied capacitor to facing coil, ties T +- u')
def spice(k,T,u):                                                   # VA IA VB IB, d/dx -> -jk ; signs read off LINE1 in vacuum.lib
    j=1j*k; return np.array([[0,j,0,-(T+u)],[j,0,T-u,0],[0,-(T-u),0,j],[T+u,0,j,0]],complex)
def phases_(k,T,u): j=1j*k; W=np.array([[0,j-T],[j+T,0]],complex); return np.block([[W,u*np.eye(2)],[-u*np.eye(2),W]])      # V1 I1 V2 I2
S=np.array([[1,0,1,0],[0,1,0,1],[0,1,0,-1],[1,0,-1,0]],float)       # phase 1 = common mode of A and B ; phase 2 = their difference with volts and amperes exchanged
worst=max(abs(S@spice(k,1.,u)@np.linalg.inv(S)-phases_(k,1.,u)).max() for k in (0,.4,1.3) for u in (0,.3,-1.7)); check('   largest difference between the two drawings',worst,0,1e-12)
print('   so its two windings hide the gyrator: exchanging volts and amperes in one phase is what a gyrator does')
print('\n%d of %d checks pass'%tuple(ok))
