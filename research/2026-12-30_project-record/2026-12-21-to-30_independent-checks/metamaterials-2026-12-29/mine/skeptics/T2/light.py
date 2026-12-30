# First order in light's force: pace of a one-handed copy on the face of a stack on cubes, own axis against across.
# Flowing time, light on the links of the same cubes (E^2+B^2, pace 1), even in depth. Copy at K, share nought there, so it sits on layer 0.
import numpy as np, sys
def gl(n,a,b):
    x,w=np.polynomial.legendre.leggauss(n); return (b-a)/2*x+(a+b)/2,(b-a)/2*w
def surf(lam2,mu):
    a=lam2+mu*mu+1
    g=2/(a+np.sqrt(a*a-4*mu*mu))       # corner of 1/(lam2+W'W)
    Rp=g/(1-g)                          # corner of 1/(lam2+WW')
    return g,Rp
def run(K,r=1.0,nl=24,nw=24,p=3,gauge=1.0,m0=None):
    K=np.array(K,float)
    # mu(k)=m-r sum cos k_i , nought at K
    m=r*np.cos(K).sum()
    x,w=gl(nl,0,1); l=np.pi*x**p; wl=np.pi*p*x**(p-1)*w
    l=np.concatenate([-l[::-1],l]);wl=np.concatenate([wl[::-1],wl])
    L=np.array(np.meshgrid(l,l,l,indexing='ij'));WL=wl[:,None,None]*wl[None,:,None]*wl[None,None,:]
    th,wth=gl(nw,0,np.pi/2)
    sgn=np.cos(K)                      # bare slopes
    d=np.sin(K[:,None,None,None]+L); mu=m-r*np.cos(K[:,None,None,None]+L).sum(0)
    Q2=(4*np.sin(L/2)**2).sum(0); d2=(d**2).sum(0)
    c2=np.cos(L/2)**2; s2=np.sin(L/2)**2
    # c_i=cos(K_i+l_i/2), s_i=sin(K_i+l_i/2): products don't hang on K (K_i=0 or pi)
    cs=np.cos(L/2)*np.sin(L/2)
    rho=np.sqrt(Q2)
    Z=np.zeros(3);Z0=0.; T=np.zeros(3)
    for t,wt in zip(th,wth):
        om=rho*np.tan(t); jac=rho/np.cos(t)**2*wt*2      # both signs of omega
        lam2=om*om+d2; g,Rp=surf(lam2,mu); D=1/(om*om+Q2); W=WL*jac/(2*np.pi)**4
        S2=s2.sum(0);C2=c2.sum(0)
        # time part: coefficient of i omega in the integrand: F0=(sum c^2)Rp + r^2 sum s^2 g - Rp ; d/d(omega')
        # -e^2 int D(om-om') F0*i om : derivative D' = 2 om D^2
        F0=(C2-1)*Rp+r*r*S2*g
        Z0+= -(W*2*om*om*D*D*F0).sum()
        for j in range(3):
            Fj=d[j]*(2*c2[j]-C2)*Rp+2*r*cs[j]*mu*g-r*r*S2*d[j]*g-d[j]*Rp
            dF=-d[j]*Rp*cs[j]+r*mu*g*(c2[j]-s2[j])-r*r*d[j]*g*cs[j]
            Z[j]+= -(W*(2*np.sin(L[j])*D*D*Fj+D*dF)).sum()
    # tadpole: slope_j -> slope_j(1-e^2<A_j^2>/2), <A^2>=int d3l/(2pi)^3 1/(2 sqrt(Q2))
    A2=(WL/(2*rho)).sum()/(2*np.pi)**3
    Zs=Z*sgn - A2/2                    # relative change of slope, per e^2
    return Zs,Z0,A2
if __name__=="__main__":
    al=4*np.pi
    for nm,K in (("centre (0,0,0)",(0,0,0)),("copy (pi,0,0)",(np.pi,0,0)),("(pi,pi,0)",(np.pi,np.pi,0)),("(pi,pi,pi)",(np.pi,)*3)):
        for n in (12,20,32):
            Zs,Z0,A2=run(K,nl=n,nw=n)
            # action: -i om(1+e^2 Z0c)+ slope(1+e^2 Zs): Z0 sign: K=-i om+..., change = Z0 * i om' -> relative -Z0
            print(nm,n,"slope change/alpha",np.round(Zs*al,5),"own-across %.5f"%((Zs[0]-Zs[1])*al if K[0]!=K[1] else (Zs[2]-Zs[1])*al))
    for r in (0.0,0.3,0.6,0.8,1.0,1.5,2.0,4.0):
        Zs,_,_=run((np.pi,0,0),r=r,nl=28,nw=28); print("r=%.1f own-across/alpha %.5f  times 1/137.036: %.3e"%(r,(Zs[0]-Zs[1])*al,(Zs[0]-Zs[1])*al/137.036))
