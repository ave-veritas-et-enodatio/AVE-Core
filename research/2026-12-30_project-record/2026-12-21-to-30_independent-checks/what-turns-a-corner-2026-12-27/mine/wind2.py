import wind; from wind import *
rng=np.random.default_rng(1)
for nm in ('box','five','eight'):
    f=nets(nm); ex,sg=bestsigns(f,rng); NC=f.NC
    for det in (None,1):
        wind.DET=det
        for start in ('nearly none','by lot','nearly none, corners in twos'):
            r=[]
            for z in range(4):
                q=np.zeros((NC,4,4)); q[...,0]=1; q+=(9 if start=='by lot' else .1)*rng.normal(size=q.shape); q/=np.linalg.norm(q,axis=-1,keepdims=True); ms=None
                if 'twos' in start:
                    ms=np.full((NC,4),.05); used=set()
                    for i,j,a,b in f.seams:
                        if i in used or j in used: continue
                        used|={i,j}; ms[i,a]=ms[j,b]=1
                t,e,m,h,W,q,st=run(f,sg,q,rng=rng,mstart=ms,steps=1500 if ms is not None else 600); r.append("%.5f(%d)%s"%(e/NC,st,'' if gram(q).max()<.01 else '*'))
            print(nm,"hand fixed by the rings" if det else "either hand",'|',start,'|',*r,'| exclude %.5f'%(ex/NC),flush=True)
