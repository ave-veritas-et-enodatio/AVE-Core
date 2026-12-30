"""157w, (B): boxes of 12 corners at other steps: level, lone electron at rest, and with a wave (twist). seat program of the refuter. usage: net step price [twist list]"""
import sys; sys.path.insert(0,'/home/user/audit43/run/refute')
from d12 import *
name=sys.argv[1]; t=float(sys.argv[2])
if name=='kelvin': net=kelvin(False)
else: net=diamond(box(int(name[5:])//2)[1])
N,E=net; s=-np.ones(len(E)); perm=cutbest(net,N//2)
for x in map(float,sys.argv[3].split(',')):
    r=[seat(net,s,x,-1,(Q,),t=t,nl=N//2,perm=perm,tol=3e-5,nit=80)[0] for Q in (0,1)]; print(name,N,'step',t,'price',x,'level %.5f lone %.4f'%(r[0]/N,r[1]-r[0]),flush=True)
