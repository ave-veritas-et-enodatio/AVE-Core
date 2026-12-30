"""LTspice refuses a ring made of voltage sources alone, or of voltage sources and coils without any ohms ("... are paralleled making an over-defined circuit matrix").
This lays every drawing flat (all blocks opened) and looks for such rings. ngspice doesn't check, so only this script would tell."""
import re,sys,glob,os
def flat(text):
    """list of (name, kind, node1, node2) of all two-ended voltage-like parts and coils, blocks opened"""
    subs={}; cur=None; top=[]
    lines=[]
    for l in text.splitlines():
        l=l.split(';')[0].rstrip()
        if not l or l[0]=='*': continue
        if l[0]=='+' and lines: lines[-1]+=' '+l[1:]
        else: lines.append(l)
    for l in lines:
        w=l.split(); k=w[0].lower()
        if k=='.subckt':
            pins=[]; 
            for x in w[2:]:
                if x.lower().startswith('param') or '=' in x: break
                pins.append(x.lower())
            cur=w[1].lower(); subs[cur]=(pins,[])
        elif k=='.ends': cur=None
        elif l[0]!='.': (subs[cur][1] if cur else top).append(l)
    out=[]
    def go(body,pre,m,depth=0):
        nd=lambda n:(n if n=='0' or n.lower()=='jstore' else m.get(n.lower(),pre+n.lower()))
        for l in body:
            w=l.split(); c=w[0][0].upper()
            if c=='X':
                args=[]; 
                for x in w[1:]:
                    if x.lower().startswith('params') or '=' in x: break
                    args.append(x)
                pins,b=subs[args[-1].lower()]; assert len(pins)==len(args)-1,(l,pins); go(b,pre+w[0].lower()+'.',dict(zip(pins,[nd(a) for a in args[:-1]])),depth+1)
            elif c in 'VEH' or (c=='B' and re.search(r'\bV\s*=',l)): out.append((pre+w[0],'V',nd(w[1]),nd(w[2])))
            elif c=='L': out.append((pre+w[0],'LR' if re.search(r'Rser=[1-9]',l) else 'L',nd(w[1]),nd(w[2])))
    go(top,'',{}); return out
def rings(parts,kinds):
    par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    bad=[]
    for n,k,a,b in parts:
        if k in kinds:
            if f(a)==f(b): bad.append(n)
            else: par[f(a)]=f(b)
    return bad
def look(kit):
    import sch; sch.KIT=kit
    n=0
    for f in sorted(glob.glob(kit+'*.asc')):
        t=sch.netlist(f); base=t
        inc=re.findall(r'(?im)^\s*\.include\s+(\S+)',base); t='\n'.join(open(kit+i).read() for i in inc)+'\n'+re.sub(r'(?im)^\s*\.include.*$','',base); 
        for i in re.findall(r'(?im)^\s*\.include\s+(\S+)',t): t=t.replace('.include '+i,open(kit+i).read(),1)
        p=flat(t); a=rings(p,('V','L')); b=rings(p,('V',)); n+=len(a); print('%-45s parts %6d | rings of sources and coils without ohms: %d %s | of sources alone: %d %s'%(os.path.basename(f),len(p),len(a),a[:2],len(b),b[:2]))
    return n
if __name__=='__main__':
    sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from sch import KIT
    sys.exit(look(sys.argv[1] if len(sys.argv)>1 else KIT)>0)
