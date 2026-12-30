# F4 by hand and by one integral: add up the steps that end at a spot, each as (time, place), weight 1 if no flash lies between, -2 if exactly one.
# By hand: with V = rho*pi*tau^4/24 flashes expected between, rho * integral of x*exp(-V)*(1-2V) goes to (12/pi) * x * delta'(tau^2), at ANY density.
# Known answer for a half without weight: (1/pi) * x * delta'(tau^2). So every step counts 1/12, and there's no number to set.
import numpy as np
def side(rho,T=1.0,n=4000):
    # source cos^2(pi t/2T) for 0<t<T, the same at every place; time component of the sum
    t=(np.arange(n)+0.5)/n*T; out=0
    for a in t:
        top=min(a*a,9/np.sqrt(rho*np.pi/24)); s=np.linspace(0,1,1500)*top; r=np.sqrt(np.clip(a*a-s,0,None))   # s = tau^2, only as far as exp(-V) reaches
        V=rho*np.pi*s*s/24; f=np.exp(-V)*(1-2*V)*2*np.pi*r                       # 4 pi r^2 dr = 2 pi r ds
        out+=a*np.cos(np.pi*a/2/T)**2*np.trapezoid(f,s)*T/n
    return rho/12*out
for rT in (239,955,3820,15279,1e6,1e8): print("density x reach^4 = %.0f: sum on the average %.4f (right wave: 0.5)"%(rT,side(rT)))
# scatter on one throw, single-step part: sqrt(rho * int (x0 w g/12)^2)
def scat(rho,T=1.0,n=2000):
    t=(np.arange(n)+0.5)/n*T; o=0
    for a in t:
        top=min(a*a,9/np.sqrt(rho*np.pi/24)); s=np.linspace(0,1,1500)*top; r=np.sqrt(np.clip(a*a-s,0,None)); V=rho*np.pi*s*s/24
        f=np.exp(-V)*(1+4*V)*2*np.pi*r; o+=(a*np.cos(np.pi*a/2/T)**2/12)**2*np.trapezoid(f,s)*T/n
    return np.sqrt(rho*o)
for rT in (239,3820,1e6,1e8): print("density x reach^4 = %.0f: scatter/signal %.3g = %.3f x reach/spacing (single steps only)"%(rT,scat(rT)/0.5,scat(rT)/0.5/rT**0.25))
