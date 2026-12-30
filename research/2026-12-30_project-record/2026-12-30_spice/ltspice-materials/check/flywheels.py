"""Kelvin's net of 1889 (after Whittaker) with Larmor's variant: balls, each tied to its four nearest neighbors by stiff bars, flywheels inside the balls. Marks by matrices, and the file material-flywheels.txt.
Speed of a ball = amperes through a coil (its mass). Force and torque = volts. Pull of a bar and torque of a flywheel = volts of a node, so a stiff bar = a node where the currents must add up to nought.
A ball turns with the mean of its four bars: turn = 3/8 sum of n x (difference of speed). The four n add up to nought, so its own speed drops out: only its four neighbors turn it."""
import numpy as np, sys, re
from scipy.linalg import null_space, eigh
n4=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
VC=16/(3*3**.5)                       # room of one cell (two balls) in bars cubed: 3.0792
LB,CF=VC/2,1/(2*VC)                   # coil of a ball over a cube's seam, capacitor of a flywheel over a cube's wall. Coil x capacitor = (half the time light needs for a bar)^2
cross=lambda a:np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
def pieces(k):                        # k in radians a bar. Speeds (A, B), 6 complex numbers
    ph=np.exp(1j*n4@k); bars=np.array([np.r_[-a,a*p] for a,p in zip(n4,ph)]); w=3/8*(n4.T@ph); turnA=np.hstack([np.zeros((3,3)),cross(w)]); turnB=np.hstack([-cross(w.conj()),np.zeros((3,3))]); return bars,np.vstack([turnA,turnB])
def beats(k,bar=None):
    """beat^2 in units of 1/(coil x capacitor), and the ways of moving. bar None: perfectly stiff"""
    B,T=pieces(k); K=T.conj().T@T
    if bar is None: N=null_space(B); v,V=eigh(N.conj().T@K@N); return v,N@V
    v,V=eigh(K+bar*B.conj().T@B); return v,V
def pace(k,bar=None): v,V=beats(np.asarray(k,float),bar); return 2*np.sqrt(np.abs(v))/np.linalg.norm(k),V          # over light's pace
def sides(d,cells,p):
    """pace of the wave whose twist lies along p, and of the other one"""
    u=np.array(d,float); u/=np.linalg.norm(u); k=2*np.pi/cells*u; f,V=pace(k); T=pieces(k)[1]; a=np.array(p,float); a/=np.linalg.norm(a); b=np.cross(u,a); s=[(T[:3]+T[3:])@V[:,i] for i in(0,1)]; g=[[abs(x@y)/np.linalg.norm(y) for y in s] for x in(a,b)]; return f,g
def text():
    """the cell as a SPICE block, written from the same geometry. Every current and voltage is a plain sum with numbers known before the run, so it is linear and loses nothing"""
    nm=lambda x:('%.9g'%x); o=[]; xyz='xyz'; q='cs'; loops=[(b,i,p) for b in 'ab' for i in range(3) for p in(0,1)]; G={}                          # G[node][loop] = numbers, as text with a sign
    def put(node,loop,c): G.setdefault(node,{}).setdefault(loop,[]).append(c)
    def times(node,ball,i,re,im,sg):                                                                                                   # node += sg (re + j im) x speed, written for the cosine and the sine part
        a,b=('+','-') if sg>0 else ('-','+'); put(node+'c',(ball,i,0),a+re); put(node+'s',(ball,i,1),a+re)
        if im: put(node+'c',(ball,i,1),b+im); put(node+'s',(ball,i,0),a+im)
    for a in range(4):                                                                                                                 # bars: difference of speed along the bar
        for i in range(3): sg=np.sign(n4[a,i]); times('r%d'%(a+1),'b',i,'{co%d}'%(a+1),'{si%d}'%(a+1),sg); times('r%d'%(a+1),'a',i,'{nn3}',None,-sg)
    def conj(node,ball,i,re,im,sg):                                                                                                    # the same with re - j im
        a,b=('+','-') if sg>0 else ('-','+'); put(node+'c',(ball,i,0),a+re); put(node+'s',(ball,i,1),a+re); put(node+'c',(ball,i,1),a+im); put(node+'s',(ball,i,0),b+im)
    for j in range(3):                                                                                                                 # turn of a = w x (speed of b), turn of b = -(w backwards) x (speed of a)
        k,l=(j+1)%3,(j+2)%3; W=lambda i:('{w%sr}'%xyz[i],'{w%si}'%xyz[i]); times('ta'+xyz[j],'b',l,*W(k),1); times('ta'+xyz[j],'b',k,*W(l),-1); conj('tb'+xyz[j],'a',l,*W(k),-1); conj('tb'+xyz[j],'a',k,*W(l),1)
    o+=['.subckt KELVIN side1 side2 push shove params: bar=1e6','* one ball of each kind (a and b), four bars (r1 to r4), three flywheels in each ball (ta.. and tb..), all twice (c and s) because the wave turns from ball to ball.',
        '* V..: speed of a ball in amperes. L..: its mass. r.., t..: pull of a bar and torque of a flywheel in volts. side1, side2, push: hold an even twist against all flywheels. shove: pushes all balls along the way.',
        '.param un={sqrt(nx**2+ny**2+nz**2)} up={sqrt(px**2+py**2+pz**2)}','.param ux={nx/un} uy={ny/un} uz={nz/un} ax={px/up} ay={py/up} az={pz/up}','.param bx={uy*az-uz*ay} by={uz*ax-ux*az} bz={ux*ay-uy*ax}','.param nn3={1/sqrt(3)} kb={TwoPi/cells/sqrt(3)}',
        '* how far the wave turns along each of the four bars','.param f1={kb*(ux+uy+uz)} f2={kb*(ux-uy-uz)} f3={kb*(uy-ux-uz)} f4={kb*(uz-ux-uy)}']
    o+=['.param co%d={nn3*cos(f%d)} si%d={nn3*sin(f%d)}'%(a,a,a,a) for a in(1,2,3,4)]+['* what turns a ball: 3/8 of the sum over its four neighbors. Its own speed drops out, because the four bars point evenly all round']
    for i,c in enumerate(xyz):
        for r,t in(('r','co'),('i','si')): o.append('.param w%s%s={0.375*(%s)}'%(c,r,''.join(('+' if n4[a,i]>0 else '-')+'%s%d'%(t,a+1) for a in range(4)).lstrip('+')))
    H={'side1':'a','side2':'b','push':'u'}; tw=['t%s%sc'%(b,c) for b in 'ab' for c in xyz]
    for pin,h in H.items(): o+=['V%s %s h%s 0'%(pin,pin,pin),'B%s h%s 0 V=%s*(%s)'%(pin,pin,nm(CF),'+'.join('{%s%s}*V(%s)'%(h,x[2],x) for x in tw))]
    for l in loops:
        b,i,p=l; t='%s%s%s'%(b,xyz[i],q[p]); back=''.join(c+'*V(%s)'%n for n,g in G.items() if l in g for c in g[l]).lstrip('+')+('-0.5*{u%s}*V(shove)'%xyz[i] if p==0 else '')
        o+=['V%s 0 %s1 0'%(t,t),'L%s %s1 %s2 {%s*Lseam} Rser=1u Rpar=1e15'%(t,t,t,nm(LB)),'B%s %s2 0 V=%s'%(t,t,back)]
    o.append('Bshove shove 0 I=0.5*(%s)'%'+'.join('{u%s}*I(V%s%sc)'%(xyz[i],b,xyz[i]) for b in 'ab' for i in range(3)))
    for node,g in G.items():
        cur=''.join(c+'*I(V%s%s%s)'%(l[0],xyz[l[1]],q[l[2]]) for l,cs in g.items() for c in cs).lstrip('+')
        if node in tw: cur+=''.join('+%s*{%s%s}*I(V%s)'%(nm(CF),h,node[2],pin) for pin,h in H.items())
        o+=['B%s 0 %s I=%s'%(node,node,cur),'X%s %s FLYWHEEL'%(node,node) if node[0]=='t' else 'C%s %s 0 {%s*Cwall/bar}'%(node,node,nm(CF)),'R%s %s 0 {Zpart*1e8}'%(node,node)]
    o=[re.sub(r'(\{[^}]*\})(?=\*[VI]\()',r'(\1)',x) if x[0]=='B' else x for x in o]                          # a number in braces can be negative: brackets round it, so that no program stumbles over *-
    return '\n'.join(o+['.ends KELVIN'])
FILE="""* material-flywheels.txt   Kelvin's net of 1889, with the flywheels inside the balls (Larmor's variant). For sheets M1, M7 and M7b only.
* Every ball sits in the middle of its four nearest neighbors and is tied to them by stiff bars. A ball turns with the mean of its four bars, and flywheels in it push back when it turns.
* "width" is the length of a bar here. Mass of a ball = coil, flywheel = gyrator with a coil behind it, stiff bar = a node where the speeds have to add up to nought.
* THE SCALE IS FREE: only mass over stiffness (light's pace) and the ohms at one part are put in. How heavy a ball is, or how far it turns for a given field, light doesn't tell.
.param spin=1                ; how fast the flywheels run: ohms of the gyrator over Zpart. Drops out of everything but how far the gimbals swing
.param Cfly={%s*Cwall}       ; what a flywheel looks like from outside: a capacitor
.param rgyr={spin*Zpart} Lgim={Cfly*rgyr*rgyr}      ; the gyrator, and the mass of the gimbal behind it

* ---- gyrator given in mhos: stores nothing, loses nothing, not the same both ways
.subckt GYR p1 p2 s1 s2 params: g=1m
G1 p1 p2 s1 s2 {g}
G2 s2 s1 p1 p2 {g}
.ends GYR

* ---- a pair of flywheels that spin opposite ways, for small turns. t: torque in volts, turning speed in amperes
.subckt FLYWHEEL t
X1 t 0 g 0 GYR params: g={1/rgyr}
L1 g 0 {Lgim} Rser=1u Rpar=1e15
.ends FLYWHEEL

* ---- the same for any turn. Its axes swing towards the axis it is turned about, and what it can push goes down with the cosine. V(angle) = how far they have swung, radians.
*      turns: how many times further than the ball a gimbal has to go for one radian. Free, light doesn't tell it
.subckt FLYTIP t angle params: turns=30
BT t x V={rgyr}*cos(V(angle))*I(VG)
VT x 0 0
BG g1 0 V={rgyr}*cos(V(angle))*I(VT)
VG g1 g2 0
L1 g2 0 {Lgim} Rser=1u Rpar=1e15
.param per={1/(turns*Cfly)}
BA 0 angle I={per}*I(VG)
CA angle 0 1
RA angle 0 1e12
.ends FLYTIP

""" % ('%.9g'%CF)
def write(path): open(path,'w').write(FILE+text()+"""

* ---- for sheet M1
.subckt CELL side1 side2 push
X1 side1 side2 push 0 KELVIN
.ends CELL
""")
if __name__=='__main__':
    print('coil of a ball %.5f of a seam, capacitor of a flywheel %.5f of a wall'%(LB,CF))
    rng=np.random.default_rng(1); q=1e-3; D=rng.normal(size=(300,3)); D/=np.linalg.norm(D,axis=1)[:,None]; P=np.array([pace(q*d)[0] for d in D]); print('long waves: paces %.8f to %.8f'%(P.min(),P.max()))
    for d in((1,0,0),(1,1,0),(1,1,1)): u=np.array(d)/np.linalg.norm(d); print(d,[(c,np.round(pace(2*np.pi/c*u)[0],6)) for c in(200,20,5,2.685)])
    u=np.array([1,1,0])/2**.5; S=np.linspace(2.6,2.8,401); f=[pace(2*np.pi/c*u)[0][0] for c in S]; print('softest along a face diagonal: %.4f bars, pace %.1e'%(S[np.argmin(f)],min(f)))
    for b in(50,1e6): print('bars %g times as stiff: paces at 20 bars along x'%b,np.round(pace(2*np.pi/20*np.array([1,0,0]),b)[0],4))
    if len(sys.argv)>1: write(sys.argv[1])
