"""Do the capacitors and coils in the material files belong to the shapes they claim? This script reads the finished files and shares no line with the ones that made them.
1. Our voxel (Kelvin's cell) and the four ports against school geometry.
2. Our voxel and the uneven foam against themselves: the coils alone tell how long every seam is and where it runs, so they tell the size of every wall. The capacitors have to agree.
3. The level: walls and seams together have to hold as many volts and amperes as smooth space does (that fixes the ohms, which the pace alone doesn't).
4. Both halves of a cell (cosine and sine) have to be alike.
5. The boxes for a held charge: every capacitor against the shape of its wall, for the uneven foam from the places of its 64 voxels.
6. The opposite, tried: five mistakes put in. The check has to notice each of them."""
import re, itertools, os, sys, numpy as np
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),'')
def text(m): return open(KIT+'material-%s.txt'%m).read()
def read(m,t=None):
    """capacitor of every wall, coil of every seam (over the cube's), and for every seam its walls: name, sign, place of the wall's middle from the loop's middle"""
    t=t or text(m); C={int(a):float(b) for a,b in re.findall(r'(?m)^Cw(\d+)c \S+ 0 \{([\d.eE+-]+)\*Cwall\}',t)}
    L={int(a):float(b) for a,b in re.findall(r'(?m)^Ls(\d+)c \S+ \S+ \{([\d.eE+-]+)\*Lseam\}',t)}
    G={(int(a),int(b)):np.array([float(x.strip('()')) for x in v]) for a,b,*v in re.findall(r'(?m)^\.param g(\d+)_(\d+)=\{kk\*\(([^*]+)\*ux\+([^*]+)\*uy\+([^*]+)\*uz\)\}',t)}
    S={e:[] for e in L}
    for e,j,w,s in re.findall(r'(?m)^Es(\d+)c_(\d+) \S+ \S+ w(\d+)c 0 \{(-?)\(cos',t): S[int(e)].append((int(w),-1 if s else 1,G[(int(e),int(j)//2)]))
    return C,L,S
def walls_from_coils(L,S):
    """size over distance of every wall, from the coils and the places alone. Seams with three walls only"""
    E={}; D={}
    for e,q in S.items():
        m=[x[2] for x in q]; P=[-2*x for x in m]; area=2*np.cross(m[1]-m[0],m[2]-m[0]); a=np.linalg.norm(area); long=a/L[e]                     # loop area over coil = length of the seam
        A,B_=P[1]-P[0],P[2]-P[0]; n=np.cross(A,B_); O=P[0]+(np.dot(A,A)*np.cross(B_,n)-np.dot(B_,B_)*np.cross(A,n))/(2*np.dot(n,n))           # the seam runs through the point equally far from the three middles
        for i,(w,s,_) in enumerate(q): d=P[(i+2)%3]-P[(i+1)%3]; D.setdefault(w,[]).append(np.linalg.norm(d)); E.setdefault(w,[]).append((O-m[i],long))
    out={}
    for w,q in E.items():
        assert np.ptp(D[w])<1e-6,('wall seen at two distances',w,D[w]); h=[np.linalg.norm(o) for o,_ in q]; u=[o/x if x>1e-12 else o for (o,_),x in zip(q,h)]; best=None
        for k in range(0,4):                                                                                                                  # the rim of a wall closes. A seam on the far side of the middle counts minus (or all others do: the same wall)
            for f in itertools.combinations(range(len(q)),k):
                sg=[-1 if i in f else 1 for i in range(len(q))]; r=np.linalg.norm(sum(s*l*v for s,v,(_,l) in zip(sg,u,q)))
                if best is None or r<best[0]-1e-7: best=(r,abs(sum(s*x*l for s,x,(_,l) in zip(sg,h,q)))/2,k)
            if best[0]<1e-5: break
        out[w]=(best[1]/D[w][0],best[0],len(q))
    return out
def off(m,C=None,t=None):
    c,L,S=read(m,t); c=C or c; r=walls_from_coils(L,S); assert set(r)==set(c); return max(abs(r[w][0]/c[w]-1) for w in c),max(v[1] for v in r.values()),len(c),len(L)
def level(m,t=None):
    """sum of capacitor x step x step over the walls, sum of loop x loop / coil over the seams, each over the room: 1 along every direction if they hold what smooth space holds. Returns the largest miss"""
    C,L,S=read(m,t); d={}; TB=np.zeros((3,3))
    for e,q in S.items():
        P=[-2*x[2] for x in q]; a=np.cross(P[1]-P[0],P[2]-P[0])/2 if len(q)==3 else None
        if a is None: return None
        TB+=np.outer(a,a)/L[e]
        for i,(w,s,_) in enumerate(q): d[w]=P[(i+2)%3]-P[(i+1)%3]
    TA=sum(C[w]*np.outer(x,x) for w,x in d.items()); V={'ours':1,'uneven':8}[m]; return max(abs(TA/V-np.eye(3)).max(),abs(TB/V-np.eye(3)).max())
def halves(m,t=None):
    """largest difference between the cosine half and the sine half of the cell"""
    t=t or text(m); g=lambda k,h:{int(a):float(b) for a,b in re.findall(r'(?m)^%s(\d+)%s \S+ \S+ \{([\d.eE+-]+)\*'%(k,h),t)}; o=0.
    for k in('Cw','Ls'): a,b=g(k,'c'),g(k,'s'); assert set(a)==set(b) and a,m; o=max([o]+[abs(a[i]/b[i]-1) for i in a])
    return o
def box(m,t=None):
    """the box for a held charge: (voxel, voxel, capacitor over a cube's) for every wall"""
    t=t or text(m); b=re.search(r'(?s)\.subckt CHARGED.*?\.ends CHARGED',t).group(0); return [(min(int(i),int(j)),max(int(i),int(j)),float(c)) for i,j,c in re.findall(r'(?m)^Cw\d+ v(\d+) v(\d+) \{([\d.eE+-]+)\*Cwall\}',b)],b
def walls_from_places(P,side,reach=2.6):
    """every wall between voxels at P in a box that closes on itself: cut the plane halfway between two of them by all others, take what's left. Size over distance"""
    out=[]; sh=[np.array(s)*side for s in itertools.product((-1,0,1),repeat=3)]; n=len(P)
    for i in range(n):
        N=[(j,P[j]+s-P[i]) for j in range(n) for s in sh]; N=[(j,d,d@d) for j,d in N if 1e-12<d@d<(2*reach)**2]; N.sort(key=lambda x:x[2])
        for j,d,dd in N:
            if j<i or dd>reach**2: continue
            u=np.cross(d,[1,0,0]) if abs(d[0])<.8*dd**.5 else np.cross(d,[0,1,0]); u/=np.linalg.norm(u); v=np.cross(d,u)/dd**.5; poly=[d/2+a*u+b*v for a,b in((4,4),(-4,4),(-4,-4),(4,-4))]
            for k,e,ee in N:
                if e is d: continue
                h=[p@e-ee/2 for p in poly]
                if max(h)<=1e-12: continue
                new=[]
                for a in range(len(poly)):
                    b=(a+1)%len(poly)
                    if h[a]<=0: new.append(poly[a])
                    if h[a]*h[b]<0: new.append(poly[a]+(poly[b]-poly[a])*h[a]/(h[a]-h[b]))
                poly=new
                if len(poly)<3: break
            if len(poly)>2: out.append((i,j,np.linalg.norm(sum(np.cross(poly[a]-poly[0],poly[a+1]-poly[0]) for a in range(1,len(poly)-1)))/2/dd**.5))
    return out
def boxes(m,t=None):
    """largest miss of any capacitor in the box, and how many there are"""
    w,b=box(m,t); a=(8*2**.5)**(-1/3); want={'rows':[(1.,6)],'ours':[(3*3**.5/2*a/6**.5,8),(a/8**.5,6)],'t11b-four-ports':[(1/(2*(3**.5/2)**2/3),4)]}.get(m)
    if want:                                                                                   # every voxel has to have its full count of each kind of wall
        n=1+max(j for _,j,_ in w); miss=0.; cnt=np.zeros((n,len(want)),int)
        for i,j,c in w: k=min(range(len(want)),key=lambda k:abs(c/want[k][0]-1)); miss=max(miss,abs(c/want[k][0]-1)); cnt[i,k]+=1; cnt[j,k]+=1
        return (miss if (cnt==[k for _,k in want]).all() else 1.),len(w)
    P=np.array([[float(x) for x in q.split()] for l in re.findall(r'\* middles: (.*)',b) for q in l.split(';')]); assert len(P)==64; own=sorted(x for x in walls_from_places(P,4.) if x[0]!=x[1]); w=sorted(w)
    if len(own)!=len(w): return 1.,len(w)
    return max(abs(x[2]-y[2])/(y[2]+.01) if x[:2]==y[:2] else 1. for x,y in zip(own,w)),len(w)                          # a wall next to nothing counts by its size, not by its share
def school():
    a=(8*2**.5)**(-1/3); C,L,_=read('ours')                                                      # edge of a truncated octahedron with room 1
    o=[('our voxel, six-sided wall over its distance',np.unique(np.round([v for v in C.values() if v>.3],8)),3*3**.5/2*a**2/(6**.5*a)),('our voxel, square wall over its distance',np.unique(np.round([v for v in C.values() if v<.3],8)),a**2/(8**.5*a)),
       ('our voxel, loop round a seam over the seam',np.unique(np.round(list(L.values()),8)),2*2**.5*a)]
    C,L,_=read('t11b-four-ports'); d=3**.5/2                                                    # diamond with room 1 for a part: ports sqrt(3)/2 long. Two ports a part have to hold what smooth space holds, along all three directions
    o+=[('four ports, capacitor on a port',np.unique(np.round(list(C.values()),8)),1/(2*d*d/3)),('four ports, coil round a ring of six',np.unique(np.round(list(L.values()),8)),2*(3**.5)**2/3)]; return o
if __name__=='__main__':
    for n,v,k in school(): print('%-48s in the file %s, school geometry %.8f %s'%(n,v,k,'yes' if len(v)==1 and abs(v[0]/k-1)<1e-6 else 'NO'))
    for m in('ours','uneven'): d,r,nw,ns=off(m); print('%-8s %3d walls worked out from %3d coils: capacitors agree within %.1e, rims close within %.1e %s'%(m,nw,ns,d,r,'yes' if d<1e-4 else 'NO'))
    for m in('ours','uneven'): x=level(m); print('%-8s walls and seams hold what smooth space holds, along all directions, within %.1e %s'%(m,x,'yes' if x<1e-5 else 'NO'))
    for m in('ours','uneven','t11b-four-ports'): x=halves(m); print('%-16s cosine half and sine half alike within %.1e %s'%(m,x,'yes' if x<1e-9 else 'NO'))
    for m in('rows','ours','t11b-four-ports','uneven'): x,n=boxes(m); print('%-16s box for a held charge: %d capacitors agree with their walls within %.1e %s'%(m,n,x,'yes' if x<1e-5 else 'NO'))
    # mistakes put in on purpose
    sub=lambda t,pat,f,count=0: re.sub(pat,lambda k:k.group(1)+'%.9g'%(float(k.group(2))*f)+k.group(3),t,count=count); told=lambda what,x,lim: print('put in: %-58s %s'%(what,'noticed (%.2g off)'%x if x>lim else 'NOT NOTICED'))
    for m in('ours','uneven'):
        C,_,_=read(m); C=dict(C); i=min(C,key=C.get); j=max(C,key=C.get); C[i],C[j]=C[j],C[i]; told('%s, two capacitors swapped'%m,off(m,C)[0],1e-4)
    for m in('ours','uneven'):
        t=sub(text(m),r'(?m)^(Cw\d+s \S+ 0 \{)([\d.eE+-]+)(\*Cwall\})',1.5); told('%s, all capacitors of the sine half times 1.5'%m,halves(m,t),1e-9)
        t=sub(sub(text(m),r'(?m)^(Cw\d+[cs] \S+ 0 \{)([\d.eE+-]+)(\*Cwall\})',4.),r'(?m)^(Ls\d+[cs] \S+ \S+ \{)([\d.eE+-]+)(\*Lseam\})',.25); told('%s, all walls times 4 and all seams over 4 (same pace)'%m,level(m,t),1e-5)
        b=text(m); k=b.index('.subckt CHARGED'); t=b[:k]+sub(b[k:],r'(?m)^(Cw\d+ v\d+ v\d+ \{)([\d.eE+-]+)(\*Cwall\})',1.01,1); told('%s, one capacitor in the box off by 1 %%'%m,boxes(m,t)[0],1e-5)
