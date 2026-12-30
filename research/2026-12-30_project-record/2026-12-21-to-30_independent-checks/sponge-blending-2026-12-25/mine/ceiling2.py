# as ceiling.py, with ties on the grid removed and the mean of the pattern taken out
import share, numpy as np, warnings; warnings.filterwarnings('ignore')
base=share.pattern
def pat(name,n):
    if name!='D':
        S,s=base(name,n); return S-S.mean(),s
    g=(np.arange(n)+.5)/n; X,Y,Z=np.meshgrid(g+.0131,g+.0077,g+.0049,indexing='ij'); P=np.stack([X,Y,Z],-1); best=[np.full(X.shape,9.)]*2
    for k,o in enumerate((0.,.25)):
        for b in ((0,0,0),(0,.5,.5),(.5,0,.5),(.5,.5,0)):
            d=P-(np.array(b)+o); d-=np.round(d); best[k]=np.minimum(best[k],(d**2).sum(-1))
    S=np.where(best[1]>best[0],1.,-1.); return S-S.mean(),np.sqrt(3)/4
share.pattern=pat
src=open('ceiling.py').read().split("db=lambda")[0].replace('from share import *','from share import *\npattern=share_pat'); ns={'share_pat':pat}; exec(src,ns); run=ns['run']; run.__globals__['pattern']=pat
db=lambda r:10*np.log10((1+r)/(1-r)) if r<1 else np.inf
for name,x in (('D',1.),('D',2.),('cube',2.)):
    n=16 if name=='D' else 15
    e0,c0,a0=run(name,x,n,(0,0,.3),0); c,al=abs(c0).max(),abs(a0).max(); v=e0[3]/.3
    print(name,x,'balanced: hand',round(c,4),'dB',round(db(c),2),'| flow',round(al,4),'dB',round(db(al),2),'| E/k',round(v,4),'| (2+c)/3',round((2+c)/3,4),flush=True)
    m=run(name,x,n,(0,0,0),.004)[0][3]
    for kk in (m,10*m,60*m):
        e,cc,aa=run(name,x,n,(0,0,kk),.004); r=v*kk/e[3]
        print('   weight',round(m,5),'k/weight',round(kk/m),'own ratio',round(r,5),'dB',round(db(r),1),'| true hand dB',round(db(abs(cc).max()),2),'| true flow dB',round(db(abs(aa).max()),2),flush=True)
