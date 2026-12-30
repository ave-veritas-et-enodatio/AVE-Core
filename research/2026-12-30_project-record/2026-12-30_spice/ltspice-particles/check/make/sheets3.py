"""Draws sheets 14 to 16 (version 3): light on two lines, weight on one wire, color's walls. Uses the same helpers as sheets.py"""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from sheets import *; import numpy as np
def two(name,title,desc):
    asy('vac_'+name.lower(),'X',[(-64,-32,'w1'),(-64,32,'b1'),(64,-32,'w2'),(64,32,'b2')],box+leads,title,desc,W,'BLOCK')
def two_end(name,title,desc):
    asy('vac_'+name.lower(),'X',[(-64,-32,'w'),(-64,32,'b')],box+leads[:2],title,desc,W,'BLOCK')
two('twin40','TWIN40','40 stretches of two lines with one coil between them'); two('earthed40','EARTHED40','the same with a second coil from line b to ground')
two_end('twinload','TWINLOAD','dummy load for both lines'); two_end('earthload','EARTHLOAD','dummy load for both lines, with the coil to ground')
def b14():
    s=Sheet('14-light-on-two-lines',2300,1700)
    head(s,'14. Light on two lines, with one coil between them',0,0,['.param weightW=80.3625 weightZ=91.1879 bias=174.1036   ; GeV, the three measured numbers of this sheet. One hertz here is one GeV',
     '.param Zw={2*Zown*(weightW/bias)**2} Zb={2*Zown*((weightZ/bias)**2-(weightW/bias)**2)}   ; ohms of line w and line b: 1751 and 503',
     '.param Ts={1/(8*TwoPi*weightZ)}                        ; time over one stretch, an eighth of the Z\'s width: 2.7e-19 m','.param Lmid={2*Zown/(TwoPi*TwoPi*bias*bias*Ts)}   ; the coil in the middle. Only the bias is in it',
     '.ac lin 1991 1 200','.options meascplxfmt=cartesian',
     '.meas ac goes_on_45 FIND re(V(fw)*conj(I(VW))+V(fb)*conj(I(VB))) AT=45\n.meas ac goes_on_114 FIND re(V(fw)*conj(I(VW))+V(fb)*conj(I(VB))) AT=114\n.meas ac same_volts_45 FIND mag(V(fw)/V(fb)) AT=45\n.meas ac earthed_5 FIND re(V(gw)*conj(I(VGW))+V(gb)*conj(I(VGB))) AT=5'],part='light',swap=False)
    for y,kind,load,t,p in((640,'twin40','twinload','one coil, from line w to line b, at every stretch',('s','f','','')),(940,'earthed40','earthload','the opposite, tried: a second coil from line b to ground, as strong as the other',('t','g','G','stray=1'))):
        q,f,g,line=p; line=line or None; s.note(420,y-110,t)
        s.sym('v',80,y+32,'V%s1'%g,'AC {2*sqrt(Zb)}'); gnd(s,80,y+128); s.wire((80,y+32),(176,y+32)); s.sym('rh',176,y+32,'R%sb'%g,'{Zb}'); s.wire((256,y+32),(320,y+32)); s.wire((320,y+32),(416,y+32)); s.flag(320,y+32,q+'b')
        gnd(s,176,y-32); s.sym('rh',176,y-32,'R%sw'%g,'{Zw}'); s.wire((256,y-32),(320,y-32)); s.wire((320,y-32),(416,y-32)); s.flag(320,y-32,q+'w')
        X=chain(s,480,y,[(kind,'X%s1'%g,line),(kind,'X%s2'%g,line)],224); xr=X+64
        for dy,n,o in((-32,'V%sW'%g,f+'w'),(32,'V%sB'%g,f+'b')): s.wire((xr,y+dy),(xr+96,y+dy)); s.wire((xr+96,y+dy),(xr+176,y+dy)); s.flag(xr+96,y+dy,o); s.sym('am',xr+176,y+dy,n); s.wire((xr+240,y+dy),(xr+320,y+dy))
        s.sym(load,xr+384,y,'X%s3'%g,None,line)
    # at rest: the same parts of one stretch, standing alone
    x=1500; y=640; s.note(x-40,y-110,'one stretch alone, all places alike (at rest)')
    s.sym('i',x,y,'I1','AC 1'); gnd(s,x,y+96); s.wire((x,y),(x+160,y)); s.flag(x,y,'ww'); s.sym('c',x+160,y+16,'C1','{Ts/Zw}'); s.wire((x+160,y),(x+160,y+16)); gnd(s,x+160,y+80); s.wire((x+160,y),(x+320,y)); s.sym('l',x+320,y,'L1','{Lmid}'); gnd(s,x+320,y+80)
    s.note(x+440,y+20,'line w alone with the coil: the W')
    y=860; s.sym('i',x,y,'I2','AC 1'); gnd(s,x,y+96); s.wire((x,y),(x+160,y)); s.flag(x,y,'zw'); s.sym('c',x+160,y+16,'C2','{Ts/Zw}'); s.wire((x+160,y),(x+160,y+16)); gnd(s,x+160,y+80); s.wire((x+160,y),(x+288,y)); s.sym('lh',x+288,y,'L2','{Lmid}'); s.wire((x+368,y),(x+480,y)); s.sym('c',x+480,y+16,'C3','{Ts/Zb}'); s.wire((x+480,y),(x+480,y+16)); gnd(s,x+480,y+80); s.wire((x+480,y),(x+640,y)); s.flag(x+560,y,'zb') if 0 else None; s.sym('r',x+640,y,'R2','1e12'); gnd(s,x+640,y+80); s.wire((x+640,y),(x+720,y)); s.flag(x+720,y,'zb'); s.note(x+760,y+20,'both lines with the coil: the Z, and light at nought')
    y=1080; s.sym('i',x,y,'I3','AC 1'); gnd(s,x,y+96); s.wire((x,y),(x+160,y)); s.flag(x,y,'ew'); s.sym('c',x+160,y+16,'C4','{Ts/Zw}'); s.wire((x+160,y),(x+160,y+16)); gnd(s,x+160,y+80); s.wire((x+160,y),(x+288,y)); s.sym('lh',x+288,y,'L3','{Lmid}'); s.wire((x+368,y),(x+480,y)); s.sym('c',x+480,y+16,'C5','{Ts/Zb}'); s.wire((x+480,y),(x+480,y+16)); gnd(s,x+480,y+80); s.wire((x+480,y),(x+640,y)); s.sym('l',x+640,y,'L4','{Lmid}'); gnd(s,x+640,y+80); s.wire((x+640,y),(x+720,y)); s.flag(x+720,y,'eb'); s.note(x+760,y+20,'and with a coil to ground as well: light at 36.9 GeV')
    notes(s,0,1260,[('Look at','1. re(V(fw)*conj(I(VW))+V(fb)*conj(I(VB))): the watts that go on, of 1 W sent into line b alone. 0.777 at every beat up to 91 GeV: that part of line b is light. Past 91 GeV the Z runs too and nearly all of it goes on.'),
     ('','2. V(fw) and V(fb) at 45 GeV: the same volts on both lines, 78 % of the watts on b and 22 % on w. That is what light is here: both lines moving alike, so the coil between them feels nothing.'),
     ('','3. V(ww): the W, 80.4 GeV. V(zw)-V(zb): the Z, 91.2 GeV. Same coil, set by the 174 GeV bias alone. The two weights differ because one line works the coil or two do.'),
     ('Who feels what','a particle hangs on both lines. Left half of an electron: half a unit on each. Right half: a whole unit on b. Neutrino: half a unit on w against half on b. Light has the same volts on both,'),
     ('','so both halves of the electron feel one whole charge, and the neutrino feels V(fw)-V(fb) = 0. It is connected across the two lines, like a load that only sees the difference.'),
     ('The opposite, tried','bottom row: give line b a coil to ground, too, and nothing passes below 37 GeV. Light would have a weight. Measured: under 1e-18 eV, so there is no such coil.'),
     ('Put in by hand','the W, the Z, the bias, that there is one coil only, and that the W has the same coil as the Z.   Comes out: light has no weight, its ohms (391), the shares, equal charge on both halves.'),
     ('Off by','the ohms are 3.8 % high (light has 376.7), and the Z\'s decays read 23.2 % for line w, not 22.3. Both misses are the load that all other particles put on the lines (every charged one for the ohms, mostly the top quark for the shares). Known sums, not in this circuit.'),
     ('Energy','1 W in. Below 91 GeV: 0.777 W goes on, 0.223 W comes back into the two resistors on the left. Nothing is lost and nothing stays.'),
     ('Holds for','lossless, small signal round the bias, distributed (lumps of an eighth of a width, 2.7e12 voxels of 1e-31 m). Known since 1967. Rung: consistency.')])
    s.write()
hornart=[R(48,24,-48,-24),L(-64,0,-48,0),L(48,0,64,0),L(-32,-4,32,-16),L(-32,4,32,16)]
for n,d in (('HORN1','one stretch of one line with a step-up'),('HORN5','five stretches of one line with a step-up')): asy('vac_'+n.lower(),'X',[(-64,0,'a1'),(64,0,'a2')],hornart,n,d,[(0,0,-28,'Bottom',2),(3,0,28,'Top',2)],'BLOCK')
def arc(x,y,s): P=[(-24,-20),(-14,-9),(0,-5),(14,-9),(24,-20)]; return [L(x+a,y+s*b,x+c,y+s*d) for (a,b),(c,d) in zip(P,P[1:])]
asy('vac_gyr','X',[(0,-64,'p1'),(-64,-16,'p2'),(0,64,'s1'),(-64,16,'s2')],[R(40,40,-40,-40),L(0,-64,0,-40),L(0,64,0,40),L(-64,-16,-40,-16),L(-64,16,-40,16)]+arc(0,0,1)+arc(0,0,-1),'GYR','gyrator, across two lines',[(0,48,-16,'Left',2),(3,48,16,'Left',2),(39,48,44,'Left',2)],'BLOCK')
asy('vac_gyrz','X',[(-64,-48,'p1'),(64,-48,'p2'),(-64,48,'s1'),(64,48,'s2')],[R(48,64,-48,-64),L(-64,-48,-48,-48),L(48,-48,64,-48),L(-64,48,-48,48),L(48,48,64,48)]+arc(0,0,1)+arc(0,0,-1),'GYRZ','gyrator, in series with two lines',[(0,0,-72,'Bottom',2),(3,0,-34,'Center',2),(39,0,38,'Center',2)],'BLOCK')
def b15():
    s=Sheet('15-weight-on-one-wire',2300,1900)
    head(s,'15. Weight on one wire, charge on two',0,0,['.param volts={0.2*Vunit}        ; light\'s voltage at the lower drawing, real volts','.param way=1                    ; 1: wire two runs a quarter turn behind wire one. -1: a quarter turn ahead','.step param way list 1 -1',
     '.param tie={TwoPi*f0*dx/Cl} root={tie/2+sqrt(tie*tie/4+1)} up={root*root}      ; up = what one stretch does to the volts','.param Lx={dx*Zown/Cl*SLOW/root} Cx={dx/(Zown*Cl)*SLOW/root}','.param turn={TwoPi*Qe*charge*volts/(Pl*SLOW)}   ; how fast the voltage turns one wire into the other, radians a second',
     '.param fref={ftest/1.25}','.ac lin 1201 {0.02*fref/SLOW} {3*fref/SLOW}','.options meascplxfmt=cartesian','.meas ac restbeat WHEN re(2-(V(p)+V(n))/V(m))=0'])
    y=700; s.note(40,y-90,'one wire: a coil, a capacitor and a step-up at every stretch, like a horn'); s.sym('v',80,y,'V1','AC 1'); gnd(s,80,y+96); s.wire((80,y),(176,y)); s.sym('rh',176,y,'R1','{Zown}'); s.wire((256,y),(336,y))
    x=400
    for i,(k,n) in enumerate((('horn5','p'),('horn1','m'),('horn1','n'),('horn5',None))):
        X=x+256*i; s.sym(k,X,y,'X%d'%(i+1))
        if n: s.wire((X+64,y),(X+128,y)); s.wire((X+128,y),(X+192,y)); s.flag(X+128,y,n)
    X+=64; s.wire((X,y),(X+96,y)); res(s,X+96,y,'R2','{Zown}')
    a=960; b=a+224; s.note(40,a-60,'two such wires at rest (one stretch of each, its end joined to its start), and two gyrators driven by light\'s voltage')
    for k,(yy,nm,ac) in enumerate(((a,'one','AC 1'),(b,'two','AC 1 {-90*way}')),1):
        s.sym('i',80,yy,'I%d'%k,ac); gnd(s,80,yy+96); s.wire((80,yy),(288,yy)); s.flag(80,yy,nm); s.sym('c',288,yy+16,'C%d'%k,'{Cx}'); s.wire((288,yy),(288,yy+16)); gnd(s,288,yy+80)
        s.wire((288,yy),(480,yy)); s.wire((480,yy),(576,yy)); s.sym('lh',576,yy,'L%d'%k,'{Lx}'); s.wire((656,yy),(736,yy)); s.wire((864,yy),(992,yy)); s.sym('wind',1024,yy+32,'XT%d'%k,None,'n={up}'); gnd(s,992,yy+64); gnd(s,1056,yy+64); s.wire((1056,yy),(1184,yy)); s.flag(1184,yy,nm)
    s.sym('gyr',480,a+112,'XG1',None,'g={turn*Cx}'); s.wire((480,a),(480,a+48)); s.wire((480,a+176),(480,b)); s.wire((416,a+96),(416,a+128)); s.wire((416,a+128),(416,a+144)); gnd(s,416,a+144)
    s.sym('gyrz',800,a+112,'XG2',None,'r={turn*Lx}'); s.wire((736,a),(736,a+64)); s.wire((736,a+160),(736,b)); s.wire((864,a+64),(864,a)); s.wire((864,b),(864,a+160))
    notes(s,0,1420,[('Look at','1. the trace 2-(V(p)+V(n))/V(m), as on sheet 1. It crosses nought at the rest beat and climbs with light\'s pace. One wire is enough for a weight, with half the parts of sheets 1 to 9.'),
     ('','2. V(one): one peak. At 0.8 of the rest beat when wire two runs a quarter turn behind (an electron at 0.2 weights of voltage), at 1.2 when it runs ahead (a positron). With volts = 0 both sit at 1.'),
     ('Why it has a lowest beat','an exponential horn: every stretch steps the volts up by the same share (0.26 % a femtometer for the electron) and the amperes down. Slow waves cannot follow the steps and turn back.'),
     ('Why charge needs a second wire','light\'s voltage has to turn something into something else without storing or losing anything. One wire has no partner to turn into. With two, a gyrator does it.'),
     ('Same electron as sheets 1 to 9','the mean of lines A and B is wire one. Their difference, with volts and amperes swapped, is wire two. Written that way ideal windings do the turning, but only along one direction: in all three it takes gyrators, or every line twice.'),
     ('Neutrinos','no charge, so nothing here says whether they have one wire or two. Nobody knows. If a nucleus ever lets two electrons out and no neutrinos, they have one.'),
     ('Put in by hand','the step-up (the weight), the charge (the gyrators), and that wire two is there.   Comes back: the rest beat and light\'s pace, on one wire.   Comes out: that the two ways of turning part under a voltage. With particle-light.txt "restbeat" fails in the log: light has none.'),
     ('Energy','.ac: the source pays, the resistor at the end takes it. The windings and gyrators store nothing. Upper drawing: the wave carries the same watts at every stretch.'),
     ('Holds for','lumps of a quarter width, lossless, small signal. The step-up points one way along the wire. In three directions four amounts on each wire make it look alike from every side. Rung: consistency.')])
    s.write()
def bx(n): return [R(48,n,-48,-n)]
VX=[(-64,0,'w'),(64,0,'e'),(0,-64,'n'),(0,64,'s')]; vart=bx(48)+[L(-64,0,-48,0),L(48,0,64,0),L(0,-64,0,-48),L(0,64,0,48),L(-20,0,20,0),L(0,-20,0,20)]
asy('vac_vox4','X',VX,vart,'VOX4','a voxel with four walls that asks a price',[],'BLOCK'); asy('vac_vox4m','X',VX+[(0,0,'m')],vart+[C(-20,-20,20,20)],'VOX4M','the same with an end in its middle',[],'BLOCK')
asy('vac_star37','X',[(-64,-96,'r1'),(-64,-64,'r2'),(-64,-16,'g1'),(-64,16,'g2'),(-64,64,'b1'),(-64,96,'b2'),(64,-16,'z1'),(64,16,'z2')],[R(48,112,-48,-112)]+[L(-64,y,-48,y) for y in(-96,-64,-16,16,64,96)]+[L(48,-16,64,-16),L(48,16,64,16),L(0,0,34,0),L(0,0,-17,-30),L(0,0,-17,30)],'STAR37','37 voxels with three ends, flux as a phasor',[(0,0,-116,'Bottom',2),(3,0,116,'Top',2)],'BLOCK')
def chead(s,title,cmds):
    s.note(0,0,title,4); y=80; s.cmd(0,y,'.include color.lib'); s.note(520,y,'no particle file here: this is what sits inside a proton'); y+=40
    for c in cmds: s.cmd(0,y,c); y+=36*(c.count('\n')+1)+4
    return y
def mirror(s,x,y,inst,cur,node,cap='1'):
    """a meter: a current worked out from the readings runs into one farad, so the volts are its sum over time"""
    s.sym('b',x,y,'B'+inst,'I='+cur); gnd(s,x,y); s.wire((x,y+96),(x,y+128)); s.flag(x,y+128,node); s.wire((x,y+128),(x+96,y+128)); s.sym('c',x+96,y+128,'C'+inst,cap); gnd(s,x+96,y+192); s.wire((x+96,y+128),(x+176,y+128)); res(s,x+176,y+128,'R'+inst,'1e12')
UNITC='.param price=180                  ; MeV a step for one unit of flux. Told: 0.9 GeV a femtometer, a step is 0.2 fm. 0 = ordinary walls'
def b16():
    s=Sheet('16-color-two-ends',2700,2200)
    chead(s,'16. Color between two ends: voxels that ask a price',[UNITC,'.param alone=0                    ; 1: every wall asks for itself (the counter-case)','.param Cw=1 soft=0.001 drag=0.02  ; a small ordinary part, how little flux still counts as none, and a little resistance to help the program',
      '.param ends=6                      ; where the second end sits: 2, 4 or 6 steps along the row, 22 = two along and two up','.step param ends list 2 4 6 22',
      '.param at2={max(0,1-abs(ends-2))} at4={max(0,1-abs(ends-4))} at6={max(0,1-abs(ends-6))} atd={max(0,1-abs(ends-22))}','.options method=gear reltol=1e-4 abstol=1e-7 vntol=1e-5 chgtol=1e-7 plotwinsize=0','.tran 0 3.2 0 5m'])
    x0,y0=96,620; ex={(0,2):'a',(2,2):'b2',(4,2):'b4',(6,2):'b6',(2,0):'bd'}; s.note(x0-64,y0-120,'7 x 5 voxels in a sheet. a = one end (grounded), b2 b4 b6 bd = the places for the other. The rim has no way out')
    for j in range(5):
        for i in range(7):
            x,y=x0+192*i,y0+160*j; e=ex.get((i,j)); s.sym('vox4m' if e else 'vox4',x,y,'XV%d%d'%(j+1,i+1)); 
            if e: s.flag(x,y,'0' if e=='a' else e)
            if j<4: s.wire((x,y+64),(x,y+96))
            if i<6:
                if j==2 and i==2: s.sym('am',x+64,y,'VM')
                elif j==2: s.wire((x+64,y),(x+96,y)); s.wire((x+96,y),(x+128,y)); s.flag(x+96,y,'t%d'%(i+1))
                else: s.wire((x+64,y),(x+128,y))
    X=1560; Y=560; s.note(X-40,Y-60,'the hand: pushes one unit of flux in at b within a second, holds, and takes it out again')
    s.sym('v',X,Y,'VP','PWL(0 0 1m 1 1 1 1.001 0 2 0 2.001 -1 3 -1 3.001 0)'); s.flag(X,Y,'push'); gnd(s,X,Y+96)
    for k,(n,w) in enumerate((('b2','at2'),('b4','at4'),('b6','at6'),('bd','atd'))): x=X+240*k; y=Y+240; s.sym('b',x,y,'BI%d'%(k+1),'I={%s}*V(push)'%w); gnd(s,x,y); s.flag(x,y+96,n)
    y=Y+480; s.note(X-40,y-50,'meters'); mirror(s,X,y,'J','V(push)*({at2}*V(b2)+{at4}*V(b4)+{at6}*V(b6)+{atd}*V(bd))','joules'); mirror(s,X+640,y,'Q','-I(VM)','row'); 
    notes(s,0,1500,[('Look at','1. V(joules): MeV put in. 360, 720, 1080 for 0.4, 0.8 and 1.2 fm: the same for every step, however far. That is a pull that does not fade: 900 MeV a femtometer, the weight of 15 tonnes.'),
     ('','2. V(b6), V(t5), V(t4) and so on along the row at one second: every voxel takes the same 180 V. With ordinary walls (price=0) the volts sit near the ends and fade in between.'),
     ('','3. V(row): the share of the flux on the straight row. 0.99 here, 0.22 with price=0. The price holds no length, so it can\'t set a width: the string is thin here because Cw = 1 makes the ordinary part tiny and the ends are near.   4. Let go: V(joules) goes back to nought.'),
     ('Who asks the price','the whole voxel, not each wall. If every wall asks for itself (alone=1), the diagonal (ends=22) costs 720 MeV and not 509: the pull would be 1.41 times as strong that way. Space shows no such grain.'),
     ('Law of the voxel','energy = price x length of its flux moment (charge on each wall x place of the wall). Those moments add up to charge x distance, so no net, even or uneven, can do it for less than price x distance.'),
     ('The new part','VOX4: in each half wall an ordinary capacitor in series with a source that reads the charge and pushes back with a constant voltage. It gives back all it took, like a weight that is lifted and let down.'),
     ('Put in by hand','the price, and that there is one. The pull that doesn\'t fade is that price again.   Comes out: that no net and no direction gets round it.   Left out: the ordinary part, which rules under 0.3 fm, and the string\'s own width and wobble.'),
     ('Not told','where the price comes from. Sheet 16c does without it: slip parts at the corners, which let flux through in whole units, make a string with a width of its own.'),
     ('Energy','1080 MeV in at 1.2 fm. 99 % of it sits in the row of seven voxels from end to end, and all of it comes back on letting go. In nature the string snaps before: at about 1.2 fm it is cheaper to make a new pair of ends.'),
     ('Holds for','lossless, slow (no coils: nothing here can travel), large signal by nature, lumps of 0.2 fm (2e15 voxels of 1e-31 m). Known law in circuit words. Rung: consistency.')])
    s.write()
def b16b():
    s=Sheet('16b-color-three-ends',2600,1900)
    chead(s,'16b. Color between three ends: a star without a neutral',[UNITC,'.param Cw=1 soft=0.001 drag=0.1   ; as on sheet 16','.param full=1                      ; 1: two colors that cross in one voxel are both charged in full. 0: the plain root, a rebate where they cross','.step param full list 1 0','.options method=gear reltol=1e-4 abstol=1e-7 vntol=1e-5 chgtol=1e-7 plotwinsize=0','.tran 0 3.2 0 5m'])
    X=80; Y=520; s.note(X-40,Y-60,'the hand: one unit of flux into each end within a second, a third of a turn apart, then out again')
    s.sym('v',X,Y,'VP','PWL(0 0 1m 1 1 1 1.001 0 2 0 2.001 -1 3 -1 3.001 0)'); s.flag(X,Y,'push'); gnd(s,X,Y+96)
    for k,(n,w) in enumerate((('r1','1'),('g1','-0.5'),('g2','0.8660254038'),('b1','-0.5'),('b2','-0.8660254038'))): x=X+290*k; y=Y+240; s.sym('b',x,y,'BI%d'%(k+1),'I=%s*V(push)'%w); gnd(s,x,y); s.flag(x,y+96,n)
    x=1500; y=Y+80; s.sym('star37',x,y,'XS1')
    for dy,n in((-96,'r1'),(-64,'r2'),(-16,'g1'),(16,'g2'),(64,'b1'),(96,'b2')): s.wire((x-64,y+dy),(x-128,y+dy)); s.flag(x-128,y+dy,n)
    for d in(-16,16): s.wire((x+64,y+d),(x+112,y+d))
    s.wire((x+112,y-16),(x+112,y+16)); s.wire((x+112,y+16),(x+112,y+48)); gnd(s,x+112,y+48); s.note(x+150,y-10,'the star point: grounded only to give the volts a nought. Nothing runs there')
    mirror(s,X+1520,Y+240,'J','V(push)*(V(r1)-0.5*V(g1)+0.8660254038*V(g2)-0.5*V(b1)-0.8660254038*V(b2))','joules')
    Y2=1060; s.note(X-40,Y2-60,'one color alone. The hand gives 1 A at most and 5,000 V at most, like a high-voltage tester with its own resistor. Its other terminal is "back"')
    for k,(nm,t) in enumerate((('back1','back1 leads nowhere: no neutral'),('back2','back2 is wired to the star point: a neutral'))):
        x=X+1240*k; y=Y2+96; s.sym('i',x,Y2,'IH%d'%(k+1),'PWL(0 0 1m 1 1 1 1.001 0)'); s.wire((x,Y2),(x+288,Y2)); s.flag(x,Y2,nm); s.sym('r',x+288,Y2,'RH%d'%(k+1),'5000'); s.wire((x+288,Y2+80),(x+288,y)); s.wire((x,y),(x+288,y)); gnd(s,x,y); s.wire((x+288,y),(x+352,y))
        s.sym('am',x+352,y,'VE%d'%(k+1)); s.wire((x+416,y),(x+448,y)); s.sym('star37',x+512,y+96,'XS%d'%(k+2)); s.note(x+330,Y2-10,t)
        if k: s.wire((x+576,y+80),(x+608,y+80)); s.wire((x+576,y+112),(x+608,y+112)); s.wire((x+608,y+80),(x+608,y+112)); s.wire((x+608,y+80),(x+608,y+32)); s.flag(x+608,y+32,nm)
        mirror(s,x+720,Y2,'E%d'%(k+1),'I(VE%d)'%(k+1),'in%d'%(k+1)); mirror(s,x+950,Y2,'F%d'%(k+1),'-I(VE%d)*V(%s)'%(k+1,nm),'jo%d'%(k+1))
    notes(s,0,1420,[('Look at','1. V(joules): 1620 MeV, what a star with arms of 0.6 fm would cost, and a delta costs the same. What runs here is flux spread over the patch. Each end pulls as hard as the string between two ends. Calculated on lattices: 1.02 against 1.025 GeV a femtometer.'),
     ('','2. The same with full=0: about 1410 MeV, 0.87 on this small net and 0.93 to 0.94 in smooth space. A plain price gives a rebate where colors cross, and the flux spreads out to use it. The lattices\' number is 0.98 to 1.00.'),
     ('','3. V(back1) falls to the limit of 5,000 V and V(in1) stays at nought: one color alone gets nothing in because the neutral is missing, with or without the price.   V(in2), V(jo2): with a neutral wire at the star point 0.89 of a unit gets in within the second, for 478 MeV, so 540 for a whole one. The further the wire, the more it costs.'),
     ('Three phases','the colors are one unit of flux at 0, 120 and 240 degrees, like the currents of a balanced star. At the star point they add up to nought, so no neutral wire is needed, and there is none.'),
     ('What it asks of a voxel','it has to charge two crossing colors both in full. With that rule three ends cost price x length of the star on any net, even or uneven, never less.'),
     ('Not thin strings','with full=1 a flux spread over the triangle costs no more than a thin star, so this price gives the cost, not the shape. Within one voxel of an arm lie 89, 82 and 69 % of the joules for arms of 3, 4 and 6 steps, and 58 % at 8 (by sums, check/near_arms.py).'),
     ('','Lattices see arms about 0.8 fm across once the ends are over 0.5 fm from the middle (arXiv hep-lat/0606016). Flux in whole units can\'t split up like this: on sheet 16d the same count stays at 93, 92, 92 and 91 %, and no full=1 is needed. There each end is fed against the middle, so one color alone does get in (667 MeV at 3 steps).'),
     ('Put in by hand','the price (read off two ends), three phases, no neutral, and full=1, which I chose because it makes this price cost as much as a star.   Comes out: the pull on three ends.'),
     ('Not in here','quarks\' weights, the spin, and why the proton weighs 938 MeV: only 9 of them are its quarks\' own weight. Strings that snap.'),
     ('Energy','1620 MeV in, all back on letting go. Alone: nothing in. Holds for: lossless, slow, large signal, lumps of 0.2 fm. Rung: consistency.')])
    s.write()
# ---------------------------------------------------------------------------------------------- 16c, 16d
sine=lambda x,y,w,h: [L(x+int(round(w*i/12)),y-int(round(h*np.sin(2*np.pi*i/12))),x+int(round(w*(i+1)/12)),y-int(round(h*np.sin(2*np.pi*(i+1)/12)))) for i in range(12)]
asy('vac_ch','C',[(0,0,'1'),(64,0,'2')],[L(0,0,28,0),L(28,-16,28,16),L(36,-16,36,16),L(36,0,64,0)],'C','capacitor, lying',[(0,32,-20,'Bottom',2),(3,32,20,'Top',2)])
asy('vac_slip','X',[(-64,0,'p'),(64,0,'m')],[R(48,28,-48,-28),L(-64,0,-48,0),L(48,0,64,0)]+sine(-36,0,72,18),'SLIP','slip part: volts go as the sine of the charge that has gone through it',[(0,0,-32,'Bottom',2),(3,0,32,'Top',2)],'BLOCK')
asy('vac_corner','X',[(0,-64,'n'),(64,0,'e'),(0,64,'s'),(-64,0,'w')],[C(-34,-34,34,34),L(-64,0,-34,0),L(34,0,64,0),L(0,-64,0,-34),L(0,34,0,64)]+sine(-22,0,44,12),'CORNER','a corner where four voxels meet: half of each of its four walls, and a slip part in the ring round it',[],'BLOCK')
asy('vac_hand6','X',[(-64,-80+32*k,'w%d'%(k+1)) for k in range(6)]+[(64,-16,'joules'),(64,16,'steps')],[R(48,112,-48,-112)]+[L(-64,-80+32*k,-48,-80+32*k) for k in range(6)]+[L(48,-16,64,-16),L(48,16,64,16)],'HAND6','carries an end through six walls and back',[(0,0,-116,'Bottom',2),(3,0,116,'Top',2)],'BLOCK')
def b16c():
    s=Sheet('16c-a-string-that-holds-itself',2900,3000)
    y=chead(s,'16c. A string that holds itself together: slip parts at the corners, no price',['.param Vc=176                     ; volts of the slip part at every corner. 0: ordinary walls alone','.step param Vc list 176 0',
      '.param Cw=1.32m drag=0.1          ; farads of a wall, ohms in the ring round a corner (only there to help the program)','.options method=gear reltol=1e-4 abstol=1e-7 vntol=1e-5 chgtol=1e-7 plotwinsize=0','.tran 0 13 0 10m'])
    s.note(0,y+10,'1 V = 1 MeV for one unit of flux, 1 C = one unit of flux, 1 J = 1 MeV. A step is 0.2 fm. Told: Vc and Cw, so that a long string pulls 180 MeV a step (0.9 GeV a femtometer) and its flux falls to 1/e in 0.175 fm (arXiv 1410.4394).')
    # the sheet of voxels: 13 x 9, their 12 x 8 inner corners
    x0,y0=100,560; mid=3
    s.note(x0-64,y0-140,'13 x 9 voxels. Each empty square is a VOXEL, each wire the WALL between two of them, each round part the CORNER where four meet. Volts on a wire = volts across that wall,')
    s.note(x0-64,y0-108,'times Cw = flux through it. End a stays, the other end is carried from a to square 1, 2, ... 6 and back. The rim leads nowhere: no flux can leave.')
    for j in range(8):
        for i in range(12):
            x,y=x0+160*i,y0+160*j; s.sym('corner',x,y,'XC%d_%d'%(j+1,i+1))
            if i<11: s.wire((x+64,y),(x+96,y))
            if j<7:
                nm={3:'r%d'%(i-2)}.get(j) if 3<=i<=8 else None
                if i==5 and j in(1,2,4,5): nm={1:'up2',2:'up1',4:'down1',5:'down2'}[j]
                if nm: s.wire((x,y+64),(x,y+80)); s.wire((x,y+80),(x,y+96)); s.flag(x,y+80,nm)
                else: s.wire((x,y+64),(x,y+96))
    for k in range(7): s.note(x0+160*(k+2)+64,y0+160*3+80,'a' if k==0 else str(k),3)
    # the hand and the meters
    X=2140; Y=620; s.note(X-90,Y-170,'the hand: pushes one unit of flux through walls r1 to r6 in turn, a second each,'); s.note(X-90,Y-138,'waits, and takes it back the same way. Every second the end has got one voxel further')
    s.sym('hand6',X+100,Y+40,'XH1')
    for k in range(6): s.wire((X+36,Y-40+32*k),(X-20,Y-40+32*k)); s.flag(X-20,Y-40+32*k,'r%d'%(k+1))
    for d,n in((24,'joules'),(56,'steps')): s.wire((X+164,Y+d),(X+230,Y+d)); s.flag(X+230,Y+d,n)
    Y=940; s.note(X-90,Y-50,'the books: joules in the walls, joules in the slip parts, flux in the five middle rows halfway (at r3)')
    s.flag(X,Y,'Jwalls'); res(s,X,Y,'RJ1','1'); s.flag(X+180,Y,'Jslips'); res(s,X+180,Y,'RJ2','1'); worked(s,X+400,Y,'BF','five','{Cw}*(V(up2)+V(up1)+V(r3)+V(down1)+V(down2))')
    Y=1180; s.note(X-90,Y-60,'the new part by itself: 1/4 A through it. After 1 s 176 V, after 2 s 56 J in it, after 4 s one whole unit is through and it has cost nothing')
    s.sym('i',X,Y,'I1','PWL(0 0 1m 0.25)'); gnd(s,X,Y); s.wire((X,Y+96),(X+96,Y+96)); s.flag(X,Y+96,'one'); s.sym('slip',X+160,Y+96,'XS1',None,'params: top={Vc}'); s.wire((X+224,Y+96),(X+256,Y+96)); gnd(s,X+256,Y+96); mirror(s,X+400,Y-20,'S','0.25*V(one)','part')
    Y=1640; s.note(X-90,Y-170,'one corner by itself, drawn with wire: four voxels A B C D, their four walls in a ring, and the slip part in the ring. A unit goes in at A and out at B.'); s.note(X-90,Y-138,'Three quarters take the wall between A and B, a quarter goes the long way round. With the slip part 0.805 and 0.195: flux is drawn together a little')
    s.sym('i',X-60,Y-96,'I2','PWL(0 0 1m 1.25 0.8 1.25 0.801 0)'); gnd(s,X-60,Y-96); s.wire((X-60,Y),(X+120,Y)); s.wire((X+120,Y),(X+208,Y)); s.flag(X+120,Y,'A'); s.sym('ch',X+208,Y,'C1','{Cw}'); s.wire((X+272,Y),(X+440,Y))
    s.wire((X+440,Y),(X+520,Y)); gnd(s,X+520,Y); s.sym('c',X+440,Y+40,'C2','{Cw}'); s.wire((X+440,Y),(X+440,Y+40)); s.wire((X+440,Y+104),(X+440,Y+160)); s.sym('c',X+120,Y+40,'C4','{Cw}'); s.wire((X+120,Y),(X+120,Y+40)); s.wire((X+120,Y+104),(X+120,Y+160))
    s.flag(X+440,Y+160,'C'); s.flag(X+120,Y+160,'D'); s.wire((X+120,Y+160),(X+136,Y+160)); s.sym('ch',X+136,Y+160,'C3','{Cw}'); s.wire((X+200,Y+160),(X+232,Y+160)); s.sym('slip',X+296,Y+160,'XS2',None,'params: top={Vc}'); s.wire((X+360,Y+160),(X+360,Y+160)); s.wire((X+360,Y+160),(X+440,Y+160))
    s.flag(X+200,Y+160,'E'); s.sym('b',X+640,Y,'BL','V=1-{Cw}*V(A)'); s.flag(X+640,Y,'round'); gnd(s,X+640,Y+96)
    for k,n in enumerate(('A','C','D','E')): s.flag(X+180*k-40,Y+290,n); res(s,X+180*k-40,Y+290,'RA%d'%(k+1),'1e12')
    notes(s,0,1960,[('Look at','1. V(joules) against V(steps): after a first jump the line runs straight, 184, 181, 180, 180 MeV for each further step. Nobody asked a price for length. With Vc=0 it bends over: 66, 55, 51, 49.'),
     ('','2. V(five): the flux stays in a band five voxels wide, 0.95 of it with the ends six steps apart. With Vc=0 it spreads over the sheet: 0.68 and falling.'),
     ('','3. After 7 s the end is carried back, and V(joules) goes back to nought. V(Jwalls)+V(Jslips) follows V(joules) all the way: the string keeps what the hand puts in.'),
     ('Why it holds','a whole unit that has gone round a corner costs the slip part nothing, half a unit costs the most. Across the string that count goes from nought to one, corner by corner. The walls would like it to go gently, over many corners;'),
     ('','the slip parts want it over with, in few. So the string has a width of its own, about 0.175 fm to each side, and every further step costs the same.'),
     ('Flow or strain','a strain. While the string is held nothing runs here. What squeezes the flux are the volts on the slip parts, a slip part is a capacitor whose volts repeat, and 414 of the 1169 MeV are stored in them. If magnetic charge exists there, standing volts are that charge running round the string,'),
     ('','and nothing is burnt: like the current round a magnet\'s flux in a superconductor. Lattices see such a current (arXiv 1302.6865). But that is a way to read the volts, and the circuit doesn\'t show it: pendulums on a twisted band obey the same equation with strain alone.'),
     ('Put in by hand','flux in whole units (the slip part repeats after one), and the two values Vc and Cw.   Comes out: a string at all, its shape, a pull that doesn\'t fade, and nearly the same pull in every direction (along a diagonal 1.02 times that along a row, by sums: check/tilt_deep.py).'),
     ('The new part','V = Vc sin(2 pi q), q = the charge that has gone through. A Josephson junction with volts and amperes swapped. One thin superconducting wire close to absolute zero does this: its volts repeat after each pair of electrons (arXiv 2208.05811). A net of them nobody has built.'),
     ('Known physics','a vacuum that squeezes color\'s flux as a superconductor squeezes a magnet\'s (\'t Hooft and Mandelstam, 1976), on a flat sheet Polyakov\'s string of 1977. Films that do it to electric flux are called superinsulators (arXiv 1807.01984).'),
     ('Not in here','the string\'s wobble, which makes strings on lattices about twice as wide and lets them widen slowly (arXiv 1302.3633); strings that snap; the third direction. There a slip part sits at every seam and the pull stays as steady with distance, but how strong it is hangs on the voxel: 576, 816, 1067 and 1331 MeV a femtometer for voxels of 0.2, 0.1, 0.05 and 0.025 fm, still climbing (sums only). A flat sheet settles.'),
     ('Energy','1169 MeV in at 1.2 fm, stored as 756 in the walls and 414 in the slip parts (rounded). On release all of it comes back but the 0.12 burnt in the rings. Whoever pulls the end pays. Holds for: lossless, slow (no coils, nothing travels), large signal by nature, lumps of 0.2 fm. Rung: consistency.')])
    s.write()
asy('vac_star127','X',[(-64,-96,'r1'),(-64,-64,'r2'),(-64,-16,'g1'),(-64,16,'g2'),(-64,64,'b1'),(-64,96,'b2'),(64,-16,'s1'),(64,16,'s2')],[R(48,112,-48,-112)]+[L(-64,y,-48,y) for y in(-96,-64,-16,16,64,96)]+[L(48,-16,64,-16),L(48,16,64,16),L(0,0,34,0),L(0,0,-17,-30),L(0,0,-17,30),L(0,0,-34,0)]+sine(-22,72,44,10),'STAR127','127 voxels with slip parts at every corner, four places for an end',[(0,0,-116,'Bottom',2),(3,0,116,'Top',2)],'BLOCK')
def b16d():
    s=Sheet('16d-a-star-that-holds-itself',2700,2000)
    chead(s,'16d. Three ends with slip parts: the star comes out by itself',['.param Vc=35.7                    ; volts of each slip part, three at every corner, one between each two colors','.param Cw=0.749m drag=0.02        ; farads of a wall, ohms in the ring round a corner (only there to help the program)',
      '.param arm=3                       ; steps from the middle to each end','.step param arm list 2 3 4','.options method=gear reltol=1e-4 abstol=1e-7 vntol=1e-5 chgtol=1e-7 plotwinsize=0','.tran 0 3.2 0 5m'])
    s.note(0,440,'1 V = 1 MeV for one unit of flux, 1 C = one unit of flux, 1 J = 1 MeV. A step is 0.2 fm. Told: Vc and Cw, set on TWO ends (180 MeV a step, flux falls to 1/e in 0.175 fm). The three slip parts at a corner are alike.')
    X=80; Y=600; s.note(X-40,Y-60,'the hand: one unit of flux into each end within a second, then out again, as on sheet 16b')
    s.sym('v',X,Y,'VP','PWL(0 0 1m 1 1 1 1.001 0 2 0 2.001 -1 3 -1 3.001 0)'); s.flag(X,Y,'push'); gnd(s,X,Y+96)
    for k,(n,w) in enumerate((('r1',''),('g1','-0.5*'),('g2','0.8660254038*'),('b1','-0.5*'),('b2','-0.8660254038*'),('t1',''),('s1','-1*'))): x=X+290*k; y=Y+240; s.sym('b',x,y,'BI%d'%(k+1),'I=%sV(push)'%w); gnd(s,x,y); s.flag(x,y+96,n)
    Y=1130; s.note(X-40,Y-170,'three ends, a third of a turn apart, one of each color'); s.sym('star127',X+200,Y,'XS1',None,'params: arm={arm}')
    for dy,n in((-96,'r1'),(-16,'g1'),(16,'g2'),(64,'b1'),(96,'b2')): s.wire((X+136,Y+dy),(X+72,Y+dy)); s.flag(X+72,Y+dy,n)
    s.note(X+940,Y-170,'two ends of one color, opposite each other: the string to compare with'); s.sym('star127',X+1180,Y,'XS2',None,'params: arm={arm}')
    s.wire((X+1116,Y-96),(X+1052,Y-96)); s.flag(X+1052,Y-96,'t1'); s.wire((X+1244,Y-16),(X+1308,Y-16)); s.flag(X+1308,Y-16,'s1')
    mirror(s,X+400,Y-90,'J3','V(push)*(V(r1)-0.5*V(g1)+0.8660254038*V(g2)-0.5*V(b1)-0.8660254038*V(b2))','three'); mirror(s,X+1480,Y-90,'J2','V(push)*(V(t1)-V(s1))','two')
    s.flag(X+2100,Y-60,'Jwalls'); res(s,X+2100,Y-60,'RJW','1'); s.flag(X+2280,Y-60,'Jslips'); res(s,X+2280,Y-60,'RJS','1'); s.note(X+2060,Y-120,'joules kept in all walls and all slip parts, both patches')
    notes(s,0,1360,[('Look at','1. V(three) at 1.5 s: 1180, 1710, 2249 MeV for arms of 2, 3 and 4 steps. V(two): 849, 1209, 1571 for two ends as far apart as two arms. So each further step costs 177 and 180 MeV on every arm, and 180 and 181 between two ends.'),
     ('','2. What nobody told it is the middle. Three arms cost less than three strings with an end each: 93, 104 and 108 MeV less for arms of 2, 3 and 4 steps, 109 in the end (by sums, check/middle.py). Lattices: 131 +- 7 (Koma and Koma, arXiv 1703.06247).'),
     ('','   A long arm has to pull like the string, because the slip parts are alike for all colors: 0.98 and 0.99 times as hard here, 1.000 at 9 steps. Lattices: 0.993 +- 0.008. Sheet 16b needed a rule for this (full=1, two colors that cross pay in full).'),
     ('','3. Let go: all of it comes back. V(Jwalls)+V(Jslips) is V(three)+V(two).'),
     ('Why a star','between the arms the corners are at rest, because what has gone round them is a whole number of units. Crossing an arm adds one unit of its color. Once round the middle adds one of each, which is nought: the star closes without a neutral.'),
     ('Its shape','thin arms, however long: within one voxel of an arm lie 95, 93 and 92 % of the joules for arms of 2, 3 and 4 steps, and still 90 % at 20 (by sums, check/near_arms.py). With the price of sheet 16b that share falls: 82 % at 4 steps, 58 % at 8.'),
     ('One color alone','gets in here, for 667 MeV at 3 steps: each end is fed against the middle, and the middle is a return. On sheet 16b it doesn\'t, because there is none.'),
     ('Put in by hand','three phases, whole units, three equal slip parts at a corner, no way out at the rim, Vc and Cw.   Comes out: a star, thin arms, what the middle saves.   Not in here: quarks\' weights, spin, the strings\' wobble, strings that snap.'),
     ('The three slip parts','sit in delta, one between each two colors, and the strings lie in a star. Known physics: a superconductor for magnetic charge with a field for each color pair gives stars (Chernodub, hep-ph/0208105).'),
     ('Energy','1710 MeV in for a star with arms of 0.6 fm, all but under 1 back. Holds for: lossless, slow, large signal, lumps of 0.2 fm, a flat sheet. Rung: consistency.')])
    s.write()
if __name__=='__main__':
    for f in [b14]+[globals()[n] for n in('b15','b16','b16b','b16c','b16d') if n in globals()]: f()
    print('sheets written')
