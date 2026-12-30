"""157w, the fifth corner (one seat for each charge) by a third road, my own program: Kelvin's voxel closed on itself over its faces with a wave (phase) k, all states kept.
Four seats a corner (e up, e down, p up, p down) with ordinary signs between all of them (the flip rule); a narrower corner = the same matrix with the forbidden fillings struck out.
rest(x,k) = lowest state with one electron more minus lowest state of the vacuum. With k not nought no standing wave costs nothing, so the vacuum can't change over there.
usage: turned6.py room k-list price-list ; room = four | charge | kind"""
import sys; sys.path.insert(0,'/home/user/audit43/run/refute')
from base import *
import scipy.sparse as sp, scipy.sparse.linalg as sl
name,ks,xs=sys.argv[1],[tuple(map(float,k.split(','))) for k in sys.argv[2].split('/')],[float(x) for x in sys.argv[3].split(',')]
t=float(sys.argv[4]) if len(sys.argv)>4 else .75
N,E=kelvin(); M=4*N
locs={'four':list(range(16)),'charge':[o for o in range(16) if (o&3)!=3 and (o>>2)!=3],'kind':[0,1,2,4,8]}[name]
st=np.array([0],np.int64)
for c in range(N): st=(st[:,None]|(np.array(locs,np.int64)[None,:]<<(4*c))).ravel()
pc=lambda a: np.array([bin(int(v)).count('1') for v in a]) if len(a)<1 else sum((a>>b)&1 for b in range(M))
em=sum(3<<(4*c) for c in range(N)); q=pc(st&em)-pc(st&(em<<2))
sec={Q:np.sort(st[q==Q]) for Q in (0,1)}; num={Q:pc(sec[Q]).astype(float) for Q in sec}
def par(a,m): # number of filled modes below m, odd or even
    a=a&((1<<m)-1); a^=a>>32; a^=a>>16; a^=a>>8; a^=a>>4; a^=a>>2; a^=a>>1; return a&1
def two(S,m1,c1,m2,c2): # op(m1) op(m2) on all states of S; c=1 creates. returns cols, rows, sign
    ok=((S>>m2)&1)==1-c2; idx=np.nonzero(ok)[0]; a=S[idx]; sg=par(a,m2); a=a^(1<<m2)
    ok=((a>>m1)&1)==1-c1; idx=idx[ok]; a=a[ok]; sg=sg[ok]^par(a,m1); a=a^(1<<m1)
    r=np.searchsorted(S,a); r[r==len(S)]=0; ok=S[r]==a
    return idx[ok],r[ok],1-2*sg[ok].astype(float)
def ham(S,k):
    R,C,V=[],[],[]
    def add(m1,c1,m2,c2,z):
        if abs(z)<1e-12: return
        c,r,g=two(S,m1,c1,m2,c2); R.append(r);C.append(c);V.append(g*z)
    for (i,j,n,W,sh) in E:
        g=-1.; ph=np.exp(1j*np.dot(k,sh))
        A=t*g*ph*W; P=t*g*np.conj(ph)*W; B=g*ph*ds(n)@W@isy; D=g*np.conj(ph)*(ds(-n)@W.conj().T@isy)
        for a in range(2):
            for b in range(2):
                add(4*i+a,1,4*j+b,0,A[a,b]); add(4*i+2+a,1,4*j+2+b,0,P[a,b]); add(4*i+a,1,4*j+2+b,1,B[a,b]); add(4*j+a,1,4*i+2+b,1,D[a,b])
    H=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(len(S),len(S))); return H+H.conj().T
if __name__=='__main__':
    print(name,'step',t,'states',{Q:len(sec[Q]) for Q in sec},flush=True)
    for k in ks:
        H={Q:ham(sec[Q],np.array(k)) for Q in sec}
        for x in xs:
            e={}
            for Q in sec:
                w,v=sl.eigsh(H[Q]+sp.diags(x*num[Q]),k=2,which='SA',tol=1e-7); o=np.argsort(w); e[Q]=(w[o],[float((abs(v[:,u])**2*num[Q]).sum()) for u in o])
            print('k',k,'price',x,'level %.5f'%(e[0][0][0]/N),'rest %.4f %.4f'%(e[1][0][0]-e[0][0][0],e[1][0][1]-e[0][0][0]),'next vacuum up %.3f'%(e[0][0][1]-e[0][0][0]),'ends a corner %.3f %.3f'%(e[0][1][0]/N,e[1][1][0]/N),flush=True)
