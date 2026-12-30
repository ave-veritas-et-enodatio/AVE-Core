import time; from rotor import *; from run_star import follow, overlaps
def box():        # four ports a corner, four corners: two layers, each corner joined twice to both of the other layer
    sh=(0,0,1,1); return 4,[(c,2+(c+sh[a])%2,tetra[a]) for c in range(2) for a in range(4)],[a for a in range(4)]
def simplex():    # five corners, all joined; directions of ports: corner 0 sees the four others along tetra; the others: each its own tetra (flat frame): direction of the seam as drawn from corner 0's frame
    pts=np.array([np.zeros(3)]+list(tetra)); return 5,[(i,j,(pts[j]-pts[i])/np.linalg.norm(pts[j]-pts[i])) for i,j in itertools.combinations(range(5),2)],None
def exact_best(N,S,most):
    """the exact rule at every corner, best ring signs (seams up to a flip of a corner)"""
    W=Way(N,-1,-1,-1); keep=np.flatnonzero(W.num<=most); K=[W.seam(i,j,n,.75).tocsr()[keep][:,keep] for i,j,n in S]; P=sp.diags(3*W.num[keep]); best=[]
    tree=set(); seen={0}
    while len(seen)<N:
        for l,(i,j,_) in enumerate(S):
            if (i in seen)!=(j in seen): tree.add(l); seen|={i,j}
    free=[l for l in range(len(S)) if l not in tree]
    for bits in itertools.product((1,-1),repeat=len(free)):
        g=np.ones(len(S)); g[free]=bits; H=P+sum(a*k for a,k in zip(g,K)); best.append((low(H.tocsr(),1,tol=1e-6)[0],tuple(g)))
    return sorted(best)
if __name__=="__main__":
    t0=time.time()
    N,S,_=box(); b=exact_best(N,S,99); print('box, exact rule everywhere, best ring signs',[(round(e,5),g) for e,g in b[:4]],'worst %.5f'%b[-1][0],'%d s'%(time.time()-t0),flush=True)
    half=Rotor(1); thirds=[turn(n,2*np.pi/3) for n in tetra]; back=[turn(n,-2*np.pi/3) for n in tetra]
    for chir in (1,-1):
        for e,g in b[:2]:
            n=Net(N,S,'right',half,99,signs=g,chir=chir); print('chir',chir,'signs',g,'states',n.D*n.R,'thirds %.5f'%n.low(thirds,0,0)[0][0],'thirds back %.5f'%n.low(back,0,0)[0][0],'no turn %.5f'%n.low([turn((0,0,1),0)]*4,0,0)[0][0],'%d s'%(time.time()-t0),flush=True)
