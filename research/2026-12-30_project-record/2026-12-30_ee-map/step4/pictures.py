"""Step 4, Grant's three pictures of weight, checked: a balanced polyphase mismatch, four phasors, linear. Written after the check of 20:44Z.
Four phasors: phase order (abc or acb) times direction (forward or backward). Right half = abc forward and acb backward, left half = abc backward and acb forward.
Dirac's equation for a line in one direction, borrowed. Units: rest beat = 1, top speed = 1. Energy: lossless, the beat is what is stored; in = out."""
import numpy as np
order=['abc fwd','abc back','acb fwd','acb back']; forward=np.array([1,-1,1,-1.]); abc=np.array([1,1,-1,-1.]); right=np.array([1,0,0,1.])
def H(p,balanced=1.,unbalanced=0.):
    h=np.diag(p*forward).astype(float); h[0,1]=h[1,0]=h[2,3]=h[3,2]=balanced           # mismatch alike on all phases: throws back, keeps the order
    h[0,2]=h[2,0]=h[1,3]=h[3,1]=unbalanced; return h                                    # an unbalance would swap the order
for p in (0.,.5,3.,20.):
    w,v=np.linalg.eigh(H(p)); k=w>0; r=sorted((v[:,k]**2*right[:,None]).sum(0)); print('wave number %5.1f: beats %s, law %.6f; share of the right half %s'%(p,np.round(w[k],6),np.sqrt(1+p*p),np.round(r,4)))
O=np.diag(abc); print('balanced mismatch keeps the phase order:',np.allclose(H(3.)@O,O@H(3.)),'; an unbalance keeps it:',np.allclose(H(3.,1.,.3)@O,O@H(3.,1.,.3)))
R=np.diag(right); print('running alone keeps right and left apart:',np.allclose(H(3.,0.)@R,R@H(3.,0.)),'; the mismatch does:',np.allclose(H(3.)@R,R@H(3.)))
