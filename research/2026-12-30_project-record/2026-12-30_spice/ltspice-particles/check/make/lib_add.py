"""Adds the later parts to vacuum.lib (matched loads, resolver, rings, sheet, stations, atom). Run once on a fresh copy of version 1."""
s=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'vacuum-first-half.lib')).read()
s=s.split('* ==== later parts ====')[0].rstrip()+'\n'
s=s.replace('.global Jstore','.param Alf=7.2973525643e-3        ; 1/137.036, how strongly one charge grips light. Measured (CODATA 2022)\n.global Jstore')
s+='''* ==== later parts ====

* MATCHR, MATCHL   matched loads for one beat only (ftest), for .ac runs: half a stretch and two resistors with the ohms that a wave of that beat sees.
*         Exact on the lumped line, also behind a voltage step and also for a wave that runs below the gap (a pair).
.subckt MATCHR a b params: volts=0
.param tie={TwoPi*f0*dx/Cl}
.param port={TwoPi*Qe*charge*volts*dx/(Pl*Cl)}
.param w2={TwoPi*ftest*dx/Cl-port}
.param r2={sqrt((abs(w2-tie)+1e-9)/(abs(w2+tie)+1e-9))}
.param ch={sqrt(1-max(0,min(0.9,(w2*w2-tie*tie)/4)))}
CA a 0 {dx/(Zown*Cl)*SLOW/2}
RA a 0 {Zown/(r2*ch)}
LB b x1 {dx*Zown/Cl*SLOW/2} Rser=1u Rpar=1e15
VB x1 x2 0
EB x3 x2 a 0 {(tie+port)/2}
FA a 0 VB {(tie+port)/2}
RB x3 0 {Zown*r2*ch}
.ends MATCHR
.subckt MATCHL a b params: volts=0
.param tie={TwoPi*f0*dx/Cl}
.param port={TwoPi*Qe*charge*volts*dx/(Pl*Cl)}
.param w2={TwoPi*ftest*dx/Cl-port}
.param r2={sqrt((abs(w2-tie)+1e-9)/(abs(w2+tie)+1e-9))}
.param ch={sqrt(1-max(0,min(0.9,(w2*w2-tie*tie)/4)))}
CB b 0 {dx/(Zown*Cl)*SLOW/2}
RB b 0 {Zown*r2/ch}
RA y1 0 {Zown*ch/r2}
LA y1 y2 {dx*Zown/Cl*SLOW/2} Rser=1u Rpar=1e15
VA y2 y3 0
EA a y3 b 0 {(tie-port)/2}
FB b 0 VA {(tie-port)/2}
.ends MATCHL

* RESOLVER  two windings on a shaft turned by an angle (degrees). Ideal, lossless, works from DC up.
*         s1 = cos p1 + sin p2, s2 = cos p2 - sin p1, and the currents go back the same way. A 50/50 coupler is a resolver at 45 degrees.
.subckt RESOLVER p1 p2 s1 s2 params: angle=0
.param co={cos(angle*0.017453292519943295)}
.param si={sin(angle*0.017453292519943295)}
E1 n1 0 p1 0 {co}
E2 m1 n1 p2 0 {si}
V1 m1 s1 0
E3 n2 0 p2 0 {co}
E4 m2 n2 p1 0 {-si}
V2 m2 s2 0
F1 p1 0 V1 {co}
F2 p1 0 V2 {-si}
F3 p2 0 V1 {si}
F4 p2 0 V2 {co}
.ends RESOLVER

* SITE, DIAG   the sheet for two alike: place of the one across, place of the other up. f squared stands for energy (Kron, 1945).
*         SITE: a capacitor in the middle, half a coil to each side. DIAG: both at one place. The sheet is folded along that line, so it holds half
*         a capacitor. swap_sign = -1 shorts it (the odd mode sees a short there, reflection -1), +1 leaves it open (the even mode, reflection +1).
*         The 1 milliohm (a quarter of a millionth of the sheet's own ohms) is there because rings of ideal coils have no answer at DC.
.subckt SITE le up ri dn params: capa=1 coil=1
C1 m 0 {capa}
R1 le x1 1m
L1 x1 m {coil/2} Rser=1u Rpar=1e15
R2 up x2 1m
L2 x2 m {coil/2} Rser=1u Rpar=1e15
R3 ri x3 1m
L3 x3 m {coil/2} Rser=1u Rpar=1e15
R4 dn x4 1m
L4 x4 m {coil/2} Rser=1u Rpar=1e15
.ends SITE
.subckt DIAG up le params: capa=1 coil=1
C1 m 0 {capa/2}
R2 up x2 1m
L2 x2 m {coil/2} Rser=1u Rpar=1e15
R3 le x3 1m
L3 x3 m {coil/2} Rser=1u Rpar=1e15
RS m 0 {exp(2.302585093*(4.5+7.5*swap_sign))}
.ends DIAG

* STATION   a station that reads one shared dial (0 to 1 V = one whole turn) against its own knob (degrees) and answers +1 V or -1 V
.subckt STATION dial out params: knob=0 flip=1
.param set={knob/360}
.param fl={flip}
B1 out 0 V={fl}*(u(cos(6.283185307179586*(V(dial)-{set})))*2-1)
.ends STATION
* LINKED4   two linked particles as they have to be drawn: four lines, one for each pair of answers (up up, up down, down up, down down).
*         Each station's knob turns TWO resolvers, one for each thing the other side can find. V(E) = the mean of answer times answer.
*         The pair starts as (up down) - (down up). Knobs in degrees of turning; half_units says how fast an answer turns with its knob.
.subckt LINKED4 E params: one=0 two=0
.param h1={one*half_units/2}
.param h2={two*half_units/2}
V1 uu 0 0
V2 ud 0 0.7071067811865476
V3 du 0 -0.7071067811865476
V4 dd 0 0
XA1 uu du a1 a3 RESOLVER params: angle={h1}
XA2 ud dd a2 a4 RESOLVER params: angle={h1}
XB1 a1 a2 o1 o2 RESOLVER params: angle={h2}
XB2 a3 a4 o3 o4 RESOLVER params: angle={h2}
R1 o1 0 1
R2 o2 0 1
R3 o3 0 1
R4 o4 0 1
B1 E 0 V=V(o1)*V(o1)-V(o2)*V(o2)-V(o3)*V(o3)+V(o4)*V(o4)
.ends LINKED4

* PULSE1   one pulse that runs one way round a line of Z ohms (series volts and shunt amperes together)
.subckt PULSE1 a b params: Z=50 mid=1 wide=1
.param Zz={Z}
.param mm={mid}
.param ww={wide}
B1 b a V=exp(-0.5*((time-{mm})/{ww})**2)
B2 0 b I=exp(-0.5*((time-{mm})/{ww})**2)/{Zz}
.ends PULSE1

* KICK    hits one place of the line with both sources a quarter of a beat apart, for .ac runs. turn = 1: only waves whose electron part
*         turns forward answer. turn = -1: only those that turn backward (on a line held at the rest voltage: the bound ones).
.subckt KICK a0 b0 a1 b1 params: turn=1
V1 a1 a0 0
I2 0 a1 0 AC 1
V3 b1 b0 0 AC {Zown} {-90*turn}
.ends KICK

* ATOM1   one stretch of the electron's line round a nucleus, from the middle outward (its lowest kind of wave, equal on all sides).
*         Two things are added to the plain line. A taper by the radius: ideal turns ratios r/r, because the same wave has to fill a bigger
*         ball. And light's voltage -alpha hbar c / (e r), the nucleus' own. The whole line is held at minus the rest voltage, so the beat that
*         is left is the bond's: the tie of line A's capacitor and line B's coil is cancelled, the other one doubled.
*         settings: reach (m, how far out the last place is), steps (how many stretches), grade (how much finer they are near the middle)
.subckt ATOM1 a1 b1 a2 b2 params: n=0
.param gr={reach/(exp(grade)-1)}
.param rp={gr*(exp(grade*n/steps)-1)}
.param rg={gr*(exp(grade*(n+0.5)/steps)-1)}
.param rf={gr*(exp(grade*(n+1)/steps)-1)}
.param rn={gr*(exp(grade*(n+1.5)/steps)-1)}
.param hg={rf-rp}
.param hf={rn-rg}
.param pull={Alf}
.param pg={-pull*hg/rg}
.param pf={2*TwoPi*f0*hf/Cl+pull*hf/rf}
.param s1={rp/rg}
.param s2={rf/rg}
.param r2={rf/rn}
CA a1 0 {hg/(Zown*Cl)*SLOW}
E1 n1 0 b1 0 {s1}
LB n1 n2 {hg*Zown/Cl*SLOW} Rser=1u Rpar=1e15
VB n2 n3 0
E2 n3 n4 b2 0 {s2}
E3 0 n4 a1 0 {pg}
F1 b1 0 VB {s1}
F2 0 b2 VB {s2}
F3 a1 0 VB {pg}
CB b2 0 {hf/(Zown*Cl)*SLOW}
E4 m1 0 a1 0 {s2}
LA m1 m2 {hf*Zown/Cl*SLOW} Rser=1u Rpar=1e15
VA m2 m3 0
E5 m3 m4 a2 0 {r2}
E6 0 m4 b2 0 {pf}
F4 a1 0 VA {s2}
F5 0 a2 VA {r2}
F6 b2 0 VA {pf}
.ends ATOM1
.subckt ATOM10 a0 b0 a10 b10 params: from=0
X0 a0 b0 a1 b1 ATOM1 params: n={from}
X1 a1 b1 a2 b2 ATOM1 params: n={from+1}
X2 a2 b2 a3 b3 ATOM1 params: n={from+2}
X3 a3 b3 a4 b4 ATOM1 params: n={from+3}
X4 a4 b4 a5 b5 ATOM1 params: n={from+4}
X5 a5 b5 a6 b6 ATOM1 params: n={from+5}
X6 a6 b6 a7 b7 ATOM1 params: n={from+6}
X7 a7 b7 a8 b8 ATOM1 params: n={from+7}
X8 a8 b8 a9 b9 ATOM1 params: n={from+8}
X9 a9 b9 a10 b10 ATOM1 params: n={from+9}
.ends ATOM10

* BAG1    one stretch of a line without weight, shut in a ball: the inside of a proton. Same taper by the radius as ATOM1, no voltage.
*         Inside the ball the tie is nought. Outside it is wall, a hundred times the ball's own scale: that is what shuts the wave in.
*         settings: ball (m, the radius), cells (stretches inside), wall (tie outside, in 1/ball)
.subckt BAG1 a1 b1 a2 b2 params: n=0
.param hi={ball/cells}
.param hw={ball/wall/5}
.param io={max(0,min(1,cells-n))}
.param il={max(0,min(1,cells-1-n))}
.param rp={io*n*hi+(1-io)*(ball+(n-cells)*hw)}
.param rg={io*(n+0.5)*hi+(1-io)*(ball+(n-cells+0.5)*hw)}
.param rf={io*(n+1)*hi+(1-io)*(ball+(n-cells+1)*hw)}
.param rn={il*(n+1.5)*hi+(1-il)*(ball+(n-cells+1.5)*hw)}
.param hg={rf-rp}
.param hf={rn-rg}
.param pg={(1-io)*wall*hg/ball}
.param pf={(io-il)*wall*hw/2/ball+(1-io)*wall*hf/ball}
.param s1={rp/rg}
.param s2={rf/rg}
.param r2={rf/rn}
CA a1 0 {hg/(Zown*Cl)*SLOW}
E1 n1 0 b1 0 {s1}
LB n1 n2 {hg*Zown/Cl*SLOW} Rser=1u Rpar=1e15
VB n2 n3 0
E2 n3 n4 b2 0 {s2}
E3 0 n4 a1 0 {pg}
F1 b1 0 VB {s1}
F2 0 b2 VB {s2}
F3 a1 0 VB {pg}
CB b2 0 {hf/(Zown*Cl)*SLOW}
E4 m1 0 a1 0 {s2}
LA m1 m2 {hf*Zown/Cl*SLOW} Rser=1u Rpar=1e15
VA m2 m3 0
E5 m3 m4 a2 0 {r2}
E6 0 m4 b2 0 {pf}
F4 a1 0 VA {s2}
F5 0 a2 VA {r2}
F6 b2 0 VA {pf}
.ends BAG1
.subckt BAG10 a0 b0 a10 b10 params: from=0
X0 a0 b0 a1 b1 BAG1 params: n={from}
X1 a1 b1 a2 b2 BAG1 params: n={from+1}
X2 a2 b2 a3 b3 BAG1 params: n={from+2}
X3 a3 b3 a4 b4 BAG1 params: n={from+3}
X4 a4 b4 a5 b5 BAG1 params: n={from+4}
X5 a5 b5 a6 b6 BAG1 params: n={from+5}
X6 a6 b6 a7 b7 BAG1 params: n={from+6}
X7 a7 b7 a8 b8 BAG1 params: n={from+7}
X8 a8 b8 a9 b9 BAG1 params: n={from+8}
X9 a9 b9 a10 b10 BAG1 params: n={from+9}
.ends BAG10

* MIXER   the neutrinos' winding: three lines on the electron's, muon's and tau's side, three on the side of the ones with a weight each.
*         Every line is a pair (x and y, a quarter of a beat apart), because the phase nd turns x into y. Four resolvers in a row for each of x and y.
*         Angles in degrees: n12, n13, n23, nd. back = 1: from the three with a weight each back to electron, muon, tau.
.subckt MIXER ex ey mx my tx ty 1x 1y 2x 2y 3x 3y
XA1 mx tx m1x t1x RESOLVER params: angle={-n23}
XA2 my ty m1y t1y RESOLVER params: angle={-n23}
XB1 t1x t1y t2x t2y RESOLVER params: angle={nd}
XC1 ex t2x e1x t3x RESOLVER params: angle={-n13}
XC2 ey t2y e1y t3y RESOLVER params: angle={-n13}
XD1 t3x t3y 3x 3y RESOLVER params: angle={-nd}
XE1 e1x m1x 1x 2x RESOLVER params: angle={-n12}
XE2 e1y m1y 1y 2y RESOLVER params: angle={-n12}
.ends MIXER
.subckt UNMIX 1x 1y 2x 2y 3x 3y ex ey mx my tx ty
XE1 1x 2x e1x m1x RESOLVER params: angle={n12}
XE2 1y 2y e1y m1y RESOLVER params: angle={n12}
XD1 3x 3y t3x t3y RESOLVER params: angle={nd}
XC1 e1x t3x ex t2x RESOLVER params: angle={n13}
XC2 e1y t3y ey t2y RESOLVER params: angle={n13}
XB1 t2x t2y t1x t1y RESOLVER params: angle={-nd}
XA1 m1x t1x mx tx RESOLVER params: angle={n23}
XA2 m1y t1y my ty RESOLVER params: angle={n23}
.ends UNMIX

* ------------------------------------------------------------------------------------------------ sheet 13
* TWENTIETH   a twentieth of the particle's width of line, with the two windings set one by one.
*             up = dn = 1 is the particle. up = 1, dn = -1 is a voltage and no weight
.subckt TWENTIETH a1 b1 a2 b2 params: up=1 dn=1
.param Ly={width/20*Zown/Cl*SLOW}
.param Cy={width/20/(Zown*Cl)*SLOW}
.param ty={TwoPi*f0*width/20/Cl}
CA a1 0 {Cy}
LB b1 x1 {Ly} Rser=1u Rpar=1e15
VB x1 x2 0
EB b2 x2 a1 0 {up*ty}
FA a1 0 VB {up*ty}
CB b2 0 {Cy}
LA a1 x3 {Ly} Rser=1u Rpar=1e15
VA x3 x4 0
EA a2 x4 b2 0 {dn*ty}
FB b2 0 VA {dn*ty}
.ends TWENTIETH
.subckt ONEWIDTH a1 b1 a2 b2 params: up=1 dn=1
X1 a1 b1 p1 q1 TWENTIETH params: up={up} dn={dn}
X2 p1 q1 p2 q2 TWENTIETH params: up={up} dn={dn}
X3 p2 q2 p3 q3 TWENTIETH params: up={up} dn={dn}
X4 p3 q3 p4 q4 TWENTIETH params: up={up} dn={dn}
X5 p4 q4 p5 q5 TWENTIETH params: up={up} dn={dn}
X6 p5 q5 p6 q6 TWENTIETH params: up={up} dn={dn}
X7 p6 q6 p7 q7 TWENTIETH params: up={up} dn={dn}
X8 p7 q7 p8 q8 TWENTIETH params: up={up} dn={dn}
X9 p8 q8 p9 q9 TWENTIETH params: up={up} dn={dn}
X10 p9 q9 p10 q10 TWENTIETH params: up={up} dn={dn}
X11 p10 q10 p11 q11 TWENTIETH params: up={up} dn={dn}
X12 p11 q11 p12 q12 TWENTIETH params: up={up} dn={dn}
X13 p12 q12 p13 q13 TWENTIETH params: up={up} dn={dn}
X14 p13 q13 p14 q14 TWENTIETH params: up={up} dn={dn}
X15 p14 q14 p15 q15 TWENTIETH params: up={up} dn={dn}
X16 p15 q15 p16 q16 TWENTIETH params: up={up} dn={dn}
X17 p16 q16 p17 q17 TWENTIETH params: up={up} dn={dn}
X18 p17 q17 p18 q18 TWENTIETH params: up={up} dn={dn}
X19 p18 q18 p19 q19 TWENTIETH params: up={up} dn={dn}
X20 p19 q19 a2 b2 TWENTIETH params: up={up} dn={dn}
.ends ONEWIDTH
* COILWIDTH   the other way to give a line a rest beat: a plain coil from line A to ground at every place. Line B runs alone
.subckt COILTWENTIETH a1 b1 a2 b2
.param Ly={width/20*Zown/Cl*SLOW}
.param Cy={width/20/(Zown*Cl)*SLOW}
.param Lg={20*width*Zown/Cl*SLOW/((TwoPi*f0*width/Cl)**2+1e-12)}
C1 a1 0 {Cy/2}
L1 a1 g1 {2*Lg} Rser=1u Rpar=1e15
R1 g1 0 {Zown*1e-9}
LA a1 a2 {Ly} Rser=1u Rpar=1e15
C2 a2 0 {Cy/2}
L2 a2 g2 {2*Lg} Rser=1u Rpar=1e15
R2 g2 0 {Zown*1e-9}
C3 b1 0 {Cy/2}
LB b1 b2 {Ly} Rser=1u Rpar=1e15
C4 b2 0 {Cy/2}
.ends COILTWENTIETH
.subckt COILWIDTH a1 b1 a2 b2
X1 a1 b1 p1 q1 COILTWENTIETH
X2 p1 q1 p2 q2 COILTWENTIETH
X3 p2 q2 p3 q3 COILTWENTIETH
X4 p3 q3 p4 q4 COILTWENTIETH
X5 p4 q4 p5 q5 COILTWENTIETH
X6 p5 q5 p6 q6 COILTWENTIETH
X7 p6 q6 p7 q7 COILTWENTIETH
X8 p7 q7 p8 q8 COILTWENTIETH
X9 p8 q8 p9 q9 COILTWENTIETH
X10 p9 q9 p10 q10 COILTWENTIETH
X11 p10 q10 p11 q11 COILTWENTIETH
X12 p11 q11 p12 q12 COILTWENTIETH
X13 p12 q12 p13 q13 COILTWENTIETH
X14 p13 q13 p14 q14 COILTWENTIETH
X15 p14 q14 p15 q15 COILTWENTIETH
X16 p15 q15 p16 q16 COILTWENTIETH
X17 p16 q16 p17 q17 COILTWENTIETH
X18 p17 q17 p18 q18 COILTWENTIETH
X19 p18 q18 p19 q19 COILTWENTIETH
X20 p19 q19 a2 b2 COILTWENTIETH
.ends COILWIDTH
'''
open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','vacuum.lib'),'w').write(s)
