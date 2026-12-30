"""Part 3: two ends of different sorts in the place at once, coming and going in every order, every way. V is the one hand-over of sort 1 alone (if there is one)."""
from cut import *
def orders():
    for p in itertools.permutations((('in',0),('out',0),('in',1),('out',1))):
        if p.index(('in',0))<p.index(('out',0)) and p.index(('in',1))<p.index(('out',1)): yield p
def test(old,new,rng,n=300):
    r,V,var=handover(old,new); 
    if not r: return None
    v=V[0]/np.abs(V[0]).max(); byo={}
    for (o,m),k in var.items(): byo.setdefault(o,{})[m]=v[k]
    # sort 2 alone, too
    W0,W1=words1(old,1),words1(new,1); ok2=[]
    def compare(wo,wn):
        res=set()
        for o,d in byo.items():
            po=old.word(wo,(o,(None,None))); 
            if po is None: return None
            po,(o2,_)=po; acc={}
            for m,z in d.items():
                q=new.word(wn,(m,(None,None))); acc[q[1][0]]=acc.get(q[1][0],0)+z*q[0]
            for m2,z in acc.items():
                t=byo[o2].get(m2,0)*po; res.add(complex(np.round(z/t,6)) if abs(t)>1e-9 else 'x')
        return res
    for kl in W0:
        for wn in W1[kl]: ok2.append(compare(W0[kl][0],wn)=={1})
    ords=list(orders()); two={True:[0,0],False:[0,0]}; same=0
    for _ in range(n):
        a,b,c,d=rng.integers(0,old.no,4); p=ords[rng.integers(len(ords))]; port={('in',0):a,('out',0):c,('in',1):b,('out',1):d}
        def build(P,path0,path1,mix=None):
            w=[]; pend={0:list(path0),1:list(path1)}; out=[]
            for ev in p:
                k,q=ev
                if k=='in': out.append(('in',int(port[ev]),q)); inside.add(q)
                else:
                    out+= [('hop',e,q) for e in pend[q]]; pend[q]=[]; out.append(('out',int(port[ev]),q)); inside.discard(q)
                # hops of ends inside at random moments
                for q2 in list(inside):
                    while pend[q2] and rng.random()<.6: out.append(('hop',pend[q2].pop(0),q2))
            return out
        inside=set(); o0,o1=old.ways(old.outer[a],old.outer[c])[0],old.ways(old.outer[b],old.outer[d])[0]; wo=build(old,o0,o1); inside=set()
        w0=new.ways(new.outer[a],new.outer[c]); w1=new.ways(new.outer[b],new.outer[d]); wn=build(new,w0[rng.integers(len(w0))],w1[rng.integers(len(w1))])
        def meet(P,w):
            pos=[None,None]; f=False
            for k,x,q in w:
                pos[q]=P.outer[x] if k=='in' else None if k=='out' else (P.inner[x][1] if P.inner[x][0]==pos[q] else P.inner[x][0]); f|=pos[0] is not None and pos[0]==pos[1]
            return f
        g=compare(wo,wn)=={1}; f=meet(new,wn); two[f][0]+=g; two[f][1]+=1
    return "sort 2 alone %d of %d alike | two at once: %d of %d where they never share a new corner, %d of %d where they do"%(sum(ok2),len(ok2),*two[False],*two[True])
if __name__=="__main__":
    for nm in ("new_voxel","swap"):
        for a in (-1,1):
            for c in (-1,1):
                for eta in (1,-1):
                    print(nm,"corners","+-"[a<0],"one corner","+-"[c<0],"second sort","alike" if eta>0 else "other way","|",test(*places(np.random.default_rng(3),a,a,c,c,eta)[nm],np.random.default_rng(7)),flush=True)
    print("old and new corner may differ in c (a = -):")
    for nm in ("new_voxel","swap"):
        for co in (-1,1):
            for cn in (-1,1): print("  ",nm,"old c","+-"[co<0],"new c","+-"[cn<0],test(*places(np.random.default_rng(3),-1,-1,co,cn,1)[nm],np.random.default_rng(7)),flush=True)
