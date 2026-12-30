from weigh import *
P,K=kinds(); gb=1/np.linalg.norm(sum((tet[b]-tet[0])/np.linalg.norm(tet[b]-tet[0]) for b in (1,2,3)))
print("inner pull that balances: %.4f"%gb)
for gin in (gb,1.):
    for L in (4,6): print("good walls, inner pull %.3f"%gin,L,pulls(*cut(L,(1,)*6,1.,gin=gin))[1].round(4),flush=True)
for nm,ss in K.items():
    for gin in (gb,):
        print("hands",nm,"inner pull %.3f"%gin,[(L,pulls(*cut(L,ss[0],1j,gin=gin))[1].round(3).tolist()) for L in (4,6,8)],flush=True)
