"""both corners of a strong seam count a plus for electron with positron; whole foam; limits from above. usage: turned_two.py kind vox seed law fac how_many extra ..."""
from turned import *
kind,vox,seed,law,fac=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); F=net(kind,vox,seed,law); x=prices(F,fac); H=one(F,x,np.ones(len(F["a"]))); wU=np.linalg.eigh(H); t0=time.time(); eds={}
for e in np.argsort(-F["t"])[:int(sys.argv[6])]:
    a,b=F["a"][e],F["b"][e]; d=[4*a+i for i in range(4)]+[4*b+i for i in range(4)]; r=[]
    for L in map(int,sys.argv[7:]):
        h,nf,_=active(H,d,0,L,wU); w=np.linalg.eigvalsh(h); eds.setdefault((len(h),nf),ED(len(h),nf)); T=eds[len(h),nf].ham(h,[((0,1),(2,3)),((4,5),(6,7))]); r.append(ground(T,1e-5)-w[:nf].sum())
    print(kind,vox,seed,'seam',e,'step %.1f'%F["t"][e],'corners',a,b,'both turned cost, by size',np.round(r,4),'%d s'%(time.time()-t0),flush=True)
