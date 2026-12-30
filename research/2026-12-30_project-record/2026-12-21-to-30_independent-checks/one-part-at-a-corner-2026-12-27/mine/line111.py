"""Same as line.py for a line that goes through six-sided walls (along 111; voxel distance sqrt(3)/2 cube edges)."""
import line; from line import *
line.ETA=-1
def cell(A):
    A=np.array(A,float); Ai=np.linalg.inv(A); base=sorted({tuple(np.round(np.mod(v,1),6)) for p in set(itertools.permutations((0,.25,.5))) for sg in itertools.product((1,-1),repeat=3) for v in [np.array(p)*sg]})
    R=range(-9,10); pts={}
    for c in itertools.product(R,repeat=3):
        for b in base:
            f=np.add(c,b)@Ai; f=np.where(abs(f-np.round(f))<1e-7,np.round(f),f)
            if (f>=0).all() and (f<1).all(): pts[tuple(np.round(np.add(c,b),5))]=1
    pos=np.array(sorted(pts)); assert len(pos)==round(12*abs(np.linalg.det(A))); s=[]
    for i in range(len(pos)):
        for sh in itertools.product((-2,-1,0,1,2),repeat=3):
            d=pos+np.array(sh)@A-pos[i]; r=np.linalg.norm(d,axis=1)
            for j in np.nonzero(abs(r-2**.5/4)<1e-5)[0]:
                if tuple(np.round(d[j],5))>(0,0,0): s.append((i,j,d[j],np.array(sh)))
    assert len(s)==2*len(pos); return pos,s
for n,m,nk in ((4,1,(1,2,6)),(4,2,(1,1,6)),(6,2,(1,1,4))):
    A=[(n,-n,0),(m,m,-2*m),(.5,.5,.5)]; pos,s=cell(A); e1=np.array([1,-1,0])/2**.5; e2=np.array([1,1,-2])/6**.5; Lx=n*2**.5; Ly=m*6**.5; h=np.ones(len(s)); e=.0137
    for l,(i,j,d,sh) in enumerate(s):
        y0=pos[i]@e2-e; y1=y0+d@e2
        for M in range(-3,4):
            Y=M*Ly
            if (y0-Y)*(y1-Y)<0:
                X=((pos[i]+d*(Y-y0)/(d@e2))@e1)%Lx
                if 1e-3<X<Lx/2: h[l]*=-1
    for x in (3.,6.):
        a,ga=E(pos,s,np.ones(len(s)),x,nk); b,gb=E(pos,s,h,x,nk); print('111 line, box',n,m,'corners',len(pos),'price',x,'level %.5f'%(a/len(pos)+2*x),'one line, for each voxel passed: %.4f pairs (lowest %.3f, flipped %d)'%((b-a)/2,gb,(h<0).sum()),flush=True)
