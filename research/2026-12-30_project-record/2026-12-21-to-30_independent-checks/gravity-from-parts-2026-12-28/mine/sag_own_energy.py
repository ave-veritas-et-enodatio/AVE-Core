# Our look at sag_toy.py: the script works out "step" (the energy step of clock AND line together) and never prints it.
import numpy as np
nf=200; b=np.diag(np.sqrt(np.arange(1,nf)),1); X=b+b.T; num=np.diag(np.arange(nf))
def go(W,D):
    g=W/(2*D); w0=np.linalg.eigvalsh(W*num)[0]; H1=np.eye(nf)+W*num+g*X; w,v=np.linalg.eigh(H1); c=v[:,0]
    E=-(W/(2*g))*X; read=c@E@c
    return read, w[0]-w0, 1-W/(4*D*D)
print("line's pace W, jitter D (steps) | reading tells | step of clock and line together (sets the beat) | by hand 1 - W/4D^2")
for W,D in ((47.3,1),(47.3,3),(47.3,5),(47.3,10),(47.3,20),(200,20)):
    r,s,hnd=go(W,D); print(f"  {W:>6} {D:>4} | {r:.4f} | {s:+.4f} | {hnd:+.4f}")
