from share import *
for kind in ("evened","fell"):
    for fac in (1.,3.,10.,30.,100.):
        for S in (.5,1.): r=[least(net(kind,24,s,1),S,fac)[1] for s in (0,1)]; print(kind,24,"law 1, step",.75*fac,"S",S,"own price least weight",np.round(r,4),"times step",np.round(np.array(r)*.75*fac,3),flush=True)
