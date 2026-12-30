"""Runs an LTspice netlist in ngspice: the few words that differ are translated, nothing else is touched."""
import re, subprocess, os, numpy as np, time
from concurrent.futures import ThreadPoolExecutor
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),''); TMP=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tmp','')
os.makedirs(TMP,exist_ok=True)
def translate(net,particle=None,sets=None):
    """LTspice text to ngspice text"""
    out=[]; notes=[]
    for l in net.splitlines():
        m=re.match(r'\s*\.include\s+(\S+)',l,re.I)
        if m:
            f=m.group(1)
            if f.startswith('particle-') and particle: f='particle-%s.txt'%particle
            out.append(open(KIT+f).read())
        elif re.match(r'\s*\.(meas|step|options\s+plotwinsize)',l,re.I): notes.append(l)
        else: out.append(l)
    t='\n'.join(out)
    t=re.sub(r'(?im)^\.options meascplxfmt=\S+\s*$','',t)          # only says how LTspice prints a number
    t=re.sub(r'\s+Rser=\S+ Rpar=1e15','',t)                          # a millionth of an ohm and 1e15 ohms: only LTspice needs them said
    t=re.sub(r'(?im)^(\.options.*?)\s(plotwinsize|numdgt)=\S+',r'\1',t)
    t=re.sub(r'(?i)\.ac list (\S+)\s*$',r'.ac lin 1 \1 \1',t,flags=re.M)
    t=re.sub(r'(?im)^\.tran\s+0\s+(\{[^}]*\}|\S+)\s+(\{[^}]*\}|\S+)\s+(\{[^}]*\}|\S+)',r'.tran \3 \1 \2 \3',t)   # ngspice wants a print step
    t=re.sub(r'(?im)^\.backanno.*$','',t)
    for k,v in (sets or {}).items():
        t,n=re.subn(r'(?im)^(\.param\s+%s\s*=)\s*\S.*$'%re.escape(k),lambda m:m.group(1)+str(v),t)
        assert n>=1,'no setting called '+k
    return t,notes
def run(net,name,outs,particle=None,sets=None,tmax=110):
    t,_=translate(net,particle,sets); f=TMP+name
    ctl=['.control','set wr_singlescale','option numdgt=14','run','wrdata %s.out %s'%(name,' '.join(outs)),'quit','.endc','.end']
    open(f+'.cir','w').write(t+'\n'+'\n'.join(ctl)+'\n')
    if os.path.exists(f+'.out'): os.remove(f+'.out')
    p=subprocess.run(['ngspice','-b',name+'.cir'],cwd=TMP,capture_output=True,text=True,timeout=tmax); o=p.stdout+p.stderr
    bad=[l for l in o.splitlines() if re.search(r'rror|nknown|too small|singular|not found',l)]
    if bad: print('   !',name,bad[:4])
    d=np.loadtxt(f+'.out'); return d[None,:] if d.ndim==1 else d
def par(fn,jobs,n=4):
    with ThreadPoolExecutor(n) as ex: return list(ex.map(lambda j:fn(*j),jobs))
