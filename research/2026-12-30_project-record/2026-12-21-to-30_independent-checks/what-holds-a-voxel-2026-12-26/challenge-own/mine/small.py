import numpy as np
from math import pi
# --- tower of levels in a cube with vanishing walls, smooth cut minus the smooth (Weyl) parts
def fin(e,a=1.):
    n=np.arange(1,int(40/(e*pi))+2);r=np.sqrt((n[:,None]**2+n[None]**2)[:,:,None]+(n**2)[None,None,:]) if len(n)<330 else None
    s=.5*(pi*r*np.exp(-e*pi*r)).sum()
    return s,s-(1/8*4*pi*pi/2*6/(e*pi)**4-3/8*2*pi*pi/2*2/(e*pi)**3+3/8*2*pi/2/(e*pi)**2)
for e in(.2,.1,.05):print('cut 1/%g: half sum %.4f finite part %.5f'%(e,*fin(e)))
print('lowest level alone, half: %.3f, whole %.3f'%(pi*3**.5/2,pi*3**.5))
def cut(w,Lam):
    n=np.arange(1,int(40*Lam*w/pi)+3)[:300];r=np.sqrt((n[:,None]**2+n[None]**2)[:,:,None]+(n**2)[None,None,:])*pi/w;return .5*(r*np.exp(-r/Lam)).sum()
for L in(4,8):print('one cutoff',L,[(w,round(float(cut(w,L)),3)) for w in(1,.8,.6,.4,.3,.2)])
# --- speed across a stack of thin cells: E^2=(sin t/h)^2+(R(1-cos t)/h)^2
t=np.linspace(1e-5,pi-1e-5,400001)
def vm(R):
    E=np.sqrt(np.sin(t)**2+(R*(1-np.cos(t)))**2);v=(np.sin(t)*np.cos(t)+R*R*(1-np.cos(t))*np.sin(t))/E;return v.max(),t[v.argmax()]
for R in(.812,1,1.05,1.1,1.1547,1.2,1.3,1.4,.7/.3,7):print('R %.4f top group speed %.4f c at phase %.2f a cell'%(R,*vm(R)))
lo,hi=1.,1.4
for _ in range(50):
    m=(lo+hi)/2
    if vm(m)[0]>1+1e-7:hi=m
    else:lo=m
print('over light from R = %.4f, that is thickness %.3f s at tie .70, %.3f at .50, %.3f at .30'%(hi,.703/hi,.5/hi,.3/hi))
# Kelvin's foam mean gap:
# --- rows
m=dict(e=.000511,mu=.10566,tau=1.777,u=.0022,d=.0047,s=.0934,c=1.27,b=4.18,t=172.7)
for dB in(9.5,11,14):
    q={k:1+int(np.ceil(20*np.log10(174/v)/dB-1e-9)) for k,v in m.items()};S=sum(q[k]*(3 if k in'udscbt' else 1) for k in q)
    out=[]
    for mn in(.05e-9,.0086e-9,.001e-9):out.append(1+int(np.ceil(20*np.log10(174/mn)/dB)))
    print(dB,'dB: charged',S,'with one each',S+3,'neutrino of .05/.0086/.001 eV:',out,' three at .05: all',S+3*out[0],' normal order .05,.0086,.001:',S+sum(out))
print('hold 16..39: shares',162/16,121/39,'with neutrinos',243/16,175/39)
# --- energies
b=1.054571817e-34*299792458/3.5e-29;s=3.5e-29;print('beat',b)
for C in(80,156,177,193):print(C,'beats: %.2e J/m3, over measured level %.1e, over 8000 J/m3 %.1e'%(C*b/s**3,C*b/s**3/5.3e-10,C*b/s**3/8e3))
for C in(32.5+30*5.2,32.5+35*5.2,32.5+37*5.2,68.8+24*5.2,90.2+15*5.2):print('push with own waves, C=%.1f: %.2e Pa'%(C,C*b/3/s**3))
print('bound 24 r 6/pi:',[round(24*r*6/pi,1) for r in(.3,.5,.812)],'row',round(672*.812*6/pi,0))
