from turned import *
kind,vox,seed,law,fac=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); F=net(kind,vox,seed,law); x=prices(F,fac); H=one(F,x,np.ones(len(F["a"]))); wU=np.linalg.eigh(H); t0=time.time()
for c in map(int,sys.argv[6].split(',')):
    d=[4*c+i for i in range(4)]; r=[]
    for L in map(int,sys.argv[7:]):
        h,nf,_=active(H,d,L//10,L%10,wU); w=np.linalg.eigvalsh(h); T=ED(len(h),nf).ham(h,[((0,1),(2,3))]); r.append(ground(T)-w[:nf].sum())
    print(kind,vox,seed,'corner',c,'layers',sys.argv[7:],np.round(r,5),'%d s'%(time.time()-t0),flush=True)
