"""step at which the longest waves of the flip rule's light electron begin to run ahead: sign of E/(ck)-1 at small k, mean over directions"""
import sys; sys.path.insert(0,'/home/user/audit43/run/sums')
from nets import *
g=(1+5**.5)/2; dirs=np.array([[a,b,c] for a in (1,-1) for b in (1,-1) for c in (1,-1)]+[[0,a/g,b*g] for a in (1,-1) for b in (1,-1)]+[[a/g,b*g,0] for a in (1,-1) for b in (1,-1)]+[[a*g,0,b/g] for a in (1,-1) for b in (1,-1)])/3**.5
for name,net in (('kelvin',kelvin_prim()),('four ports',diamond_prim())):
    s=-np.ones(len(net['seams'])); N=net['N']
    def al(t,u,q=.15):
        E=lambda q: np.sort(np.linalg.eigvalsh(onebody(net,s,x=4*t,t=t,k=net['A']@(q*u))))[2*N]/q
        return (E(q)/E(q/20)-1)/q**2
    for t in (.6,.7,.75,.8,.85,.9,.95,1.): v=[al(t,u) for u in dirs]; print(name,t,'mean %.5f least %.5f most %.5f'%(np.mean(v),min(v),max(v)))
