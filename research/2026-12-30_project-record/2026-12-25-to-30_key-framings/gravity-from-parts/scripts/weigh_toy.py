# Same line as in sag_toy.py, plus a probe weight that feels the line (kappa x X). Weigh the clock for a time T.
# Does the pull tell the clock's step, and what's left of the beat? hbar = 1, one step = 1. Exact: x is conserved, so each x is its own small problem.
import numpy as np
nf=60; b=np.diag(np.sqrt(np.arange(1,nf)),1); X=b+b.T; num=np.diag(np.arange(nf))
W=47.3; D=3.; g=W/(2*D); kap=.8
sp=1.; sx=1/(2*sp); x=np.linspace(-5*sx,5*sx,201); px=np.exp(-x**2/(2*sx**2)); px/=px.sum()
eig={}
for n in (0,1):
    for i,xx in enumerate(x): eig[n,i]=np.linalg.eigh(n*np.eye(nf)+W*num+(g*n+kap*xx)*X)
print(" T in beats | kick by the pull, step told against the probe's own spread | beat left: worked out, by hand exp(-(kick/spread)^2/8)")
for beats in (0,.5,1,2,4,8,16):
    T=2*np.pi*beats; amp=np.zeros(len(x),complex)
    for i in range(len(x)):
        st=[]
        for n in (0,1):
            w,U=eig[n,i]; v0=U[:,0]*np.sign(U[0,0])          # line at rest for this n and x (weight brought in slowly)
            st.append((np.exp(-1j*(w[0]-n)*T),v0))
        amp[i]=np.conj(st[0][0])*st[1][0]*(st[0][1]@st[1][1])
    kick=2*kap*g*T/W
    print(f"   {beats:>5} | {kick/sp:6.2f} | {abs(np.sum(px*amp)):.3f}, {np.exp(-(kick/sp)**2/8)*np.exp(-1/(8*D*D)):.3f}")
