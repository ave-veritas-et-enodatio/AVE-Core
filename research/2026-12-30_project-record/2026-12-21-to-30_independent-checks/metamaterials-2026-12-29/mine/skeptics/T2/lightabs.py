import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
import numpy as np, light
def surf(lam2,mu):
    a=lam2+mu*mu+1;g=2/(a+np.sqrt(a*a-4*mu*mu));b=1-mu*mu;q=np.sqrt(b*b+2*lam2*(1+mu*mu)+lam2**2)
    one=np.where(b>0,(lam2+(2*lam2*(1+mu*mu)+lam2**2)/(q+abs(b)))/(a+q),(lam2-b+q)/(a+q))
    return g,1/(lam2+mu*mu*one)
light.surf=surf
for K in ((0,0,0),(np.pi,0,0)):
    for n in (16,24,32):
        Zs,Z0,_=light.run(K,nl=n,nw=n);print(K,n,"pace against bare light, over alpha",np.round((Zs+Z0)*4*np.pi,5))
