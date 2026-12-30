"""S1. Which way does a link lean when momentum passes, for two sorts of maker?
Paper sums only: closed formulas, small matrices, Fourier sums on a box of 64^3 parts. Nothing is stepped in time.
Units in the toy part: part width 1, light's pace 1."""
import numpy as np
rng=np.random.default_rng(1)
print('A. A rule for everything that gives way')
print('   energy = E(maker) + sum over links of lean_l x momentum_l. Lowest level for given momenta.')
# small quantum maker: 3 links, each lean is an operator of a random 24-level maker with couplings; momenta are given numbers
worst=1e9; n=0
for trial in range(200):
    d=24
    H0=rng.normal(size=(d,d)); H0=(H0+H0.T)/2
    V=[]
    for l in range(3):
        a=rng.normal(size=(d,d)); V.append((a+a.T)/2)
    P=rng.normal(size=3)*0.7
    def lean(P):
        w,U=np.linalg.eigh(H0+sum(p*v for p,v in zip(P,V)))
        g=U[:,0]; return np.array([g@v@g for v in V])
    h=1e-4; J=np.zeros((3,3))
    for j in range(3):
        e=np.zeros(3); e[j]=h
        J[:,j]=(lean(P+e)-lean(P-e))/(2*h)
    ev=np.linalg.eigvalsh((J+J.T)/2)
    worst=min(worst,-ev.max()); n+=1
print('   %d random makers, 24 levels each, 3 links: the answer d(lean)/d(momentum) never has a positive direction.'%n)
print('   smallest (minus the largest eigenvalue): %.2e  (>= 0 means: every one leans AGAINST the momentum)'%worst)

print()
print('B. On a box of 64^3 parts: one parcel of momentum in the middle, along x')
N=64
k=2*np.pi*np.fft.fftfreq(N); KX,KY,KZ=np.meshgrid(k,k,k,indexing='ij')
S=[2*np.sin(q/2) for q in (KX,KY,KZ)]        # lattice slopes
S2=S[0]**2+S[1]**2+S[2]**2; S2[0,0,0]=1
P=np.zeros((N,N,N)); P[0,0,0]=1; Pk=np.fft.fftn(P); Pk[0,0,0]=0
# gives way: maker energy = J/2 (slope of lean)^2, no rest direction -> long range
J=1.0
v_give=np.real(np.fft.ifftn(-Pk/(J*S2)))
# takes in: lines pi_ij (symmetric, no even pressure), 2 d_j pi_ij = P_i, energy = 2/mu' ... -> mu (lap v + 1/3 grad div v) = -P
mu=1.0
Px=Pk
# solve mu(q^2 v_i + (1/3) q_i q.v)=P_i  -> v_i = (1/(mu q^2)) (P_i - q_i (q.P)/(4 q^2))
vx=np.real(np.fft.ifftn((Px-S[0]*S[0]*Px/(4*S2))/(mu*S2)))
print('   distance along x:            4        8       12')
print('   gives way, lean            %s'%'  '.join('%+.5f'%(v_give[r,0,0]-v_give[N//2,N//2,N//2]) for r in (4,8,12)))
print('   -1/(4 pi J r)              %s'%'  '.join('%+.5f'%(-1/(4*np.pi*J*r)) for r in (4,8,12)))
print('   takes in, lean             %s'%'  '.join('%+.5f'%(vx[r,0,0]-vx[N//2,N//2,N//2]) for r in (4,8,12)))
print('   +8/(32 pi mu r)            %s'%'  '.join('%+.5f'%(8/(32*np.pi*mu*r)) for r in (4,8,12)))
print('   (the box is finite and repeats itself, which shifts all values by some 0.01)')
print('   difference between two spots, which the shift does not touch:')
print('   gives way  f(4)-f(8) = %+.5f, law %+.5f'%(v_give[4,0,0]-v_give[8,0,0],-1/(4*np.pi)*(1/4-1/8)))
print('   takes in, ahead      = %+.5f, law %+.5f'%(vx[4,0,0]-vx[8,0,0],8/(32*np.pi)*(1/4-1/8)))
print('   takes in, beside     = %+.5f, law %+.5f'%(vx[0,4,0]-vx[0,8,0],7/(32*np.pi)*(1/4-1/8)))

print()
print("C. Kelvin's point load in a stiff solid, u = [(3-4nu)F + n(n.F)]/(16 pi mu (1-nu) r)")
for nu in (-1.0,0.0,0.25,0.5):
    A=1/(16*np.pi*(1-nu)); a=(3-4*nu)
    print('   Poisson %5.2f: ahead:beside = %.3f, loop part (curl) x 4 pi mu r^2/F = %.6f'%(nu,(a+1)/a,(a+1)*A*4*np.pi))
print('   nu = -1 gives 7 F + n(n.F): the pattern of the measured law, a solid without resistance to even squeezing')
print('   check of the vector rule: 1/(1-2nu) = 1/3 for nu = -1: %.4f'%(1/(1-2*-1.0)))
# numeric curl check by finite differences
def u(x,F,nu,mu=1.0):
    r=np.linalg.norm(x); n=x/r
    return ((3-4*nu)*F+n*(n@F))/(16*np.pi*mu*(1-nu)*r)
F=np.array([1.,0,0]); x=np.array([0.3,1.1,-0.4]); h=1e-5
for nu in (-1.0,0.25):
    J=np.zeros((3,3))
    for j in range(3):
        e=np.zeros(3); e[j]=h; J[:,j]=(u(x+e,F,nu)-u(x-e,F,nu))/(2*h)
    curl=np.array([J[2,1]-J[1,2],J[0,2]-J[2,0],J[1,0]-J[0,1]]); r=np.linalg.norm(x)
    print('   curl by differences, nu=%5.2f: %s, law F x n/(4 pi r^2): %s'%(nu,np.round(curl,7),np.round(np.cross(F,x/r)/(4*np.pi*r**2),7)))

print()
print('D. The measured law in numbers')
G=6.67430e-11;c=2.99792458e8;hb=1.054571817e-34
mu_s=c**2/(16*np.pi*G); print('   stiffness of the taker: mu = c^2/(16 pi G) = %.3e kg/m; loop part 1/(4 pi mu) = %.4e, 4G/c^2 = %.4e'%(mu_s,1/(4*np.pi*mu_s),4*G/c**2))
for s in (1e-31,1.616e-35): print('   one part %.3e m wide: c^2 s/(32 pi G) = %.3e kg = %.3e J'%(s,c**2*s/(32*np.pi*G),c**4*s/(32*np.pi*G)))
M=5.9722e24;R=6.371e6;J=5.86e33
v=2*G*J/(c**2*R**2); print('   Earth turning, at the equator: lean %.3e m/s = %.2e of c'%(v,v/c))
vE=369.8e3; l=4*G*M*vE/(c**3*R); print("   Earth's 370 km/s against the sky's glow: lean 4GMv/(c^3 r) at the ground = %.2e of c"%l)
rho=M/(4/3*np.pi*R**3); 
# stored energy of the turning lean, even ball with the real J
om=J/(0.4*M*R**2)
E=0.5*(8*np.pi*G*rho*om/c**2)*rho*om*(8*np.pi/3)*R**7*(1/15-1/35)
print('   energy stored in the lean of the turning Earth (even ball, real J): +%.2e J, of %.2e J turning: 1 part in %.1e'%(E,0.5*J*7.292e-5,0.5*J*7.292e-5/E))
P1=1e-15*1.0*c**3/(4*G); print('   to lean links a meter away by 1 part in 1e15 takes a momentum of %.1e kg m/s; the LHC beam (3.6e8 J) leans them by %.0e'%(P1,4*G*(3.6e8/c)/c**3))
Mh=67.9*1.98847e30; r=2*G*Mh/c**2
print('   68 suns: edge %.1f km, %.3e s across the radius'%(r/1e3,r/c))
