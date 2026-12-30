"""What the field of one whole charge holds if the charge sits on one voxel: 1/2 e^2 G(j,j), G = the net's answer to a charge with an even counter-charge.
In units of e^2/(eps * width). Needs only the walls' capacitors."""
import numpy as np
from nets import rows,kelvin
from uneven import foam
def spread(net,M):
    """same voxel everywhere: sum over a box of M^3 cells (waves)"""
    A=net['A']; G=0; B=2*np.pi*np.linalg.inv(A).T; r=np.arange(M)/M; n=0
    kk=np.array(np.meshgrid(r,r,r,indexing='ij')).reshape(3,-1).T@B
    D=np.zeros(len(kk))
    for i,j,R,v,C in net['links']: D+=C*(2-2*np.cos(kk@v))
    return (1/D[1:]).sum()/len(kk)
w=0.5**(1/3)
for name,net,wd in(('cubes',rows(),1.0),('Kelvin foam',kelvin(),w)):
    g=[spread(net,M)*wd for M in(24,48)]; ext=2*g[1]-g[0]; print(name,'box 24, 48, no end:',np.round(g,5),round(ext,5),' half of it',round(ext/2,5))
for n,seed in((60,1),(60,2)):
    net=foam(n,seed); K=np.zeros((n,n))
    for i,j,R,v,C in net['links']:
        if i==j: continue
        K[i,i]+=C; K[j,j]+=C; K[i,j]-=C; K[j,i]-=C
    G=np.linalg.pinv(K); d=np.diag(G); print('random foam, by shape: G on each voxel, mean, scatter, min, max',d.mean().round(4),d.std().round(4),d.min().round(4),d.max().round(4))
    K=np.zeros((n,n)); c=np.mean([l[4] for l in net['links']])
    for i,j,R,v,C in net['links']:
        if i==j: continue
        K[i,i]+=c; K[j,j]+=c; K[i,j]-=c; K[j,i]-=c
    d=np.diag(np.linalg.pinv(K)); print('   the same foam, all walls alike:',d.mean().round(4),d.std().round(4),d.min().round(4),d.max().round(4))
a=1e-31; al=1/109.58; hc=1.973269804e-7; e=1.602176634e-19
print('e^2/(eps w) =',4*np.pi*al*hc/a,'eV =',4*np.pi*al*hc/a*e,'J')
