"""Adds the parts of version 3 to vacuum.lib: light on two lines (sheet 14), weight on one wire (15). Writes color.lib for sheets 16 and 16b. Can be run again."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from sch import KIT
P=KIT+'vacuum.lib'; s=open(P).read().split('* ==== parts of version 3 ====')[0].rstrip()+'\n\n* ==== parts of version 3 ====\n'
# ---------------------------------------------------------------------------------------------- 14
def pair(name,earth):
    o=['.subckt %s w1 b1 w2 b2 params: damp=0 leak=0%s'%(name,' stray=1' if earth else ''),
       'CW w1 0 {Ts/Zw}','CB b1 0 {Ts/Zb}','LM w1 b1 {Lmid} Rser=1u Rpar=1e15']
    if earth: o.append('LE b1 0 {Lmid/stray} Rser=1u Rpar=1e15')
    o+=['LW w1 xw {Ts*Zw} Rser=1u Rpar=1e15','RW xw w2 {Zw*(damp+1e-12)}','LB b1 xb {Ts*Zb} Rser=1u Rpar=1e15','RB xb b2 {Zb*(damp+1e-12)}','GW w1 0 w1 0 {leak/Zw}','GB b1 0 b1 0 {leak/Zb}','.ends '+name]
    return '\n'.join(o)
def row(name,part,n,extra='',ends=False,damps=None):
    o=['.subckt %s w0 b0%s%s'%(name,'' if ends else ' w%d b%d'%(n,n),' params: stray=1' if extra else '')]
    for i in range(n):
        o.append('X%02d w%d b%d w%d b%d %s'%(i+1,i,i,i+1,i+1,part)+(' params:' if extra or damps else '')+(' damp=%.6g leak=%.6g'%(damps[i],(damps[i]+(damps[i-1] if i else 0))/2) if damps else '')+(' stray={stray}' if extra else ''))
    if ends: o+=['RWE w%d 0 {Zw}'%n,'RBE b%d 0 {Zb}'%n]
    return '\n'.join(o+['.ends '+name])
D=[.15*((i+.5)/40)**2 for i in range(40)]
s+='''
* ------------------------------------------------------------------------------------------------ light on two lines
* TWIN       two ordinary lossless lines side by side, w and b, with ONE coil from hot wire to hot wire at every stretch. Nothing goes to
*            ground but the lines' own capacitors. Moving alike (common mode) they put no volts on the coil and run free: that is light.
*            Moving against each other (differential mode) they work the coil: that is the Z, with a rest beat.
*            Known physics (Glashow 1961, Weinberg 1967) in circuit words. Settings: Zw, Zb (ohms of the two lines), Lmid (the coil of one
*            stretch), Ts (time over one stretch). Volts on w are the volts one unit of its charge feels, and the same on b.
* EARTHED    the counter-case: the same with a second coil from b to ground, "stray" times as strong. Then no mode is free.
* ..LOAD     dummy loads: forty stretches whose loss grows as the square.   damp = series ohms over Z, leak = shunt mhos times Z, for each stretch
'''
s+='\n'.join([pair('TWIN1',0),row('TWIN20','TWIN1',20),row('TWINLOAD','TWIN1',40,ends=True,damps=D),
              '.subckt TWIN40 w1 b1 w2 b2\nX1 w1 b1 m n TWIN20\nX2 m n w2 b2 TWIN20\n.ends TWIN40',
              pair('EARTHED1',1),row('EARTHED20','EARTHED1',20,'s'),'.subckt EARTHED40 w1 b1 w2 b2 params: stray=1\nX1 w1 b1 m n EARTHED20 params: stray={stray}\nX2 m n w2 b2 EARTHED20 params: stray={stray}\n.ends EARTHED40',row('EARTHLOAD','EARTHED1',40,'s',ends=True,damps=D)])+'\n'
s+='''
* ------------------------------------------------------------------------------------------------ weight on one wire
* HORN1   one stretch of ONE lossless line whose volts are stepped up a little by an ideal winding at every stretch, and whose amperes are
*         stepped down as much: 0.26 % a femtometer for the electron. An exponential horn does the same to sound, and like a horn the line has a
*         lowest beat: the rest beat. Same trace as LINE1, with half the parts. What it has no place for is charge.
*         Exact on lumps: (2 pi dx/c)^2 (f^2 - f0^2) = 2 - 2 cos(phase over one stretch)
.subckt HORN1 a1 a2
.param tie={TwoPi*f0*dx/Cl}
.param root={tie/2+sqrt(tie*tie/4+1)}
C1 a1 0 {dx/(Zown*Cl)*SLOW/root}
L1 a1 x1 {dx*Zown/Cl*SLOW/root} Rser=1u Rpar=1e15
E1 y1 0 x1 0 {root*root}
VS y1 a2 0
F1 x1 0 VS {root*root}
.ends HORN1
.subckt HORN5 a1 a6
X1 a1 a2 HORN1
X2 a2 a3 HORN1
X3 a3 a4 HORN1
X4 a4 a5 HORN1
X5 a5 a6 HORN1
.ends HORN5
* GYRZ   gyrator given in ohms, for putting in series with two lines: V(p1,p2) = r I2, V(s1,s2) = -r I1. Stores nothing, loses nothing,
*        and is not the same both ways. GYR is the same thing given in mhos, for putting across two lines. A flywheel is such a part.
.subckt GYRZ p1 p2 s1 s2 params: r=1
VA p1 x 0
H1 x p2 VB {r}
VB s1 y 0
H2 s2 y VA {r}
.ends GYRZ
'''
open(P,'w').write(s); print(len(s.splitlines()),'lines')
# ---------------------------------------------------------------------------------------------- 16
# a file of its own: color.lib needs no particle file
import numpy as np
P=KIT+'color.lib'; s='''* color.lib   parts for LTspice: voxels that ask a price for color's flux (sheets 16 and 16b), and corners with slip parts that need no price (16c and 16d). Needs nothing else.
* Units of these parts: 1 V = 1 MeV for one unit of color's flux, 1 C = one unit of flux, 1 J = 1 MeV. A step (one voxel) is 0.2 fm on the sheets.
* VOX4M   one flat voxel with four walls (w e n s = the middle of each wall, m = the voxel's middle, where an end can sit). Each half wall is an
*         ordinary capacitor (2 Cw) in series with a source that reads the charge on the voxel's walls and pushes back with a constant voltage,
*         whatever the amount: price x direction / 2. Energy in the voxel = price x sqrt(X^2 + Y^2), X = mean of the charge through w and e, Y = through s and n.
*         Written as a current source across its own small resistor (drag), which is the same thing with half the unknowns.
*         A source that depends on the charge alone gives back all it took: no loss. Settings: price (volts a step), soft (how little flux still
*         counts as none), Cw (farads a wall), drag (ohms in each half wall, only there to help the program: burns under a thousandth, or 0.8 % with full = 0),
*         alone = 1: every wall asks for itself (the counter-case).
* VOX4    the same without a pin in the middle
* VOX6P   a voxel with six walls whose flux is a phasor (two parts, a and b): the three colors are 1 at 0, 120 and 240 degrees.
*         Price x sqrt(|P|^2 + 2 full |Pxa Pyb - Pxb Pya|). full = 1: two colors that cross in one voxel are both charged in full.
*         full = 0: the plain root, which gives a rebate.
* STAR37  37 of them, three ends (r, g, b) three steps from the middle, and the middle itself (z), where a neutral wire could go. One unit into r is r1 = 1, r2 = 0;
*         into g it is -1/2 and 0.866; into b -1/2 and -0.866
* Known: a price at small fields gives a string ('t Hooft, hep-th/0207179). Where the price comes from isn't told here. CORNER and SLIP at the end of this file get along without one.
.subckt VOX4M w e n s m
C1 w c1 {2*Cw}
R1 w c1 1e12
RS1 c1 m {drag}
B1 c1 m I=-(V(ux)+{alone}*{price}*{Cw}*V(w,c1)/sqrt(4*{Cw}*{Cw}*V(w,c1)*V(w,c1)+{soft}*{soft}))/{drag}
C2 c2 e {2*Cw}
R2 c2 e 1e12
RS2 m c2 {drag}
B2 m c2 I=-(V(ux)+{alone}*{price}*{Cw}*V(c2,e)/sqrt(4*{Cw}*{Cw}*V(c2,e)*V(c2,e)+{soft}*{soft}))/{drag}
C3 s c3 {2*Cw}
R3 s c3 1e12
RS3 c3 m {drag}
B3 c3 m I=-(V(uy)+{alone}*{price}*{Cw}*V(s,c3)/sqrt(4*{Cw}*{Cw}*V(s,c3)*V(s,c3)+{soft}*{soft}))/{drag}
C4 c4 n {2*Cw}
R4 c4 n 1e12
RS4 m c4 {drag}
B4 m c4 I=-(V(uy)+{alone}*{price}*{Cw}*V(c4,n)/sqrt(4*{Cw}*{Cw}*V(c4,n)*V(c4,n)+{soft}*{soft}))/{drag}
BX 0 x I={Cw}*(V(w,c1)+V(c2,e))
RX x 0 1
BY 0 y I={Cw}*(V(s,c3)+V(c4,n))
RY y 0 1
BR 0 r I=sqrt(V(x)*V(x)+V(y)*V(y)+{soft}*{soft})
RR r 0 1
BUX 0 ux I=(1-{alone})*{price}*0.5*V(x)/V(r)
RUX ux 0 1
BUY 0 uy I=(1-{alone})*{price}*0.5*V(y)/V(r)
RUY uy 0 1
.ends VOX4M
.subckt VOX4 w e n s
X1 w e n s m VOX4M
.ends VOX4
'''
def vox6p():
    T=[(np.cos(np.pi*k/3),np.sin(np.pi*k/3)) for k in range(6)]; f=lambda x:'%.12g'%(0 if abs(x)<1e-12 else x)
    o=['.subckt VOX6P '+' '.join('p%d%s'%(k+1,c) for k in range(6) for c in 'ab')+' ma mb']
    node=lambda n,e:['B%s 0 %s I=%s'%(n.upper(),n,e),'R%s %s 0 1'%(n.upper(),n)]
    for c in 'ab':
        for k,(x,y) in enumerate(T,1): u='+'.join(t for t in ('%s*V(ux%s)'%(f(x),c) if abs(x)>1e-9 else '','%s*V(uy%s)'%(f(y),c) if abs(y)>1e-9 else '') if t).replace('+-','-'); o+=['C%d%s c%d%s p%d%s {2*Cw}'%(k,c,k,c,k,c),'R%d%s c%d%s p%d%s 1e12'%(k,c,k,c,k,c),'RS%d%s m%s c%d%s {drag}'%(k,c,c,k,c),'B%d%s m%s c%d%s I=-0.5*(%s)/{drag}'%(k,c,c,k,c,u)]
        for d,a in (('x',0),('y',1)): o+=node(d+c,'{Cw}*(%s)'%'+'.join('%s*V(c%d%s,p%d%s)'%(f(t[a]),k,c,k,c) for k,t in enumerate(T,1) if abs(t[a])>1e-9).replace('+-','-'))
    o+=node('d','V(xa)*V(yb)-V(xb)*V(ya)')+node('sg','{full}*V(d)/sqrt(V(d)*V(d)+{soft}*{soft}*{soft}*{soft})')+node('r','sqrt(V(xa)*V(xa)+V(xb)*V(xb)+V(ya)*V(ya)+V(yb)*V(yb)+2*{full}*sqrt(V(d)*V(d)+{soft}*{soft}*{soft}*{soft})+{soft}*{soft})')
    o+=node('uxa','{price}*(V(xa)+V(sg)*V(yb))/V(r)')+node('uyb','{price}*(V(yb)+V(sg)*V(xa))/V(r)')+node('uxb','{price}*(V(xb)-V(sg)*V(ya))/V(r)')+node('uya','{price}*(V(ya)-V(sg)*V(xb))/V(r)')+['.ends VOX6P']
    return '\n'.join(o)
def star37(R=3,n=3):
    P_={};D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]                                                   # places (i,j), x = i+j/2, y = j sqrt3/2: neighbors at 0, 60, ... 300 degrees
    V=[(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if abs(i+j)<=R]; E={(n,0):'r',(-n,n):'g',(0,-n):'b'}
    o=['.subckt STAR37 r1 r2 g1 g2 b1 b2 z1 z2']
    for k,(i,j) in enumerate(V,1):
        pins=[]
        for a,(di,dj) in enumerate(D):
            q=(i+di,j+dj); nm=(P_.setdefault(frozenset([(i,j),q]),'w%d'%(len(P_)+1)) if q in V else 'o%d_%d'%(k,a+1)); pins+=[nm+'a',nm+'b']
        e=E.get((i,j)); m=[e+'1',e+'2'] if e else ['z1','z2'] if (i,j)==(0,0) else ['m%da'%k,'m%db'%k]; o.append('X%d %s VOX6P'%(k,' '.join(pins+m)))
    return '\n'.join(o+['.ends STAR37']),len(V)
t,nv=star37(); s+=vox6p()+'\n'+t+'\n'
# ---------------------------------------------------------------------------------------------- 16c, 16d
def hand6():
    """carries an end through six walls in turn, out and back: 1.25 A for 0.8 s is one unit"""
    o=['.subckt HAND6 w1 w2 w3 w4 w5 w6 joules steps']
    for k in range(1,7):
        t=lambda a,s_: '%g 0 %g %g %g %g %g 0'%(a,a+.001,s_*1.25,a+.8,s_*1.25,a+.801)
        o+=['I%d 0 m%d PWL(%s%s %s)'%(k,k,'' if k==1 else '0 0 ',t(k-1,1),t(13-k,-1)),'V%d m%d w%d 0'%(k,k,k)]
    return '\n'.join(o+['BJ 0 joules I='+'+'.join('V(w%d)*I(V%d)'%(k,k) for k in range(1,7)),'CJ joules 0 1','RJ joules 0 1e12','BS 0 steps I='+'+'.join('I(V%d)'%k for k in range(1,7)),'CS steps 0 1','RS steps 0 1e12','.ends HAND6'])
def star127(R=6,n=4):
    """six walls a voxel. Walls point along (1,0), (-1,1), (0,-1), the three ways the arms r, g, b go: then the ring round every corner that points up runs with its three walls and round every other one against them"""
    V={(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if abs(i+j)<=R}; w={}
    for i,j in sorted(V):
        for a,b in((1,0),(-1,1),(0,-1)):
            if (i+a,j+b) in V: w[((i,j),(i+a,j+b))]='w%d'%(len(w)+1)
    o=['.subckt STAR127 r1 r2 g1 g2 b1 b2 s1 s2 params: arm=3']+['.param on%d={max(0,min(1,arm-%d))}'%(k,k-1) for k in range(1,n+1)]; k=0
    for i in range(-R-1,R+1):
        for j in range(-R-1,R+1):
            for way,q in((1,[(i,j),(i+1,j),(i,j+1)]),(-1,[(i+1,j),(i,j+1),(i+1,j+1)])):
                if all(v in V for v in q):
                    k+=1; m=[w[(x,y)] for x,y in (zip(q,q[1:]+q[:1]) if way==1 else ((q[1],q[0]) if 0 else (q[0],q[1]),(q[1],q[2]),(q[2],q[0])))]; o.append('X%d %s TRICORNER params: way=%d'%(k,' '.join('%sa %sb'%(x,x) for x in m),way))
    for e,(a,b),sg in(('r',(1,0),1),('g',(-1,1),1),('b',(0,-1),1),('s',(-1,0),-1)):
        W=[w[((a*(t-1),b*(t-1)),(a*t,b*t))] if sg==1 else w[((a*t,b*t),(a*(t-1),b*(t-1)))] for t in range(1,n+1)]
        for p,c in(('1','a'),('2','b')):
            o+=['V%s%s %s%s y%s%s 0'%(e,p,e,p,e,p),'B%s%s y%s%s 0 V=%s'%(e,p,e,p,'+'.join('%s{on%d}*V(%s%s)'%('' if sg==1 else '-1*',t,x,c) for t,x in enumerate(W,1)))]+['F%s%s%d 0 %s%s V%s%s {%s*on%d}'%(e,p,t,x,c,e,p,sg,t) for t,x in enumerate(W,1)]
    return '\n'.join(o+['.ends STAR127']),k,len(w)
s+="""
* ------------------------------------------------------------------------------------------------ sheets 16c and 16d: strings that hold themselves together. No price here
* SLIP    the new part, two pins. Its volts go as the sine of the charge that has gone through it: V = top x sin(2 pi q). Half a unit through it costs
*         top/pi joules, a whole unit nothing. It stores and gives back, it burns nothing: a capacitor whose volts repeat. Start it from rest, because it only
*         knows the charge that went through since then. This is the mirror image of a Josephson junction (there the
*         amperes go as the sine, and the sum of the volts over time stands in the brackets). One such part exists: a thin cold superconducting
*         wire, whose volts repeat after each pair of electrons (Mooij and Nazarov, cond-mat/0511535; steps in the current seen in arXiv 2208.05811). No net of them does.
* CORNER  the place where four voxels of a flat sheet meet. Its four pins are the four WALLS that end there (n e s w), not the voxels: volts on a pin = volts
*         across that wall, charge on it = flux through that wall. Half of each wall's capacitor sits here, the other half in the next corner. The ring round
*         the corner goes through n and e forwards and through s and w backwards, by ideal windings, because two rings share every wall. In the ring sit one
*         slip part and a small resistor (drag) to help the program. What runs round a ring changes no voxel's sum, so an end stays where it is, however the
*         flux spreads. In the kit for materials the same ring has a coil. Here nothing travels, so it's left out.
*         Settings: Vc (volts of the slip part), Cw (farads of a wall), drag (ohms). Every corner adds its joules to Jwalls and Jslips (1 V = 1 MeV)
* HAND6   the hand on sheet 16c. Pushes one unit through six walls, one after the other, a second each, and then back. joules = what it has put in
.global Jwalls Jslips
.subckt SLIP p m params: top=1
V1 p x 0
F1 0 q V1 1
C1 q 0 1
R1 q 0 1e12
B1 x m V={top}*sin(6.283185307179586*V(q))
.ends SLIP
.subckt CORNER n e s w
CN n 0 {Cw/2}
CE e 0 {Cw/2}
CS s 0 {Cw/2}
CW w 0 {Cw/2}
RN n 0 1e12
RE e 0 1e12
RS s 0 1e12
RW w 0 1e12
E1 x1 0 0 n 1
E2 x2 x1 0 e 1
E3 x3 x2 s 0 1
E4 x4 x3 w 0 1
RD x4 x5 {drag}
XS x5 x6 SLIP params: top={Vc}
VR x6 0 0
FN 0 n VR 1
FE 0 e VR 1
FS s 0 VR 1
FW w 0 VR 1
FQ 0 q VR 1
CQ q 0 1
RQ q 0 1e12
BJW 0 Jwalls I=0.25*{Cw}*(V(n)*V(n)+V(e)*V(e)+V(s)*V(s)+V(w)*V(w))
BJS 0 Jslips I={Vc}*(1-cos(6.283185307179586*V(q)))/6.283185307179586
.ends CORNER
"""+hand6()+"""
* TRICORNER  the corner where three voxels of a sheet with SIX walls each meet, for color's three phases. Flux is a phasor here: every wall is two pins, a and b, and
*         the three colors are one unit at 0, 120 and 240 degrees. In the ring sit three slip parts in delta, one between each two colors: each counts how much more of the
*         one color than of the other has gone round, so one unit of one color counts +1 in one, -1 in the next and 0 in the third, and costs nothing when it's whole.
*         Written with current sources and one volt for each ampere in the ring, which is the same thing as CORNER with fewer unknowns. way = 1 or -1: ring with or against its walls
* STAR127 127 such voxels. Four places for an end, all "arm" steps from the middle (1 to 4): r, g and b a third of a turn apart, s opposite to r. A pin pair is a port between the
*         middle and that place: volts = volts along the arm's walls added up, amperes = flux sent out along the arm. No price, no rule for colors that cross, no neutral
.subckt TRICORNER p1a p1b p2a p2b p3a p3b params: way=1
"""+'\n'.join('C%d%s p%d%s 0 {Cw/2}\nR%d%s p%d%s 0 1e12\nG%d%s 0 p%d%s i%s 0 {way}'%(k,c,k,c,k,c,k,c,k,c,k,c,c) for k in(1,2,3) for c in 'ab')+"""
BSA sa 0 V={Vc}*(sin(6.283185307179586*V(x1))-sin(6.283185307179586*V(x3)))
BSB sb 0 V={Vc}*(1.1547005383792515*sin(6.283185307179586*V(x2))-0.5773502691896258*(sin(6.283185307179586*V(x1))+sin(6.283185307179586*V(x3))))
"""+'\n'.join('BI%s 0 i%s I=-({way}*(V(p1%s)+V(p2%s)+V(p3%s))+V(s%s))/{drag}\nRI%s i%s 0 1\nGQ%s 0 q%s i%s 0 1\nCQ%s q%s 0 1\nRQ%s q%s 0 1e12'%((c,)*14+(c,)) for c in 'ab')+"""
BX1 x1 0 V=V(qa)-0.5773502691896258*V(qb)
BX2 x2 0 V=1.1547005383792515*V(qb)
BX3 x3 0 V=-V(qa)-0.5773502691896258*V(qb)
BJW 0 Jwalls I=0.25*{Cw}*(V(p1a)*V(p1a)+V(p1b)*V(p1b)+V(p2a)*V(p2a)+V(p2b)*V(p2b)+V(p3a)*V(p3a)+V(p3b)*V(p3b))
BJS 0 Jslips I={Vc}*(3-cos(6.283185307179586*V(x1))-cos(6.283185307179586*V(x2))-cos(6.283185307179586*V(x3)))/6.283185307179586
.ends TRICORNER
"""+star127()[0]+'\n'
open(P,'w').write(s); print(nv,'voxels in the star,',len(s.splitlines()),'lines in all')
