from le_pass_head import *
import le_sector as S
S.RET=True
import numpy as np
for ratio in (1.0,0.3,0.1,0.03):
  for box,n in ((14,9000),(20,9000),(14,18000)):
    lev,vec,where,rh,ri=S.grid_levels(along(math.pi/2,ratio),box,n,count=8)
    n_=len(rh)
    o=np.argsort(abs(lev)); lev=lev[o]; vec=vec[:,o]
    lm=np.zeros(len(where)); lm[:n_]=1; lm[2*n_:3*n_-1]=1
    print(ratio,box,n,'levels',np.round(lev,6))
    near=np.abs(lev)<1e-3
    V=vec[:,near]; V,_=np.linalg.qr(V)
    ins=V.T@(V*(where<box/2)[:,None]); w,U=np.linalg.eigh(ins); W=V@U
    for k in range(W.shape[1]):
        v=W[:,k]; print('   inside',round(w[k],6),'left',round((v**2*lm).sum(),6),'mean r',round((v**2*where).sum(),4))
