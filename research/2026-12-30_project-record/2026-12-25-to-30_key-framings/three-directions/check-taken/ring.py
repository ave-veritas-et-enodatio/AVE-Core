# D1's ring: each voxel touches the seven before it and the seven after it. Is it Kelvin's foam with two of its three ways round rolled up?
# Kelvin's foam by who touches whom: points of Z^3; round each unit cube six tetrahedra 0, e_i, e_i+e_j, e_1+e_2+e_3 (Freudenthal).
# Its 14 neighbors are plus and minus e1,e2,e3,e1+e2,e1+e3,e2+e3,e1+e2+e3. Send e1->1, e2->2, e3->4 and count round the ring (modulo N).
import itertools, collections
def ring(N):
    T=set()
    for v in range(N):
        for p in itertools.permutations((1,2,4)):
            a=[v]
            for s in p: a.append((a[-1]+s)%N)
            T.add(tuple(sorted(a)))
    return sorted(T)
def look(T,N):
    E=collections.Counter(); F=collections.Counter(); deg=collections.Counter()
    for t in T:
        assert len(set(t))==4
        for e in itertools.combinations(t,2): E[e]+=1
        for f in itertools.combinations(t,3): F[f]+=1
        for v in t: deg[v]+=1
    nb=collections.defaultdict(set)
    for a,b in E: nb[a].add(b); nb[b].add(a)
    ok_seam=all(c==2 for c in F.values()); euler=N-len(E)+len(F)-len(T)
    ball=all(2*len(nb[v])==deg[v]+4 for v in range(N))      # V-E+F=2 round every voxel
    steps=sorted({min((b-a)%N,(a-b)%N) for a,b in E})
    # link of each voxel connected?
    conn=True
    for v in (0,):
        tri=[tuple(x for x in t if x!=v) for t in T if v in t]
        adj=collections.defaultdict(set)
        for t in tri:
            for a,b in itertools.combinations(t,2): adj[a].add(b); adj[b].add(a)
        seen={tri[0][0]}; st=[tri[0][0]]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        conn=conn and seen==nb[v]
    sides=collections.Counter(E.values())
    # how far apart, in walls
    d={0:0}; q=[0]
    for x in q:
        for y in nb[x]:
            if y not in d: d[y]=d[x]+1; q.append(y)
    way=sum(d.values())/N
    S=lambda g,b:(g*sum((len(nb[v])-14)**2 for v in range(N))+b*sum((c-5.1043)**2 for c in E.values()))/N
    return dict(voxels=N,corners=len(T)/N,seams_ok=ok_seam,euler=euler,balls=ball and conn,neighbors=sorted({len(nb[v]) for v in range(N)}),steps=steps,sides={k:round(v/len(E),4) for k,v in sorted(sides.items())},way=round(way,3),far=max(d.values()),price_g1=S(1,0),price_b1=round(S(0,1),6))
for N in (15,16,20,54,128,250,432,1024,2000):
    print(look(ring(N),N))
for N in (12,13,14):
    try: r=look(ring(N),N); print(N,'neighbors',r['neighbors'],'seams ok',r['seams_ok'],'balls',r['balls'],'steps',r['steps'])
    except AssertionError: print(N,'no proper net')
# Kelvin's own, wrapped round alike in three directions (as in nets.c): the same price a voxel
def kelvin(L):
    idx=lambda x,y,z,c:2*((x%L)+L*((y%L)+L*(z%L)))+c
    off=[(0,0),(-1,0),(-1,-1),(0,-1)]; T=set()
    for x,y,z in itertools.product(range(L),repeat=3):
        for u in range(3):
            P=idx(x,y,z,0); st=[0,0,0]; st[u]=1; Q=idx(x+st[0],y+st[1],z+st[2],0); R=[]
            for a,b in off:
                d=[0,0,0]; d[(u+1)%3]=a; d[(u+2)%3]=b; R.append(idx(x+d[0],y+d[1],z+d[2],1))
            for k in range(4): T.add(tuple(sorted((P,Q,R[k],R[(k+1)%4]))))
    return sorted(T)
print('Kelvin L=4',look(kelvin(4),128)); print('Kelvin L=6',look(kelvin(6),432)); print('Kelvin L=8',look(kelvin(8),1024))
# the short ways round: whole steps (a,b,c) with a+2b+4c = 0, counted in walls crossed (max(0,a,b,c)-min(0,a,b,c))
short=[]
for a,b,c in itertools.product(range(-6,7),repeat=3):
    if (a,b,c)!=(0,0,0) and a+2*b+4*c==0: short.append((max(0,a,b,c)-min(0,a,b,c),(a,b,c)))
short.sort(); print('shortest ways round that never use the length of the ring:',short[:8])
