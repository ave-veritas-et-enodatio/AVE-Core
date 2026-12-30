# (a) pace against light's own at each copy; (b) the same difference when the copy keeps a share mu0 from stage to stage (spread over layers)
import sys;sys.path.insert(0,"/home/user/audit61/sk/T2")
import numpy as np
from light import run,gl
al=4*np.pi
for nm,K in (("centre",(0,0,0)),("(pi,0,0)",(np.pi,0,0))):
    for n in (14,22,30):
        Zs,Z0,_=run(K,nl=n,nw=n);print(nm,n,"(pace-1)/alpha before light's own shift:",np.round((Zs+Z0)*al,4))
def spread(mu0,Ls=14,n=9,nw=9,p=3,r=1.0):
    K=np.array([np.pi,0,0]);m=mu0+r*np.cos(K).sum()
    x,w=gl(n,0,1);l=np.pi*x**p;wl=np.pi*p*x**(p-1)*w
    # use symmetry l->-l for y,z ; keep all of x
    l=np.concatenate([-l[::-1],l]);wl=np.concatenate([wl[::-1],wl])
    A=np.array(np.meshgrid(l,l,l,indexing='ij')).reshape(3,-1);W3=(wl[:,None,None]*wl[None,:,None]*wl[None,None,:]).ravel()
    keep=(A[1]>0)&(A[2]>0);A=A[:,keep];W3=W3[keep]*4
    sg=np.array([-1,1,1.]);d=np.sin(K[:,None]+A);mu=m-r*np.cos(K[:,None]+A).sum(0)
    Q2=(4*np.sin(A/2)**2).sum(0);d2=(d**2).sum(0);c2=np.cos(A/2)**2;s2=np.sin(A/2)**2;cs=np.cos(A/2)*np.sin(A/2);rho=np.sqrt(Q2)
    # semi-infinite: layers 0..Ls-1, far end cut (share^2Ls small)
    u=mu0**np.arange(Ls) if mu0 else np.eye(Ls)[0]; u=u/np.linalg.norm(u)
    Td=np.diag(np.ones(Ls-1),-1);T=Td.T;I=np.eye(Ls)
    Wm=mu[:,None,None]*I-Td                    # W=mu-T^dagger ; W^dagger u=0
    WW=Wm@np.swapaxes(Wm,1,2);WdW=np.swapaxes(Wm,1,2)@Wm
    # treat far end as open to a continuing stack: fine because u is nought there
    th,wth=gl(nw,0,np.pi/2);Z=np.zeros(3)
    for t,wt in zip(th,wth):
        om=rho*np.tan(t);jac=rho/np.cos(t)**2*wt*2;lam2=(om*om+d2)[:,None,None]
        Rp=np.einsum('i,nij,j->n',u,np.linalg.inv(lam2*I+WW),u)
        Rm_=np.linalg.inv(lam2*I+WdW);g=np.einsum('i,nij,j->n',u,Rm_,u);mg=np.einsum('i,nij,j->n',u,Wm@Rm_,u)
        D=1/(om*om+Q2);W=W3*jac/(2*np.pi)**4;S2=s2.sum(0);C2=c2.sum(0)
        for j in range(3):
            Fj=d[j]*(2*c2[j]-C2)*Rp+2*r*cs[j]*mg-r*r*S2*d[j]*g-d[j]*Rp
            dF=-d[j]*Rp*cs[j]+r*mg*(c2[j]-s2[j])-r*r*d[j]*g*cs[j]
            Z[j]+=-(W*(2*np.sin(A[j])*D*D*Fj+D*dF)).sum()
    Zs=Z*sg;return (Zs[0]-(Zs[1]+Zs[2])/2)*al
for mu0 in (0,.3,.5,.6,-.3,-.5):
    a=spread(mu0,Ls=10 if abs(mu0)<.4 else 16);b=spread(mu0,Ls=10 if abs(mu0)<.4 else 16,n=11,nw=11);print("share %.2f own-across /alpha %.4f %.4f  -> %.3e"%(mu0,a,b,b/137.036))
print("--- running down, light even (copies' skews add to nought): exp(-(4 alpha/3 pi) ln)")
for top,low in ((1.973e24,.511e6),(1.973e24,1.777e9)):
    L=np.log(top/low);
    for a in (1/137.036,1/128.):print("ln=%.1f alpha=1/%.0f keeps %.3f"%(L,1/a,np.exp(-4*a/(3*np.pi)*L)))
d=.17235/137.036
for lim in (1e-21,1e-20,1e-17):print("digits at limit",lim,"%.1f"%np.log10(d*.87/lim))
print("dial b in d=sin k + b sin 2k that cures it: %.2e"%(d/4))
