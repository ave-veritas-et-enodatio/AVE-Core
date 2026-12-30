"""Step 2, the leakage curve of the weak barrier: every slow decay is one test voltage on the same device. 2026-12-30.
x: energy the decay has to spend, per whole charge, in MV. y: charge times leaks per second, for ONE pair of loads, with the winding's turns and the
decay's own shape taken out (both from clean_decays.py). Curve: the bias (muon's life) and the W's weight, nothing fitted (circuit_law.leak_rate_full).
Second panel: how far each measured leak lies off the curve, in per cent. Energy: in = the drop, out = the pieces' motion and weights, nothing stored."""
import sys, json, io, contextlib
from math import *
sys.path[:0]=['/mnt/project-files/ee-map/template','/mnt/project-files/ee-map/step2']
import circuit_law as cl
import clean_decays as cd
e=1.602176634e-19; me=.51099895
curve=lambda MV: e*cl.leak_rate_full(MV,cl.BIAS)
by={r['no']:r for r in cd.rows}
off=lambda r:(100*(r['m']/r['p']-1),100*r['m']/r['p']*hypot(r['em']/r['m'],r['ep']/r['p']))      # measured leak over the circuit's
rows=[]
def put(slug,MV,pct,err,kind): rows.append(dict(slug=slug,mv=float('%.5g'%MV),amps=float('%.4g'%(curve(MV)*(1+pct/100))),pct=round(pct,2),err=round(err,2),kind=kind))
Q=dict(C10=1907.994,O14=2831.23,Mg22=4124.53,Ar34=5464.30+0,Ca38=6612.12,Al26m=4232.66,Cl34=5491.662,K38m=6044.240,Sc42=6426.28,V46=7052.45,Mn50=7634.451,Co54=8244.37,Ga62=9181.07,Rb74=10416.8)
p7=by[7]['p']
for k,(a,b,F,dF) in cd.Ft.items(): put(k,(Q[k]/1e3-me),100*(p7/F-1),100*p7/F*hypot(dF/F,by[7]['ep']/p7),'nucleus')
r=by[6]; put('neutron',1.2933325,100*(r['p']/r['m']-1),100*hypot(r['em']/r['m'],r['ep']/r['p']),'sharp')
put('pion to pion0',139.57039-134.9768,*off(by[8]),'sharp'); put('kaon to pion',493.677-134.9768,*off(by['9']),'miss')
put('muon',105.15,0,0,'sets'); put('tau to electron',1776.42,*off(by[1]),'sharp'); put('tau to muon',1671.27,*off(by[2]),'sharp')
put('top',172600.,*off(by[17]),'rough')
for no,mv in (('21a',1115.683-938.272),('21b',1197.449-939.565),('21c',1321.71-1115.683),('22a',1500.),('22b',1500.),('22c',4650.),('22d',4650.)): put(by[no]['name'],mv,*off(by[no]),'rough')
if __name__=='__main__':
    for r in rows: print('%-28s %10.5g MV  %10.3e A  off %+6.2f +- %5.2f %%  %s'%(r['slug'],r['mv'],r['amps'],r['pct'],r['err'],r['kind']))
    pts=[]
    for i in range(0,141):
        mv=10**(0+i*5.5/140); pts.append((round(mv,4),curve(mv)))
    s=lambda a,b:log(curve(b)/curve(a))/log(b/a); print('SLOPE: 1 to 10 MV %.4f ; 100 MV to 1 GV %.4f ; 1 to 10 GV %.3f ; 20 to 40 GV %.2f ; 60 to 100 GV %.1f ; 200 to 300 GV %.2f'%(s(1,10),s(100,1000),s(1000,10000),s(2e4,4e4),s(6e4,1e5),s(2e5,3e5)))
    lo,hi=min(r['amps'] for r in rows if r['kind']!='rough'),max(r['amps'] for r in rows); print('SPAN: %.1f decades of current over %.1f decades of voltage'%(log10(hi/lo),log10(172600/1.2933)))
    json.dump(dict(rows=rows,curve=[[a,float('%.5g'%b)] for a,b in pts]),open('/tmp/w/hipot.json','w'))
    ok=[abs(s(1,10)-5)<1e-3,abs(s(2e5,3e5)-3)<.35,all(abs(r['pct'])<1 for r in rows if r['kind'] in('nucleus','sharp','sets')),abs(rows[[r['slug'] for r in rows].index('kaon to pion')]['pct'])>1]
    print('checks: slope 5 at the low end %s, near 3 well above the corner %s, every sharp one inside 1 %% %s, the kaons outside %s'%tuple(ok)); print('%d of %d checks hold'%(sum(ok),len(ok)))
