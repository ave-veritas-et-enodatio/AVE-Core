from chain import *
print('--- ripple with walls and seams at their own places, half a cell apart')
for k in (1,4,20,60,100,120):
    q=2*np.pi*k/N; i=np.arange(N); a=1e-2
    r=[]
    for ph in (0,.7,1.4):
        lnL=a*np.cos(q*(i+.25)+ph); lnC=-a*np.cos(q*(i-.25)+ph); r.append((hum(lnL,lnC)-E0)/N/np.mean(np.concatenate([lnL**2,lnC**2])))
    f=np.sin(q/4)**2/np.cos(q/4)*np.log(1/np.tan(q/8))/np.pi
    print('q',round(q,3),'cost a cell / <s^2>',np.round(r,6),' closed form',round(f,6))
