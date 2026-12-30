"""A kind that is only a list of who is next to whom: no places, no lengths, no angles. One farad a link, one henry a ring of four links (every ring of four that the list holds: my choice).
Writes rooms.lib for sheet M8: the list of a cube net of 125 voxels closed on itself, with shuffled names, and the same list with a tenth of its links tied anew by a dice throw.
The marks (tones and the whole curve) come from plain matrices, not from the circuit."""
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import numpy as np
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),''); LOSS=.01
def cube(L):
    ix=lambda p:(p[0]%L)*L*L+(p[1]%L)*L+p[2]%L; return L**3,[(ix(p),ix((p[0]+(k==0),p[1]+(k==1),p[2]+(k==2)))) for p in np.ndindex(L,L,L) for k in range(3)]
def retie(E,share,seed=1):
    """two links swap an end, until this share of them has been touched. Every voxel keeps its six links"""
    r=np.random.default_rng(seed); E=[tuple(sorted(e)) for e in E]; S=set(E); want=int(round(share*len(E))); moved=set()
    while len(moved)<want:
        i,j=(int(x) for x in r.choice(len(E),2,replace=False)); (a,b),(c,d)=E[i],E[j]
        if r.random()<.5: c,d=d,c
        if len({a,b,c,d})<4: continue
        x,y=tuple(sorted((a,d))),tuple(sorted((c,b)))
        if x in S or y in S: continue
        S-={E[i],E[j]}; E[i],E[j]=x,y; S|={x,y}; moved|={i,j}
    return E,moved
def rings(E):
    """every ring of four voxels without a short cut across it"""
    N={}
    for a,b in E: N.setdefault(a,set()).add(b); N.setdefault(b,set()).add(a)
    seen=set(); out=[]
    for a in sorted(N):
        for b in sorted(N[a]):
            for d in sorted(N[a]):
                if d<=b or d in N[b]: continue
                for c in sorted((N[b]&N[d])-{a}):
                    k=frozenset((frozenset((a,c)),frozenset((b,d))))
                    if c not in N[a] and k not in seen: seen.add(k); out.append((a,b,c,d))
    return out
def lists():
    """room A, room B: links as pairs of shuffled names, rings, and the link that is listened to"""
    n,E=cube(5); s=np.random.default_rng(7).permutation(n); A=[tuple(sorted((int(s[a]),int(s[b])))) for a,b in E]; o=np.random.default_rng(8).permutation(len(A)); A=[A[int(i)] for i in o]
    B,moved=retie(A,.1); RA,RB=rings(A),rings(B); cnt=lambda R,e:sum(set(e)<=set(r) and (abs(r.index(e[0])-r.index(e[1])) in(1,3)) for r in R)
    port=next(i for i in range(len(A)) if i not in moved and cnt(RB,B[i])==4); return A,RA,B,RB,port
def matrix(E,R):
    ix={}; D=np.zeros((len(E),len(R)))
    for i,(a,b) in enumerate(E): ix[(a,b)]=(i,1); ix[(b,a)]=(i,-1)
    for k,r in enumerate(R):
        for x,y in zip(r,r[1:]+r[:1]): i,s=ix[(x,y)]; D[i,k]+=s
    return D
def seen(E,R,port,f):
    """volts at the listened link for one ampere, at the beats f. Links and rings all lose LOSS per second"""
    u,w,_=np.linalg.svd(matrix(E,R)); w=np.r_[w,np.zeros(len(E)-len(w))]; p=2j*np.pi*f[:,None]+LOSS; return ((u[port]**2)[None]*p/(p*p+w[None]**2)).sum(1),np.sort(w[w>1e-9]),u[port]**2,w
def tones(f,y,least=.02):
    """tops of the real part, taller than 'least' ohms, placed by a parabola"""
    k=np.where((y[1:-1]>y[:-2])&(y[1:-1]>=y[2:])&(y[1:-1]>least))[0]+1; return [float(f[i]+(f[1]-f[0])*.5*(y[i-1]-y[i+1])/(y[i-1]-2*y[i]+y[i+1])) for i in k]
def lib():
    A,RA,B,RB,port=lists()
    o=['* rooms.lib   two rooms for sheet M8 that are only lists of who is next to whom. Needs nothing else. Written by check/make/rooms.py',
       '* One farad a link (LINK), one henry a ring of four links (RING4). No meters anywhere: names, links and rings are all there is. loss = share of its swing that everything loses each second, only there',
       '* so that the tones have a width',
       '.subckt LINK a','C1 a 0 1','R1 a 0 {1/loss}','.ends LINK',
       '* RING4  the coil round a ring, fed by its four links through ideal windings, written as one farad behind gyrators: volts on q = amperes in the coil. sa .. sd = 1 or -1: with or against the link\'s own arrow',
       '.subckt RING4 a b c d params: sa=1 sb=1 sc=1 sd=1']+['G%s1 0 q %s 0 {s%s}\nG%s2 %s 0 q 0 {s%s}'%(c,c,c,c,c,c) for c in 'abcd']+['C1 q 0 1','R1 q 0 {1/loss}','.ends RING4']
    for nm,E,R,t in(('ROOMA',A,RA,'the list of a cube net, five voxels to a side and closed on itself, names shuffled'),('ROOMB',B,RB,'the same list, a tenth of its links tied anew by a dice throw. Every voxel still has six links')):
        ix={}
        for i,(a,b) in enumerate(E): ix[(a,b)]=(i,1); ix[(b,a)]=(i,-1)
        nd=lambda i:'p' if i==port else 'k%d'%i
        o+=['* %s  %s. %d links, %d rings. In each LINK\'s name the two voxels it ties'%(nm,t,len(E),len(R)),'.subckt %s p'%nm]+['XL%d_%d %s LINK'%(a,b,nd(i)) for i,(a,b) in enumerate(E)]
        for k,r in enumerate(R):
            q=[ix[(x,y)] for x,y in zip(r,r[1:]+r[:1])]; o.append('XR%d %s RING4 params: %s'%(k+1,' '.join(nd(i) for i,_ in q),' '.join('s%s=%d'%(c,s) for c,(_,s) in zip('abcd',q))))
        o.append('.ends '+nm)
    open(KIT+'rooms.lib','w').write('\n'.join(o)+'\n'); return A,RA,B,RB,port
F=np.linspace(.01,.6,1181)
def marks():
    A,RA,B,RB,port=lists(); return seen(A,RA,port,F),seen(B,RB,port,F)
if __name__=='__main__':
    A,RA,B,RB,port=lib(); a,b=marks(); print(len(A),len(RA),len(B),len(RB),'port',A[port],B[port])
    print('room A tones, beats a second',np.round(tones(F,a[0].real),5),'levels',np.round(np.unique(np.round(a[1],6))/2/np.pi,5)[:6],[(round(float(x)/2/np.pi,5),int((abs(a[1]-x)<1e-6).sum())) for x in np.unique(np.round(a[1],6))][:4])
    print('room B tones seen',np.round(tones(F,b[0].real),4)[:20],len(tones(F,b[0].real)),'levels under the first tone of A:',int((b[1]<1.17).sum()),'of',len(b[1]),'lowest',np.round(b[1][:6]/2/np.pi,5))
