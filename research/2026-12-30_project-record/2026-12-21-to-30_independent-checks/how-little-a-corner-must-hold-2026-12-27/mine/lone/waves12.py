"""157w (B): a slow to fast electron in Kelvin's cubic cell of 12 corners at a price where it is light there, against the flip rule's at x=4t. wave w per seam length along an edge or the space diagonal"""
import sys; sys.path.insert(0,'/home/user/audit43/run/refute')
from d12 import *
sys.path.insert(0,'/home/user/audit43/run/sums'); import nets as NN
net=kelvin(False); N,E=net; s=-np.ones(len(E)); perm=cutbest(net,N//2); kc=NN.kelvin_cubic(); L=np.sqrt(2)/4
def D(w,d,t):
    k=w/L*np.array(d)/np.linalg.norm(d); return np.sort(np.linalg.eigvalsh(NN.onebody(kc,-np.ones(len(kc['seams'])),x=4*t,t=t,k=k)))[24]
if __name__=='__main__':
    t,x=float(sys.argv[1]),float(sys.argv[2])
    for d in ((1,0,0),(1,1,1)):
        for w in map(float,sys.argv[3].split(',')):
            k=w/L*np.array(d)/np.linalg.norm(d); r=[seat(net,s,x,-1,(Q,),t=t,nl=6,perm=perm,tol=3e-5,nit=80,k=tuple(k))[0] for Q in (0,1)]
            print('step',t,'price',x,'way',d,'wave',w,'seat %.4f over wave %.3f'%(r[1]-r[0],(r[1]-r[0])/w),'| flip rule %.4f over wave %.3f'%(D(w,d,t),D(w,d,t)/w),flush=True)
