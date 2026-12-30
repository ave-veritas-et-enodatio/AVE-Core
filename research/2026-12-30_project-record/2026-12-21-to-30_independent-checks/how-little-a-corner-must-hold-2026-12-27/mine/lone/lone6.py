"""157w, (B): a lone electron at rest on an ENDLESS net, one seat for each kind, by connected pieces, loose ends mended (each missing seam puts LOOSE on its corner's price, each seam present takes it off; nothing changes in the endless net).
My own, on reader 2's list of pieces and program (run/sums), with a price for each corner. usage: net most prices looses rules"""
import sys,time,os; sys.path.insert(0,'/home/user/audit43/run/sums')
from p2 import *
import ed as E_
L4=ct.CDLL('/home/user/audit43/mine/lone/libed4.so'); L4.mk.restype=P; L4.dim.restype=ct.c_long; L4.dim.argtypes=[P]; L4.fr.argtypes=[P]; L4.ground.restype=ct.c_double
E_.L=L4
TT=float(os.environ.get('STEP','.75')); KK=int(os.environ.get('KINDS','1'))
WP_=False
def prices(sn,x,lo):
    d=np.zeros(sn['N']); 
    for i,j,*_ in sn['seams']: d[i]+=1; d[j]+=1
    return np.ascontiguousarray(x+4*lo-lo*d,float)
def ph_(sn):
    c={0:1}; ch=True
    while ch:
        ch=False
        for i,j,*_ in sn['seams']:
            if i in c and j not in c: c[j]=-c[i]; ch=True
            if j in c and i not in c: c[i]=-c[j]; ch=True
    return np.array([c[i] for i in range(sn['N'])])
def fermi(sn,s,xs):
    N=sn['N']; H=onebody(dict(N=N,seams=sn['seams']),s,x=0.,zeta=1,t=TT)
    H+=np.diag(np.kron(xs,[1,1,-1,-1])); w,V=np.linalg.eigh(H); k=w.argsort()[2*N:]; ei=[4*i+a for i in range(N) for a in range(2)]
    u,sv,vh=np.linalg.svd(V[np.ix_(ei,k)]); O=u@vh; E0=w[w<0].sum()+2*xs.sum(); return E0,O@np.diag(w[k])@O.conj().T,sv.min()
def seats(way,sn,s,xs):
    N=sn['N']; si=[a[0] for a in sn['seams']];sj=[a[1] for a in sn['seams']]; am=np.ascontiguousarray(seam_amps(sn['seams'],s,zeta=1,t=TT,K=KK),complex)
    def op(b):
        D=b.D; ar=b.args
        def mv(v):
            v=np.ascontiguousarray(v,complex); o=np.empty(D,complex); L4.matvec(ar[0],ar[1],*ar[2:10],A(am),A(xs),A(v),A(o)); return o
        return D,mv
    b=E_.Box(way,N,si,sj); D,mv=op(b); rg=np.random.default_rng(0)
    if D<300: E0=np.linalg.eigvalsh(np.array([mv(e) for e in np.eye(D)]).T)[0]
    else:
        v=rg.standard_normal(D)+1j*rg.standard_normal(D); its=ct.c_int(); E0=L4.ground(*b.args,A(am),A(xs),A(v),300,ct.c_double(1e-6),ct.byref(its))
    b.free(); b=E_.Box(way,N,si,sj,Q=[1]+[0]*(KK-1)); D,mv=op(b)
    dig=np.empty((D,N),np.uint8); L4.getdig(b.b,A(dig)); one=np.where(way.nend[dig].sum(1)==1)[0]; bas={}
    for r in one:
        i=int(np.where(dig[r]>0)[0][0]); bas[2*i+{1:0,2:1}[way.loc[dig[r][i]]]]=r
    if D<450: e,V=np.linalg.eigh(np.array([mv(q) for q in np.eye(D)]).T)
    else:
        Q=np.zeros((D,2*N),complex)
        for k in range(2*N): Q[bas[k],k]=1
        QQ=Q; HQ=np.array([mv(QQ[:,k]) for k in range(2*N)]).T; e0=None
        for it in range(16):
            R=HQ[:,-Q.shape[1]:]; R=R-QQ@(QQ.conj().T@R); R=R-QQ@(QQ.conj().T@R); u,sv_,_=np.linalg.svd(R,full_matrices=False); Q=u[:,sv_>1e-8]
            if Q.shape[1]==0: break
            QQ=np.hstack([QQ,Q]); HQ=np.hstack([HQ,np.array([mv(Q[:,k]) for k in range(Q.shape[1])]).T]); T=QQ.conj().T@HQ; e,y=np.linalg.eigh((T+T.conj().T)/2)
            if e0 is not None and abs(e[:2*N]-e0).max()<1e-6: break
            e0=e[:2*N]
        V=QQ@y[:,:4*N]; e=e[:4*N]
    P_=V[[bas[k] for k in range(2*N)]]; wt=(abs(P_)**2).sum(0); k=np.sort(np.argsort(-wt)[:2*N]); u,sv,vh=np.linalg.svd(P_[:,k]); O=u@vh; b.free()
    global slip; slip=max(slip,int(k.max()-(2*N-1))); return E0,O@np.diag(e[k]-E0)@O.conj().T,sv.min()
def sums(nl,f,x,lo,fl):
    We=[];Wl=[];te=np.zeros(nl.nmax);tl=np.zeros(nl.nmax);sm=9
    for i,c in enumerate(nl.rep):
        sn=nl.small(c); xs=prices(sn,x,lo); E0,H,sv=f(sn,signs(sn,fl) if not WP_ else -np.ones(len(sn['seams'])),xs); sm=min(sm,sv); n=sn['N']; ph=(ph_(sn) if not WP_ else np.ones(n)); T=.5*sum((ph@H[a::2,a::2]@ph) for a in range(2)).real
        we=E0-sum(m*We[k] for k,m in nl.sub[i].items()); wl=T-n*(x+4*lo)-sum(m*Wl[k] for k,m in nl.sub[i].items()); We.append(we);Wl.append(wl); te[len(c)-1]+=we*nl.mult[i]; tl[len(c)-1]+=wl*nl.mult[i]
    return np.cumsum(te)/nl.N, x+4*lo+np.cumsum(tl)/nl.N, sm
if __name__=='__main__':
    name=sys.argv[1]; n=int(sys.argv[2]); net=dict(kelvin=kelvin_prim,diamond=diamond_prim,wp=lambda:wpnet('tangent'))[name](); WP_=name=='wp'; nl=NL(net,n,verbose=True); fl={4:1,6:1}; r=lambda a:' '.join('%.4f'%v for v in a)
    ways={m:Way(int(m),K=KK,cap=1,capall=1) for m in sys.argv[4].split(',') if m!='D'}
    for z in sys.argv[3].split(','):
        x,lo=map(float,z.split('='))
        for m in sys.argv[4].split(','):
            slip=0; t0=time.time(); a,b,s=sums(nl,fermi if m=='D' else (lambda sn,s_,xs:seats(ways[m],sn,s_,xs)),x,lo,fl); print(name,'step',TT,'kinds',KK,'price',x,'loose',lo,'rule',m,'| level',r(a),'| lone',r(b),'| overlap %.2f slip %d %ds'%(s,slip,time.time()-t0),flush=True)
