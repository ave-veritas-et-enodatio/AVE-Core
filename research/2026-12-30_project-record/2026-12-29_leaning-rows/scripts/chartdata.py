"""Rows for the page's chart: shells solved out to 10,000 parts, and the count for wider holes on straight rows, all in the grids' own frame (soft absorber)."""
import sys, json, numpy as np
from newcount import growth
from rows2d import ring, near
A3=0.0995; which=sys.argv[1]; out=[]
if which=='shells':
    for W in (200,400,1000,3000,10000):
        g=[]
        for f in (1.,) if W>3000 else (.95,1.,1.05):
            for vm in (1.45,1.5,1.55):
                V,L,ga,r,Vt=ring(W*f,0,L=1.7,vmax=vm,t0=1.05,t1=1.4,dim=3); zs=[z for x in (0,.2,.45,.8) for z in near(V,L,ga,(0.05+1j*x)/(W*f),k=8,Vt=Vt,tol=1e-8)]; g.append(max(z.real for z in zs)*W*f)
        out.append((W,float(np.exp(np.log(g).mean())))); print('shells',W,'%.3f (%.3f %.3f)'%(out[-1][1],min(g),max(g)),flush=True)
else:
    cl,ex=(48,35.3) if which=='round' else (1,1.4)
    for W in ((150,250,500,1000,3000,10000) if which=='round' else (34,50,70,100,150,250,500,1000,3000,10000)):
        rho=lambda w: A3*w*w/cl*(1+ex/w); fs=(.92,.96,1.,1.04,1.08) if W<=250 else (.95,1.,1.05) if W<=1000 else (1.,); vs=(1.45,1.5,1.55) if W<=1000 else (1.5,)
        g=[growth(W*f,rho(W*f),vmax=v,beats=(0,.1,.25,.5,.9) if W<=250 else (0,.05,.15))[0] for f in fs for v in vs]; out.append((W,float(np.exp(np.log(np.maximum(g,1e-5)).mean())))); print(which,W,'%.4f (%.4f %.4f)'%(out[-1][1],min(g),max(g)),flush=True)
json.dump(out,open('out/chart_%s.json'%which,'w'))
