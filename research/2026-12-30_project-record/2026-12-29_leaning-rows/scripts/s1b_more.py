"""S1b. The same rule for heat, and for a maker at the top of its hill. S8. What the rows' own shaking looks like as a wave of gravity."""
import numpy as np
rng=np.random.default_rng(7)
def answer(H0,V,P,T=None,top=False):
    w,U=np.linalg.eigh(H0+sum(p*v for p,v in zip(P,V)))
    if top: g=U[:,-1]; return np.array([g@v@g for v in V])
    if T is None: g=U[:,0]; return np.array([g@v@g for v in V])
    b=np.exp(-(w-w[0])/T); b/=b.sum(); return np.array([np.einsum('i,ji,jk,ki->',b,U,v,U) for v in V])
def J(f,P,h=1e-4):
    M=np.zeros((3,3))
    for j in range(3):
        e=np.zeros(3); e[j]=h; M[:,j]=(f(P+e)-f(P-e))/(2*h)
    return np.linalg.eigvalsh((M+M.T)/2)
bad_heat=0;bad_top=0
for t in range(100):
    d=16; a=rng.normal(size=(d,d)); H0=(a+a.T)/2; V=[(lambda a:(a+a.T)/2)(rng.normal(size=(d,d))) for l in range(3)]; P=rng.normal(size=3)*.5; T=rng.uniform(.2,3)
    bad_heat+=J(lambda p:answer(H0,V,p,T),P).max()>1e-6; bad_top+=J(lambda p:answer(H0,V,p,top=True),P).min()<-1e-6
print('S1b. 100 random makers kept at a fixed heat: %d lean with the momentum anywhere. 100 random makers held at their TOP level: %d lean against it anywhere.'%(bad_heat,bad_top))
print()
print("S8. Rows shaking as a wave along z, parts shifted by u sin(kz): light sees the stretch h_ij = d_i u_j + d_j u_i")
k=np.array([0,0,1.0])
for nm,u in (('sideways, along x',np.array([1.,0,0])),('sideways, along y',np.array([0,1.,0])),('lengthwise',np.array([0,0,1.]))):
    h=np.outer(k,u)+np.outer(u,k); hp=(h[0,0]-h[1,1])/2; hc=h[0,1]; print('   %-18s stretch-and-squeeze across the way (Einstein\'s two): %.1f, %.1f; slants along the way (xz, yz): %.1f, %.1f; along z: %.1f'%(nm,hp,hc,h[0,2],h[1,2],h[2,2]))
print('   So shaking rows never make Einstein\'s two patterns. They make the two slants.')
# curvature of a pure shift is nought (linear Riemann R_0i0j ~ h_ij,00 - ... for a shift that moves in time it is made up by the lean): R_xzxz etc
q=np.array([0.3,-0.7,0.6]); u=np.array([0.2,0.5,-0.4]); h=np.outer(q,u)+np.outer(u,q)
R=np.einsum('i,l,jk->ijkl',q,q,h)+np.einsum('j,k,il->ijkl',q,q,h)-np.einsum('i,k,jl->ijkl',q,q,h)-np.einsum('j,l,ik->ijkl',q,q,h); print('   Curvature of a stretch that is made only by shifting parts: largest entry %.1e'%abs(R).max())
