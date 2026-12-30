# own program: carry the trough's steepness (V = lam |H|^4) up. Own state: gY, g2, g3, yt, yb, ytau, lam
import numpy as np, sys
from math import pi, log, exp, sqrt
hc=1.973269804e-16 # GeV m
k=1/(16*pi**2)
def beta(y,loops,only=None):
    gp,g,s,t,b,l3,l=y; G,W,C,T,B,L=gp*gp,g*g,s*s,t*t,b*b,l3*l3
    d=np.array([41/6*gp*G,-19/6*g*W,-7*s*C, t*(4.5*T+1.5*B+L-8*C-9/4*W-17/12*G), b*(4.5*B+1.5*T+L-8*C-9/4*W-5/12*G), l3*(2.5*L+3*T+3*B-9/4*W-15/4*G),
      24*l*l+l*(12*T+12*B+4*L-9*W-3*G)-6*T*T-6*B*B-2*L*L+3/8*(2*W*W+(W+G)**2)])*k
    if loops>1:
        d+=k*k*np.array([gp*G*(199/18*G+4.5*W+44/3*C-17/6*T), g*W*(1.5*G+35/6*W+12*C-1.5*T), s*C*(11/6*G+4.5*W-26*C-2*T),
          t*(-12*T*T+T*(131/16*G+225/16*W+36*C-12*l)+1187/216*G*G-.75*W*G+19/9*G*C-23/4*W*W+9*W*C-108*C*C+6*l*l),0,0,
          -312*l**3+l*l*(-144*T+108*W+36*G)+l*(-3*T*T+T*(80*C+45/2*W+85/6*G)-73/8*W*W+39/4*W*G+629/24*G*G)
          +30*T**3-32*T*T*C-8/3*T*T*G-9/4*T*W*W+21/2*T*W*G-19/4*T*G*G+305/16*W**3-289/48*W*W*G-559/48*W*G*G-379/48*G**3])
    return d
def start(mt=172.60,mh=125.13,a3=0.1180):   # published start values at the top's weight, from memory (Buttazzo and others 2013)
    x=mt-173.34; h=mh-125.15; a=(a3-.1184)/.0007
    return np.array([.35830+.00011*x,.64779+.00004*x,1.1666+.00314*a-.00046*x,.93690+.00556*x-.00003*h-.00042*a,.0155,.0100,.12604+.00206*h-.00004*x]),mt
def up(y,m,targets,loops=2,n=300):
    out=[];lo=log(m);cross=None
    for T in sorted(targets):
        h=(log(T)-lo)/n
        for i in range(n):
            a=beta(y,loops);b=beta(y+h/2*a,loops);c=beta(y+h/2*b,loops);d=beta(y+h*c,loops);z=y+h/6*(a+2*b+2*c+d)
            if cross is None and z[6]<0: cross=exp(lo+(i+y[6]/(y[6]-z[6]))*h)
            y=z
        lo=log(T);out.append(y)
    return out,cross
if __name__=='__main__':
    Q=[hc/1e-25,hc/3.5e-29,hc/1e-31,1.220890e19]
    print('energies GeV',['%.3g'%q for q in Q])
    def show(n,y,m,L):
        o,c=up(y,m,Q,L); print('%-34s'%n,' '.join('%+.4f'%v[6] for v in o),' crosses %.2g GeV = %.2g m'%(c,hc/c) if c else ' never')
        return o
    print('steepness at:                       1e-25 m 3.5e-29 1e-31 Planck')
    y,m=start(); o=show('two loops, published start',y,m,2); show('one loop, published start',y,m,1)
    y,m=start(173.34,125.15,.1184); show('check: 173.34 (print -0.0143 at Pl.)',y,m,2)
    base=o
    for nm,kw in (('top +0.27',dict(mt=172.87)),('top +1',dict(mt=173.6)),('top -1',dict(mt=171.6)),('color +0.0009',dict(a3=.1189)),('color -0.0009',dict(a3=.1171)),('Higgs +0.11',dict(mh=125.24))):
        y,m=start(**kw); p=show(nm,y,m,2)
    sys.path.insert(0,'/home/user/audit63/src3'); 
    from engine import vacuum as V, software as S
    z=V.Z0; y=np.array([z['g1']*sqrt(.6),z['g2'],z['g3'],z['y_top'],z['y_bottom'],z['y_tau'],z['lam']]); print('sweep start: yt %.4f lam %.4f g3 %.4f'%(y[3],y[6],y[2]),' published yt %.4f lam %.4f g3 %.4f'%tuple(start()[0][[3,6,2]]))
    show('two loops, sweep start',y,S.MTOP,2)
    for a in (1e-25,1e-26,3.5e-29,1e-31): print('sweep own carry at',a,V.local(a)['steep'])
    # how much the number set on one part differs from the one in smooth space's books: one round, constant field
    gp,g,s,t=base[2][:4]; print('at 1e-31 m: gY %.3f g2 %.3f g3 %.3f yt %.3f'%(gp,g,s,t))
    from numpy.polynomial.legendre import leggauss
    # K: integral over a cube net of 1/(khat^2+m^2)^2 = k(-ln m^2 + K), by 4D sum with shifted points at small m, two sizes
    def bz(N,f):
        p=2*pi*(np.arange(N)+.5)/N; s2=np.add.outer(np.add.outer(4*np.sin(p/2)**2,4*np.sin(p/2)**2),np.add.outer(4*np.sin(p/2)**2,4*np.sin(p/2)**2)); return s2
    tt=np.exp(np.linspace(log(1e-6),log(1e7),40001)); 
    def i0e(x):
        th=(np.arange(400)+.5)*pi/400; 
        return np.where(x<60,np.array([np.mean(np.exp(xx*(np.cos(th)-1))) if xx<60 else 0 for xx in x]),1/np.sqrt(2*pi*np.maximum(x,1e-9))*(1+1/(8*np.maximum(x,1))+9/(128*np.maximum(x,1)**2)+225/(3072*np.maximum(x,1)**3)))
    I=i0e(2*tt)**4; m2=1e-5; val=np.trapezoid(tt*tt*np.exp(-m2*tt)*I,np.log(tt)); KB=val/k+log(m2); print('K boson on cubes %.3f'%KB, ' plain net electron K %.3f'%(KB-log(4)))
    # overlap (perfect left and right halves, what a deep stack gives): difference to boson on a grid
    for N in (24,32,40):
        p=2*pi*(np.arange(N)+.5)/N; c=1-np.cos(p); ss=np.sin(p)**2; add=lambda u: (u[:,None,None,None]+u[None,:,None,None]+u[None,None,:,None]+u[None,None,None,:])
        b=add(c)-1; w=np.sqrt(add(ss)+b*b); x=2*(1+b/w); kh=add(2*c); d=np.mean((1-x/4)**2/x**2-1/kh**2)/k; print('  overlap N',N,'K %.3f'%(KB+d))
    KO=KB+d
    W=g*g; Z=W+gp*gp; gauge=3*(2*W*W/16+Z*Z/16)*4/(64*pi**2)*(KB+1.5-5/6)
    for nm,KF in (('plain net',KB-log(4)),('deep stack',KO),('K=0',0),('K=8',8)):
        top=-12*t**4/(64*pi**2)*KF; print('  shift from forces %+.4f, from top (%s) %+.4f, sum %+.4f; on one part about %+.4f'%(gauge,nm,top,gauge+top,base[2][6]+gauge+top))
