exec(open('/home/user/audit61/sk/V1/bcc3.py').read().split('Z=zeros(a,b);')[0])
Z=zeros(a,b)
for m,g in ((3.7,.1),(3.6,.2)):
    w=[(names.get(canon(k),'other'),int(np.sign(np.linalg.det(jac(k,a,b)))),round(m+r(k,A,B,g),2)) for k in Z.values() if abs(m+r(k,A,B,g))<1]
    print('time reversal broken m=%.1f g=%.1f'%(m,g),w,'whole number of the bulk %.3f'%chern(m,g,44,40))
