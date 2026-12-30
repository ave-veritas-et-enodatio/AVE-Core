import sys; import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from sch import *
symbols()
# a lying ammeter (a 0 V source) for reading currents in a line
asy('vac_am','V',[(0,0,'+'),(64,0,'-')],[L(0,0,16,0),C(16,-16,48,16),L(48,0,64,0),L(26,6,32,-8),L(32,-8,38,6),L(28,1,36,1)],'0','ammeter: a source of 0 V',[(0,32,-20,'Bottom',2)])
four=[(-64,-32,'a1'),(-64,32,'b1'),(64,-32,'a2'),(64,32,'b2')]; leads=[L(-64,-32,-48,-32),L(-64,32,-48,32),L(48,-32,64,-32),L(48,32,64,32)]; box=[R(48,48,-48,-48)]
W=[(0,0,-52,'Bottom',2),(3,0,0,'Center',2),(39,0,52,'Top',2)]
asy('vac_vh','V',[(0,0,'+'),(64,0,'-')],[L(0,0,16,0),C(16,-16,48,16),L(48,0,64,0),L(8,-14,8,-6),L(4,-10,12,-10),L(52,-10,60,-10)],'V','voltage source, lying',[(0,32,-20,'Bottom',2),(3,32,20,'Top',2)])
asy('vac_wind2','X',[(-32,-32,'p1'),(-32,32,'p2'),(32,32,'s1'),(32,-32,'s2')],[R(16,48,-16,-48),L(-32,-32,-16,-32),L(-32,32,-16,32),L(16,-32,32,-32),L(16,32,32,32),L(-4,-40,-4,40),L(4,-40,4,40)],'WIND','ideal winding pair, second winding the other way up',[(0,0,-52,'Bottom',2),(39,0,84,'Top',2)],'BLOCK')
asy('vac_kick','X',four,box+leads+[L(-10,-34,0,-14),L(0,-14,10,-34)],'KICK','hits one place, both sources a quarter of a beat apart',W,'BLOCK')
asy('vac_atom10','X',four,box+leads,'ATOM10','10 stretches of the electron\'s line round a nucleus',W,'BLOCK')
asy('vac_bag10','X',four,box+leads,'BAG10','10 stretches of a line without weight, shut in a ball',W,'BLOCK')
asy('vac_onewidth','X',four,box+leads,'ONEWIDTH','one width of the particle\'s line in twenty stretches',W,'BLOCK')
asy('vac_coilwidth','X',four,box+leads,'COILWIDTH','one width of line with a coil to ground at every place',W,'BLOCK')
asy('vac_site','X',[(-32,0,'le'),(0,-32,'up'),(32,0,'ri'),(0,32,'dn')],[C(-14,-14,14,14),L(-32,0,-14,0),L(14,0,32,0),L(0,-32,0,-14),L(0,14,0,32)],'SITE','one place of the sheet for two: C in the middle, half an L to each side',[(0,8,-22,'Left',1)],'BLOCK')
asy('vac_diag','X',[(0,-32,'up'),(-32,0,'le')],[R(-10,-10,10,10),L(-10,0,-32,0),L(0,-32,0,-10)],'DIAG','both at one place: shorted for electrons, open for light',[(0,14,18,'Left',1)],'BLOCK')
asy('vac_station','X',[(-64,0,'dial'),(64,0,'out')],[R(48,32,-48,-32),L(-64,0,-48,0),L(48,0,64,0)],'STATION','reads the dial against its own knob, answers +1 or -1',[(0,0,-36,'Bottom',2),(3,0,0,'Center',2),(39,0,36,'Top',2)],'BLOCK')
asy('vac_linked4','X',[(64,0,'E')],[R(48,32,-48,-32),L(48,0,64,0)],'LINKED4','two linked particles on four lines',[(0,0,-36,'Bottom',2),(3,0,0,'Center',2),(39,0,36,'Top',2)],'BLOCK')
asy('vac_pulse1','X',[(-64,0,'a'),(64,0,'b')],[R(48,24,-48,-24),L(-64,0,-48,0),L(48,0,64,0)],'PULSE1','one pulse, one way',[(0,0,-28,'Bottom',2),(3,0,0,'Center',2),(39,0,28,'Top',2)],'BLOCK')
six=[(-80+32*i) for i in range(6)]
asy('vac_mixer','X',[(-64,y,n) for y,n in zip(six,('ex','ey','mx','my','tx','ty'))]+[(64,y,n) for y,n in zip(six,('1x','1y','2x','2y','3x','3y'))],[R(48,96,-48,-96)]+[L(-64,y,-48,y) for y in six]+[L(48,y,64,y) for y in six],'MIXER','the neutrinos\' winding',[(0,0,-100,'Bottom',2),(3,0,0,'Center',2)],'BLOCK')
asy('vac_unmix','X',[(-64,y,n) for y,n in zip(six,('1x','1y','2x','2y','3x','3y'))]+[(64,y,n) for y,n in zip(six,('ex','ey','mx','my','tx','ty'))],[R(48,96,-48,-96)]+[L(-64,y,-48,y) for y in six]+[L(48,y,64,y) for y in six],'UNMIX','the neutrinos\' winding, back',[(0,0,-100,'Bottom',2),(3,0,0,'Center',2)],'BLOCK')

SWAP='Swap this line to run another particle: particle-light.txt, particle-electron.txt, particle-proton.txt, particle-neutrino.txt'
def head(s,title,x,y,cmds,part='electron',swap=True):
    s.note(x,y,title,4); y+=80
    s.cmd(x,y,'.include vacuum.lib'); y+=40
    s.cmd(x,y,'.include particle-%s.txt'%part); 
    if swap: s.note(x+520,y,SWAP)
    y+=40
    for c in cmds: s.cmd(x,y,c); y+=36*(c.count('\n')+1)+4
    return y
def notes(s,x,y,rows):
    for k,t in rows: s.note(x,y,(k+':  ' if k else '')+t); y+=36*(t.count('\n')+1)+4
def chain(s,x,y,items,dx=192,labels={}):
    """blocks in a row. items: (kind, name, line) or None for a gap in the row. labels: {i: (name on line A, name on line B)} on the wires behind block i"""
    n=len(items)
    for i,(k,inst,line) in enumerate(items):
        X=x+i*dx; s.sym(k,X,y,inst,None,line)
        if i<n-1:
            for dy,j in((-32,0),(32,1)):
                a=(X+64,y+dy); b=(X+dx-64,y+dy); m=(X+dx//2,y+dy)
                if i in labels and labels[i][j]: s.wire(a,m); s.wire(m,b); s.flag(m[0],m[1],labels[i][j])
                else: s.wire(a,b)
    return x+(n-1)*dx
def gnd(s,x,y): s.flag(x,y,'0')
def res(s,x,y,inst,val): s.sym('r',x,y,inst,val); gnd(s,x,y+80)
def energy(s,x,y):
    """the line's own store: every stretch pours its energy into Jstore as amperes, 1 ohm turns it into volts"""
    s.flag(x,y,'Jstore'); res(s,x,y,'RJ','1')
def worked(s,x,y,inst,node,expr):
    s.sym('b',x,y,inst,'V='+expr); gnd(s,x,y+96); s.flag(x,y,node)

# ================================================================================================ 0
def b0():
    s=Sheet('0-at-rest',2000,1100)
    y=head(s,'0. One particle at rest: a coil and a capacitor',0,0,[
     '.param volts=0       ; light\'s voltage where it sits, real volts. Try {0.2*Vunit}',
     '.param grip={charge*volts/Vunit}',
     '.param Lown={Zown/(TwoPi*f0)*SLOW}   Cown={SLOW/(Zown*TwoPi*f0)}',
     '.param Vtop={sqrt(2*UNIT*SLOW/Cown)}',
     '.ic V(electron)={Vtop} V(positron)={Vtop}',
     '.tran 0 {12*SLOW/f0} 0 {SLOW/f0/400} uic','.options method=trap reltol=1e-6 plotwinsize=0'])
    y=460
    for i,(n,sg) in enumerate((('electron','1+grip'),('positron','1-grip'))):
        x=80+i*640
        s.sym('c',x,y+16,'C%d'%(i+1),'{Cown}'); s.wire((x,y),(x,y+16)); s.wire((x,y+80),(x,y+96)); gnd(s,x,y+96)
        s.wire((x,y),(x+160,y)); s.flag(x,y,n)
        s.wire((x+160,y),(x+160,y+16)); s.sym('wind',x+192,y+48,'X%d'%(i+1),None,'n={%s}'%sg)
        s.wire((x+160,y+80),(x+160,y+96)); gnd(s,x+160,y+96)
        s.wire((x+224,y+16),(x+224,y),(x+352,y)); s.wire((x+224,y+80),(x+224,y+96)); gnd(s,x+224,y+96)
        s.sym('l',x+352,y,'L%d'%(i+1),'{Lown}'); s.wire((x+352,y+80),(x+352,y+96)); gnd(s,x+352,y+96)
    notes(s,0,640,[('Look at','V(electron) and V(positron). One full swing takes 1/f0. With volts = 0.2 of the weight the two beats part: one 20 % slower, one 20 % faster.'),
     ('Put in by hand','the weight (it sets coil and capacitor) and the charge. Volts per ampere, 4108 ohm, is a choice of scale and no finding.'),
     ('Energy','the tank holds one count and keeps it, half in the coil and half in the capacitor on average. One count is worth h x beat: 511 keV for an electron at 0 V.'),
     ('Holds for','a particle at rest seen from outside, over times longer than a beat. Lumped, lossless, small signal. It cannot move: that takes the line of sheets 1 to 9.'),
     ('Light has no such sheet','without weight there is nothing at rest.')])
    s.write()
# ================================================================================================ 1
def b1():
    s=Sheet('1-rest-beat-and-pace',2200,1100)
    head(s,'1. Rest beat and pace',0,0,['.param fref={ftest/1.25}','.ac lin 401 {0.02*fref/SLOW} {3*fref/SLOW}','.options meascplxfmt=cartesian',
      '.meas ac restbeat WHEN re(2-(V(p)+V(n))/V(m))=0'])
    y=460; x=400
    s.sym('v',80,y-32,'V1','AC 1'); gnd(s,80,y+64); s.sym('rh',128,y-32,'R1','{Zown}'); s.wire((80,y-32),(128,y-32)); s.wire((208,y-32),(x-64,y-32))
    s.wire((x-64,y+32),(272,y+32),(272,y+64)); res(s,272,y+64,'R2','{Zown}')
    X=chain(s,x,y,[('line5','X1',None),('line1','X2',None),('line1','X3',None),('line5','X4',None),('dummyr','X5',None)],256,{0:('p',None),1:('m',None),2:('n',None)})
    energy(s,X+160,y-32)
    notes(s,0,700,[('Look at','the trace  2-(V(p)+V(n))/V(m)  (three places next to each other on line A). It is (2 pi dx/c)^2 (f^2 - f0^2), exactly, at every f.'),
     ('','Where it crosses nought is the rest beat. How steeply it climbs is light\'s pace. Below the crossing no wave runs, above it one does.'),
     ('Put in by hand','the weight, light\'s pace.   Comes out: both again, from one trace, so weight and inertia are one setting (measured equal to 4 parts in 10 million, 2005). With particle-light.txt "restbeat" fails in the log: light has none.'),
     ('Energy','.ac: what the source gives runs into the dummy load. Nothing stays.'),
     ('Holds for','a line of lumps, dx = a quarter of the particle\'s width. Lossless but for the dummy load, small signal. Rung: consistency.')])
    s.write()
# ================================================================================================ 2 and 9
def b2():
    s=Sheet('2-push-with-energy-books',2800,1300)
    head(s,'2 and 9. Push it with a voltage step, and keep the energy books',0,0,['.param jump={5/12*Vunit}     ; 212.9 kV for the electron: takes it from 0.6 to 0.8 of light\'s pace',
      '.tran 0 {230*TICK} 0 {0.08*TICK} uic','.options method=trap reltol=1e-5 abstol=1e-9 vntol=1e-4 trtol=7 plotwinsize=0'])
    y=440; r1=[('dummyl','XL',None),('meter','XM0',None),('launch','XS','late=56 long=14'),('meter','XM1',None),('line20','X1',None),('line20','X2',None),('line20','X3',None),('meter','XM2',None)]
    X=chain(s,80,y,r1,192,{6:('before',None)})
    for i,n in((1,'Eleft'),(3,'Egiven'),(7,'Estep')): s.wire((80+192*i,y+64),(80+192*i,y+112)); s.flag(80+192*i,y+112,n)
    for dy,n in((-32,'ja'),(32,'jb')): s.wire((X+64,y+dy),(X+96,y+dy)); s.flag(X+96,y+dy,n)
    y2=700; x2=272
    for dy,n in((-32,'ja'),(32,'jb')): s.wire((x2-96,y2+dy),(x2-64,y2+dy)); s.flag(x2-96,y2+dy,n)
    v='volts={jump}'
    X=chain(s,x2,y2,[('line20','X4',v),('line20','X5',v),('line20','X6',v),('meter','XM3',None),('dummyr','XR',v)],192,{2:('after',None)}); s.wire((x2+192*3,y2+64),(x2+192*3,y2+112)); s.flag(x2+192*3,y2+112,'Ethru')
    energy(s,X+176,y2-48)
    y3=880
    for i,(n,e) in enumerate((('given','V(Egiven)-V(Eleft)'),('back','-V(Eleft)'),('through','V(Ethru)'),('on_line','V(Jstore)'),('gap','V(Egiven)-V(Ethru)-V(Jstore)'))): worked(s,80+i*420,y3,'B%d'%(i+1),n,e)
    notes(s,0,1040,[('Look at','V(before), V(after): the burst. Then V(given), V(through), V(back), V(on_line), V(gap): 1 V = one count.'),
     ('Try','turn the particle round: on the LAUNCH block swap its two left wires and its two right wires (a with b). The same burst is now a positron and the same step stops it.'),
     ('Put in by hand','weight, charge, light\'s pace.   Comes out: the new pace (0.8) and which way each charge is pushed.'),
     ('Energy','given = through + back. On this line one volt on the meters is one count. Real energy = count x h x beat, so behind the step each count moves with 212.9 keV more. The supply that holds the step pays it.'),
     ('Holds for','lumps of a quarter width (pace right to 1 %), lossless, small signal: the burst does not bend the line. The step is sharp, so 4 % comes back: a gentle slope sends nothing back.')])
    s.write()
# ================================================================================================ 3
def b3():
    s=Sheet('3-breakdown',2400,1200)
    head(s,'3. Breakdown (hi-pot): how much voltage until it conducts',0,0,['.param against={2*min(1,max(0,charge+1))-1}    ; the sign that pushes against the particle','.param push={against*kick*Vunit}      ; kick = volts across the step, in units of weight / charge',
      '.step param kick 0 3.2 0.05','.param kick=2.5','.ac lin 3 {0.999*ftest/SLOW} {1.001*ftest/SLOW}   ; the middle one counts. Three, so that .meas has a stretch to read from','.options meascplxfmt=cartesian',
      '.meas ac passed FIND re(V(oa)*conj(I(VA2))+V(ob)*conj(I(VB2)))*Zown/(2*Rwave*cos(PHhalf)) AT={ftest/SLOW}'])
    y=520; x=80
    chain(s,x,y,[('matchl','XL',None),('tone','XS',None),('line20','X1',None),('line20','X2','volts={push}')],192)
    xr=x+192*3+64
    for dy,n,o in((-32,'VA2','oa'),(32,'VB2','ob')): s.wire((xr,y+dy),(xr+64,y+dy)); s.sym('am',xr+64,y+dy,n); s.wire((xr+128,y+dy),(xr+192,y+dy)); s.wire((xr+192,y+dy),(xr+256,y+dy)); s.flag(xr+192,y+dy,o)
    s.sym('matchr',xr+320,y,'XR',None,'volts={push}'); energy(s,xr+480,y-48)
    notes(s,0,680,[('Look at','the .meas line "passed" against kick (right-click the log, Plot .step\'ed .meas data): the share of the wave\'s power that gets through.'),
     ('','0 to 1/4: it slows down but passes. 1/4 to 9/4: blocked, a little leaks through, less the thicker the blocked part. Past 9/4: it conducts again.'),
     ('','The blocked span is 2 weights / charge wide: 1.022 million volts for the electron. Past it the line passes the wave as the crossed one (positrons): pairs.'),
     ('Put in by hand','weight and charge.   Comes out: a breakdown voltage of twice the weight, not once.'),
     ('Energy','.ac: given = passed + sent back, at every kick. In a real breakdown the supply pays 1.022 MeV for each pair.'),
     ('Holds for','lumps of a quarter width, lossless, small signal, a sharp step. Not for the proton: its inside gives way at 145 MeV, far below 1.9 billion volts. A steady breakdown of empty space has not been seen yet.')])
    s.write()
# ================================================================================================ 4, 5
def ring(s,x,y,joint,src,td):
    """line closed on itself: source, line, joint. returns nothing; the net 'ring' is where to look"""
    s.sym('t',x+320,y,'T1','Td={%s} Z0={Zown}'%td); s.wire((x+256,y+16),(x+256,y+48)); gnd(s,x+256,y+48); s.wire((x+384,y+16),(x+384,y+48)); gnd(s,x+384,y+48)
def b4():
    s=Sheet('4-whole-charge',1900,1100)
    head(s,'4. Whole charge: a line whose lap is one h/e',0,0,['.param lap={Pl/Qe}     ; volt-seconds once round: 4.1357e-15 V s','.param hold=1          ; volts that push the phase round',
      '.param slow4={hold*Qe/Pl}     ; hertz on this sheet read as whole charges','.param leak=0.02       ; share of the swing lost on each lap, so that the peaks end somewhere','.ac lin 1281 0.02 3.22'])
    y=540
    s.sym('rh',160,y,'R1','{leak*Zown}')      # source of the wave: series volts and shunt amperes together, so it runs one way
    s.wire((240,y),(304,y)); s.sym('vh',304,y,'V1','AC -1'); s.wire((368,y),(432,y)); s.wire((432,y),(512,y)); s.wire((512,y),(640,y)); s.flag(512,y,'ring')
    s.sym('i',432,y,'I1','AC {-1/Zown}'); gnd(s,432,y+96)
    s.sym('t',704,y+16,'T1','Td={lap/hold*slow4} Z0={Zown}'); s.wire((640,y+32),(640,y+64)); gnd(s,640,y+64); s.wire((768,y+32),(768,y+64)); gnd(s,768,y+64)
    s.wire((768,y),(832,y),(832,y-128),(80,y-128),(80,y)); s.wire((80,y),(160,y)); s.sym('r',80,y,'R2','{Zown/leak}'); gnd(s,80,y+80)
    notes(s,0,720,[('Look at','V(ring). The bottom axis reads as charge, in whole charges. It rings at 0, 1, 2, 3 and nowhere else: a third or a half of a charge does not close on itself.'),
     ('Put in by hand','that the ring closes after one h/e. Told that, only whole charges fit. Nobody has told us why it closes: a circuit that closes by itself would be news.'),
     ('Thirds','quarks carry thirds. Alone they do not fit, three together do (2/3 + 2/3 - 1/3 = 1): the lap has to be shared by three. See sheet 12.'),
     ('Measured','electron and proton charge equal and opposite to 1 part in 10^21. Neutrons and neutrinos: 0.'),
     ('Energy','a count n held at 1 V is worth n eV and beats at n x 241.8 THz. What leaks on each lap the source pays.'),
     ('Holds for','a distributed line, small signal, slowed 2.418e14 times. The same sheet for every particle: only the count differs. Rung: consistency.')])
    s.write()
def b5():
    s=Sheet('5-half-turn',1900,1100)
    head(s,'5. Half turn: does it come back upright?',0,0,['.param joint={cos(3.141592653589793*half_units)}     ; -1: the two wires cross where the ring closes. 1: they do not','.tran 0 4.5 0 2m uic','.options method=trap reltol=1e-6 plotwinsize=0'])
    y=500
    s.sym('pulse1',272,y,'XP',None,'Z={Zown} mid=0.3 wide=0.03'); s.wire((336,y),(464,y)); s.wire((464,y),(576,y)); s.flag(464,y,'ring')
    s.sym('t',640,y+16,'T1','Td=1 Z0={Zown}'); s.wire((576,y+32),(576,y+64)); gnd(s,576,y+64); s.wire((704,y+32),(704,y+64)); gnd(s,704,y+64)
    s.wire((704,y),(800,y)); s.sym('wind',832,y+32,'XJ',None,'n={joint}'); s.wire((800,y+64),(800,y+80)); gnd(s,800,y+80); s.wire((864,y+64),(864,y+80)); gnd(s,864,y+80)
    s.wire((864,y),(912,y),(912,y-128),(144,y-128),(144,y),(208,y))
    notes(s,0,680,[('Look at','V(ring). One second is one whole turn of the particle, 360 degrees. Electron, proton, neutrino: the pulse comes back upside down after one turn and upright after two. Light: upright after one.'),
     ('Put in by hand','the crossing of the two wires (half_units = 1 or 2 in the particle\'s file).   Comes out: the notes of such a ring lie at half counts (1/2, 3/2), so the least spin is half a unit.'),
     ('Measured','neutrons turned once come back with their sign turned: the pattern repeats after 720 degrees (704 +- 38 in the first test, 1975).'),
     ('Energy','the pulse keeps what it was given, lap after lap.'),
     ('Holds for','a distributed line without loss, small signal. The lap is an angle here, not a length. Rung: consistency.')])
    s.write()
# ================================================================================================ 6
def b6():
    s=Sheet('6-magnet',2200,1300)
    head(s,'6. Magnet: how strongly it turns in a field',0,0,['.param Bpair={Pl/(TwoPi*Qe*width*width)}      ; 4.414e9 tesla for the electron','.param field={0.1*Bpair}','.ac lin 2401 {0.95*ftest/1.25/SLOW} {1.45*ftest/1.25/SLOW}'])
    for r,(y,sg,nm) in enumerate(((480,'field','up'),(780,'-field','down'))):
        it=[('dummyl','XL%d'%r,None)]+[('field20','X%d%d'%(r,i),'from=%d tesla={%s}'%(-60+20*i,sg)) for i in range(6)]+[('dummyr','XR%d'%r,None)]
        chain(s,80,y,it,224,{3:(nm,None)}); xi=80+224*3+112       # the drive: one ampere into line A in the middle
        s.wire((xi,y-32),(xi,y-80)); s.sym('i',xi,y-176,'I%d'%r,'AC 1'); s.wire((xi,y-176),(xi+112,y-176),(xi+112,y-160)); gnd(s,xi+112,y-160)
    energy(s,80+224*7+160,480-48)
    notes(s,0,920,[('Look at','V(up) and V(down): the same line in a field and in the opposite field. The peaks are its notes.'),
     ('','First note up = 1.0000 f0, first note down = 1.0954 f0: turning the spin over. First to second note up (1.0000 to 1.1832): two steps of the orbit.'),
     ('','In f squared the spin step is 0.2 and one orbit step is 0.2. Their ratio is half the magnet\'s strength: g/2 = 1.000.'),
     ('Put in by hand','weight, charge, two lines.   Comes out without tuning: strength 2 (Dirac, 1928). Not in it: the 0.00116 more that is measured. That is light\'s own load on the electron.'),
     ('Measured','electron 1.00116. Proton 2.7928, so this circuit FAILS for the proton: it has parts inside. Neutrino and light: no answer to the field, as here.'),
     ('Energy','.ac: the source pays, the dummy loads take. The magnet does no work.'),
     ('Holds for','lumps of a quarter width, lossless, small signal. The field is a tenth of 4.4 billion tesla, to see the steps apart. Their ratio does not depend on it.')])
    s.write()
def _gnd2(s,x,y): s.wire((x,y),(x+64,y),(x+64,y+16)); s.flag(x+64,y+16,'0')

# ================================================================================================ 7
def stub(s,x,y,d,name): s.wire((x,y),(x+32*d,y)); s.flag(x+32*d,y,name)
def b7(N=6):
    s=Sheet('7-two-alike',2400,1700)
    head(s,'7. Two alike: can both be in one place?',0,0,['.param pitch={1000*width}','.param Cs={pitch/(Zown*Cl)*SLOW}   Ls={pitch*Zown/Cl*SLOW}','.param fs={Cl/(TwoPi*pitch)/SLOW}','.param half={sqrt(0.5)}','.ac lin 3001 {0.3*fs} {2.2*fs}'])
    # the sheet: across = place of one, up = place of the other. Only the half with one <= other is there, the rest is its mirror picture
    X=lambda i:140+64*i; Y=lambda j:860-64*j
    for j in range(1,N+1):
        for i in range(1,j+1):
            x,y=X(i),Y(j)
            s.sym('diag' if i==j else 'site',x,y,('XD%d'%i) if i==j else 'XS%d%d'%(i,j),None,'capa={Cs} coil={Ls}')
            if i==1: s.flag(x-32,y,'shake' if j==3 else '0')
            if j==N: s.flag(x,y-32,'0')
    s.flag(X(1)+32,Y(4),'look'); s.sym('v',60,Y(3)+80,'V1','AC 1'); s.flag(60,Y(3)+80,'shake'); gnd(s,60,Y(3)+176)
    s.note(X(1)-120,Y(1)+70,'across: place of the one, 1 to 6.  up: place of the other.  Squares: both in one place'); s.note(X(1)-120,Y(1)+106,'(that line is a short when swap_sign = -1, open when it is +1)')
    # the 50/50 coupler, both particles through it
    x0=1000; ys=(500,740)
    for k,(n,v) in enumerate((('i11','0'),('i12','AC {half}'),('i21','AC {half*swap_sign}'),('i22','0'))): s.sym('v',x0+(0,110,310,560)[k],480,'V%d'%(k+2),v); s.flag(x0+(0,110,310,560)[k],480,n); gnd(s,x0+(0,110,310,560)[k],576)
    for k,(kx,y,p,q,a,b,nm) in enumerate(((1800,500,'i11','i21','m11','m21','XA1'),(1800,740,'i12','i22','m12','m22','XA2'),(2100,500,'m11','m12','o11','o12','XB1'),(2100,740,'m21','m22','o21','o22','XB2'))):
        s.sym('resolver',kx,y,nm,None,'angle=45'); stub(s,kx-64,y-32,-1,p); stub(s,kx-64,y+32,-1,q); stub(s,kx+64,y-32,1,a); stub(s,kx+64,y+32,1,b)
    for k,n in enumerate(('o11','o12','o21','o22')): s.flag(x0+110*k,700,n); res(s,x0+110*k,700,'R%d'%(k+1),'1')
    s.note(1000,410,'a 50/50 coupler, one particle into each side. i12: the one in side 1, the other in side 2'); s.note(1500,410,'')
    notes(s,0,1000,[('Look at','1. V(look): the first peak of the sheet. f squared stands for energy. Electrons 1.268, light 0.536 (in units of fs squared): two electrons cannot both take the lowest swing, so the pair needs 2.4 times as much (5/2 on a sheet without lumps).'),
     ('','2. abs(V(o11))**2+abs(V(o22))**2 = chance that both leave by the same side. Light 1, electrons 0, by chance 0.5. Measured: light goes together (1987), electrons keep apart, by 45 +- 5 % of the full effect (2013, the two sources were not quite alike).'),
     ('Put in by hand','the sign on a swap (swap_sign), and that it goes on one wave shared by the two.   Comes out: a short on the line where both would be in one place.'),
     ('In EE words','electrons are the odd (differential) mode of the pair and see a virtual ground there, reflection -1. Light is the even (common) mode and sees an open, reflection +1.'),
     ('Not a layout','the sheet has two axes because there are two particles. It is not a drawing of space: one place on it means "one is here and the other there".'),
     ('Energy','.ac: the source pays, the four resistors take it. The sheet is lossless and holds what it has.'),
     ('Holds for','slow particles in a box of 6 places, lumped, lossless, small signal, no force between them. For light the sheet shows the sharing only: its energy goes with f, not f squared. Rung: consistency.')])
    s.write()
# ================================================================================================ 8
def b8():
    s=Sheet('8-linked-pairs',2400,1500)
    head(s,'8. Linked pairs: two stations, laid out in space and laid out as four lines',0,0,['.param a1=0 a2={90/half_units} b1={45/half_units} b2={135/half_units}      ; the four knob settings, degrees. An answer turns half_units times as fast as its knob','.tran 0 1 0 0.2m uic','.options plotwinsize=0','.meas tran S_dial FIND V(mean) AT=1','.meas tran S_lines FIND V(Slines) AT=1'])
    s.sym('b',80,480,'B1','V=time'); s.flag(80,480,'dial'); gnd(s,80,576)
    for k,(n,p,f) in enumerate((('A1','half_units*a1',1),('A2','half_units*a2',1),('B1','half_units*b1',-1),('B2','half_units*b2',-1))):
        y=460+136*k; s.sym('station',360,y,'XS'+n,None,'knob={%s} flip=%d'%(p,f)); stub(s,296,y,-1,'dial'); stub(s,424,y,1,n)
    s.sym('b',640,480,'B2','V=-(V(A1)*(V(B1)-V(B2))+V(A2)*(V(B1)+V(B2)))'); s.flag(640,480,'Sdial'); gnd(s,640,576)
    s.sym('b',640,720,'B3','I=-V(Sdial)'); s.wire((640,720),(880,720)); s.flag(880,720,'mean'); s.wire((640,816),(640,832)); gnd(s,640,832); s.sym('c',880,736,'C1','1'); s.wire((880,720),(880,736)); s.wire((880,800),(880,832)); gnd(s,880,832)
    for k,(p,r) in enumerate((('a1','b1'),('a1','b2'),('a2','b1'),('a2','b2'))):
        y=460+136*k; s.sym('linked4',1480,y,'XL%d'%(k+1),None,'one={%s} two={%s}'%(p,r)); stub(s,1544,y,1,'E%d'%(k+1)); s.sym('r',1700+90*k,720,'R%d'%(k+1),'1'); s.flag(1700+90*k,720,'E%d'%(k+1)); gnd(s,1700+90*k,800)
    s.sym('b',1760,480,'B4','V=-(V(E1)-V(E2)+V(E3)+V(E4))'); s.flag(1760,480,'Slines'); gnd(s,1760,576)
    s.note(240,360,'laid out in space: each station sees the dial and its own knob, nothing else'); s.note(1300,360,'four lines, one for each pair of answers')
    notes(s,0,980,[('Look at','V(Sdial) stays at 2 all the way round the dial, V(mean) ends at 2.000, V(Slines) = 2.828. Turn a knob (change b1 or b2) and V(Sdial) drops to -2 on part of the dial. It is never anything but +2 or -2.'),
     ('Measured','2.0747 +- 0.0033, between two electric circuits 30 meters apart (superconducting, 2023). Above 2, so the left circuit FAILS, whatever its parts are.'),
     ('Why','at each instant one of B1-B2 and B1+B2 is nought and the other +-2, and A1, A2 are +-1. The average of +2 and -2 cannot pass 2. This rests on: each station answers from the dial and its own knob, every pair is counted, knobs are free.'),
     ('The right one passes','but look inside LINKED4: each knob turns two resolvers, one for each thing the OTHER side can find. It is a circuit for the pair as a whole. Its four lines are not places.'),
     ('Way out in space','one more wire that carries a knob\'s setting to the other station. It would have to be faster than light, and nobody could send a message on it.'),
     ('Put in by hand','the shared wave of the pair. Goes for electrons, light and any other particle alike: only the speed of the knob differs.'),
     ('Energy','no part of the link carries energy from station to station. Left: ideal sources. Right: 1 W in, 1 W into the four loads.'),
     ('Holds for','lumped, right side lossless. SPICE wires have no delay at all, so SPICE by itself does not forbid the extra wire: the ruler and the clock do.')])
    s.write()
# ================================================================================================ 10
def b10():
    s=Sheet('10-hydrogen',2000,1200)
    head(s,'10. Hydrogen: the electron\'s line round a proton',0,0,['.param reach={4000*width}      ; how far out the line goes: 29 times hydrogen\'s own size','.param steps=50 grade=5         ; fifty stretches, finer near the middle','.ac lin 6000 {3e14/SLOW} {4.2e15/SLOW}'],swap=False)
    y=480; it=[('atom10','X0','from=0'),('atom10','X1','from=10'),('kick','XK','turn=-1'),('atom10','X2','from=20'),('atom10','X3','from=30'),('atom10','X4','from=40')]
    it=[('atom10','X0','from=0'),('atom10','X1','from=10'),('kick','XK','turn=-1'),('atom10','X2','from=20'),('atom10','X3','from=30'),('atom10','X4','from=40')]
    X=chain(s,200,y,it,224,{2:('ring',None)}); s.wire((136,y-32),(104,y-32)); s.sym('r',104,y-32,'R1','1e15'); gnd(s,104,y+48)
    s.wire((136,y+32),(136,y+80)); gnd(s,136,y+80)
    s.wire((X+64,y-32),(X+128,y-32)); gnd(s,X+128,y-32); s.wire((X+64,y+32),(X+64,y+80)); s.sym('r',X+64,y+80,'R2','1e15'); gnd(s,X+64,y+160)
    s.note(160,y-110,'middle: the proton sits here'); s.note(X-60,y-110,'far out')
    notes(s,0,760,[('Look at','V(ring). The peaks are hydrogen\'s levels: hertz x SLOW x h = energy. 3.294e15, 8.25e14 and 3.67e14 Hz, so 13.62, 3.41 and 1.52 eV. Measured: 13.598, 3.400, 1.511, for a proton that is not held still.'),
     ('','The needles about 2,000 times lower are free electrons in the box, not levels.'),
     ('Put in by hand','the electron\'s weight, 1/137 (how strongly one charge grips light), one line shorted at the middle.   Comes out: the ladder 1, 1/4, 1/9 and its height, alpha^2/2 of the weight.'),
     ('Lumps','fifty stretches read 0.13 % high, a hundred 0.03 %, two hundred 0.01 %: it settles on 13.606 (a proton held still).'),
     ('Energy','to pull the electron out takes 13.6 eV, which whoever pulls has to pay. The circuit is held at minus the rest voltage (-511 kV), so what beats here is the bond alone. The line keeps what it holds.'),
     ('Holds for','lumped, lossless, small signal, waves equal on all sides (s waves), proton held still and without size. Rung: consistency. The rule is known since 1913, the equation since 1928.')])
    s.write()
# ================================================================================================ 11
def b11():
    s=Sheet('11-neutrinos-that-swap',2200,1300)
    y=head(s,'11. Three neutrinos that swap',0,0,['.param n12=33.44 n23=43.28 n13=8.56 nd=212      ; the winding, degrees. Measured','.param m21=7.388e-5 m31=2.509e-3               ; differences of the weights squared, eV^2. Measured','.param per={1e-6*Qe/(2*Pl*Cl)}                ; turns of slip for each eV^2 and km/GeV: 0.4033','.param anti=1                                   ; 1 neutrino, -1 antineutrino','.ac dec 300 10 1e5'],swap=False)
    s.cmds=None
    y0=560; six=[-80+32*i for i in range(6)]; x1=420; x2=1300
    s.sym('mixer',x1,y0,'XA'); s.sym('unmix',x2,y0,'XB')
    s.sym('v',80,y0+80,'V1','AC 1'); s.sym('v',200,y0+80,'V2','AC {anti} -90'); gnd(s,80,y0+176); gnd(s,200,y0+176)
    s.flag(80,y0+80,'sx'); s.flag(200,y0+80,'sy')
    for k,yy in enumerate(six):
        if k==0: stub(s,x1-64,y0+yy,-1,'sx')
        elif k==1: stub(s,x1-64,y0+yy,-1,'sy')
        else: stub(s,x1-64,y0+yy,-1,'0')
        stub(s,x1+64,y0+yy,1,'p%d'%(k+1)); stub(s,x2-64,y0+yy,-1,'q%d'%(k+1))
        stub(s,x2+64,y0+yy,1,('ex','ey','mx','my','tx','ty')[k])
    for k in range(6):
        col=k//2; xx=660+col*170; yy=y0-60+ (k%2)*120
        td=('1n','{per*m21}','{per*m31}')[col]
        s.sym('t',xx+30,yy,'T%d'%(k+1),'Td=%s Z0=1'%td)
        s.wire((xx-34,yy-16),(xx-34,yy-40)); s.flag(xx-34,yy-40,'p%d'%(k+1)); s.wire((xx+94,yy-16),(xx+94,yy-40)); s.flag(xx+94,yy-40,'q%d'%(k+1))
        gnd(s,xx-34,yy+16); gnd(s,xx+94,yy+16)
    for k,n in enumerate(('ex','ey','mx','my','tx','ty')): s.sym('r',1560+80*k,y0-60,'R%d'%(k+1),'1'); s.flag(1560+80*k,y0-60,n); gnd(s,1560+80*k,y0+20)
    notes(s,0,860,[('Look at','abs(V(ex))**2, abs(V(mx))**2, abs(V(tx))**2: the chance to find an electron, muon or tau neutrino when an electron neutrino set out. The bottom axis is distance over energy: 1 Hz = 1 km/GeV.'),
     ('','Reactors at 1.6 km: 500 km/GeV, the first small dip, 0.91. At 53 km: 15,000 km/GeV, the deep one, about 0.2. The winding turns 3 lines into 3 others, the lines run at slightly different pace, the second winding turns back.'),
     ('Put in by hand','three angles, one phase, two differences.   Comes out: every distance and every energy from the same six numbers. Neutrino and antineutrino differ only by anti (sheet drawn for the electron\'s kind: there they agree; move V1 and V2 to mx, my to see a difference).'),
     ('Energy','what goes in at the left (1 W) comes out in the three loads, at every point of the sweep. The three lines carry the same energy, only the beat of the slip differs.'),
     ('Holds for','distributed lines, lossless, small signal, no matter on the way, all three keep in step (not true for light from far supernovas). Rung: consistency.')])
    s.write()
# ================================================================================================ 12
def b12():
    s=Sheet('12-inside-a-proton',2200,1300)
    head(s,'12. Inside a proton: three waves without weight, shut in a ball',0,0,['.param ball=1.7185e-15          ; m, the radius. The one setting, chosen so that the sum is a proton\'s weight','.param cells=20 wall=100        ; twenty stretches inside, then wall','.ac lin 4000 {0.5*Cl/(TwoPi*ball)/SLOW} {9*Cl/(TwoPi*ball)/SLOW}'],part='proton',swap=False)
    y=480; X=chain(s,200,y,[('bag10','X0','from=0'),('kick','XK','turn=1'),('bag10','X1','from=10'),('bag10','X2','from=20'),('bag10','X3','from=30'),('bag10','X4','from=40')],224,{1:('ring',None)})
    s.wire((136,y-32),(104,y-32)); s.sym('r',104,y-32,'R1','1e15'); gnd(s,104,y+48); s.wire((136,y+32),(136,y+80)); gnd(s,136,y+80)
    s.wire((X+64,y-32),(X+128,y-32)); gnd(s,X+128,y-32); s.wire((X+64,y+32),(X+64,y+80)); s.sym('r',X+64,y+80,'R2','1e15'); gnd(s,X+64,y+160)
    s.note(160,y-110,'middle of the ball'); s.note(200+224*2-60,y-110,'inside, tie nought'); s.note(200+224*3-60,y-110,'wall, tie 100')
    notes(s,0,760,[('Look at','V(ring). First note 5.63e22 Hz = 2.03 in units of c/(2 pi ball) (2.0428 without lumps). Three waves on it hold 704 MeV, the push of the wall 235 MeV: 938 MeV.'),
     ('Put in by hand','a wall that color cannot cross, three phases that sum to nought, thirds of charge (2/3, 2/3, -1/3), one radius.'),
     ('Comes out','three quarters of the weight is moving waves and one quarter wall, whatever the radius. Not one gram of it is the weight of a part.'),
     ('Fails','with the radius set by the weight, the magnet comes out 3.31 (measured 2.7928) and the charge\'s size 1.25 fm (measured 0.84): 18 % and 49 % off. A rough inside, right in kind only.'),
     ('Energy','in: 938 MeV to make one (twice that, for it is made with its opposite). Stored: 704 in the waves, 235 in the wall. Out: nothing, it lasts.'),
     ('Holds for','lumped, lossless, small signal, parts without weight, a sharp wall. Why the wall is there is not in the circuit: three wires that must sum to nought are told, not grown.')])
    s.write()
# ================================================================================================ the cell, drawn open
def cell():
    s=Sheet('0b-one-stretch-drawn-open',2000,1300)
    head(s,'0b. One stretch of the line, drawn open: two coils, two capacitors, two windings',0,0,['.param volts=0       ; light\'s voltage, real volts. Try {0.2*Vunit}',
      '.param tie={TwoPi*f0*dx/Cl} port={TwoPi*Qe*charge*volts*dx/(Pl*Cl)}','.param Lx={dx*Zown/Cl*SLOW} Cx={dx/(Zown*Cl)*SLOW}','.ic V(a)={sqrt(2*UNIT*SLOW/Cx)} V(a_block)={sqrt(2*UNIT*SLOW/Cx)}','.tran 0 {12*SLOW/f0} 0 {SLOW/f0/400} uic','.options method=trap reltol=1e-6 plotwinsize=0'])
    a,b=480,800
    s.wire((80,a),(160,a)); s.wire((160,a),(288,a)); s.wire((288,a),(480,a)); s.flag(80,a,'a'); s.sym('c',160,a,'CA','{Cx}'); gnd(s,160,a+64)
    s.wire((288,a),(288,608)); s.sym('wind',320,640,'XT1',None,'n={tie+port}'); s.wire((288,672),(288,688)); gnd(s,288,688)
    s.wire((80,b),(160,b)); s.flag(80,b,'b'); s.sym('lh',160,b,'LB','{Lx}'); s.wire((240,b),(352,b),(352,672)); s.wire((352,608),(352,560),(448,560),(448,b)); s.wire((448,b),(560,b)); s.wire((560,b),(640,b)); s.wire((640,b),(960,b)); s.flag(960,b,'b')
    s.sym('c',560,b,'CB','{Cx}'); gnd(s,560,b+64)
    s.sym('lh',480,a,'LA','{Lx}'); s.wire((560,a),(752,a),(752,608)); s.wire((640,b),(640,608),(688,608)); s.sym('wind2',720,640,'XT2',None,'n={tie-port}'); s.wire((688,672),(688,688)); gnd(s,688,688)
    s.wire((752,672),(880,672),(880,a),(960,a)); s.flag(960,a,'a')
    s.note(40,a-60,'line A'); s.note(40,b+90,'line B')
    # the same as a block from the library
    s.sym('line1',1300,640,'X1',None,'volts={volts}'); stub(s,1236,608,-1,'a_block'); stub(s,1236,672,-1,'b_block'); stub(s,1364,608,1,'a_block'); stub(s,1364,672,1,'b_block'); s.note(1180,540,'the same stretch as a block'); energy(s,1560,608)
    notes(s,0,960,[('Look at','V(a): an electron at rest. V(b): what a positron at rest would swing on, silent here. V(a)-V(a_block) = 0: the drawing and the block are the same circuit.'),
     ('How it works','line A\'s capacitor feeds line B\'s coil through one winding, line B\'s capacitor feeds line A\'s coil through the other. Both windings step down by dx over the particle\'s width. That is the weight.'),
     ('','Light\'s voltage steps one winding up and the other down. That is the charge. With no winding at all the two lines run alone, as light\'s two sideways waves do.'),
     ('Why the ends are joined','right end tied to left end (same names) means: the same everywhere along the line, so nothing moves. Put stretches in a row instead and the electron can run: sheets 1 to 9.'),
     ('Put in by hand','the ratio of the windings, which is the weight. The two-line build itself is Dirac\'s equation of 1928 for one direction, in coils and capacitors.'),
     ('Energy','one count, kept. Lumped, lossless, small signal.')])
    s.write()
def b13():
    s=Sheet('13-three-drawings-one-echo',2300,1500)
    y0=head(s,'13. Three drawings of one width of line, told apart by their echo',0,0,['.param fref={ftest/1.25}','.ac lin 301 {0.01*fref/SLOW} {3.01*fref/SLOW}','.options meascplxfmt=cartesian',
      '\n'.join('.meas ac %s%s FIND mag(V(a%d)-1)**2+mag(V(b%d))**2 AT={%s*fref/SLOW}'%(n,t,k,k,x) for k,n in((1,'electron'),(2,'coil'),(3,'volts')) for t,x in(('_slow','0.01'),('_rest','1'),('_twice','2')))])
    for k,(y,kind,line,txt) in enumerate(((760,'onewidth','up=1 dn=1','the electron: both windings turned the same way'),(980,'coilwidth',None,'a plain coil to ground at every place'),(1200,'onewidth','up=1 dn=-1','one winding the other way round: a voltage, no weight')),1):
        s.note(860,y-10,txt); s.sym('v',80,y-32,'V%d'%k,'AC 2'); gnd(s,80,y+64); s.sym('rh',128,y-32,'Rs%d'%k,'{Zown}'); s.wire((80,y-32),(128,y-32)); s.wire((208,y-32),(304,y-32)); s.wire((304,y-32),(400,y-32)); s.flag(304,y-32,'a%d'%k)
        s.wire((400,y+32),(304,y+32)); s.wire((304,y+32),(240,y+32),(240,y+48)); s.flag(304,y+32,'b%d'%k); res(s,240,y+48,'Rb%d'%k,'{Zown}')
        s.sym(kind,464,y,'X%d'%k,None,line)
        s.wire((528,y-32),(592,y-32)); s.wire((592,y-32),(720,y-32)); s.flag(592,y-32,'c%d'%k); res(s,720,y-32,'Rc%d'%k,'{Zown}'); s.wire((528,y+32),(592,y+32),(592,y+48)); res(s,592,y+48,'Rd%d'%k,'{Zown}')
    notes(s,0,1390,[('Look at','the share sent back, mag(V(a1)-1)**2+mag(V(b1))**2, and the same with 2 and 3. Beat next to nought, rest beat, twice the rest beat:'),
     ('','electron 58, 50 and 25 percent, on the other line. Plain coil to ground 100, 20 and 2 percent, on the same line. Voltage only: nothing comes back at any beat.'),
     ('Why it matters','the electron and the coil have the same rest beat and the same pace at every beat, so sheet 1 cannot tell them apart. The echo can. In hydrogen the coil gives a splitting of 29.2 GHz where 10.97 is measured (worked out by hand).'),
     ('Put in by hand','one weight, in three different places of the drawing.   Comes out: that a weight is a tie between two lines, and that the same tie with one winding turned is a voltage.'),
     ('Energy','what comes in goes back or goes through, share by share. Lossless, nothing stays.'),
     ('Holds for','a piece one width long (386 fm for an electron) in twenty lumps, small signal. Rung: consistency.')])
    s.write()
if __name__=='__main__':
    for f in (b0,cell,b1,b2,b3,b4,b5,b6,b7,b8,b10,b11,b12,b13): f()
    print('sheets written')
