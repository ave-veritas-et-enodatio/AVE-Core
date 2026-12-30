"""The count for every width that was solved, in the grids' own frames: middle over largest leans 1.45, 1.5, 1.55 and widths within 8 percent (the exact holes scatter the same way). Writes out/counts_space.json / out/counts_plane.json"""
import sys, json, numpy as np
from newcount import growth
A3=0.0995; A2=0.4944      # levels of one sign for each c/R of beat, by volume (rho.py)
def middle(W,rho,**kw): return float(np.exp(np.mean([np.log(max(growth(W*f,rho*f**(kw.get('dim',3)-1),vmax=v,beats=(0,.1,.25,.5,.9,1.4),**kw)[0],1e-4)) for f in (.92,.96,1.,1.04,1.08) for v in (1.45,1.5,1.55)])))
which=sys.argv[1]; out={}
if which=='space':
    for nm,cl,ex,Ws in (('round',48,35.3,(24,28,34,42,50,60,70,85,100)),('mirrors',8,11.7,(14,17,20,24,30,36)),('lopsided',1,1.4,(8,10,12,14,17,20,24))):
        for W in Ws: rho=A3*W**2/cl*(1+ex/W); out['%s %g'%(nm,W)]=[middle(W,rho),rho]; print(nm,W,'%.4f'%out['%s %g'%(nm,W)][0],flush=True)
else:
    for nm,cl,ex,Ws in (('round',8,.22,(160,226,320,452)),('lopsided',1,.15,(20,28,40,56,80,113,160))):
        for W in Ws: rho=A2*W/cl*(1+ex); out['%s %g'%(nm,W)]=[middle(W,rho,dim=2,t0=1.25,t1=1.8,L=2.3),rho]; print(nm,W,'%.4f'%out['%s %g'%(nm,W)][0],flush=True)
json.dump(out,open('out/counts_%s.json'%which,'w'))
