"""157w (B): the whole band of one electron on an ENDLESS net, sums over all connected pieces of the electron's effective table of numbers (mended loose ends), then its speed over all waves. usage: STEP=.. net seams price=loose rule(D or -1)"""
import lone5 as M; from lone5 import *
name=sys.argv[1]; n=int(sys.argv[2]); x,lo=map(float,sys.argv[3].split('=')); m=sys.argv[4]
net=dict(kelvin=kelvin_prim,diamond=diamond_prim)[name](); nl=NL(net,n); fl={4:1,6:1}; f=fermi if m=='D' else (lambda sn,s_,xs:seats(Way(int(m),cap=1,capall=1),sn,s_,xs))
if m!='D': WW=Way(int(m),cap=1,capall=1); f=lambda sn,s_,xs:seats(WW,sn,s_,xs)
M.slip=0; t0=time.time(); W={}; T={}   # W[c]: dict (v,w)->2x2 with v,w true corners of the canonical piece
def col(v): # net-wide staggering sign is taken care of by solving with + signs and reading bands at the lowest point
    return 1
def shift(v,R): return (v[0],tuple(int(a) for a in np.array(v[1])+np.array(R)))
allT={}
for n_,l in enumerate(nl.lv):
    for c in sorted(l):
        sn=nl.small(c); xs=prices(sn,x,lo); s=signs(sn,fl)
        # put a gauge in which all seams are minus (uniform lowest wave): bipartite colouring on the net, seams + -> multiply by colours
        E0,H,sv=f(sn,s,xs); vs=sn['vs']; ph=ph_(sn); H=H*np.kron(np.outer(ph,ph),np.ones((2,2)))
        w={(a,b):H[2*i:2*i+2,2*j:2*j+2].copy() for i,a in enumerate(vs) for j,b in enumerate(vs)}
        for i,a in enumerate(vs): w[a,a]=w[a,a]-(x+4*lo)*np.eye(2)
        if len(c)>1:
            for mm in subsets_connected(c,nl.ends):
                q=[c[i] for i in range(len(c)) if mm>>i&1]; cq=nl.canon(q)
                # shift between q and its canonical form
                base=[b for b in q if nl.canon([b2 for b2 in q])==tuple(sorted((e,tuple(int(z) for z in np.array(r)-np.array(b[1]))) for e,r in q))][0]; R=base[1]
                for (a,b),h in W[cq].items(): w[shift(a,R),shift(b,R)]=w[shift(a,R),shift(b,R)]-h
        W[c]=w
        for (a,b),h in w.items():
            k=(a[0],b[0],tuple(np.array(b[1])-np.array(a[1]))); allT[k]=allT.get(k,0)+h
N=net['N']
def Hk(k): # k cartesian, true positions
    H=np.zeros((2*N,2*N),complex)
    for (i,j,R),h in allT.items(): H[2*i:2*i+2,2*j:2*j+2]+=h*np.exp(1j*(net['W'][j]+np.array(R)@net['A']-net['W'][i])@k)
    return H+(x+4*lo)*np.eye(2*N)
d=dict(kelvin=2**.5/4,diamond=3**.5/4)[name]; lev_=lambda k: np.sort(np.linalg.eigvalsh(Hk(k)))
print(name,'seams',n,'step',TT,'price',x,'loose',lo,'rule',m,'| at rest %.4f'%lev_(np.zeros(3))[0],'%ds'%(time.time()-t0),flush=True)
for nm,u in (('edge',(1,0,0)),('space diagonal',(1,1,1)),('face diagonal',(1,1,0))):
    u=np.array(u)/np.linalg.norm(u); ws=(.2,.3,.4,.5,.6,.8,1.,1.2,1.4,1.7,2.); print('  ',nm,' '.join('%.1f:%.3f/%.3f'%(w,lev_(w/d*u)[0],lev_(w/d*u)[0]/w) for w in ws),flush=True)
import pickle; pickle.dump(dict(T=allT,x=x+4*lo,net=name),open('band_%s_%d_%s_%g_%s.pkl'%(name,n,TT,x,m),'wb'))
