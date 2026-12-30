"""Hand-over at a swap (two corners to three round a wall) and at a new voxel (one corner to four). Own code. Switches: lit seams, ends of two sorts.
Crossing an inner seam along its arrow: i (sort 1), eta i (sort 2); against it the complex conjugate. At each corner a minus (if a = -) for each lit seam earlier in the corner's own order; sort 2 passes sort 1 at one corner with c.
We look for V: old states without ends -> new ones, outer seams as they are, with P_new V = V P_old for every way through. nullity = how many V."""
import itertools, numpy as np, sys
class Place:
    def __init__(s,outer,inner,a,c=-1,eta=1,order=None,phase=1j,am=None):
        """outer[k] = corner of outer seam k; inner = list (i,j) arrows; a: one sign or one for each corner"""
        s.outer,s.inner=outer,inner; s.nc=max([*outer,*[x for e in inner for x in e]])+1; s.a=[a]*s.nc if np.isscalar(a) else a; s.c=[c]*s.nc if np.isscalar(c) else c; s.eta=eta; s.ph=phase; s.no=len(outer); s.ni=len(inner)
        s.at=[[k for k in range(s.no) if outer[k]==x]+[s.no+e for e,(i,j) in enumerate(inner) if x in (i,j)] for x in range(s.nc)]
        if order is not None:
            for x in range(s.nc): order.shuffle(s.at[x])
    def string(s,x,l,lit):
        if s.a[x]>0: return 1
        k=0
        for m in s.at[x]:
            if m==l: break
            k+=lit>>m&1
        return -1 if k&1 else 1
    # state: (lit bits, ends) ends = tuple (corner of sort 1 or None, corner of sort 2 or None); returns (phase, state)
    def mode(s,x,q,ends): return s.c[x] if q==1 and ends[0]==x else 1          # sort 2 passes sort 1's switch
    def enter(s,k,q,st):
        lit,ends=st; x=s.outer[k]; 
        if ends[q] is not None: return None
        ph=s.string(x,k,lit)*s.mode(x,q,ends); e=list(ends); e[q]=x; return ph,(lit^(1<<k),tuple(e))
    def leave(s,k,q,st):
        lit,ends=st; x=s.outer[k]
        if ends[q]!=x: return None
        ph=s.string(x,k,lit)*s.mode(x,q,ends); e=list(ends); e[q]=None; return ph,(lit^(1<<k),tuple(e))
    def hop(s,e,q,st):
        lit,ends=st; i,j=s.inner[e]
        if ends[q] not in (i,j): return None
        fwd=ends[q]==i; x,y=(i,j) if fwd else (j,i); l=s.no+e; p=s.ph*(s.eta if q==1 else 1); p=p if fwd else np.conj(p)
        ph=p*s.string(x,l,lit)*s.string(y,l,lit)*s.mode(x,q,ends); en=list(ends); en[q]=None; ph*=s.mode(y,q,tuple(en)); en[q]=y; return ph,(lit^(1<<l),tuple(en))
    def word(s,w,st):
        """w: list of ('in',k,q) ('out',k,q) ('hop',e,q)"""
        ph=1
        for kind,k,q in w:
            r=(s.enter if kind=='in' else s.leave if kind=='out' else s.hop)(k,q,st)
            if r is None: return None
            ph*=r[0]; st=r[1]
        return ph,st
    def base(s): return [l for l in range(1<<(s.no+s.ni)) if all(sum(l>>m&1 for m in s.at[x])%2==0 for x in range(s.nc))]
    def ways(s,x,y,most=3):
        """all ways without a corner twice, as lists of inner seams"""
        out=[]
        def go(p,seen,es):
            if p==y: out.append(es); return
            if len(es)==most: return
            for e,(i,j) in enumerate(s.inner):
                if p in (i,j):
                    z=j if p==i else i
                    if z not in seen: go(z,seen|{z},es+[e])
        go(x,{x},[]); return out
def words1(P,q=0):
    """(alpha, beta) -> list of words: in by alpha, out by beta, every way"""
    return {(k,l):[[('in',k,q)]+[('hop',e,q) for e in w]+[('out',l,q)] for w in P.ways(P.outer[k],P.outer[l])] for k in range(P.no) for l in range(P.no) if k!=l}
def handover(old,new,extra=(),phases=None):
    """nullity of all conditions; phases: {way length difference: factor} allowed for counts"""
    bo,bn=old.base(),new.base(); mask=(1<<old.no)-1; var={(o,n):k for k,(o,n) in enumerate((o,n) for o in bo for n in bn if n&mask==o&mask)}; rows=[]
    def cond(wo,wn,f=1):
        for o in bo:
            po,o2=old.word(wo,(o,(None,None))); o2=o2[0]
            r={}
            for n in bn:
                if n&mask!=o&mask: continue
                pn,n2=new.word(wn,(n,(None,None))); n2=n2[0]; r.setdefault(n2,{})[var[o,n]]=pn
            for n2,d in r.items():
                row=np.zeros(len(var),complex)
                for k,v in d.items(): row[k]+=v
                row[var[o2,n2]]-=f*po; rows.append(row)
    W0,W1=words1(old),words1(new)
    for kl in W0:
        for w0 in W0[kl][:1]:
            for w1 in W1[kl]: cond(w0,w1,1 if phases is None else phases(kl,len(w1)-2,len(w0)-2))
    for wo,wn in extra: cond(wo,wn)
    A=np.unique(np.round(np.array(rows),9),axis=0); w,U=np.linalg.eigh(A.conj().T@A); r=int((w<1e-8).sum()); return r,(U[:,:r].T if r else None),var
def places(rng,ao,an,co=-1,cn=-1,eta=1,phase=1j):
    ar=lambda L:[(i,j) if rng.random()<.5 else (j,i) for i,j in L]
    k4=(Place([0,0,0,0],[],ao,co,eta,rng,phase),Place([0,1,2,3],ar(list(itertools.combinations(range(4),2))),an,cn,eta,rng,phase))
    sw=(Place([0,0,0,1,1,1],ar([(0,1)]),ao,co,eta,rng,phase),Place([0,1,2,0,1,2],ar([(0,1),(1,2),(2,0)]),an,cn,eta,rng,phase))
    return dict(new_voxel=k4,swap=sw)
if __name__=="__main__":
    rng=np.random.default_rng(1)
    print("a way through m inner seams gone twice (row of corners):")
    for ph,nm in ((1j,"footprint alike from both ends (quarter)"),(1,"no footprint")):
        for a in (-1,1):
            out=[]
            for m in range(1,6):
                P=Place([0]+[m],[(i,i+1) if rng.random()<.5 else (i+1,i) for i in range(m)],a,phase=ph,order=rng); s={}
                w=[('hop',e,0) for e in range(m)]; val=set()
                # twice the same way: the end is set down again at the start; read the corners between only
                for lit in range(1<<(m+2)):
                    p1,st=P.word(w,(lit,(0,None))); p2,st2=P.word(w,(st[0],(0,None))); q=p1*p2; val.add((complex(np.round(q,9)),st2[0]==lit))
                out.append(sorted({v[0].real if abs(v[0].imag)<1e-9 else v[0] for v in val},key=str))
            print("  ",nm,"a","+" if a>0 else "-",[o if len(o)>1 else o[0] for o in out])
    for nm in ("new_voxel","swap"):
        for ph,t in ((1j,"quarter"),(1,"no footprint")):
            for ao in (-1,1):
                for an in (-1,1):
                    r=[handover(*places(np.random.default_rng(z),ao,an,phase=ph)[nm])[0] for z in range(4)]; print(nm,t,"old corner","+-"[ao<0],"new corners","+-"[an<0],"how many hand-overs (4 draws of order and arrows):",r,flush=True)
    print("each new corner its own sign:")
    for nm,k in (("new_voxel",4),("swap",3)):
        for ao in itertools.product((1,-1),repeat=1 if k==4 else 2):
            ok=[an for an in itertools.product((1,-1),repeat=k) if handover(*places(np.random.default_rng(5),list(ao),list(an))[nm])[0]]; print("  ",nm,"old",ao,"works with new:",ok,flush=True)
