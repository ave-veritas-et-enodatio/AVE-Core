# Grant, 12:49: "I feel like we need to combine biquarternions and our motor view". Which rows of the dictionary hold, by numbers.
import numpy as np
rng=np.random.default_rng(1)
s0=np.eye(2); s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.]).astype(complex)]
# quaternion units as 2x2 tables: i=-i*sx ... ; a biquaternion is any complex 2x2 table (4 complex numbers)
def vec(v): return sum(-1j*a*m for a,m in zip(v,s))
def parts(M): return (np.trace(M)/2, np.array([1j*np.trace(M@m)/2 for m in s]))
u=np.ones(3)/np.sqrt(3)
def rot(axis,t): return np.cos(t/2)*s0+np.sin(t/2)*vec(axis)
# 1. Park as a turn about the (1,1,1) axis
th=0.7; i=rng.normal(size=3)
c=lambda t:np.array([np.cos(t),np.cos(t-2*np.pi/3),np.cos(t+2*np.pi/3)]); sn=lambda t:-np.array([np.sin(t),np.sin(t-2*np.pi/3),np.sin(t+2*np.pi/3)])
park=lambda t:np.sqrt(2/3)*np.array([c(t),sn(t),np.full(3,1/np.sqrt(2))])
r=rot(u,-th); q=r@vec(i)@r.conj().T; sc,ve=parts(q)
print('1. Park(th) i          ',park(th)@i)
print('   Park(0) of turned i ',park(0)@ve.real,' scalar part',abs(sc))
print('   common part before, after',u@i,u@ve.real)
print('   the turn itself after one full turn',np.round(rot(u,2*np.pi)[0,0].real,12),'after two',np.round(rot(u,4*np.pi)[0,0].real,12))
# 2. Clarke's common part is no scalar part
print('2. scalar part of the three currents written as i,j,k:',abs(parts(vec(i))[0]),' common part:',u@i)
print('   scalar part once multiplied by the common axis:',parts(vec(i)@vec(u))[0].real,'= minus the common part')
# 3. boost: forward up, backward down, product fixed. speed = net power over total
for v in (0.6,0.9,0.999):
    g=1/np.sqrt(1-v*v); E,p=g,g*v; n=((1+v)/(1-v))**.25
    print(f'3. v={v}: forward E+p {E+p:.4f}, backward E-p {E-p:.4f}, product {(E+p)*(E-p):.6f}; amplitude ratio n={n:.4f}, n^2={n*n:.4f}; (F-B)/(F+B)={((E+p)-(E-p))/(2*E):.4f}; F/B {10*np.log10((E+p)/(E-p)):.2f} dB; reflection {np.sqrt((E-p)/(E+p)):.4f}')
g=2.3e15/0.51099895e6; print('   2.3 PeV electron: front to back',20*np.log10(2*g),'dB')
v1,v2=.6,.5; n=lambda v:((1+v)/(1-v))**.25; N=n(v1)*n(v2); print('   two boosts in a row: turns ratios multiply:',(N**4-1)/(N**4+1),'against (v1+v2)/(1+v1v2)',(v1+v2)/(1+v1*v2))
# 4. on the electron's four complex numbers (one biquaternion): a turn does the same to both halves, a boost the opposite
eta=np.arctanh(.6); Bst=np.cosh(eta/2)*s0+np.sinh(eta/2)*s[2]; Inv=np.linalg.inv(Bst)
psi=np.array([1.,0]); print('4. boost along its spin: right half x',(Bst@psi)[0].real,' left half x',(Inv@psi)[0].real,' product',((Bst@psi)[0]*(Inv@psi)[0]).real)
print('   knobs of a unit biquaternion: 3 turns + 3 boosts. det of a turn',np.linalg.det(rot(u,.7)).real.round(12),' of a boost',np.linalg.det(Bst).real.round(12))
# 5. common and differential change of plus and minus sizes, four-port sponge numbers of framing 37 (speed of the caught wave at swing 1, 3, 10 beats)
print('5. electron speed on the sponge at swing 1,3,10 beats: 0.98 0.88 0.68; light: 1 1 1. So both sizes up together slows the electron only')
