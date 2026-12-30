"""Speed of the light wave of each table, in units of the bare half's (r .75): twist one way round the box and look at the lowest singular value."""
import sys,re
import numpy as np
def run(src,argv,tabname,mk):
    sys.argv=argv; g={}; exec(src,g); return g
base=open('along.py').read().split("nv=len(vox)")[0]
def lowest(kind,th):
    sys.argv=["x","2"]; g={}
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): exec(base,g)
    seams,V,place,P,corners,sig,M=[g[k] for k in ("seams","V","place","P","corners","sig","M")]; r=.75
    N=P if kind!="half" else len(corners); uc={"half":0,"own":0,"near":.0446,"mix":0}[kind]; E={"half":3.,"own":1.75,"near":3*(r+uc),"mix":3*r}[kind]
    q=np.zeros((N,2,N,2),complex); q[range(N),:,range(N),:]=E*np.eye(2); k=np.array([th,0,0])/8.    # per quarter unit, box 8 quarters -> twist th
    if uc:
        for i in range(len(corners)):
            for v in V[i]:
                for w in V[i]:
                    if v!=w: q[place[i,v],:,place[i,w],:]-=uc*np.eye(2)
    for e,(a,b,n) in enumerate(seams):
        S=np.tensordot(n,sig,1); f=np.exp(1j*k@(n*np.sqrt(2))); sh=sorted(set(V[a])&set(V[b])); wa=[v for v in V[a] if v not in sh][0]; wb=[v for v in V[b] if v not in sh][0]
        if kind=="half": st=[(a,b,r)]; pr=[(a,b,1.)]
        else:
            st=[(place[a,u],place[b,v],r/3) for u in sh for v in sh]
            same=[(place[a,u],place[b,u]) for u in sh]; oth=[(place[a,u],place[b,v]) for u in sh for v in sh if u!=v]; en=[(place[a,wa],place[b,v]) for v in sh]+[(place[a,u],place[b,wb]) for u in sh]
            pr={"own":[(*x,1.) for x in same],"near":[(*x,1/3) for x in oth+en],"mix":[(*x,2/3) for x in same]+[(*x,1/3) for x in en]}[kind]
        for i,j,w in st: q[j,:,i,:]-=w*f*np.eye(2); q[i,:,j,:]-=w*np.conj(f)*np.eye(2)
        for i,j,w in pr: q[j,:,i,:]+=w*f*S; q[i,:,j,:]-=w*np.conj(f)*S
    return np.linalg.svd(q.reshape(2*N,2*N),compute_uv=False)[-1]
h=lowest("half",.2)
for kd in ("half","own","mix","near"): print(kd,"lowest at a small wave, over the bare half's: %.4f"%(lowest(kd,.2)/h))
