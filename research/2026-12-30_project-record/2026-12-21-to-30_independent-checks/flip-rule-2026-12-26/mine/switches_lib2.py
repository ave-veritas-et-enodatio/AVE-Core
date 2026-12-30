import numpy as np, itertools
from ed import sig, isy
def spectrum_rule(seams,n,orders,x,t,eta=1,quarter=False,own=False):
    """seams on: bits 12.., ends: 4 bits a corner; only states with even count at each corner"""
    NS=len(seams); st=[]; N=3; slot={}; cnt=[0]*N
    for l,(i,j) in enumerate(seams):
        for c in (i,j): slot[c,l]=4+cnt[c]; cnt[c]+=1
    for s in range(1<<(12+NS)):
        ok=True
        for c in range(N):
            k=bin(s>>(4*c)&15).count("1")+sum(s>>(12+l)&1 for l in range(NS) if c in seams[l]); 
            if k%2: ok=False;break
        if ok and sum(bin(s>>(4*c)&3).count("1")-bin(s>>(4*c+2)&3).count("1") for c in range(N))==0: st.append(s)
    st=np.array(st); ix={s:k for k,s in enumerate(st)}
    pos=[{m:p for p,m in enumerate(o)} for o in orders]
    def between(s,c,m,l):
        a,b=sorted((pos[c][m],pos[c][slot[c,l]])); z=0
        for p in range(a+1,b):
            q=orders[c][p]
            if q<4: z+=s>>(4*c+q)&1
            else:
                k=[k for (cc,k),v in slot.items() if cc==c and v==q]; z+=(s>>(12+k[0])&1) if k else 0
        return z
    qf=1j if quarter else 1.
    import scipy.sparse as sp
    R,C,V=[],[],[]
    for s in st:
        k=ix[s]; R.append(k);C.append(k);V.append(x*bin(s&4095).count("1"))
        for l,(i,j) in enumerate(seams):
            M=np.tensordot(n[l],sig,1)@isy
            for m in range(4):
                a,b=1<<(4*i+m),1<<(4*j+m)
                if bool(s&a)!=bool(s&b):
                    r=s^a^b^(1<<(12+l)); R.append(ix[r]);C.append(k);f=(qf if s&a else np.conj(qf)); V.append(-t*f*(1 if m<2 else eta)*(-1)**(between(s,i,m,l)+between(s,j,m,l)))
            for o,(e,p) in enumerate(((i,j),(j,i))):
                for q in (0,1):
                    for w in (0,1):
                        a,b=1<<(4*e+q),1<<(4*p+2+w); z=M[q,w]*((1-2*o) if not quarter else -1j)
                        if bool(s&a)==bool(s&b):
                            r=s^a^b^(1<<(12+l)); amp=(z if not s&a else np.conj(z))*(-1)**(between(s,e,q,l)+between(s,p,2+w,l)); R.append(ix[r]);C.append(k);V.append(amp)
    H=sp.csr_matrix((V,(R,C)),shape=(len(st),)*2); assert abs(H-H.getH()).max()<1e-12
    return np.linalg.eigvalsh(H.toarray())
