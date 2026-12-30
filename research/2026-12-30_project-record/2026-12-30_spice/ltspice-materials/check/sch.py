"""Drawing side of the kit: writes LTspice symbols (.asy) and schematics (.asc), reads a drawing back into a netlist, draws it as a picture.
The netlist that is run is always read back from the drawing, never written by hand."""
import re, os, math
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*1),'')

# ------------------------------------------------------------------------------------------------ symbols
def asy(name,prefix,pins,art,value=None,desc='',wins=None,typ='CELL',spiceline=None):
    o=['Version 4','SymbolType '+typ]+list(art)
    for w in (wins or []): o.append('WINDOW %d %d %d %s %d'%w)
    if value is not None: o.append('SYMATTR Value '+value)
    o.append('SYMATTR Prefix '+prefix)
    if spiceline: o.append('SYMATTR SpiceLine '+spiceline)
    if desc: o.append('SYMATTR Description '+desc)
    for i,(x,y,n) in enumerate(pins,1): o+=['PIN %d %d NONE 8'%(x,y),'PINATTR PinName '+n,'PINATTR SpiceOrder %d'%i]
    open(KIT+name+'.asy','w').write('\n'.join(o)+'\n')
L=lambda *a:'LINE Normal %d %d %d %d'%a
R=lambda *a:'RECTANGLE Normal %d %d %d %d'%a
C=lambda *a:'CIRCLE Normal %d %d %d %d'%a

def symbols():
    W=[(0,0,-52,'Bottom',2),(3,0,0,'Center',2),(39,0,52,'Top',2)]
    four=[(-64,-32,'a1'),(-64,32,'b1'),(64,-32,'a2'),(64,32,'b2')]
    leads=[L(-64,-32,-48,-32),L(-64,32,-48,32),L(48,-32,64,-32),L(48,32,64,32)]
    box=[R(48,48,-48,-48)]
    for n,d in (('LINE1','one stretch of the particle\'s line'),('LINE5','5 stretches of the particle\'s line'),('LINE20','20 stretches of the particle\'s line')):
        asy('vac_'+n.lower(),'X',four,box+leads,n,d,W,'BLOCK')
    asy('vac_field20','X',four,box+leads,'FIELD20','20 stretches of the particle\'s line in a magnet\'s field',W,'BLOCK')
    asy('vac_atom','X',four,box+leads,'ATOM10','10 stretches of the electron\'s line round a nucleus',W,'BLOCK')
    for n in ('TONE','LAUNCH'): asy('vac_'+n.lower(),'X',four,box+leads+[L(-32,-16,32,-16),L(32,-16,20,-24),L(32,-16,20,-8)],n,'one-way source',W,'BLOCK')
    asy('vac_meter','X',four+[(0,64,'E')],box+leads+[L(0,48,0,64)],'METER','in-line energy meter',[(0,0,-52,'Bottom',2),(3,0,0,'Center',2)],'BLOCK')
    asy('vac_dummyr','X',[(-64,-32,'a'),(-64,32,'b')],box+leads[:2],'DUMMYR','dummy load, right end',W,'BLOCK')
    asy('vac_matchr','X',[(-64,-32,'a'),(-64,32,'b')],box+leads[:2],'MATCHR','matched load for one beat, right end',W,'BLOCK')
    asy('vac_dummyl','X',[(64,-32,'a'),(64,32,'b')],box+leads[2:],'DUMMYL','dummy load, left end',W,'BLOCK')
    asy('vac_matchl','X',[(64,-32,'a'),(64,32,'b')],box+leads[2:],'MATCHL','matched load for one beat, left end',W,'BLOCK')
    asy('vac_resolver','X',[(-64,-32,'p1'),(-64,32,'p2'),(64,-32,'s1'),(64,32,'s2')],box+leads+[C(-16,16,16,48),L(0,32,11,21)],'RESOLVER','two windings turned by an angle, ideal',[(0,0,-52,'Bottom',2),(3,0,-16,'Center',2),(39,0,52,'Top',2)],'BLOCK')
    asy('vac_wind','X',[(-32,-32,'p1'),(-32,32,'p2'),(32,-32,'s1'),(32,32,'s2')],[R(16,48,-16,-48),L(-32,-32,-16,-32),L(-32,32,-16,32),L(16,-32,32,-32),L(16,32,32,32),L(-4,-40,-4,40),L(4,-40,4,40)],'WIND','ideal winding pair, works from DC up',[(0,0,-52,'Bottom',2),(39,0,84,'Top',2)],'BLOCK')
    # small parts. Own copies, so nothing depends on which symbols an LTspice version ships
    zz=[L(0,0,0,16),L(0,16,10,21),L(10,21,-10,31),L(-10,31,10,41),L(10,41,-10,51),L(-10,51,10,61),L(10,61,0,64),L(0,64,0,80)]
    asy('vac_r','R',[(0,0,'1'),(0,80,'2')],zz,'R','resistor',[(0,16,24,'Left',2),(3,16,56,'Left',2)])
    asy('vac_c','C',[(0,0,'1'),(0,64,'2')],[L(0,0,0,28),L(-16,28,16,28),L(-16,36,16,36),L(0,36,0,64)],'C','capacitor',[(0,20,12,'Left',2),(3,20,52,'Left',2)])
    asy('vac_l','L',[(0,0,'1'),(0,80,'2')],[L(0,0,0,16)]+['ARC Normal -8 %d 8 %d 0 %d 0 %d'%(y,y+16,y+16,y) for y in (16,32,48)]+[L(0,64,0,80)],'L','coil without loss',[(0,16,24,'Left',2),(3,16,56,'Left',2)],spiceline='Rser=1u Rpar=1e15')
    rh=[L(0,0,16,0),L(16,0,21,-10),L(21,-10,31,10),L(31,10,41,-10),L(41,-10,51,10),L(51,10,61,-10),L(61,-10,64,0),L(64,0,80,0)]
    asy('vac_rh','R',[(0,0,'1'),(80,0,'2')],rh,'R','resistor, lying',[(0,40,-14,'Bottom',2),(3,40,14,'Top',2)])
    asy('vac_lh','L',[(0,0,'1'),(80,0,'2')],[L(0,0,16,0)]+['ARC Normal %d -8 %d 8 %d 0 %d 0'%(x,x+16,x,x+16) for x in (16,32,48)]+[L(64,0,80,0)],'L','coil without loss, lying',[(0,40,-14,'Bottom',2),(3,40,14,'Top',2)],spiceline='Rser=1u Rpar=1e15')
    src=[L(0,0,0,16),C(-32,16,32,80),L(0,80,0,96)]
    asy('vac_v','V',[(0,0,'+'),(0,96,'-')],src+[L(-6,32,6,32),L(0,26,0,38),L(-6,64,6,64)],'V','voltage source',[(0,40,32,'Left',2),(3,40,64,'Left',2)])
    asy('vac_i','I',[(0,0,'+'),(0,96,'-')],src+[L(0,30,0,66),L(0,66,-5,56),L(0,66,5,56)],'I','current source',[(0,40,32,'Left',2),(3,40,64,'Left',2)])
    asy('vac_b','B',[(0,0,'+'),(0,96,'-')],src+[L(-10,36,10,60),L(10,36,-10,60)],'V=0','worked-out source',[(0,40,32,'Left',2),(3,40,64,'Left',2)])
    asy('vac_t','T',[(-64,-16,'1+'),(-64,16,'1-'),(64,-16,'2+'),(64,16,'2-')],[R(48,24,-48,-24),L(-64,-16,-48,-16),L(-64,16,-48,16),L(48,-16,64,-16),L(48,16,64,16)],'Td=1 Z0=50','line without loss, distributed',[(0,0,-28,'Bottom',2),(3,0,72,'Top',2)])

# ------------------------------------------------------------------------------------------------ writing a sheet
class Sheet:
    def __init__(s,name,w=2400,h=1200): s.name=name; s.w,s.h=w,h; s.wires=[]; s.flags=[]; s.syms=[]; s.texts=[]
    def wire(s,*p):
        for (x1,y1),(x2,y2) in zip(p,p[1:]):
            assert x1==x2 or y1==y2,(p,); 
            if (x1,y1)!=(x2,y2): s.wires.append((x1,y1,x2,y2))
    def flag(s,x,y,n): s.flags.append((x,y,n))
    def sym(s,kind,x,y,inst,value=None,line=None): s.syms.append((kind,x,y,inst,value,line)); return (x,y)
    def note(s,x,y,t,size=2): s.texts.append((x,y,';',t,size))
    def cmd(s,x,y,t,size=2): s.texts.append((x,y,'!',t,size))
    def write(s):
        o=['Version 4','SHEET 1 %d %d'%(s.w,s.h)]
        o+=['WIRE %d %d %d %d'%w for w in s.wires]+['FLAG %d %d %s'%f for f in s.flags]
        for k,x,y,i,v,l in s.syms:
            o.append('SYMBOL vac_%s %d %d R0'%(k,x,y)); o.append('SYMATTR InstName '+i)
            if v is not None: o.append('SYMATTR Value '+v)
            if l is not None: o.append('SYMATTR SpiceLine '+l)
        for x,y,c,t,z in s.texts: o.append('TEXT %d %d Left %d %s%s'%(x,y,z,c,t.replace('\n','\\n')))
        open(KIT+s.name+'.asc','w').write('\n'.join(o)+'\n')

# ------------------------------------------------------------------------------------------------ reading a drawing back
def read_asy(n):
    pins=[];att={};wins={};art=[]
    for l in open(KIT+n+'.asy').read().splitlines():
        w=l.split()
        if w[0]=='PIN': pins.append([int(w[1]),int(w[2]),None,None])
        elif w[0]=='PINATTR': pins[-1][2 if w[1]=='PinName' else 3]=w[2]
        elif w[0]=='SYMATTR': att[w[1]]=l.split(None,2)[2]
        elif w[0]=='WINDOW': wins[int(w[1])]=(int(w[2]),int(w[3]),w[4],int(w[5]))
        elif w[0] in('LINE','RECTANGLE','CIRCLE','ARC'): art.append((w[0],[int(v) for v in w[2:]]))
    return dict(pins=sorted(((x,y,n,int(o)) for x,y,n,o in pins),key=lambda p:p[3]),att=att,wins=wins,art=art)
def read_asc(path):
    wires=[];flags=[];syms=[];texts=[]
    for l in open(path).read().splitlines():
        w=l.split()
        if not w: continue
        if w[0]=='WIRE': wires.append(tuple(int(v) for v in w[1:5]))
        elif w[0]=='FLAG': flags.append((int(w[1]),int(w[2]),w[3]))
        elif w[0]=='SYMBOL': syms.append(dict(kind=w[1],x=int(w[2]),y=int(w[3]),rot=w[4],att={}))
        elif w[0]=='SYMATTR': syms[-1]['att'][w[1]]=l.split(None,2)[2]
        elif w[0]=='TEXT': texts.append((int(w[1]),int(w[2]),w[3],int(w[4]),l.split(None,5)[5]))
    return wires,flags,syms,texts
def netlist(path):
    """the drawing as a netlist, by LTspice's rules: name, nodes in SpiceOrder, Value, SpiceLine"""
    wires,flags,syms,texts=read_asc(path); par={}
    def find(p):
        par.setdefault(p,p)
        while par[p]!=p: par[p]=par[par[p]]; p=par[p]
        return p
    ends=set()
    for x1,y1,x2,y2 in wires: par[find((x1,y1))]=find((x2,y2)); ends|={(x1,y1),(x2,y2)}
    A={}; pinpts={}
    for s in syms:
        assert s['rot']=='R0'
        a=A.setdefault(s['kind'],read_asy(s['kind'])); s['pts']=[(s['x']+x,s['y']+y) for x,y,_,_ in a['pins']]
        for p in s['pts']: pinpts[p]=pinpts.get(p,0)+1; find(p)
    for x,y,n in flags: find((x,y))
    allp=set(ends)|set(pinpts)|{(x,y) for x,y,_ in flags}
    for x1,y1,x2,y2 in wires:                                     # every joint has to be at a wire's end, never in the middle
        for (x,y) in allp:
            if (x,y) in((x1,y1),(x2,y2)): continue
            if min(x1,x2)<=x<=max(x1,x2) and min(y1,y2)<=y<=max(y1,y2): raise ValueError('%s: a joint in the middle of wire %s at %s'%(path,(x1,y1,x2,y2),(x,y)))
    name={}
    for x,y,n in flags:
        r=find((x,y))
        if r in name and name[r]!=n: raise ValueError('%s: two names on one net: %s %s'%(path,name[r],n))
        name[r]=n
    k=0; cnt={}
    for s in syms:
        for p in s['pts']: cnt[find(p)]=cnt.get(find(p),0)+1
    mayopen={find(p) for s in syms if s['kind'].startswith(('vac_vox4','vac_star37','vac_kelvin','vac_corner','vac_star127')) for p in s['pts']}; nc=0                       # a voxel's wall at the rim, an end that isn't there: nothing beyond it
    for r in cnt:
        if cnt[r]==1 and r not in name and r in mayopen: nc+=1; name[r]='NC_%02d'%nc
        if cnt[r]==1 and r not in name: raise ValueError('%s: a loose pin at %s'%(path,r))
        if r not in name: k+=1; name[r]='N%03d'%k
    out=['* '+os.path.basename(path)]; seen=set()
    for s in syms:
        a=A[s['kind']]['att']; at={**a,**s['att']}; i=at['InstName']
        if i.lower() in seen: raise ValueError('two parts called '+i)
        seen.add(i.lower())
        if i[0].upper()!=a['Prefix'][0]: i=a['Prefix'][0]+i
        out.append(' '.join([i]+[name[find(p)] for p in s['pts']]+[at[k] for k in('Value','SpiceLine') if at.get(k)]))
    for x,y,al,z,t in texts:
        if t[0]=='!': out+=t[1:].split('\\n')
    return '\n'.join(out)+'\n'

# ------------------------------------------------------------------------------------------------ a picture of a sheet
def picture(path,png=None,scale=0.011,svg=None,dpi=70):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.patches import Arc,Ellipse,Rectangle
    wires,flags,syms,texts=read_asc(path); xs=[];ys=[]
    for w in wires: xs+=[w[0],w[2]]; ys+=[w[1],w[3]]
    for s in syms: xs+=[s['x']-90,s['x']+90]; ys+=[s['y']-90,s['y']+110]
    for t in texts:
        n=max(len(q) for q in t[4].split('\\n')); xs+=[t[0],t[0]+n*13*(t[3]/2)]; ys+=[t[1]-20,t[1]+26*len(t[4].split('\\n'))*(t[3]/2)]
    x0,x1,y0,y1=min(xs)-30,max(xs)+30,min(ys)-30,max(ys)+30
    fig,ax=plt.subplots(figsize=((x1-x0)*scale,(y1-y0)*scale)); ax.set_position([0,0,1,1]); ax.axis('off'); ax.set_xlim(x0,x1); ax.set_ylim(y1,y0)
    pt=scale*72; F=lambda z:20*pt*(z/2)*0.92
    ink='#1f2937'; blue='#1d4ed8'
    for a in wires: ax.plot([a[0],a[2]],[a[1],a[3]],color=ink,lw=1)
    ends={}
    for a in wires:
        for p in((a[0],a[1]),(a[2],a[3])): ends[p]=ends.get(p,0)+1
    for p,n in ends.items():
        if n>=3: ax.plot(*p,'s',color=ink,ms=3)
    for x,y,n in flags:
        if n=='0': ax.plot([x-14,x+14,x,x-14],[y,y,y+14,y],color=ink,lw=1)
        else: ax.text(x,y-3,n,color='#b45309',fontsize=F(2),ha='center',va='bottom',family='DejaVu Sans')
    va={'Bottom':('center','bottom'),'Top':('center','top'),'Center':('center','center'),'Left':('left','center'),'Right':('right','center')}
    for s in syms:
        a=read_asy(s['kind']); X,Y=s['x'],s['y']
        for k,v in a['art']:
            if k=='LINE': ax.plot([X+v[0],X+v[2]],[Y+v[1],Y+v[3]],color=blue,lw=1.1)
            elif k=='RECTANGLE': ax.add_patch(Rectangle((X+min(v[0],v[2]),Y+min(v[1],v[3])),abs(v[2]-v[0]),abs(v[3]-v[1]),fill=True,fc='#eff6ff',ec=blue,lw=1.1,zorder=0.5))
            elif k=='CIRCLE': ax.add_patch(Ellipse((X+(v[0]+v[2])/2,Y+(v[1]+v[3])/2),abs(v[2]-v[0]),abs(v[3]-v[1]),fill=False,ec=blue,lw=1.1))
            elif k=='ARC':
                cx,cy=(v[0]+v[2])/2,(v[1]+v[3])/2; up=v[4]!=v[6]
                ax.add_patch(Arc((X+cx,Y+cy),abs(v[2]-v[0]),abs(v[3]-v[1]),theta1=180 if up else 270,theta2=360 if up else 90,ec=blue,lw=1.1))
        for w,key in((0,'InstName'),(3,'Value'),(39,'SpiceLine')):
            t=s['att'].get(key,a['att'].get(key) if key!='InstName' else None)
            if w in a['wins'] and t:
                x,y,al,z=a['wins'][w]; ha,vv=va[al]; ax.text(X+x,Y+y,t,color=blue if w==3 else ink,fontsize=F(z)*0.85,ha=ha,va=vv,family='DejaVu Sans')
    for x,y,al,z,t in texts:
        ax.text(x,y-10*(z/2),t[1:].replace('\\n','\n').replace('$','\\$'),color='#111827' if t[0]=='!' else '#4b5563',fontsize=F(z),ha='left',va='top',family='DejaVu Sans Mono' if t[0]=='!' else 'DejaVu Sans',linespacing=1.25)
    if png: fig.savefig(png,dpi=dpi)
    if svg: fig.savefig(svg)
    plt.close(fig)
