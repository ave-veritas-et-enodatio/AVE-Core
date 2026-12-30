# own check of V6: does a chain with a lean run away? Levels only, nothing stepped in time.
# CAUTION: the absorber here is only 250 parts long and the growing wave is some 3,000, so the 5.0e-4 a step for the gentle lean is
# too high by about half. On longer rows it's 3.41e-4 (check_lean_long.py), 2.7 times more every 10 ms for 68 suns. The yes or no stands.
# phi' = pi + A phi, pi' = K phi - A^T pi - g pi   with d_l = phi_{l+1}-phi_l, energy = pi^2/2 + d^2/2 + v d (pi_l+pi_l+1)/2
import numpy as np
def levels(v,N,absorb=0):
    n=N+1; D=np.zeros((N,n)); S=np.zeros((N,n))
    for l in range(N): D[l,l]=-1; D[l,l+1]=1; S[l,l]=.5; S[l,l+1]=.5
    V=np.diag(v)
    dphi_phi=S.T@V@D; dphi_pi=np.eye(n); dpi_phi=-(D.T@D); dpi_pi=-(D.T@V@S)
    G=np.zeros(n)
    if absorb: x=np.arange(n); s=np.clip((x-(n-absorb))/absorb,0,1); G=0.25*s**2
    M=np.block([[dphi_phi-np.diag(0*G),dphi_pi],[dpi_phi,dpi_pi-np.diag(G)]])
    w=np.linalg.eigvals(M)
    # smallest eigenvalue of the energy's quadratic form
    H=np.block([[D.T@D,D.T@V@S],[S.T@V@D,np.eye(n)]]); h=np.linalg.eigvalsh((H+H.T)/2)[0]
    return w.real.max(),h
N=700; x=np.arange(N)+.5
out=np.sqrt(200/x)
gentle=np.where(x>=200,out,np.where(x>=200/2.25,np.minimum(out,1.5),1.5*np.minimum(1,x/60.)))
steep=np.sqrt(210/(x+10))
stop=np.where(x>=200,out,1.0)          # climbs until light just stands still, and stops
stop2=np.where(x>=200,out,np.minimum(1,x/60.))
for name,v in (('gentle, 1.5 at most',gentle),('steep, 4.6 in the middle',steep),('stops at 1',stop),('stops at 1, nothing in the middle',stop2),('no lean',0*x)):
    g,h=levels(v,N,absorb=250)
    print('%-34s fastest growth a step %.2e   lowest level of the energy %.2e'%(name,g,h))
