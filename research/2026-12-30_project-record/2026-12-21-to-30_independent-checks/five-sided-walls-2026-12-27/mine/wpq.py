from wp import *
pos,S,sides=foam(); L=list(S.items()); N=46; Sx,So=[],[]
def lev(sg,x,t,eta,quarter,nk=2):
    tot=0; g=(np.arange(nk)+.5)/nk*2*np.pi; hop,p1,p2=(1,1,-1) if not quarter else (1j,1j,1j)
    for k in itertools.product(g,repeat=3):
        if k[0]>np.pi+1e-9 and nk==2 and False: continue
        h=np.zeros((184,184),complex)
        for q,((i,j,*c),d) in enumerate(L):
            M=np.tensordot(d/np.linalg.norm(d),sig,1)@isy; b=np.zeros((4,4),complex); b[:2,:2]=-t*np.conj(hop)*np.eye(2); b[2:,2:]=eta*t*hop*np.eye(2); b[:2,2:]=p1*M; b[2:,:2]=(p2*M).conj().T
            b=b*np.exp(1j*np.dot(k,c))*sg[q]; h[4*i:4*i+4,4*j:4*j+4]+=b; h[4*j:4*j+4,4*i:4*i+4]+=b.conj().T
        for i in range(N): h[4*i:4*i+4,4*i:4*i+4]+=np.diag([x,x,-x,-x])
        w=np.linalg.eigvalsh(h); tot+=(w[w<0].sum()+2*x*N)/N
    return tot/nk**3
rng=np.random.default_rng(2)
if __name__=="__main__":
    print("check, no quarter:",lev(np.ones(92),3.,.75,1,False))
    for x in (3.,6.):
        for eta in (-1,1):
            best=[]
            for s in range(3 if eta<0 else 1):
                sg=rng.choice([1.,-1.],92) if s else np.ones(92); e=lev(sg,x,.75,eta,True)
                for _ in range(2):
                    for q in rng.permutation(92):
                        sg[q]*=-1; f=lev(sg,x,.75,eta,True)
                        if f<e-1e-9: e=f
                        else: sg[q]*=-1
                best.append(e)
            print("x",x,"eta",eta,"with the quarter counted against exclusion, best signs found by single flips:",np.round(best,5),"mesh 3:",round(lev(sg,x,.75,eta,True,3),5),flush=True)
