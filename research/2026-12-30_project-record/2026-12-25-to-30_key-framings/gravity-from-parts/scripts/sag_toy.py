# Toy for "nearly is free": a clock (levels 0 and 1), one line (a stiff spring with its own fast wiggle W) whose resting place follows the clock's energy.
# H = h + W b+b + g h (b+b+). Reading at the line: E = -(W/2g) (b+b+)/... so that its mean is the energy. hbar = 1, one step = 1.
import numpy as np
nf=140
b=np.diag(np.sqrt(np.arange(1,nf)),1); X=b+b.T; num=np.diag(np.arange(nf))
def run(W,D):
    g=W/(2*D)                      # zero-point spread of the reading E = -(W/2g) X is D
    out=[]
    for e in (0,1.):
        H=e*np.eye(nf)+W*num+g*e*X
        w,v=np.linalg.eigh(H); out.append((w,v,v[:,0]))
    E=-(W/(2*g))*X
    c0,c1=out[0][2],out[1][2]; c1=c1*np.sign(c0@c1)
    mean=[c0@E@c0,c1@E@c1]; sd=np.sqrt(c0@E@E@c0-mean[0]**2)
    return mean,sd,abs(c0@c1),out[1][0][0]-out[0][0][0],E,out
print("Instant reading of the line against the clock's energy (0 or 1), line at rest around each level")
for D in (.25,.5,1,3):
    mean,sd,v,step,E,out=run(47.3,D)
    print(f"  spread of one instant reading {sd:.2f} steps | mean readings {mean[0]:+.3f}, {mean[1]:+.3f} | swing of the clock left {v:.3f} (by hand exp(-1/8D^2) = {np.exp(-1/(8*D*D)):.3f}) | least possible miss for that swing {v/2:.3f}")
print("Same reading averaged over a time T (in beats of the clock), spread 3 steps at an instant, line 47 times faster than the clock")
W,D=47.3,3.; mean,sd,v,step,E,out=run(W,D)
w,U,c=out[1]; EE=U.T@E@U; c0=U.T@c
for beats in (0,.013,.13,1.3,13,131):
    T=2*np.pi*beats
    dw=w[:,None]-w[None,:]
    S=np.sinc(dw*T/2/np.pi) if T>0 else np.ones_like(dw)
    A=EE*S*np.exp(1j*dw*T/2)
    m=(c0@A@c0).real; s=np.sqrt(max((np.linalg.norm(A@c0)**2)-m*m,0))
    print(f"  T={beats:>6} beats: reads {m:.4f} +- {s:.4f}")
