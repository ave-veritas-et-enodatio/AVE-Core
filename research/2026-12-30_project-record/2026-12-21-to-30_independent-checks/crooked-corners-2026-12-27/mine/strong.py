"""Part 6: net of four ports (16 corners, open copy), one seam steps f times as strongly; an end costs at each corner what its own steps give back (3 elsewhere). Exclusion exact by cavity equations; rivals by network. Positron's sign at that one seam alike or turned over.
usage: strong.py f exact | strong.py f D,D way:eta way:eta"""
import sys
from foamtree import *
def dia(L=2):
    import itertools
    ix={c:i for i,c in enumerate(itertools.product(range(L),repeat=3))}; Mn=len(ix); a=[];b=[];n=[]; seam=np.zeros((2*Mn,4),int); sign=np.zeros((2*Mn,4)); other=np.zeros((2*Mn,4),int)
    for c in ix:
        for l in range(4):
            d=list(c)
            if l: d[l-1]=(d[l-1]-1)%L
            i,j=ix[c],Mn+ix[tuple(d)]; e=len(a); a.append(i); b.append(j); n.append(tet[l]); seam[i,l]=e; sign[i,l]=1; other[i,l]=j; k=l; seam[j,k]=e; sign[j,k]=-1; other[j,k]=i
    M=len(a); return dict(N=2*Mn,a=np.array(a),b=np.array(b),n=np.array(n),g=np.ones(M),t=np.full(M,.75),seam=seam,sign=sign,other=other,room=np.ones(2*Mn))
def own(F): x=np.zeros(F["N"]); np.add.at(x,F["a"],F["t"]); np.add.at(x,F["b"],F["t"]); return x
if __name__=="__main__":
    f=float(sys.argv[1]); F=dia(); F["t"][0]*=f; x=own(F); eta=np.ones(len(F["a"])); eta2=eta.copy(); eta2[0]=-1
    F0=dia(); print("f",f,"even net",exact(F0,3.),"exclusion, whole box: alike %.5f, turned at the strong seam %.5f, turned everywhere %.5f"%(F["N"]*exact(F,x,eta),F["N"]*exact(F,x,eta2),F["N"]*exact(F,x,-eta)),flush=True)
    if sys.argv[2]!="exact":
        Ds=[int(k) for k in sys.argv[2].split(",")]
        for w in sys.argv[3:]:
            way=tuple(-1 if ch=="m" else 1 for ch in w[:3]); e={"a":eta,"t":eta2,"o":-eta}[w[3]]; T=FT(F,way,x,e); t0=time.time()
            for i,D in enumerate(Ds):
                T.run(D,((.3,8),(.1,12),(.03,12),(.01,6)) if not i else ((.1,5),(.03,8),(.01,8))); print("  way",w,"D",D,"whole box %.5f"%(T.energy()*F["N"]),"%.0f s"%(time.time()-t0),flush=True)
