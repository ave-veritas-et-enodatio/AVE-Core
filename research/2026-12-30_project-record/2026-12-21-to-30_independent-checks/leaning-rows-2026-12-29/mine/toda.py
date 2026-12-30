# mine: is Q = sum[(p_i+p_{i+1})(1-exp(-d_i))/2 - p_i^3/6] kept by Toda rows (link energy exp(-d)+d-1, d=x_{i+1}-x_i)? time derivative by the equations of motion, no stepping.
import numpy as np
rng=np.random.default_rng(1); n=12; w=0; w2=0
for _ in range(300):
    x=rng.normal(size=n); p=rng.normal(size=n); d=np.roll(x,-1)-x; f=1-np.exp(-d)   # V'(d)
    pd=f-np.roll(f,1); xd=p; dd=np.roll(xd,-1)-xd; s=p+np.roll(p,-1); sd=pd+np.roll(pd,-1)
    q=(s*f/2-p**3/6); qd=sd*f/2+s*np.exp(-d)*dd/2-p**2*pd/2
    w=max(w,abs(qd.sum()))
    # same for a plain bent link d^2/2 - d^3/6 (the first terms only)
    f3=d-d**2/2; pd3=f3-np.roll(f3,1); q3=(pd3+np.roll(pd3,-1))*f3/2+s*(1-d)*dd/2-p**2*pd3/2; w2=max(w2,abs(q3.sum()))
print('Toda: largest rate of change of Q over 300 random states %.1e ; same Q on links bent by the first terms only %.1e'%(w,w2))
