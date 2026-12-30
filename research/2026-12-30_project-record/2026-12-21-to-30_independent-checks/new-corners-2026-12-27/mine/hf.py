from nk import *
p=PK(*ports(2,(0,0,1,1)),mx=99).sorts(range(16)); v=None; e={}
for T in (.25,.45,.55):
    W,u=p.low(T,3.,'cos',tp=-.75,v0=v,tol=1e-6,ncv=12); v=u[:,0]; e[T]=W[0]; print("box all ends cos T %.2f level %.6f right %.4f"%(T,W[0],1-p.share(v).mean()),flush=True)
c=.5*(e[.55]-e[.45])/.1; print("cost stored a corner at half a pair: %.1f J; flicker loses a corner %.1f J"%(c/4*1770,((e[.45]+e[.55])/2-c+6.28751118)/4*1770))
