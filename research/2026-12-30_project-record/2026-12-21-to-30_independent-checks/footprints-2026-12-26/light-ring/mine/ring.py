import sys,numpy as np,time
from voxel import *
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
N=24
class Side:
    def __init__(s,area,r,Es=(11.2,11.8,12.4,13.0,13.6)):
        s.area,s.r,s.Es=area,r,np.array(Es); s.sea=SeaOwn(area,3,r); s.hop=s.sea.A; s.ans=[answers(s.sea,E) for E in Es]; s.tab={}
    def cost(s,E,mu):                       # cost of a shut wall and of a wall with its sign turned, at price E, with mu for each far half
        k=round(mu,6)
        if k not in s.tab:
            c=[costs(a,N,mu/.75) for a in s.ans]; s.tab[k]=[CubicSpline(s.Es,[x[i][w] for x in c]) for i in (0,1) for w in (6,4)]
        t=s.tab[k]; return {6:float(t[0](E)),4:float(t[1](E))},{6:float(t[2](E)),4:float(t[3](E))}
    def wall1(s,cm,mu2): return np.linalg.eigh(np.array([[mu2/2,-mu2/2],[-mu2/2,mu2/2+cm]]))
    def ring(s,E,mu,F,mx=5,level=False,mxl=4):
        """E effective price of an end elsewhere (bare + mu); F of x=L(L+1) in p."""
        co,cm=s.cost(E,mu); lev,mk,ek=band(E,s.sea.t6,s.sea.t4,s.r); m=mk.mean(); ends=2*(1-m)*N; g2=N*(1-m*m)/4
        rng=np.random.default_rng(1); a,b=rng.integers(0,len(ek),(2,40000)); wt=1-mk[a]*mk[b]; csh=np.mean([co[6],co[4]])+mu; f=lambda x:(wt/(ek[a]+ek[b]+x)).sum()/wt.sum(); wF=1/f(csh)-csh
        w1={c:s.wall1(cm[c],2*mu)[0][0] for c in (6,4)}; e1=8*w1[6]+6*w1[4]
        n=4*g2; lo=int(np.floor(n)); fr=n-lo; out=[]
        for n3 in (lo,lo+1):
            v=vox(n3,mx,False); h0=sum(co[c]*v.no[i]+cm[c]*v.nm[i]+mu*v.lit[i] for i,c in enumerate((6,4)))+wF*v.nt
            FL,_=fun(v.L2,F); w,u=np.linalg.eigh(h0+FL); g=u[:,0]; L2=g@v.L2@g; mF=g@FL@g
            Xo=[g@v.X[i]@g/q for i,q in enumerate((8,6))]
            sig=np.nan
            if level:
                z=vox(n3,mxl,True); h=sum(co[c]*z.no[i]+cm[c]*z.nm[i]+mu*z.lit[i] for i,c in enumerate((6,4)))+wF*z.nt; FL0,_=fun(z.L2,F); FLx,_=fun(z.L2x,F)
                H0=h+FL0; v0=vox(n3,mxl,False); h00=sum(co[c]*v0.no[i]+cm[c]*v0.nm[i]+mu*v0.lit[i] for i,c in enumerate((6,4)))+wF*v0.nt; f0,_=fun(v0.L2,F); eg=np.linalg.eigvalsh(h00+f0)[0]
                ww,uu=np.linalg.eigh(H0); g0=uu[:,0]; assert abs(ww[0]-eg)<1e-6,(ww[0],eg)
                V=FLx-FL0-mu*np.eye(z.d); y=20.; ebar=1/(mk/(ek+y)).mean()-y
                b=V@g0; first=g0@b; sig=-(first-b@np.linalg.solve(H0+(ebar-eg)*np.eye(z.d)+V,b))   # pull down, >0
                sig2=-(first-(uu.T@b)**2@np.array([(mk/(ek+max(q-eg,0))).mean() for q in ww]))
                # G at energy y: <mk/(ek+y)>
            out.append((w[0],L2,mF,Xo[0],Xo[1],sig,first if level else np.nan,sig2 if level else np.nan))
        o=(1-fr)*np.array(out[0])+fr*np.array(out[1]); ev,L2,mF,X6,X4,sig,first,sig2=o
        # openness of a wall: two voxels act on it; one alone + twice the change
        Xw=[(lambda e,u:u[0,0]**2-u[1,0]**2)(*s.wall1(cm[c],2*mu)) for c in (6,4)]; Xb=[2*a-b for a,b in zip((X6,X4),Xw)]
        rule=s.r*(8*s.sea.t6*Xb[0]+6*s.sea.t4*Xb[1])
        return dict(ring=N*lev+.5*e1+(ev-e1)-mu*ends,L2=L2,mF=mF,X=Xb,rule=rule,pull=sig,pull2=sig2,first=first,own=mu*(1-m),lvl=rule+sig+mu*(1-m)-E,ends=ends,g2=g2,wF=wF,band=N*lev,corr=ev-e1)
if __name__=="__main__":
    for area,r,I,E in ((False,.85,1.035,12.30),(True,.849,1.065,12.27)):
        S=Side(area,r); A=S.hop/I
        for mx in (4,5):
            t=time.time(); o=S.ring(E,.75*A,lambda x:A*x,mx=mx,level=mx==4); print("area" if area else "alike","old law, mx",mx,{k:(np.round(v,3).tolist() if isinstance(v,(list,np.ndarray)) else round(float(v),3)) for k,v in o.items()},"%.1fs"%(time.time()-t),flush=True)
