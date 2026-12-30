import sys,itertools,numpy as np
def L(f):
    T=np.loadtxt(f,dtype=int); E={}
    for t in T:
        for a,b in itertools.combinations(sorted(t),2): E[(a,b)]=E.get((a,b),0)+1
    return T,E
T0,E0=L(sys.argv[1]); 
for f in sys.argv[2:]:
    T,E=L(f); n=T.max()+1; z=np.zeros(n)
    for a,b in E: z[a]+=1; z[b]+=1
    q=np.array(list(E.values()))
    keep=len(set(E0)&set(E))/len(E0); exp=len(E)/(n*(n-1)/2)
    print(f, 'voxels',n,'corners/voxel %.3f'%(len(T)/n),'walls kept %.3f (forgotten: %.3f)'%(keep,exp),'(z-14)^2 a voxel %.3f'%((z-14)**2).mean(),'(z-mean)^2 %.3f'%z.var(),'(q-5.1043)^2 a wall %.3f'%((q-5.1043)**2).mean(),flush=True)
