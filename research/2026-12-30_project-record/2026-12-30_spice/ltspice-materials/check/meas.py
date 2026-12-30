"""The .meas lines of the sheets, worked out by LTspice's rules from the waves that ngspice calculated. ngspice itself skips them.
WHEN x=val: the first place where x passes val (RISE=n, FALL=n: the n-th place where it does so upwards, downwards), on a straight line between two points.
FIND x AT t: x at t, on a straight line between two points.   INTEG x: the sum under the curve.   PARAM: a formula of the others.
Only a stand-in: nobody has seen what LTspice itself prints.
Runs alone:  python3 meas.py            all sheets as drawn        python3 meas.py M1 smooth     one sheet with another material (or particle)"""
import sys,re,numpy as np; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); import engine as E
FN=dict(im=np.imag,re=np.real,mag=np.abs,abs=np.abs,conj=np.conj,sqrt=np.sqrt,cos=np.cos,sin=np.sin,exp=np.exp)
def lines(net): return [l.split(';')[0].strip() for l in net.replace('\\n','\n').split('\n') if re.match(r'\s*\.meas',l,re.I)]
def signals(ls): 
    o=[]
    for l in ls:
        for s in re.findall(r'\b[VI]\([^()]*\)',re.sub(r'^\s*\.meas\s+\S+\s+\S+','',l)):
            if s.lower() not in o: o.append(s.lower())
    return o
def names(ls,sig):
    o=set(); made=[l.split()[2].lower() for l in ls]
    for l in ls:
        b=re.sub(r'(?i)^\s*\.meas\s+\S+\s+\S+','',l); b=re.sub(r'\b[VIvi]\([^()]*\)','',b); b=re.sub(r'\b(RISE|FALL|CROSS)=\d+','',b)
        for w in re.findall(r'[A-Za-z_]\w*',re.sub(r'\b\d+\.?\d*(?:e[-+]?\d+|[umkgtnpf])?\b','',b)):
            if w.lower() not in('when','find','at','integ','param','max','min') and w.lower() not in FN and w.lower() not in made: o.add(w.lower())
    return sorted(o)
def measure(net,name,particle=None,sets=None,run=None,edit=None,extra=()):
    """dict of all .meas lines of one drawing. edit: a function that changes the text of a .meas line first"""
    ls=lines(net); ls=[edit(l) for l in ls] if edit else ls; sig=signals(ls); ac=ls[0].split()[1].lower()=='ac'; pn=names(ls,sig)
    probes='\n'.join('Vprobe_%s probe_%s 0 %s{%s}'%(p,p,'0 AC ' if ac else '',p) for p in pn)
    n=re.sub(r'(?im)^\s*\.end\s*$','',net)+'\n'+probes+'\n'
    d=(run or E.run)(n,name,sig+['v(probe_%s)'%p for p in pn],particle,sets); x=d[:,0]; env={}; w=2 if ac else 1
    get=lambda i:d[:,1+2*i]+1j*d[:,2+2*i] if ac else d[:,1+i]
    val={s:get(i) for i,s in enumerate(sig)}; par={p:float(np.real(get(len(sig)+i)[0])) for i,p in enumerate(pn)}; out={}
    def ev(t):
        """an LTspice formula as a Python one: signals, functions, numbers with a letter behind, names"""
        o=[]
        for m in re.finditer(r"(?P<sig>\b[VIvi]\([^()]*\))|(?P<num>\d+\.?\d*(?:[eE][-+]?\d+)?[a-zA-Z]*)|(?P<fn>[A-Za-z]\w*)(?=\()|(?P<nm>[A-Za-z_]\w*)|(?P<ch>\*\*|.)",t):
            k,v=m.lastgroup,m.group(0)
            if k=='sig': o.append('S_(%r)'%v.lower())
            elif k=='num':
                a=re.match(r'([\d.]+(?:[eE][-+]?\d+)?)([a-zA-Z]*)',v); o.append('%s*%g'%(a.group(1),dict(u=1e-6,m=1e-3,k=1e3,n=1e-9,p=1e-12,f=1e-15)[a.group(2).lower()]) if a.group(2) else a.group(1))
            elif k=='fn': o.append('F_(%r)'%v.lower())
            elif k=='nm': o.append('P_(%r)'%v.lower())
            else: o.append({'{':'(','}':')'}.get(v,v))
        return eval(''.join(o),{'S_':val.__getitem__,'F_':FN.__getitem__,'P_':lambda k:out[k] if k in out else par[k],'__builtins__':{}})
    for l in ls:
        _,kind,nm,rest=l.split(None,3); nm=nm.lower(); u=rest.split(None,1); k=u[0].upper()
        try:
            if k=='PARAM': out[nm]=ev(u[1])
            elif k=='INTEG': y=np.real(ev(u[1])); out[nm]=float(np.trapezoid(y*np.ones_like(x),x))
            elif k=='FIND': e,at=re.split(r'\s+AT\s*=?\s*',u[1],flags=re.I); y=ev(e); t=float(np.real(ev(at))); y=y*np.ones_like(x); out[nm]=float(np.real(np.interp(t,x,np.real(y)))) if len(x)>1 else float(np.real(y[0]))
            elif k=='WHEN':
                m=re.match(r'(.*?)=\s*([-\d.eE]+)\s*(?:(RISE|FALL|CROSS)=(\d+))?\s*$',u[1],re.I); y=np.real(ev(m.group(1)))-float(m.group(2)); way=(m.group(3) or 'CROSS').upper(); nth=int(m.group(4) or 1)
                up=(y[:-1]<0)&(y[1:]>=0); dn=(y[:-1]>0)&(y[1:]<=0); i=np.where({'RISE':up,'FALL':dn,'CROSS':up|dn}[way])[0]
                if len(i)<nth: out[nm]=None
                else: j=i[nth-1]; out[nm]=float(x[j]-y[j]*(x[j+1]-x[j])/(y[j+1]-y[j]))
            else: out[nm]='?'+k
        except TypeError: out[nm]=None                                    # a formula of something that was not found
    return out
if __name__=='__main__':
    import glob,os,sch; from sch import netlist
    try: from mengine import run as RUN                                    # the materials' kit
    except ImportError: RUN=E.run
    sch.KIT=E.KIT; pick=sys.argv[1] if len(sys.argv)>1 else ''; other=sys.argv[2] if len(sys.argv)>2 else None   # python3 meas.py M1 smooth     python3 meas.py 1- proton
    for f in sorted(glob.glob(E.KIT+pick+'*.asc')):
        n=netlist(f); b=os.path.basename(f)[:-4]
        if lines(n): print(b,'|','  '.join('%s %s'%(k,'not found' if v is None else '%.7g'%v) for k,v in measure(n,'meas_'+b.split('-')[0],other,None,RUN).items()))
