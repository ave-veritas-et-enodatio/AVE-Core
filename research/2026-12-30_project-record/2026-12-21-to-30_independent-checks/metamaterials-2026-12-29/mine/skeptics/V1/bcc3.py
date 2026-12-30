exec(open('/home/user/audit61/sk/V1/bcc2.py').read().split('# 1. slab')[0])
src=open('/home/user/audit61/sk/V1/bcc2.py').read(); exec(src[src.index('def chern'):src.index('for m,g in ((3.5,0.),(3.5,.3),(-9.,0.),(1.')])
a,b=4.,-1.   # pace 1 at centre and corners
print('pace at centre, P, P\':',[np.round(np.linalg.svd(jac(k,a,b))[1],4).tolist() for k in (np.zeros(3),P,-P)])
Z=zeros(a,b); 
for m,g in ((3.5,0.),(3.5,.3),(3.75,.0),(-9.,0.),(1.,0.),(2.,0.),(6.,0.)):
    s=sum(int(np.sign(np.linalg.det(jac(k,a,b)))) for k in Z.values() if abs(m+r(k,A,B,g))<1)
    print('m=%.2f g=%.1f: whole number of the bulk %.3f (36), %.3f (48); count by meeting points %d'%(m,g,chern(m,g,36,36),chern(m,g,48,40),s))
n=24; F=np.array(list(it.product(range(n),repeat=3)))/n; K=F@B1
for m,g in ((3.5,0.),(3.5,.3),(3.25,0.),(-9.,0.)):
    e=np.concatenate([slabmany(k,m,g,12) for k in np.array_split(K,60)]); low=np.where(e<.1)[0]
    print('slab 12 stages m=%.2f g=%.1f: %d zone points of %d with level under .1:'%(m,g,len(low),len(e)),[(names.get(canon(K[i]),np.round(F[i],2).tolist()),'%.1e'%e[i]) for i in low],'next lowest %.3f'%np.sort(e)[len(low)])
# size of the window of m for one hand, centre+two corners only, against b/a
for bb in (-.2,-.6,-1.,-1.4,-1.8,.6):
    Z=zeros(a,bb); ok=[]
    for m in np.arange(-12,8,.01):
        w=[k for k in Z.values() if abs(m+r(k,A,B,0))<1]
        if len(w)==3 and {names.get(canon(k)) for k in w}=={'Gamma','P',"P'"}: ok.append((m,sum(int(np.sign(np.linalg.det(jac(k,a,bb)))) for k in w)))
    print('b/a=%.2f: centre+two corners alone for m from %.2f to %.2f, net hands %s'%(bb/a,ok[0][0],ok[-1][0],{h for _,h in ok}) if ok else 'b/a=%.2f none'%(bb/a))
