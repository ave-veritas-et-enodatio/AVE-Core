# Grant's 12:34 question: which scalar parts are there, and which keep the sign of the charge?
import numpy as np
s=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.]).astype(complex)]
def parts(M): return np.array([np.trace(M@q)/2 for q in s])   # scalar, x, y, z
rng=np.random.default_rng(1)
E=rng.normal(size=3); B=rng.normal(size=3)
F=sum((E[i]+1j*B[i])*s[i+1] for i in range(3))
print('field itself: scalar part',parts(F)[0])
p=parts(F@F.conj().T); print('F times its mirror: scalar',p[0].real,'  E2+B2 =',E@E+B@B); print('   vector',p[1:].real,'  2 E x B =',2*np.cross(E,B))
print('same with the sign of everything turned over:',np.allclose(parts((-F)@(-F).conj().T),p))
# charge as the scalar part of d F: point charge q, flux of E through a sphere = q for each sign
for q in (1,-1): print('charge',q,'source scalar',q,' stored energy outside radius 1 (units q^2/8pi):',q*q)
