"""Fourth order by exact perturbation: E4 = <V S V S V S V> - <V S V><V S^2 V>, S = 1/(x N) off the vacuum. One seam and two seams at one corner (angle), all ways."""
from ed import *
def e4(w,V):
    v0=np.zeros(w.D,complex); v0[np.searchsorted(w.st,0)]=1; S=np.where(w.num>0,1/np.maximum(w.num,1),0)
    p=S*(V@v0); q=S*(V@p); E2=-np.vdot(v0,V@p).real; E3=np.vdot(p,V@p).real       # x=1 units
    r=V@q; E4=-np.vdot(p,r).real if False else None
    # E4 = -<0|V S V S V S V|0> + <0|VSV|0><0|V S^2 V|0>
    return E2,E3,-np.vdot(V@p,S*(V@p)).real+(-E2)*np.vdot(p,p).real
if __name__=="__main__":
    print("coefficient of 1/x^3; one corner of the net = 2 seams + 6 pairs of seams; fit in t^2: c0 + c2 t^2 + c4 t^4 ")
    for eta in (1,-1):
        for w3 in WAYS:
            out=[]
            for t in (0.,.5,1.):
                w=Way(2,*w3,eta); one=e4(w,w.seam(0,1,[0,0,1],t))[2]
                w=Way(3,*w3,eta); W=[]
                for cs in (1.,-1/3,-1.,.2):
                    V=w.seam(0,1,[0,0,1],t)+w.seam(0,2,[np.sqrt(1-cs*cs),0,cs],t); W.append(e4(w,V)[2]-2*one)
                lin=np.polyfit((1.,-1/3,-1.,.2),W,2); out.append((one,W[1],lin,2*one+6*W[1]))
            tot=[o[3] for o in out]; c4,c2=np.linalg.solve([[.0625,.25],[1,1]],[tot[1]-tot[0],tot[2]-tot[0]])
            print("eta %+d way %s: corner total %.4f %+.4f t^2 %+.4f t^4 | seam alone at t=1 %.3f, pair of seams: square term in n.n %.1e, slope %.3f, const %.3f"%(eta,"".join("+-"[x<0] for x in w3),tot[0],c2,c4,out[2][0],out[2][2][0],out[2][2][1],out[2][2][2]))
