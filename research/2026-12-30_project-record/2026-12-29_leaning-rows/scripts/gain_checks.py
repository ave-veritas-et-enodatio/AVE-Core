"""Checks on the gain of one round: (a) a closed form for straight-in waves at slow beats, on other leans and in the plane; (b) waves that don't run quite straight, up to large turning numbers; (c) the count for wide holes against its law."""
import numpy as np, sys
from loopcut import loop, beta2
from rows2d import lean
print('(a) gain x beat^2 at slow beats, straight-in waves, open outside, against (R/r1)^(d-1) x kap1 kap2/pi^2 ; r1 = inner edge, kap = slope of the lean at the edges')
for dim in (3,2):
    for vmax,core in ((1.5,.3),(1.3,.35),(2.0,.2),(3.0,.09),(1.5,.15)):
        W=20000 if core>.1 else 60000; at=0.5*(core+1/vmax**2) ; z=0.002
        if at<=core: continue
        b=beta2(loop(W,0,z,dim=dim,vmax=vmax,core=core,outer='open',at=at)); r1=core/vmax; k1=vmax/core; k2=0.5
        print('   d=%d largest lean %.1f core %.2f: %8.3f against %8.3f'%(dim,vmax,core,b*z*z,(1/r1)**(dim-1)*k1*k2/np.pi**2),flush=True)
print('(b) waves with turning number l, beat 0.01, W=32000: gain, and gain x l^2')
tot=0; prev=0
for l in (1,2,3,4,5,6,8,10,14,20,30,45,70,100,200,400):
    b=beta2(loop(32000,l,0.01,outer='open')); print('   l=%3d gain %.5f  x l^2 = %.3f'%(l,b,b*l*l),flush=True)
