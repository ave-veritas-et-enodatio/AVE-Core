"""Symbols and LTspice sheets for the materials. The drawing is the circuit: netlists are read back from it."""
import sys; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..')); import sch; sch.KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*2),''); from sch import *
symbols()
four=[(-64,-32,'a1'),(-64,32,'b1'),(64,-32,'a2'),(64,32,'b2')]; leads=[L(-64,-32,-48,-32),L(-64,32,-48,32),L(48,-32,64,-32),L(48,32,64,32)]; box=[R(48,48,-48,-48)]
W=[(0,0,-52,'Bottom',2),(3,0,0,'Center',2),(39,0,52,'Top',2)]; W2=[(0,0,-52,'Bottom',2),(3,0,0,'Center',2)]
arrow=[L(-32,-24,32,-24),L(32,-24,20,-32),L(32,-24,20,-16)]; arrowl=[L(32,-24,-32,-24),L(-32,-24,-20,-32),L(-32,-24,-20,-16)]
asy('vac_row10','X',four,box+leads,'ROW10','ten voxels of the material, light\'s two sideways lines',W,'BLOCK')
asy('vac_cell','X',[(-64,-32,'side1'),(-64,0,'side2'),(-64,32,'push')],box+[L(-64,y,-48,y) for y in(-32,0,32)],'CELL','the smallest piece of the material that repeats, seen by one wave',W,'BLOCK')
asy('vac_burst','X',[(64,-32,'x'),(64,32,'y')],box+leads[2:]+arrow,'BURST','a burst on line x, line y listens',W,'BLOCK')
asy('vac_burstr','X',[(-64,-32,'x'),(-64,32,'y')],box+leads[:2]+arrowl,'BURST','a burst on line x, line y listens',W,'BLOCK')
asy('vac_burstlow','X',[(64,32,'x'),(64,-32,'y')],box+leads[2:]+[L(a,-b,c,-d) for a,b,c,d in((-32,-24,32,-24),(32,-24,20,-32),(32,-24,20,-16))],'BURST','a burst on the lower line',W,'BLOCK')
asy('vac_meter','X',four+[(0,64,'E')],box+leads+[L(0,48,0,64)],'METER','joules that went through, left to right',W2,'BLOCK')
asy('vac_meterm','X',[(64,-32,'a1'),(64,32,'b1'),(-64,-32,'a2'),(-64,32,'b2'),(0,64,'E')],box+leads+[L(0,48,0,64)],'METER','joules that went through, right to left',W2,'BLOCK')
asy('vac_ends','X',[(-64,-32,'x'),(-64,32,'y'),(64,-32,'E'),(64,32,'E2')],box+leads,'ENDS','both lines end in their own ohms. E, E2: joules burnt there',W,'BLOCK')
asy('vac_endsm','X',[(64,-32,'x'),(64,32,'y'),(-64,-32,'E'),(-64,32,'E2')],box+leads,'ENDS','both lines end in their own ohms. E, E2: joules burnt there',W,'BLOCK')
asy('vac_grows','X',[(64,-32,'swing'),(64,0,'keeps'),(64,32,'paid')],box+[L(48,y,64,y) for y in(-32,0,32)],'GROWS','a wave shut in a length that grows',W,'BLOCK')
asy('vac_crowd','X',[(64,-32,'speed1'),(64,32,'mean')],box+leads[2:],'CROWD100','a hundred electrons left alone',W,'BLOCK')
asy('vac_am','V',[(0,0,'+'),(64,0,'-')],[L(0,0,16,0),C(16,-16,48,16),L(48,0,64,0),L(26,6,32,-8),L(32,-8,38,6),L(28,1,36,1)],'0','ammeter: a source of 0 V',[(0,32,-20,'Bottom',2)])
two=[(-64,0,'in'),(64,0,'out')]; box2=[R(48,32,-48,-32),L(-64,0,-48,0),L(48,0,64,0)]; Wt=[(0,0,-36,'Bottom',2),(3,0,0,'Center',2),(39,0,36,'Top',2)]
asy('vac_stages','X',two,box2,'STAGES61','sixty-one stages in a row',Wt,'BLOCK')
asy('vac_bucked','X',two,box2,'BUCKED','two windings that buck each other',Wt,'BLOCK')
asy('vac_charged','X',[(64,0,'J')],[R(48,32,-48,-32),L(48,0,64,0)],'CHARGED','one whole charge on one voxel',Wt,'BLOCK')
RUNS={'M1':'Runs with every file material-<name>.txt but t13-never-repeats.','M2':'Runs with every file material-<name>.txt but t8-long-links and flywheels.','M3':'Runs with every file material-<name>.txt but flywheels.',
 'M4':'Try material-flashes.txt, which jolts the electron. No other file does, so they all give nought (flywheels has no block for this sheet).',
 'M6':'Runs with material- rows, ours, uneven, stretch, t1-leaning, t4-resonant, t7-handed, t11b-four-ports, t12-leaky, t13-never-repeats. The other files have no block for this sheet.'}
def head(s,title,x,y,cmds,part='rows',swap=True):
    s.note(x,y,title,4); y+=80
    s.cmd(x,y,'.include medium.lib'); y+=40
    if part: s.cmd(x,y,'.include material-%s.txt'%part)
    if swap and title[:2] in RUNS: s.note(x+520,y,'Swap this line to run another material. '+RUNS[title[:2]])
    y+=40
    for c in cmds: s.cmd(x,y,c); y+=36*(c.count('\n')+1)+4
    return y
def notes(s,x,y,rows):
    for k,t in rows: s.note(x,y,(k+':  ' if k else '')+t); y+=36*(t.count('\n')+1)+4
def chain(s,x,y,items,dx=192):
    for i,(k,inst,line) in enumerate(items):
        X=x+i*dx; s.sym(k,X,y,inst,None,line)
        if i<len(items)-1:
            for dy in(-32,32): s.wire((X+64,y+dy),(X+dx-64,y+dy))
    return x+(len(items)-1)*dx
def gnd(s,x,y): s.flag(x,y,'0')
def worked(s,x,y,inst,node,expr): s.sym('b',x,y,inst,'V='+expr); gnd(s,x,y+96); s.flag(x,y,node)
WAVE=['.param cells=20                ; how many voxels long the wave is','.param nx=1 ny=0 nz=0          ; which way it runs','.param px=0 py=1 pz=0          ; which way side1 swings. Square to the line above','.param fw={Cl/(cells*width)/SLOW}   ; hertz on this sheet that a smooth line would give']
# ================================================================================================ M0
def m0():
    s=Sheet('M0-one-voxel-drawn-open',2600,1500)
    y=head(s,'M0. One voxel drawn open: three walls, three seams (cubes)',0,0,WAVE[:2]+[WAVE[3],'.param nn={sqrt(nx**2+ny**2+nz**2)} kk={TwoPi/cells}',
      '.param sx={2*sin(kk*nx/nn/2)} sy={2*sin(kk*ny/nn/2)} sz={2*sin(kk*nz/nn/2)}   ; how much two walls differ that face each other across a voxel','.ac lin 1601 {0.3*fw} {1.9*fw}','.options meascplxfmt=cartesian','.meas ac beat WHEN Im(1/V(wy))=0 FALL=1','.meas ac pace PARAM beat/fw'],None,False)
    y0=640
    s.note(0,y0-70,'walls: eps x area / distance')
    for i,q in enumerate('xyz'):
        X=60+i*270; s.flag(X,y0,'w'+q); s.wire((X,y0),(X,y0+16)); s.sym('c',X,y0+16,'C'+q,'{Cwall}'); gnd(s,X,y0+80)
        s.wire((X,y0),(X+112,y0)); s.sym('r',X+112,y0,'R'+q,'{Zpart*1e8}'); gnd(s,X+112,y0+80)
    s.sym('i',900,y0,'I1','AC 1'); s.flag(900,y0,'wy'); gnd(s,900,y0+96)
    s.note(1100,y0-70,'seams: mu x loop / length, each fed by the two pairs of walls that it joins')
    for i,(q,(a,ra),(b,rb)) in enumerate((('x',('z','{sy}'),('y','{-sz}')),('y',('x','{sz}'),('z','{-sx}')),('z',('y','{sx}'),('x','{-sy}')))):
        X=1180+i*480; Y=y0+32
        # two windings one above the other, second sides in series with the seam's coil
        s.sym('wind',X,Y,'X%s1'%q,None,'n='+ra); s.flag(X-32,Y-32,'w'+a); gnd(s,X-32,Y+32)
        s.sym('wind',X,Y+208,'X%s2'%q,None,'n='+rb); s.flag(X-32,Y+176,'w'+b); gnd(s,X-32,Y+240)
        s.wire((X+32,Y+32),(X+32,Y+176)); s.wire((X+32,Y-32),(X+144,Y-32)); s.sym('l',X+144,Y-32,'L'+q,'{Lseam}'); gnd(s,X+144,Y+48)
        s.wire((X+32,Y+240),(X+80,Y+240)); s.sym('r',X+80,Y+240,'Ro'+q,'{Zpart*1e-8}'); gnd(s,X+80,Y+320)
    notes(s,0,1080,[('Look at','V(wy). It rings where the wave fits: 0.99589 of a smooth line\'s beat for a wave 20 voxels long. Make cells 200 and it is 0.99996: light\'s pace, the same in every direction.'),
     ('What is what','a capacitor on every wall between two voxels, a coil round every seam where walls meet, and nothing inside the voxel. The windings carry no size: their ratio only says how far the wave has turned. A net needs them, because every wall works for four seams: 12 a cube, folded into six here.'),
     ('','For a wave straight along x only the wall y and the seam z work, and what is left is one coil and one capacitor for each voxel: the plain ladder of sheet M2.'),
     ('Put in by hand','the voxel\'s width (1e-31 m), 471 ohm at one part, light\'s pace, and Faraday\'s law: a coil round a seam feels the volts round it. That wiring alone makes two sideways waves and no push-pull wave. Comes out: their lag (Yee 1966, Weiland 1977).'),
     ('Energy','.ac: 1 A goes round, nothing is burnt. A wave\'s energy sits half in the walls and half in the seams.'),
     ('Holds for','one voxel is one lump. Lossless, linear, waves longer than about three voxels. Taken for granted: that neighboring coils don\'t feel each other (sheet M2b shows what if).')])
    s.write()
# ================================================================================================ M1
def m1():
    s=Sheet('M1-any-wave-on-one-cell',2600,1240)
    head(s,'M1. Any wave on one cell: how many waves, how fast, does light weigh anything',0,0,WAVE+['.ac lin 1601 {0.3*fw} {1.9*fw}','.options meascplxfmt=cartesian',
      '.meas ac beat1 WHEN Im(1/V(a))=0 FALL=1\n.meas ac pace1 PARAM beat1/fw','.meas ac beat2 WHEN Im(1/V(b))=0 FALL=1\n.meas ac pace2 PARAM beat2/fw','.meas ac beat3 WHEN Im(1/V(c))=0 FALL=1\n.meas ac pushed PARAM beat3/fw'])
    y=820
    for i,(n,t) in enumerate((('a','one sideways swing'),('b','the other one'),('c','push and pull along the way'))):
        x=80+i*640; py=y-32+32*i; s.note(x,y-150,t)
        s.sym('i',x,py,'I%d'%(i+1),'AC 1'); gnd(s,x,py+96); s.wire((x,py),(x+160,py)); s.wire((x+160,py),(x+256,py)); s.flag(x+160,py,n)
        s.sym('cell',x+320,y,'X%d'%(i+1))
        for j in range(3):
            if j!=i: s.wire((x+256,y-32+32*j),(x+240,y-32+32*j)); s.flag(x+240,y-32+32*j,'open%d%d'%(i+1,j+1))
    notes(s,0,990,[('Look at','the log: pace1 and pace2 are the two sideways waves over light on a smooth line. "pushed" fails to be found when no push-pull wave runs, and that is what light needs.'),
     ('','FALL=1 in the .meas lines: 1/V also changes sign where V itself passes through nought, but upwards. That is no wave. Uneven foam along 1 1 0: its two waves lie within one step of this sweep, so both lines print a pace between the two.'),
     ('','Try cells = 200, 20, 10 and nx ny nz = 1 1 0 or 1 1 1. A net is as good as smooth space when both paces go to 1 for long waves in every direction.'),
     ('Put in by hand','the shape of the cell, the voxel\'s width and ohms, and the wiring (a coil round every seam, which alone makes two sideways waves and no third).   Comes out: their pace, alike in every direction for long waves, and the lag of short ones.'),
     ('Energy','.ac on a net without loss: 1 A goes round, nothing is burnt.'),
     ('Holds for','small signals, one endless even net. Tricks t1, t2, t3, t5, t7 and t9 are not in their cell and show on sheet M2. t13 has no cell.')])
    s.write()
# ================================================================================================ M2
def m2():
    s=Sheet('M2-burst-through-forty-voxels',3000,1700)
    head(s,'M2. A burst of light through forty voxels, with the energy books',0,0,['.param Tb={20*width/Cl*SLOW}      ; one beat of the burst: 20 voxels to a wave','.param Tend={18*Tb} Tmid={6.75*Tb} Tsmooth={2*Tb}','.param Esent={Tb*0.75*sqrt(TwoPi/2)/Zpart/SLOW}      ; joules in one burst of 1 V\n.param one={1/Esent}','.tran 0 {Tend} 0 {Tb/200} uic','.options method=trap reltol=1e-6 plotwinsize=0',
      '\n'.join('.meas tran s%d INTEG V(thru%d)+V(other%d)\n.meas tran e%d FIND V(thru%d)+V(other%d) AT={0.9999*Tend}\n.meas tran late%d PARAM (Tend-s%d/e%d-Tmid)/Tsmooth'%((k,)*9) for k in(1,2,3))])
    r=[('row10','from=%d'%f) for f in(0,10,20,30)]
    for k,y,n in((1,820,'upper line, left to right'),(2,1000,'upper line, right to left'),(3,1180,'lower line, left to right')):
        s.note(1540,y-10,n)
        if k==2: it=[('endsm','XE2',None)]+[(a,'X2%d'%i,b) for i,(a,b) in enumerate(r)]+[('meterm','XM2',None),('burstr','XB2',None)]; im,ie=5,0
        else: it=[('burst' if k==1 else 'burstlow','XB%d'%k,None),('meter','XM%d'%k,None)]+[(a,'X%d%d'%(k,i),b) for i,(a,b) in enumerate(r)]+[('ends','XE%d'%k,None)]; im,ie=1,6
        chain(s,144,y,it); xm=144+192*im; s.wire((xm,y+64),(xm+32,y+64)); s.flag(xm+32,y+64,'net%d'%k)
        xe=144+192*ie; sg=-1 if k==2 else 1
        for dy,nm in((-32,'E%d'%k),(32,'F%d'%k)): s.wire((xe+sg*64,y+dy),(xe+sg*128,y+dy)); s.flag(xe+sg*128,y+dy,nm)
    for k in(1,2,3):
        thru,oth=('E%d'%k,'F%d'%k) if k<3 else ('F3','E3')
        for j,(n,e) in enumerate((('thru%d'%k,'V(%s)*{one}'%thru),('other%d'%k,'V(%s)*{one}'%oth),('back%d'%k,'1-V(net%d)*{one}'%k),('gap%d'%k,'(V(net%d)-V(E%d)-V(F%d))*{one}'%(k,k,k)))): worked(s,1960+j*250,760+(k-1)*180,'B%d%d'%(k,j+1),n,e)
    notes(s,0,1330,[('Look at','V(thru1), V(other1), V(back1), V(gap1) at the end of the run, and the same with 2 and 3. 1 V = all the energy of one burst. Then late1, late2, late3 in the log: 1 = as late as on forty widths of smooth line. Where e1, e2 or e3 is near 0 nothing came through, and late means nothing. On rows: 1.0128. One endless wave of 20 voxels is 0.41 % late, a burst three times as much, because its joules run at the pace of the group.'),
     ('Put in by hand','the material\'s file.   Comes out: what gets through, what comes back, what changes line, and how late it is, for both ways and both sideways lines.'),
     ('Energy','given = thru + other + back + gap. Without loss the gap is 0 in the end. Leaks burn it (gap over 0). Pumps and supplies pay for more light than was sent (gap under 0).'),
     ('Holds for','waves 20 voxels long, 1 V bursts of about four beats. Lumped but for smooth space and flashes. The ends are plain resistors: up to 0.06 percent of the burst is lost to them and to the size of the time step.')])
    s.write()
asy('vac_tied40','X',four,box+leads+[C(-30,-10,-10,10),C(-10,-10,10,10),C(10,-10,30,10)],'TIED40','forty cubes in a row whose coils feel each other',[(0,0,-52,'Bottom',2),(3,0,52,'Top',2),(39,0,78,'Top',2)],'BLOCK')
def m2b():
    s=Sheet('M2b-coils-that-feel-each-other',2700,1500)
    head(s,'M2b. The same burst, but neighboring coils feel each other',0,0,['.param Tb={20*width/Cl*SLOW}      ; one beat of the burst: 20 voxels to a wave','.param Tend={18*Tb} Tmid={6.75*Tb} Tsmooth={2*Tb}','.param Esent={Tb*0.75*sqrt(TwoPi/2)/Zpart/SLOW}      ; joules in one burst of 1 V\n.param one={1/Esent}','.tran 0 {Tend} 0 {Tb/200} uic','.options method=trap reltol=1e-6 plotwinsize=0',
      '\n'.join('.meas tran s%d INTEG V(thru%d)\n.meas tran e%d FIND V(thru%d) AT={0.9999*Tend}\n.meas tran late%d PARAM (Tend-s%d/e%d-Tmid)/Tsmooth'%((k,)*7) for k in(1,2,3))],swap=False)
    for k,y,n,it in((1,820,'coils that don\'t feel each other, as on every other sheet',[('row10','X1%d'%i,'from=%d'%(10*i)) for i in range(4)]),(2,1000,'neighbors along the row coupled by +0.1, every coil divided by 1.2',[('tied40','X21','params: tie=0.1')]),(3,1180,'neighbors along the row coupled by -0.1, every coil divided by 0.8',[('tied40','X31','params: tie=-0.1')])):
        it=[('burst','XB%d'%k,None),('meter','XM%d'%k,None)]+it+[('ends','XE%d'%k,None)]; chain(s,144,y,it); xm=144+192; s.wire((xm,y+64),(xm+32,y+64)); s.flag(xm+32,y+64,'net%d'%k); xe=144+192*(len(it)-1)
        s.wire((xe+64,y-32),(xe+128,y-32)); s.flag(xe+128,y-32,'E%d'%k); s.wire((xe+64,y+32),(xe+128,y+32)); s.flag(xe+128,y+32,'F%d'%k); s.note(1500,y-10,n)
        for j,(m,e) in enumerate((('thru%d'%k,'V(E%d)*{one}'%k),('back%d'%k,'1-V(net%d)*{one}'%k))): worked(s,2200+j*250,y-60,'B%d%d'%(k,j+1),m,e)
    notes(s,0,1330,[('Look at','late1, late2, late3 in the log: how late the burst is, 1 = as late as on forty widths of smooth line. 1.0128, 0.998 and 1.035.'),
     ('What it says','with a coupling of +0.1 nearly the whole delay is gone, and the voxels are as wide as before. So a delay alone doesn\'t measure a voxel. It measures the voxel together with what its neighbors feel of each other.'),
     ('Nobody knows','the size or the sign. Wire loops that lie side by side couple with a minus, stacked ones with a plus. A voxel\'s seams aren\'t wire loops. +0.1 is the value that cancels the first part of the delay along a row.'),
     ('Every direction','coils alone can\'t do it. Coils and capacitors both tied can: own share 22/24, neighbors to the side +1/24, those ahead and behind -1/24. Then the delay at 20 voxels falls from 0.41 % to under 0.003 % whichever way the wave runs (sums only, check/tied.py).'),
     ('Energy','given = thru + back. Coils that feel each other keep their joules together and give them all back. Holds for: lumped, lossless, linear, waves 20 voxels long along a row. Rung: consistency.')])
    s.write()
# ================================================================================================ M3
def m3():
    s=Sheet('M3-space-grows-by-a-tenth',2300,1200)
    head(s,'M3. Space grows by a tenth: is old light redder than an atom\'s own beat?',0,0,['.param grow=0.1        ; space grows by this share between t = 20 and t = 60','.tran 0 110 0 5m uic','.options method=trap reltol=1e-6 plotwinsize=0',
      '.meas tran la WHEN V(light)=0 RISE=66\n.meas tran lb WHEN V(light)=0 RISE=96\n.meas tran aa WHEN V(atom)=0 RISE=66\n.meas tran ab WHEN V(atom)=0 RISE=96','.meas tran redder PARAM (ab-aa)/(lb-la)       ; light\'s beat over the atom\'s, after the growth'])
    y=620
    for i,(n,by) in enumerate((('light','by={grow}'),('atom','by={grow*atoms_follow}'))):
        x=160+i*560; s.sym('grows',x,y,'X%d'%(i+1),None,by)
        for dy,m in((-32,n),(0,n+'_keeps'),(32,n+'_paid')): s.wire((x+64,y+dy),(x+144,y+dy)); s.flag(x+144,y+dy,m)
    notes(s,0,760,[('Look at','"redder" in the log: 0.909 means that light has got a tenth redder against atoms, as measured of old light. 1 means that nobody could tell.'),
     ('Put in by hand','how much space grows, and whether atoms stretch along (atoms_follow in the material\'s file). Where space grows by new parts, atoms keep their size. In "stretch" atoms are a fixed count of the same growing parts, so they grow too, as long as the parts\' settings stay put. If those move in step so that atoms keep their size, set the switch to 0: light reddens as measured.'),
     ('Comes out','the beat goes as 1 / length, the count of light stays (energy / beat never moves), however fast the growth.'),
     ('Energy','light pays. It keeps 0.909 of its joules (V(light_keeps)), and on this sheet whoever turns the parts gets the other 0.091 (V(light_paid)). For real space known physics names nobody.'),
     ('Holds for','a wave shut in its own length. The sheet holds no net: seconds are counted in beats, joules in shares. Here the growth takes 40 beats, in the sky some 1e31. Lossless. The coil and the capacitor grow in step, so the ohms hold still.')])
    s.write()
# ================================================================================================ M4
def m4():
    s=Sheet('M4-an-electron-left-alone',2300,1100)
    head(s,'M4. An electron left alone: does it warm up?',0,0,['.tran 0 1009 0 0.1 uic','.options method=trap reltol=1e-4 plotwinsize=0','.meas tran half FIND V(mean) AT=504\n.meas tran all FIND V(mean) AT=1008.9\n.meas tran watts PARAM all/1009*1e-30'],'flashes')
    y=520; s.sym('crowd',160,y,'X1',None,'watts={jolt_watts}')
    for dy,m in((-32,'speed1'),(32,'mean')): s.wire((224,y+dy),(320,y+dy)); s.flag(320,y+dy,m)
    notes(s,0,660,[('Look at','V(speed1): one electron\'s speed, 1 V = 1 m/s, staggers away from 0. V(mean): the energy of one of a hundred, in joules x 1e30, climbs in a straight line on the average.'),
     ('Put in by hand','jolt_watts, from the material\'s file. 0 for every kind but flashes, where 6.4e-28 W is the most that one electron in a trap allows. The kind itself doesn\'t say how much.'),
     ('Comes out','that it never stops warming: noise without a resistor that takes it back. On an ordinary circuit the two come together.'),
     ('Energy','in: jolt_watts for each electron, for ever. Out: nothing. Who pays isn\'t known, and that is the bill of this kind.'),
     ('Holds for','electrons that sit still and never meet. Lumped. The jolts come out of a fixed list, one each second. Read the mean at the end: there a hundred stand for endlessly many.')])
    s.write()
# ================================================================================================ M5
def m5():
    s=Sheet('M5-what-makes-the-electron-so-light',2400,1300)
    head(s,'M5. What makes the electron so light: a tolerance test',0,0,['.param tie=2.5896e-19      ; the winding ratio for one voxel: its width over the electron\'s 3.86e-13 m. MEASURED weight, width assumed','.param tieb=1e-9            ; for the pair that bucks: 1e-9 only, because SPICE counts with 16 digits and the real job needs 19',
      '.param off=0                ; every part wrong by this share','.step param off list 0 1e-6','.ac lin 3 0.999u 1.001u     ; the middle one counts. Three, so that .meas has a stretch to read from','.options meascplxfmt=cartesian','.meas ac r1 FIND mag(V(one))/tie AT=1u\n.meas ac r2 FIND mag(V(stack))/tie AT=1u\n.meas ac r3 FIND mag(V(bucked))/tieb AT=1u'],None,False)
    y=680; s.sym('v',80,y,'V1','AC 1'); gnd(s,80,y+96); s.flag(80,y,'in')
    s.note(300,y-130,'one number (smooth space)'); s.sym('wind',400,y+32,'X1',None,'n={tie*(1+off)}'); s.flag(368,y,'in'); gnd(s,368,y+64); s.wire((432,y),(496,y)); s.flag(496,y,'one'); gnd(s,432,y+64)
    s.note(740,y-130,'a stack of stages (neat rows)'); s.sym('stages',880,y+16,'X2',None,'tie={tie} off={off}'); s.wire((816,y+16),(784,y+16)); s.flag(784,y+16,'in'); s.wire((944,y+16),(1008,y+16)); s.flag(1008,y+16,'stack')
    s.note(1260,y-130,'two that buck each other (ours)'); s.sym('bucked',1400,y+16,'X3',None,'tie={tieb} off={off}'); s.wire((1336,y+16),(1304,y+16)); s.flag(1304,y+16,'in'); s.wire((1464,y+16),(1528,y+16)); s.flag(1528,y+16,'bucked')
    for i,n in enumerate(('one','stack','bucked')): s.sym('r',1700+i*120,y,'R%d'%(i+1),'1e12'); s.flag(1700+i*120,y,n); gnd(s,1700+i*120,y+80)
    notes(s,0,860,[('Look at','r1, r2, r3 in the log: the electron\'s weight over the right one. With every part wrong by one in a million: 1.000001, 1.000061 and 1001.'),
     ('What is what','an electron is two lines tied by a winding (particle sheets). For voxels of 1e-31 m the ratio has to be 2.6e-19, or -372 dB. Three ways to get there, one for each kind that has one.'),
     ('Put in by hand','that ratio, in all three. The stack turns it into 6.1 dB a stage, sixty-one times over. Nothing says how many stages, or why.'),
     ('Comes out','how well the parts have to be made. The real pair in ours has to match to 19 digits: a part in a million off makes the electron 4 trillion times too heavy.'),
     ('Energy','nothing flows. The weight itself is 511 keV in each electron, paid when it is made.'),
     ('Holds for','far below the voxels\' own beat. Lumped, lossless, linear.')])
    s.write()
# ================================================================================================ M6
def m6():
    s=Sheet('M6-one-charge-on-each-voxel',2300,1300)
    head(s,'M6. One charge held on each voxel: does it cost the same everywhere?',0,0,['.ac lin 3 {0.999*Wtest/TwoPi} {1.001*Wtest/TwoPi}   ; the middle one counts. Three, so that .meas has a stretch to read from','.options meascplxfmt=cartesian','\n'.join('.meas ac joule%d FIND mag(V(J%d)) AT={Wtest/TwoPi}'%(i,i) for i in range(1,9))])
    for i in range(8):
        x=112+(i%4)*400; y=640+(i//4)*170; s.sym('charged',x,y,'X%d'%(i+1),None,'place=%d'%(i+1)); s.wire((x+64,y),(x+144,y)); s.flag(x+144,y,'J%d'%(i+1)); s.sym('r',x+224,y,'R%d'%(i+1),'1'); s.wire((x+144,y),(x+224,y)); gnd(s,x+224,y+80)
    notes(s,0,940,[('Look at','joule1 to joule8 in the log: what the field of one whole charge holds when something HOLDS the charge on that voxel. All alike: no place is better than another. Not alike: some voxels are cheaper. These eight are a sample: over all 64 voxels of the uneven box the joules lie 1,539 apart, among the eight 1,066.'),
     ('Put in by hand','the shape of the net, 471 ohm at one part, the voxel\'s width, and that the whole charge is held on ONE voxel.   Comes out: thousands of joules. A whole electron has 8.2e-14 J.'),
     ('Not an electron','an electron is not held. Pairs that come and go take these joules back, if like keeps apart from like, its two halves are kept apart, and no voxel has a state of its own (paper, test 9 of the project\'s plan). No standard SPICE part does that. A single-electron box at half a step does it for one node. Missing are exclusion between nodes and two mirrored halves.'),
     ('Energy','in: these joules, once, by whoever holds the charge there. They stay in the walls and come back when it is let go. Nothing is burnt, unless the walls leak.'),
     ('Holds for','a charge at rest. So this sheet compares nets with each other and weighs no electron. Lossless, lumped, linear. Only for materials with a block CHARGED in their file.')])
    s.write()
# ================================================================================================ M7
def arc(s_): P=[(-24,-20),(-14,-9),(0,-5),(14,-9),(24,-20)]; return [L(a,s_*b,c,s_*d) for (a,b),(c,d) in zip(P,P[1:])]
asy('vac_gyr','X',[(0,-64,'p1'),(-64,-16,'p2'),(0,64,'s1'),(-64,16,'s2')],[R(40,40,-40,-40),L(0,-64,0,-40),L(0,64,0,40),L(-64,-16,-40,-16),L(-64,16,-40,16)]+arc(1)+arc(-1),'GYR','gyrator: volts on one side make amperes on the other',[(0,48,-16,'Left',2),(3,48,16,'Left',2),(39,48,44,'Left',2)],'BLOCK')
asy('vac_flytip','X',[(-64,0,'t'),(64,0,'angle')],[R(48,48,-48,-48),L(-64,0,-48,0),L(48,0,64,0),C(-30,-12,30,12),L(0,-34,0,34)],'FLYTIP','a pair of flywheels in gimbals that can swing right over',[(0,0,-52,'Bottom',2),(3,0,52,'Top',2),(39,0,80,'Top',2)],'BLOCK')
asy('vac_kelvin','X',[(-64,-48,'side1'),(-64,-16,'side2'),(-64,16,'push'),(-64,48,'shove')],[R(48,64,-48,-64)]+[L(-64,y,-48,y) for y in(-48,-16,16,48)]+[C(-24,-8,-8,8),C(8,-24,24,-8),C(8,8,24,24),L(-9,-4,9,-13),L(-9,4,9,13)],'KELVIN','one cell of Kelvin\'s net seen by one wave',[(0,0,-68,'Bottom',2),(3,0,68,'Top',2),(39,0,96,'Top',2)],'BLOCK')
def m7():
    s=Sheet('M7-a-flywheel-drawn-open',2500,1500)
    head(s,'M7. A flywheel is a gyrator with a coil behind it, and pushes back like a spring. But not for ever',0,0,['.param Tb={20*width/Cl*SLOW}      ; one beat of a wave 20 bars long: 6.7 s on the sheet','.param Iq={Cfly*1/(Tb/10)}        ; a turn that makes 1 V, given within a tenth of a beat',
      '.param turns=30                   ; how many times further than the ball a gimbal has to go for one radian. Free: light doesn\'t tell it','.options method=gear reltol=1e-5 plotwinsize=0','.tran 0 {3.4*Tb} 0 {Tb/500}'],'flywheels',False)
    y=640; s.note(40,y-110,'the hand: turns the ball a little, holds it there for three beats, turns it back')
    s.sym('v',80,y,'VP','PWL(0 0 {0.1*Tb} 0 {0.1*Tb+1m} 1 {0.2*Tb} 1 {0.2*Tb+1m} 0 {3*Tb} 0 {3*Tb+1m} -1 {3.1*Tb} -1 {3.1*Tb+1m} 0)'); s.flag(80,y,'hand'); gnd(s,80,y+96)
    y=900
    for x,n,k,t in((80,'spring','S','a plain capacitor'),(640,'wheel','W','a pair of flywheels, small turns'),(1400,'tips','T','a pair that can swing right over')):
        s.note(x-40,y-60,t); s.sym('b',x,y,'B'+k,'I={Iq}*V(hand)'); gnd(s,x,y); s.wire((x,y+96),(x,y+128)); s.flag(x+{'S':300,'W':384,'T':160}[k],y+128,n); s.wire((x,y+128),(x+160,y+128)); s.sym('r',x+160,y+128,'R'+k,'{Zpart*1e8}'); gnd(s,x+160,y+208)
        if k=='S': s.wire((x+160,y+128),(x+300,y+128)); s.sym('c',x+300,y+128,'CS','{Cfly}'); gnd(s,x+300,y+192)
        if k=='W':
            s.wire((x+160,y+128),(x+384,y+128)); s.sym('gyr',x+384,y+192,'XG',None,'g={1/rgyr}'); s.wire((x+320,y+176),(x+320,y+208)); s.wire((x+320,y+208),(x+320,y+224)); gnd(s,x+320,y+224); s.wire((x+384,y+256),(x+384,y+288)); s.wire((x+384,y+288),(x+500,y+288)); s.flag(x+500,y+288,'gimbal'); s.sym('l',x+500,y+288,'LG','{Lgim}'); gnd(s,x+500,y+368)
        if k=='T': s.wire((x+160,y+128),(x+320,y+128)); s.sym('flytip',x+384,y+128,'XT',None,'turns={turns}'); s.wire((x+448,y+128),(x+512,y+128)); s.flag(x+512,y+128,'angle')
    notes(s,0,1330,[('Look at','V(spring) and V(wheel) lie on each other: a flywheel that is tilted pushes back like a spring, and gives everything back. The push is stored as the gimbals\' motion, not as strain. I(LG): they keep swinging at a steady pace all the while.'),
     ('','V(tips): when the gimbals have swung a quarter turn (V(angle) = 1.57) the push back is gone, and then it points the other way. A field that stands still for long can\'t be held by flywheels. How long it lasts is free: 0.38 beats here. Twice the field, half the time.'),
     ('Why it matters','light\'s field turns round all the time, so its gimbals only rock. The field of a charge stands still. If the vacuum were flywheels, that field would let go one day. The inside fields of old crystals have stood for billions of years. A magnet\'s field has the same trouble: here it is a steady stream of balls, and an uneven stream pulls neighbors apart that stiff bars hold together.'),
     ('Put in by hand','the flywheel\'s capacitor (from the ohms at one part and light\'s pace) and "turns".   Comes out: that a gyrator with a coil is a capacitor, and that it is one only for a while.'),
     ('Energy','in: 57.5 microjoules (on the sheet, real ones are 1e39 times less), kept in the gimbals, all back in the first two. The third gets its ball turned back while it pushes the other way, so energy stays behind in its gimbals. Nothing is burnt.'),
     ('Holds for','lumped, lossless. First two: small signal. Third: large signal. Known mechanics (Kelvin 1889, Larmor 1894) in circuit words. Rung: consistency.')])
    s.write()
def m7b():
    s=Sheet('M7b-one-cell-of-kelvins-net',2500,1500)
    head(s,'M7b. One cell of Kelvin\'s net of 1889, with the flywheels moved into the balls: two waves like light, and a third one if the bars give',0,0,WAVE+['.ac lin 8001 {0.02*fw} {20*fw}','.options meascplxfmt=cartesian','.meas ac beat WHEN Im(1/V(light))=0 FALL=1\n.meas ac pace PARAM beat/fw'],'flywheels',False)
    y=760; s.note(40,y-150,'light\'s swing: a twist held against all flywheels'); s.sym('i',80,y,'I1','AC 1'); gnd(s,80,y+96); s.wire((80,y),(208,y)); s.wire((208,y),(320,y)); s.flag(208,y,'light'); s.sym('kelvin',384,y+48,'X1',None,'bar=1e6')
    for k,(b,t,n) in enumerate((('1e6','all balls shoved along the way, bars a million times as stiff as the flywheels','stiff'),('50','the same, bars only 50 times as stiff','giving'))):
        x=840+760*k; s.note(x-40,y-150,t); s.sym('v',x,y,'V%d'%(k+1),'AC 1'); gnd(s,x,y+96); s.wire((x,y),(x+96,y)); s.sym('am',x+96,y,'V'+n); s.wire((x+160,y),(x+224,y)); s.wire((x+224,y),(x+224,y+96)); s.wire((x+224,y+96),(x+256,y+96)); s.sym('kelvin',x+320,y+48,'X%d'%(k+2),None,'bar='+b)
    notes(s,0,1010,[('Look at','1. V(light): it rings at 0.9945 of light\'s beat for a wave 20 bars long. Try nx ny nz = 1 1 0 or 1 1 1 and cells = 200: all directions come together, to 2 parts in 10,000. On sheet M1 this net runs next to the others.'),
     ('','2. I(Vgiving): a third wave at 6.66 times light\'s beat. I(Vstiff): nothing. Balls tied by stiff bars can only move sideways, so there are two waves and no push and pull. That is what light needs.'),
     ('Six ways minus four bars','two balls can move in six ways, four bars forbid four of them. Two are left at every wavelength.'),
     ('The flaw','try nx ny nz = 1 1 0, px py pz = 1 -1 0 and cells = 2.8: hardly anything holds that wave, it rings at 0.06 of light\'s beat. The net has soft spots at waves of 2.685 bars along the twelve face diagonals.'),
     ('No charge','a twist is a difference of speeds, so the twists can\'t add up to a charge. Larmor (1897) had to cut a channel, turn its walls and fill it up again. Its two ends are then a plus and a minus.'),
     ('Put in by hand','the shape, stiff bars, ohms and pace, and that the flywheels sit in the balls, as Larmor had them. Kelvin hung them on the bars: then the pace runs from 0.71 to 1 by direction (sums only).   Comes out: two waves, one pace in all directions for long waves, no third wave.'),
     ('Energy','.ac on a net without loss: 1 A or 1 V goes round, nothing is burnt.   Holds for: small signal, lumped, one endless even net. Known mechanics in circuit words. Rung: consistency.')])
    s.write()
# ================================================================================================ M8
asy('vac_room','X',[(-64,0,'p')],box+[L(-64,0,-48,0)]+[L(-30,-20,0,-34),L(0,-34,28,-14),L(28,-14,18,22),L(18,22,-20,26),L(-20,26,-30,-20),L(0,-34,18,22),L(-30,-20,18,22),L(28,-14,-20,26)],'ROOMA','a room that is only a list of links',[(0,0,-52,'Bottom',2),(3,0,52,'Top',2)],'BLOCK')
def m8():
    s=Sheet('M8-a-room-from-a-bare-list',2500,1300)
    s.note(0,0,'M8. Links with nothing under them: the list decides whether there is a room',4); y=80
    for c in('.include rooms.lib','.param loss=0.01                   ; share of its swing that everything loses each second, only there so that the tones have a width','.param w=0.5                       ; for the reading V(mix): the weight of list A. Nobody knows such weights',
      '.ac lin 1181 0.01 0.6','.options meascplxfmt=cartesian','.meas ac firsttone FIND V(a) AT=0.18709\n.meas ac same_beat_in_b FIND V(b) AT=0.18709'): s.cmd(0,y,c); y+=36*(c.count('\n')+1)+4
    for k,(n,t) in enumerate((('a','list A: that of a cube net, five voxels to a side, closed on itself, all names shuffled'),('b','list B: the same, but a tenth of the links tied anew by a dice throw'))):
        x=80; y=560+260*k; s.note(x-40,y-110,t); s.sym('i',x,y-60,'I%d'%(k+1),'AC 1'); gnd(s,x,y-60); s.wire((x,y+36),(x,y+60)); s.wire((x,y+60),(x+200,y+60)); s.flag(x+100-100,y+60,n); s.wire((x+200,y+60),(x+200,y+60)); s.sym('room',x+264,y+60,'X%s'%n.upper(),'ROOM'+n.upper())
    worked(s,900,760,'BM','mix','{w}*V(a)+(1-{w})*V(b)'); s.note(860,700,'the kind "only readings", a weighted mean over lists:')
    notes(s,0,1060,[('Look at','the REAL part of V(a) and V(b) (right-click the vertical axis, cartesian): the watts that each room takes from 1 A into one link. One farad a link, one henry a ring, 1 s = one second of these.'),
     ('List A','rings at nine clean tones and nothing between them. The first, at 0.1871 beats a second, belongs to twelve swings at once: two sideways waves in each of the six directions of a room five steps wide. The names tell none of this.'),
     ('List B','the same parts, and the room is gone: 30 of its tones lie below the first one of A, no two of them alike, so nothing is left that runs alike in several directions. At this link 68 tones stand out.'),
     ('So','this kind has an honest circuit after all. It needs a farad, a henry and a rule for which rings get a coil (here every ring of four, my choice). What it carries is up to the list, and nothing in this kind picks a list that looks like space.'),
     ('No meters','a link has no length. How far two voxels are apart is something you find out by timing a wave. If a step is called 1e-31 m and the pace is light\'s, the farad and the henry are those of a cube again.'),
     ('Not tried','lists of other makes (trees have no rings, so this rule gives them no light), rings of five or six, lists that change while light runs.'),
     ('Energy','what goes in at the link is kept in links and rings, and leaks away by "loss", which is put in. Lumped, linear, small signal. Rung: consistency.')])
    s.write()
# ================================================================================================ M9, M9b
asy('vac_ch','C',[(0,0,'1'),(64,0,'2')],[L(0,0,28,0),L(28,-16,28,16),L(36,-16,36,16),L(36,0,64,0)],'C','capacitor, lying',[(0,32,-20,'Bottom',2),(3,32,20,'Top',2)])
def sine(x,y,w,h):
    import math; p=[(x+int(round(w*i/12)),y-int(round(h*math.sin(2*math.pi*i/12)))) for i in range(13)]; return [L(*a,*b) for a,b in zip(p,p[1:])]
asy('vac_tips','X',[(-64,0,'p'),(64,0,'angle')],[R(48,48,-48,-48),L(-64,0,-48,0),L(48,0,64,0),C(-30,-12,30,12),L(0,-34,0,34)],'TIPS','flywheels in gimbals that swing further and further',[(0,0,-52,'Bottom',2),(3,0,52,'Top',2),(39,0,80,'Top',2)],'BLOCK')
asy('vac_grip','X',[(-64,0,'p'),(64,0,'steps')],[R(48,32,-48,-32),L(-64,0,-48,0),L(48,0,64,0)]+sine(-36,0,72,18),'GRIP','voxels that grip what streams through, and let go after each step',[(0,0,-36,'Bottom',2),(3,0,36,'Top',2),(39,0,64,'Top',2)],'BLOCK')
def tally(s,x,y,inst,cur,node):
    """a meter: a current worked out from the readings runs into one farad, so the volts are its sum over time"""
    s.sym('b',x,y,'B'+inst,'I='+cur); gnd(s,x,y); s.wire((x,y+96),(x,y+128)); s.flag(x,y+128,node); s.wire((x,y+128),(x+96,y+128)); s.sym('c',x+96,y+128,'C'+inst,'1'); gnd(s,x+96,y+192); s.wire((x+96,y+128),(x+176,y+128)); s.sym('r',x+176,y+128,'R'+inst,'1e12'); gnd(s,x+176,y+208)
def m9():
    s=Sheet('M9-the-sink-three-times',3000,2500)
    s.note(0,0,'M9. The sink three times: with water, with a liquid without friction, with jelly. The lines are the same, the pump\'s bill is not',4); y=80
    for c in ('.param gap=1                      ; mm between two glass plates. The thin sheet between them is cut into squares of 1 cm','.param sticky=1.0 dense=1.0       ; water: stickiness in mPa s, grams for each cubic centimeter','.param cold=0.145                 ; a liquid without friction, here cold helium: grams for each cubic centimeter','.param stiff=100                  ; jelly: pascals against shear',
      '.param Rw={12*sticky/gap**3} Lw={1.2*dense/gap} Lc={cold/gap} Cj={1m*gap**3/(12*stiff)}     ; one square of each','.param flow=0.1 shift=1e-4        ; cubic centimeters a second that run, cubic centimeters that the jelly is pushed on','.param squares=0.94736842         ; the whole net counts as this many squares in a row (18/19)','.param pw={flow*squares*Rw} pc={100*flow*squares*Lc} pj={100*shift}     ; how hard the three pumps push',
      '.options method=gear reltol=1e-5 plotwinsize=0','.tran 0 3 0 1m uic','\n'.join('.meas tran mid_%s FIND V(%s) AT=%s'%(n,n,t) for n,t in(('water','0.9'),('cold','1.5'),('jelly','1.5'))),'\n'.join('.meas tran rim_%s FIND V(%s_rim) AT=%s'%(n,n,t) for n,t in(('water','0.9'),('cold','1.5'),('jelly','1.5'))),
      '.meas tran water_later FIND V(water) AT=1.5','\n'.join('.meas tran paid_%s FIND V(bill_%s) AT=1.9'%(n,n) for n in('water','cold','jelly'))): s.cmd(0,y,c); y+=36*(c.count('\n')+1)+4
    s.note(1500,120,'Units here: 1 V = 1 pascal, 1 A = 1 cubic centimeter a second, 1 C = 1 cubic centimeter, 1 J = 1 microjoule, seconds are real ones.'); Y=1010
    for k,(n,p,t,sub) in enumerate((('water','r','WATER: a resistor for each square','the pump: a pressure for 1 s, then an open hose (0 V). The one coil is the water\'s inertia'),('cold','l','A LIQUID WITHOUT FRICTION: a coil for each square','the pump: a pressure for 10 ms, then an open hose (0 V). At 2 s it stops the flow'),('jelly','c','JELLY: a capacitor for each square','the pump: shifts the jelly once, then the tap is shut (0 A). At 2 s it takes the shift back'))):
        X=80+1000*k; q='WCJ'[k]; P=p.upper(); val={'r':'{Rw}','l':'{Lc}','c':'{Cj}'}[p]; w=64 if p=='c' else 80; ln='Rser=1u Rpar=1e15' if p=='c' else None; s.note(X-20,Y-130,t); s.note(X-20,Y-98,sub)
        for j in range(3):
            for i in range(5):
                x,yy=X+192*i,Y+176*j
                if i<4:
                    a=x+16+(192-32-w)//2
                    if i==1 and j<2: s.wire((x,yy),(x+16,yy)); s.sym('am',x+16,yy,'V%s%s'%(q,('rim','mid')[j])); a=x+96+(80-w)//2; s.wire((x+80,yy),(a,yy))
                    else: s.wire((x,yy),(a,yy))
                    s.sym(p+'h',a,yy,'%s%sh%d%d'%(P,q,j+1,i+1),val,ln); s.wire((a+w,yy),(x+192,yy))
                if j<2: b=yy+(176-w)//2; s.wire((x,yy),(x,b)); s.sym(p,x,b,'%s%sv%d%d'%(P,q,j+1,i+1),val,ln); s.wire((x,b+w),(x,yy+176))
        s.flag(X+192,Y+176,'tap'+q); s.flag(X+576,Y+176,'0'); s.flag(X+384,Y+176,'half'+q)
        if p=='c': s.flag(X+192,Y,'a'+q); s.flag(X+384,Y,'b'+q)
        yp=Y+500                                                                    # the pump
        if n=='water': s.sym('v',X,yp,'VPW','PWL(0 0 1m {pw} 1 {pw} 1.001 0)'); gnd(s,X,yp+96); s.flag(X,yp,'pump_water'); s.wire((X,yp),(X+128,yp)); s.sym('lh',X+128,yp,'LW','{squares*Lw}'); s.wire((X+208,yp),(X+272,yp)); s.flag(X+272,yp,'tapW')
        if n=='cold': s.sym('v',X,yp,'VPC','PWL(0 0 1u {pc} 10m {pc} 10.001m 0 2 0 2.000001 {-pc} 2.01 {-pc} 2.010001 0)'); gnd(s,X,yp+96); s.flag(X,yp,'tapC')
        if n=='jelly': s.sym('i',X,yp,'IPJ','PWL(0 0 1u {pj} 10m {pj} 10.001m 0 2 0 2.000001 {-pj} 2.01 {-pj} 2.010001 0)'); gnd(s,X,yp); s.wire((X,yp+96),(X+64,yp+96)); s.sym('am',X+64,yp+96,'VPJ'); s.wire((X+128,yp+96),(X+208,yp+96)); s.flag(X+208,yp+96,'tapJ')
        m=dict(water=('I(VWmid)/{flow}','I(VWrim)/{flow}','-V(pump_water)*I(VPW)'),cold=('I(VCmid)/{flow}','I(VCrim)/{flow}','-V(tapC)*I(VPC)'),jelly=('{Cj}*(V(tapJ)-V(halfJ))/{shift}','{Cj}*(V(aJ)-V(bJ))/{shift}','V(tapJ)*I(VPJ)'))[n]
        yq=yp+260; s.note(X-20,yq-50,'meters: share through the middle, share along the rim, what the pump has paid'); worked(s,X,yq,'BM'+q,n,m[0]); worked(s,X+340,yq,'BR'+q,n+'_rim',m[1]); tally(s,X+660,yq,'P'+q,m[2],'bill_'+n)
    notes(s,0,2090,[('Look at','1. V(water), V(cold), V(jelly): which share of what leaves the tap goes straight through the middle to the drain (in jelly: which share of the shift). 0.474 in all three, and 0.263 along the rim. What runs into a square runs out of it, in all three. So the lines are the same, and a picture of lines can\'t tell a flow from a strain.'),
     ('','2. At 1 s nothing pumps any more. The water stops within tenths of a second. The liquid without friction runs on, as long as its hose is open. The jelly stays bent, as long as its tap is shut.'),
     ('','3. V(bill_water), V(bill_cold), V(bill_jelly): what each pump has paid. Water costs 0.114 microjoules every second, for ever. The other two are paid once, 0.0007 and 0.0057, and give it all back at 2 s. So the bill tells water from the other two. The tap tells those two apart: I(LCh...) runs on, 0.1 cubic centimeters every second, while the jelly has moved 0.0001 once.'),
     ('For the vacuum','in walls and seams a charge at rest is the jelly: nothing runs and nobody pays. A magnet at rest is the liquid without friction. It runs round in rings, without tap or drain, while the magnet\'s own current is held. No volts or amps forbid the other drawing, charges as streams and magnets as twist, as long as both last (sheet M9b). A scale would: drains that swallow beads pull together, so like charges push apart there only if a charge has given the beads a push that they keep.'),
     ('','   Something has to move, but not everything. Parts that only hold strain never ring, whatever resistors and ideal windings tie them, so they carry no light (check/must_move.py). With coils one of light\'s two fields is a flow. With gyrators both may be strains, but behind a gyrator something spins or a supply feeds it. In walls and seams light that runs is a strain and a flow at once, half and half. Only trapped light takes turns.'),
     ('Where the likeness ends','in a liquid without friction two like drains pull together, as weights do. Two like charges push apart. The sign hangs on what the lines are: a stream\'s speed pulls like sources together. A spin, or a shift that every wall resists, pushes them apart, and so does this jelly, which sticks to its plates.'),
     ('Put in by hand','stickiness, density, stiffness and the gap.   Comes out: one picture of lines for all three.   Known physics: Hele-Shaw and Hay read a magnet\'s lines off a thin sheet of liquid in 1900. Slow liquid and jelly obey the same equation, with speed in place of shift.'),
     ('Energy','water: 0.102 microjoules in, all burnt. Without friction: 0.00069 in, kept in the motion, all back. Jelly: 0.0057 in, kept in the strain, all back.'),
     ('Holds for','a flat thin sheet, so its lines are those of two charged wires and not of two charges. Squares of 1 cm as lumps: in a smooth sheet it is 0.405 through the middle and 0.297 along each rim, again in all three (check/finer_sink.py). Slow, small signal. Rung: consistency.')])
    s.write()
def m9b():
    s=Sheet('M9b-what-stands-behind-a-wall',2900,1800)
    s.note(0,0,'M9b. What could stand behind one wall? Four stand-ins for its capacitor, and which of them hold a charge\'s field for ever',4); y=80
    for c in ('.include holds.lib','.param gripped=0.8                ; amperes: how hard the voxels grip what streams through','.param free=1                     ; the gimbals tip over after 1.57 x free seconds at 1 V. Light doesn\'t tell how long','.options method=gear reltol=1e-6 plotwinsize=0','.tran 0 5 0 1m uic',
      '\n'.join('.meas tran at4_%s FIND V(%s) AT=4'%(n,n) for n in('spring','wheels')),'.meas tran turned FIND V(turns) AT=4','.meas tran gone WHEN V(gimbals)=0 FALL=1','.meas tran caught WHEN V(weak)=0 FALL=1','.meas tran streamed FIND V(steps) AT=4'): s.cmd(0,y,c); y+=36*(c.count('\n')+1)+4
    s.note(1500,120,'Units here: 1 V = 3.77e22 volts, a wall next to a charge held on one voxel (sheet M6). 1 F = the wall of a cube, 7.08e-43 F.'); s.note(1500,156,'1 s = 1.10e-37 s, so that 1 V for 1 s is h/e: one whole turn. 1 J = 1007 joules. Planck\'s constant is put in, through h/e.')
    y=640; s.note(40,y-60,'the hand: pushes a charge onto each wall within a fiftieth of a second and lets go'); s.sym('v',80,y,'VH','PWL(0 0 1m 50 20m 50 21m 0)'); s.flag(80,y,'hand'); gnd(s,80,y+96); y=980
    for x,n,t in((80,'spring','a spring: a plain capacitor'),(560,'wheels','two wheels that turn against each other'),(1140,'gimbals','Kelvin\'s flywheels in gimbals'),(1720,'strong','a stream that the voxels grip'),(2300,'weak','the same, pushed half as hard')):
        s.note(x-40,y-60,t); s.sym('b',x,y,'B'+n[:2],'I=%sV(hand)'%('0.5*' if n=='weak' else '')); gnd(s,x,y); s.wire((x,y+96),(x,y+128)); s.flag(x,y+128,n)
        if n in('spring','wheels','strong','weak'): s.wire((x,y+128),(x+120,y+128)); s.sym('c',x+120,y+128,'C'+n[:2],'1'); gnd(s,x+120,y+192)
        if n=='wheels': s.sym('b',x+280,y,'Bturn','I=V(wheels)'); gnd(s,x+280,y); s.wire((x+280,y+96),(x+280,y+128)); s.flag(x+280,y+128,'turns'); s.wire((x+280,y+128),(x+360,y+128)); s.sym('c',x+360,y+128,'Cturn','1'); gnd(s,x+360,y+192); s.note(x+260,y-20,'how often they went round')
        if n=='gimbals': s.wire((x,y+128),(x+120,y+128)); s.sym('tips',x+184,y+128,'XT',None,'room={free}'); s.wire((x+248,y+128),(x+300,y+128)); s.flag(x+300,y+128,'angle')
        if n in('strong','weak'): s.wire((x+120,y+128),(x+200,y+128)); s.sym('grip',x+264,y+128,'XG'+n[0],None,'pull={gripped}'); s.wire((x+328,y+128),(x+380,y+128)); s.flag(x+380,y+128,'steps' if n=='strong' else 'steps2')
    notes(s,0,1290,[('Look at','V(spring), V(wheels), V(gimbals), V(strong) and V(weak). Right after the push the first four all show 1 V: no meter at the wall tells them apart at first.'),
     ('Spring','a strain. It stays, and nothing moves.'),
     ('Wheels','two wheels side by side that turn against each other, like the rollers of a mangle. The volts are how fast they turn, the farad is their inertia. V(turns) climbs for ever and the volts stay. After one whole turn all is as before. They have no spin in total, so a charged capacitor doesn\'t turn on its thread.'),
     ('Gimbals','they swing further and further. After a quarter turn the push back is gone, then it points the other way (sheet M7).'),
     ('Stream','the voxels grip what streams through, and let go and catch again after each whole step. A strong field runs on and hums. A weak one is caught and swings back, so a charge\'s field would end where it gets weak. And light would weigh something: its measured weight, under 1e-18 eV, leaves a grip of under 1e-63 A for each wall, against 2e17 on this sheet.'),
     ('So','what holds a charge\'s field for ever either stands still, or turns on the spot, or streams without any grip at all. A drain needs a place where the water goes. A wheel doesn\'t.'),
     ('Wheels in a net','each seam needs a differential that adds the turns of the four walls round it, and a spring behind it. Then the net has the circuit of sheet M0. Lattice electrodynamics is written that way, one wheel for each link (arXiv 1303.5040). With h put in, spins come in whole units, and so do charges. Light\'s own noise spreads the readable sum round a seam by 17 degrees and each wheel\'s spin by 2.6 units, so whole units don\'t stop a slow drift (check/wheels.py). The two wheels of a pair have to be alike and rigidly locked, and nobody has said by what.'),
     ('Put in by hand','h/e, the farad, the grip, the gimbals\' room.   Not told: what the wheels are made of, and what makes the differential.'),
     ('Energy','in: half a joule each, 503 real ones, an eighth for the weak one. Kept as strain, as spin, as the gimbals\' swing, as a stream that the grip slows and lets go. Nothing is burnt, nothing leaves. In a net the hum would run off as light, and the field with it.'),
     ('Holds for','one wall as a lump, no loss, large signal. A charge that is held on one voxel, which is no electron. Rung: consistency.')])
    s.write()
if __name__=='__main__':
    for f in (m0,m1,m2,m2b,m3,m4,m5,m6,m7,m7b,m8,m9,m9b): f()
    import glob
    for p in sorted(glob.glob(sch.KIT+'M*.asc')): n=netlist(p); print(p.split('/')[-1],len(n.splitlines()),'lines, read back fine')
