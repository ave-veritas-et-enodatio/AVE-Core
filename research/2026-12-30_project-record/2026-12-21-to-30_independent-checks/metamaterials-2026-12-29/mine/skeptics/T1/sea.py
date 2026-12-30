# T1, own sums 3: the level of empty space and light's own strength, with and without a stack. Time even, plain cubes, units hbar c/s
import numpy as np
from math import pi,log10
n=24; q=(np.arange(n)+.5)*2*pi/n; K=np.stack(np.meshgrid(q,q,q,indexing='ij'),-1).reshape(-1,3)
s2=(np.sin(K)**2).sum(1); wil=(1-np.cos(K)).sum(1)
light=np.mean(2*0.5*np.sqrt((4*np.sin(K/2)**2).sum(1)))
print("light's noise a place (two waves, half a quantum each): +%.3f"%light)
plain=-2*np.mean(np.sqrt(s2+wil**2)); print("one electron on plain rows (weight trimmed to nought), filled levels: %.3f ; light+electron %.3f"%(plain,light+plain))
def stack(N,W0):
    t=0
    for a in range(0,len(K),2000):
        W=W0+wil[a:a+2000]; A=W[:,None,None]*np.eye(N)-np.eye(N,k=1); X=A@A.transpose(0,2,1)+s2[a:a+2000,None,None]*np.eye(N)
        t+=np.sqrt(np.linalg.eigvalsh(X)).sum()
    return -2*t/len(K)
for W0 in (.5,-.5):
    r={N:stack(N,W0) for N in (1,2,8,16,24)}; per=(r[24]-r[16])/8; e61=r[24]+37*per
    print("dial M=%.1f: a stage more %.3f, 61 stages %.1f = %.0f times the plain electron, %.0f times light's noise and of the other sign; sum with light %.1f, %.0f times the plain sum"%(1-W0,per,e61,e61/plain,abs(e61)/light,e61+light,(e61+light)/(light+plain)))
print("digits: light alone 108.2 ; times 61: +%.1f"%log10(61))
# how far the heavy waves of the stages screen light (stiffness of the filled levels against an even electric push), 4 directions with the depth as a ring
e2=4*pi/137.036; m=16; q=(np.arange(m)+.5)*2*pi/m
k=np.stack(np.meshgrid(q,q,q,q,indexing='ij'),-1).reshape(-1,4)
for M in (.5,1.5):
    n0=1-M+(1-np.cos(k[:,:3])).sum(1)-np.cos(k[:,3]); ns=np.sin(k); E2=n0**2+(ns**2).sum(1); E=np.sqrt(E2)
    # n-hat = d/E ; |dn-hat/dk1|^2 = (|dd|^2 - (d.dd)^2/E2)/E2 ; dd=(sin k1 ; cos k1)
    a=np.sin(k[:,0]);b=np.cos(k[:,0]); dd=a*a+b*b; dot=n0*a+ns[:,0]*b; g=(dd-dot**2/E2)/E2
    chi=e2*np.mean(g/(2*E)); print("dial %.1f: one stage adds %.2e to light's stiffness against electric pushes (1 = empty), 61 stages %.3f for one electron's charge; all charged kinds (sum of charge squared 8) %.2f"%(M,chi,61*chi,8*61*chi))
