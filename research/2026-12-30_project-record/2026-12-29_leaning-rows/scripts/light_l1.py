"""Light has no perfectly round wave: its lowest turning number is 1. Is there a gain without end at slow beats for it too? Shells, both edges, open outside."""
from loopcut import loop,beta2
from rows2d import ring,near,lean
import numpy as np
for W in (2000,20000):
    for l in (1,2,3): print('light, W=%6d l=%d: gain at beat 1 .3 .1 .03 .01 .003:'%(W,l),' '.join('%.4f'%beta2(loop(W,l,z,dim=1,outer='open')) for z in (1.,.3,.1,.03,.01,.003)),flush=True)
for vm,co in ((1.3,.35),(2.0,.2),(3.0,.09)): print('   largest lean %g core %g, l=1:'%(vm,co),' '.join('%.4f'%beta2(loop(40000,1,z,dim=1,vmax=vm,core=co,outer='open',at=0.5*(co+1/vm**2))) for z in (.1,.01,.003)))
print('simplest waves, l=1:'); 
for vm,co in ((1.5,.3),(1.3,.35),(2.0,.2),(3.0,.09)): print('   largest lean %g core %g, l=1:'%(vm,co),' '.join('%.4f'%beta2(loop(40000,1,z,dim=3,vmax=vm,core=co,outer='open',at=0.5*(co+1/vm**2))) for z in (.1,.01,.003)))
