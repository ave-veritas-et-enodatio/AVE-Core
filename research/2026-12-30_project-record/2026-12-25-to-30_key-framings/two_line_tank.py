"""Own check of the two versions of the electron tank (ideal circuit lane, 10:29 Pacific).
Version 1: L-C line with a coil to ground.  Version 2: two one-way lines tied by gyrators (1+1 dimensional Dirac equation).
Question: how far does the wave lean to one half when it moves?  Dirac: right-mover share minus left-mover share = v/c.
For version 1 define the two halves by a = V + Z I (runs right), b = V - Z I (runs left) at the same frequency."""
from math import sqrt
for beta in (0.01,0.1,0.3,0.6,0.9,0.99):
    # version 1: V,I travelling wave, I/V = k/(w L) -> in units Z=1,c=1: I/V = k/w = beta (phase relation)
    V=1.0; I=beta
    a=(V+I)**2; b=(V-I)**2
    lean1=(a-b)/(a+b)
    # version 2: psi_R,psi_L with  (w - k) R = m L, (w + k) L = m R
    g=1/sqrt(1-beta*beta); w=g; k=g*beta
    R=1.0; L=(w-k)*R
    lean2=(R*R-L*L)/(R*R+L*L)
    print("v/c = %.2f   version 1 leans %.4f (%.2f times v/c)   version 2 leans %.4f (%.2f times v/c)"%(beta,lean1,lean1/beta,lean2,lean2/beta))
