# the wave formula on boxes: an end walks straight on through six-sided walls, or through four-sided ones, its opposite left behind
from trail_energy import *
p=1/137.036
for L in (6,10,13):
    pos,walls,idx,nb,seams=foam(L); N=len(pos); r=resistances(walls,p)
    for v,kind in (((1,1,1),6),((2,0,0),4)):
        m=L if kind==6 else L//2
        w=straight(L,min(m,L),np.array(v),pos); R=R_eff(N,walls,r,[(w[0],q) for q in w[1:]])
        print('%5d voxels, %d-sided walls | walls crossed, J with every wall swapping / with walls that keep the wire:'%(N,kind),
              ', '.join('%d: %.0f / %.0f'%(n+1,HOP*(R[n]/2+(n+1)*cost(kind,p)/2),HOP*R[n]) for n in range(len(R))),flush=True)
print('each wall more: %.1f J six-sided, %.1f J four-sided'%(HOP*cost(6,p)/2,HOP*cost(4,p)/2))
