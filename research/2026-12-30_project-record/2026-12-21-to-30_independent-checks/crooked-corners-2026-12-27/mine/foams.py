"""Foams without order (the author's builder ho_net.foam, read only), pulls g in Kelvin's units, two laws of the step; the hand rule at 1/x^3 corner by corner. Own rule table seam_sign2.txt."""
import sys, os, numpy as np
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/user/audit37/tree/research/2026-12-23_spherical-voxel-working-scripts/handoff')
import ho_net as ho
_K=ho.foam("kelvin",16); K_G=(_K["w"]/2/np.sqrt(_K["room"][_K["a"]]*_K["room"][_K["b"]])).mean(); K_L=_K["length"].mean()
def net(kind,vox,seed=0,law=1):
    f=ho.foam(kind,vox,seed); a,b=f["a"],f["b"]; g=f["w"]/2/np.sqrt(f["room"][a]*f["room"][b])/K_G; t=.75*g*(1 if law==1 else K_L/np.maximum(f["length"],1e-9))
    seam,other,sign=ho.ports(f); return dict(N=f["N"],a=a,b=b,n=f["n"],g=g,t=t,L=f["length"],room=f["room"],seam=seam,other=other,sign=sign,vox=f["voxels"])
def longest(F):
    """what the steps give back in the even wave (weights root of the room)"""
    e=np.sqrt(F["room"]/F["room"].sum()); return 2*(F["t"]*e[F["a"]]*e[F["b"]]).sum()
if __name__=="__main__":
    print("Kelvin: pull",K_G,"seam",K_L)
    for kind in ("kelvin","evened","fell"):
        for law in (1,2):
            tot=0; bad=dict(mmp=0,pmm=0,sgn=0,seam=0); M=0; best=[]; lead=[]; gs=[]; ts=[]; X=[]; frac=[]
            for seed in range(1 if kind=="kelvin" else 4):
                F=net(kind,16 if kind=="kelvin" else 500,seed,law); N=F["N"]; s=F["seam"]; g=F["g"][s]; t=F["t"][s]; u=(g*t)[:,:,None]*F["n"][s]*F["sign"][:,:,None]
                G=((g**2).sum(1)**2-(g**4).sum(1))/2; v=u.sum(1); v2=(v**2).sum(1); h=(u**2).sum((1,2)); tot+=N
                bad["mmp"]+=(v2>2*G).sum(); bad["pmm"]+=(v2>3*G).sum(); bad["sgn"]+=(2*v2>h).sum()
                gain=np.zeros(len(F["a"])); np.add.at(gain,s.ravel(),np.einsum("caj,cj->ca",u,v).ravel()); bad["seam"]+=(gain>0).sum(); M+=len(gain)
                # best set of turned seams for flip rule (greedy, many starts), and for (- - +)
                def E(T,w):
                    Tc=T[s]; vT=(u*Tc[:,:,None]).sum(1); hT=((u**2).sum(2)*Tc).sum(1); x=(vT*v).sum(1)
                    return hT-x-(vT**2).sum(1) if w==0 else 2*G-v2+x-(vT**2).sum(1)+hT
                rng=np.random.default_rng(seed); r=[]
                for w in (0,1):
                    lo=1e9
                    for st in range(3):
                        T=np.zeros(M if False else len(gain),int) if st==0 else rng.integers(0,2,len(gain)); c0=E(T,w)
                        for sweep in range(8):
                            ch=0
                            for e in rng.permutation(len(T)):
                                cs=[F["a"][e],F["b"][e]]; T2=T[s[cs]]; 
                                def loc(Tc):
                                    uu=u[cs]; vT=(uu*Tc[:,:,None]).sum(1); hT=((uu**2).sum(2)*Tc).sum(1); x=(vT*v[cs]).sum(1); return (hT-x-(vT**2).sum(1)).sum() if w==0 else (x-(vT**2).sum(1)+hT).sum()
                                A=loc(T2); T2=np.where(s[cs]==e,1-T2,T2); B=loc(T2)
                                if B<A-1e-12: T[e]^=1; ch+=1
                            if not ch: break
                        c=E(T,w).sum()/N
                        if c<lo: lo=c; keep=T.copy()
                    r.append(lo)
                    if w==0: frac.append(keep.mean())
                best.append(r); lead.append((G.mean(),(2*G-v2).mean(),v2.mean(),h.mean())); gs.append(F["g"]); ts.append(F["t"]/F["g"]); X.append(longest(F))
            q=lambda z: np.round(np.quantile(np.concatenate(z),(.01,.1,.5,.9,.99)),3)
            print(kind,"law",law,"corners",tot,"| in 100 corners: (--+) below",100*bad["mmp"]/tot,"(+--) below",100*bad["pmm"]/tot,"all four positron signs turned below",round(100*bad["sgn"]/tot,2),"| in 100 seams: turning this one alone gains",round(100*bad["seam"]/M,1),
              "\n   mean lead a corner, times x^3: over (+-+) %.3f over (--+) %.3f ; mean v^2 %.4f h %.3f"%tuple(np.mean(lead,0)),"| best set of turned seams gives flip rule %.4f, (--+) lies at %.3f"%tuple(np.mean(best,0)),"share turned",np.round(np.mean(frac),3),"\n   pulls",q(gs),"step over pull",q(ts),"longest wave gives back",np.round(np.mean(X),3),flush=True)
