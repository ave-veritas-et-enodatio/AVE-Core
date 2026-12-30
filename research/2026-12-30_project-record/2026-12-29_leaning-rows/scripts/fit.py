import numpy as np,sys
d=[]
for f in sys.argv[1:]:
    for l in open(f):
        t=l.split()
        if len(t)>4 and t[3]=='fastest': d.append((float(t[0]),float(t[1]),float(t[4])))
d=np.array(d)
for v in np.unique(d[:,1]):
    print('largest lean',v); X=[];Y=[]
    for R in np.unique(d[:,0]):
        g=d[(d[:,0]==R)&(d[:,1]==v),2]; print('   edge at %3g parts: %d patterns, fastest rate x R/c: middle %.3f, from %.3f to %.3f'%(R,len(g),np.exp(np.log(g).mean()),g.min(),g.max())); X+=[np.log(R)]*len(g); Y+=list(np.log(g))
    X=np.array(X);Y=np.array(Y); A=np.vstack([X-X.mean(),np.ones_like(X)]).T; p,res,_,_=np.linalg.lstsq(A,Y,rcond=None); s=np.sqrt(res[0]/(len(X)-2)/((X-X.mean())**2).sum()) if len(res) else np.nan
    print('   law: rate x R/c goes as R^(%.2f +- %.2f)'%(p[0],s))
