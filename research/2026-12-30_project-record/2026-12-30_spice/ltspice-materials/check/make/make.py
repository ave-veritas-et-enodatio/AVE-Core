"""Writes medium.lib and one file for each material"""
import numpy as np, sys
sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..'))
from nets import rows,kelvin
from diamond import diamond
from uneven import foam
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cellnet import cell,f
KIT=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),*(['..']*2),'')
LIB=r'''* medium.lib   parts for circuits of the vacuum as a material. Every material file loads the same parts.
* UNITS: volts, amperes and ohms are the real ones. Seconds, henries, farads and joules are the real ones times SLOW. Hertz are the real ones divided by SLOW.
.param Cl=299792458            ; m/s
.param Qe=1.602176634e-19      ; C
.param Pl=6.62607015e-34       ; J s
.param TwoPi=6.283185307179586
* ---- one voxel's worth of size and ohms
.param width=1e-31             ; m. One voxel. The size this project quotes, a limit and not a measurement
.param Zfar=376.730313412      ; ohms, measured from afar
.param Zpart=471.113           ; ohms at one part: the measured 1/137.036 carried down to 1e-31 m by today's law is 1/109.58. PUT IN
.param SLOW=1e39
.param Cwall={width/(Zpart*Cl)*SLOW}    ; farads, the wall of a cube: eps x wall / distance. Real: 7.0803e-43 F
.param Lseam={width*Zpart/Cl*SLOW}      ; henries, the seam of a cube: mu x loop / seam. Real: 1.57146e-37 H
.param UNIT=1                  ; the energy meters show real joules
.param Wtest=1e-3              ; sheet M6: how slowly the charge is put there and taken away, radians per second on the sheet (one swing = 18,800 times light needs for a voxel)

* ---- ideal winding (no coil of its own): volts times n one way, amperes times n the other way. Nothing kept, nothing lost
.subckt WIND p1 p2 s1 s2 params: n=1
E1 s1 m p1 p2 {n}
Vs s2 m 0
F1 p1 p2 Vs {n}
.ends WIND

* ---- energy meter in both sideways lines. V(E) = joules that went through from left to right
.subckt METER a1 b1 a2 b2 E
VA a1 a2 0
VB b1 b2 0
BP 0 E I=(V(a2)*I(VA)+V(b2)*I(VB))/({UNIT}*{SLOW})
CE E 0 1
RE E 0 1e15
.ends METER

* ---- a burst: six or so waves of light, 20 voxels long each. Series ohms = the line's own, so nothing comes back twice
.subckt BURST x y params: peak=1
.param fb={Cl/(20*width)/SLOW}
.param ss={1.5/fb}
B1 s 0 V=2*{peak}*cos(TwoPi*{fb}*(time-4.5*{ss}))*exp(-0.5*((time-4.5*{ss})/{ss})**2)
RS s x {Zpart}
RY y 0 {Zpart}
.ends BURST

* ---- sheet M2b: forty cubes in a row whose coils feel their neighbors along the row. tie = coupling between next coils (SPICE's K). Every coil is divided by
* 1 + 2 tie, so that long waves keep their pace. That neighbors' coils do NOT feel each other is an assumption of all other files
.subckt TIED40 x1 y1 x2 y2 params: tie=0.1
.param lt={Lseam/(1+2*tie)}
Cx0 x1 0 {Cwall/2}
Lx1 x1 xm1 {lt} Rser=1u Rpar=1e15
Lx2 xm1 xm2 {lt} Rser=1u Rpar=1e15
Lx3 xm2 xm3 {lt} Rser=1u Rpar=1e15
Lx4 xm3 xm4 {lt} Rser=1u Rpar=1e15
Lx5 xm4 xm5 {lt} Rser=1u Rpar=1e15
Lx6 xm5 xm6 {lt} Rser=1u Rpar=1e15
Lx7 xm6 xm7 {lt} Rser=1u Rpar=1e15
Lx8 xm7 xm8 {lt} Rser=1u Rpar=1e15
Lx9 xm8 xm9 {lt} Rser=1u Rpar=1e15
Lx10 xm9 xm10 {lt} Rser=1u Rpar=1e15
Lx11 xm10 xm11 {lt} Rser=1u Rpar=1e15
Lx12 xm11 xm12 {lt} Rser=1u Rpar=1e15
Lx13 xm12 xm13 {lt} Rser=1u Rpar=1e15
Lx14 xm13 xm14 {lt} Rser=1u Rpar=1e15
Lx15 xm14 xm15 {lt} Rser=1u Rpar=1e15
Lx16 xm15 xm16 {lt} Rser=1u Rpar=1e15
Lx17 xm16 xm17 {lt} Rser=1u Rpar=1e15
Lx18 xm17 xm18 {lt} Rser=1u Rpar=1e15
Lx19 xm18 xm19 {lt} Rser=1u Rpar=1e15
Lx20 xm19 xm20 {lt} Rser=1u Rpar=1e15
Lx21 xm20 xm21 {lt} Rser=1u Rpar=1e15
Lx22 xm21 xm22 {lt} Rser=1u Rpar=1e15
Lx23 xm22 xm23 {lt} Rser=1u Rpar=1e15
Lx24 xm23 xm24 {lt} Rser=1u Rpar=1e15
Lx25 xm24 xm25 {lt} Rser=1u Rpar=1e15
Lx26 xm25 xm26 {lt} Rser=1u Rpar=1e15
Lx27 xm26 xm27 {lt} Rser=1u Rpar=1e15
Lx28 xm27 xm28 {lt} Rser=1u Rpar=1e15
Lx29 xm28 xm29 {lt} Rser=1u Rpar=1e15
Lx30 xm29 xm30 {lt} Rser=1u Rpar=1e15
Lx31 xm30 xm31 {lt} Rser=1u Rpar=1e15
Lx32 xm31 xm32 {lt} Rser=1u Rpar=1e15
Lx33 xm32 xm33 {lt} Rser=1u Rpar=1e15
Lx34 xm33 xm34 {lt} Rser=1u Rpar=1e15
Lx35 xm34 xm35 {lt} Rser=1u Rpar=1e15
Lx36 xm35 xm36 {lt} Rser=1u Rpar=1e15
Lx37 xm36 xm37 {lt} Rser=1u Rpar=1e15
Lx38 xm37 xm38 {lt} Rser=1u Rpar=1e15
Lx39 xm38 xm39 {lt} Rser=1u Rpar=1e15
Lx40 xm39 x2 {lt} Rser=1u Rpar=1e15
Cx1 xm1 0 {Cwall}
Cx2 xm2 0 {Cwall}
Cx3 xm3 0 {Cwall}
Cx4 xm4 0 {Cwall}
Cx5 xm5 0 {Cwall}
Cx6 xm6 0 {Cwall}
Cx7 xm7 0 {Cwall}
Cx8 xm8 0 {Cwall}
Cx9 xm9 0 {Cwall}
Cx10 xm10 0 {Cwall}
Cx11 xm11 0 {Cwall}
Cx12 xm12 0 {Cwall}
Cx13 xm13 0 {Cwall}
Cx14 xm14 0 {Cwall}
Cx15 xm15 0 {Cwall}
Cx16 xm16 0 {Cwall}
Cx17 xm17 0 {Cwall}
Cx18 xm18 0 {Cwall}
Cx19 xm19 0 {Cwall}
Cx20 xm20 0 {Cwall}
Cx21 xm21 0 {Cwall}
Cx22 xm22 0 {Cwall}
Cx23 xm23 0 {Cwall}
Cx24 xm24 0 {Cwall}
Cx25 xm25 0 {Cwall}
Cx26 xm26 0 {Cwall}
Cx27 xm27 0 {Cwall}
Cx28 xm28 0 {Cwall}
Cx29 xm29 0 {Cwall}
Cx30 xm30 0 {Cwall}
Cx31 xm31 0 {Cwall}
Cx32 xm32 0 {Cwall}
Cx33 xm33 0 {Cwall}
Cx34 xm34 0 {Cwall}
Cx35 xm35 0 {Cwall}
Cx36 xm36 0 {Cwall}
Cx37 xm37 0 {Cwall}
Cx38 xm38 0 {Cwall}
Cx39 xm39 0 {Cwall}
Cx40 x2 0 {Cwall/2}
Kx1 Lx1 Lx2 {tie}
Kx2 Lx2 Lx3 {tie}
Kx3 Lx3 Lx4 {tie}
Kx4 Lx4 Lx5 {tie}
Kx5 Lx5 Lx6 {tie}
Kx6 Lx6 Lx7 {tie}
Kx7 Lx7 Lx8 {tie}
Kx8 Lx8 Lx9 {tie}
Kx9 Lx9 Lx10 {tie}
Kx10 Lx10 Lx11 {tie}
Kx11 Lx11 Lx12 {tie}
Kx12 Lx12 Lx13 {tie}
Kx13 Lx13 Lx14 {tie}
Kx14 Lx14 Lx15 {tie}
Kx15 Lx15 Lx16 {tie}
Kx16 Lx16 Lx17 {tie}
Kx17 Lx17 Lx18 {tie}
Kx18 Lx18 Lx19 {tie}
Kx19 Lx19 Lx20 {tie}
Kx20 Lx20 Lx21 {tie}
Kx21 Lx21 Lx22 {tie}
Kx22 Lx22 Lx23 {tie}
Kx23 Lx23 Lx24 {tie}
Kx24 Lx24 Lx25 {tie}
Kx25 Lx25 Lx26 {tie}
Kx26 Lx26 Lx27 {tie}
Kx27 Lx27 Lx28 {tie}
Kx28 Lx28 Lx29 {tie}
Kx29 Lx29 Lx30 {tie}
Kx30 Lx30 Lx31 {tie}
Kx31 Lx31 Lx32 {tie}
Kx32 Lx32 Lx33 {tie}
Kx33 Lx33 Lx34 {tie}
Kx34 Lx34 Lx35 {tie}
Kx35 Lx35 Lx36 {tie}
Kx36 Lx36 Lx37 {tie}
Kx37 Lx37 Lx38 {tie}
Kx38 Lx38 Lx39 {tie}
Kx39 Lx39 Lx40 {tie}
Cy0 y1 0 {Cwall/2}
Ly1 y1 ym1 {lt} Rser=1u Rpar=1e15
Ly2 ym1 ym2 {lt} Rser=1u Rpar=1e15
Ly3 ym2 ym3 {lt} Rser=1u Rpar=1e15
Ly4 ym3 ym4 {lt} Rser=1u Rpar=1e15
Ly5 ym4 ym5 {lt} Rser=1u Rpar=1e15
Ly6 ym5 ym6 {lt} Rser=1u Rpar=1e15
Ly7 ym6 ym7 {lt} Rser=1u Rpar=1e15
Ly8 ym7 ym8 {lt} Rser=1u Rpar=1e15
Ly9 ym8 ym9 {lt} Rser=1u Rpar=1e15
Ly10 ym9 ym10 {lt} Rser=1u Rpar=1e15
Ly11 ym10 ym11 {lt} Rser=1u Rpar=1e15
Ly12 ym11 ym12 {lt} Rser=1u Rpar=1e15
Ly13 ym12 ym13 {lt} Rser=1u Rpar=1e15
Ly14 ym13 ym14 {lt} Rser=1u Rpar=1e15
Ly15 ym14 ym15 {lt} Rser=1u Rpar=1e15
Ly16 ym15 ym16 {lt} Rser=1u Rpar=1e15
Ly17 ym16 ym17 {lt} Rser=1u Rpar=1e15
Ly18 ym17 ym18 {lt} Rser=1u Rpar=1e15
Ly19 ym18 ym19 {lt} Rser=1u Rpar=1e15
Ly20 ym19 ym20 {lt} Rser=1u Rpar=1e15
Ly21 ym20 ym21 {lt} Rser=1u Rpar=1e15
Ly22 ym21 ym22 {lt} Rser=1u Rpar=1e15
Ly23 ym22 ym23 {lt} Rser=1u Rpar=1e15
Ly24 ym23 ym24 {lt} Rser=1u Rpar=1e15
Ly25 ym24 ym25 {lt} Rser=1u Rpar=1e15
Ly26 ym25 ym26 {lt} Rser=1u Rpar=1e15
Ly27 ym26 ym27 {lt} Rser=1u Rpar=1e15
Ly28 ym27 ym28 {lt} Rser=1u Rpar=1e15
Ly29 ym28 ym29 {lt} Rser=1u Rpar=1e15
Ly30 ym29 ym30 {lt} Rser=1u Rpar=1e15
Ly31 ym30 ym31 {lt} Rser=1u Rpar=1e15
Ly32 ym31 ym32 {lt} Rser=1u Rpar=1e15
Ly33 ym32 ym33 {lt} Rser=1u Rpar=1e15
Ly34 ym33 ym34 {lt} Rser=1u Rpar=1e15
Ly35 ym34 ym35 {lt} Rser=1u Rpar=1e15
Ly36 ym35 ym36 {lt} Rser=1u Rpar=1e15
Ly37 ym36 ym37 {lt} Rser=1u Rpar=1e15
Ly38 ym37 ym38 {lt} Rser=1u Rpar=1e15
Ly39 ym38 ym39 {lt} Rser=1u Rpar=1e15
Ly40 ym39 y2 {lt} Rser=1u Rpar=1e15
Cy1 ym1 0 {Cwall}
Cy2 ym2 0 {Cwall}
Cy3 ym3 0 {Cwall}
Cy4 ym4 0 {Cwall}
Cy5 ym5 0 {Cwall}
Cy6 ym6 0 {Cwall}
Cy7 ym7 0 {Cwall}
Cy8 ym8 0 {Cwall}
Cy9 ym9 0 {Cwall}
Cy10 ym10 0 {Cwall}
Cy11 ym11 0 {Cwall}
Cy12 ym12 0 {Cwall}
Cy13 ym13 0 {Cwall}
Cy14 ym14 0 {Cwall}
Cy15 ym15 0 {Cwall}
Cy16 ym16 0 {Cwall}
Cy17 ym17 0 {Cwall}
Cy18 ym18 0 {Cwall}
Cy19 ym19 0 {Cwall}
Cy20 ym20 0 {Cwall}
Cy21 ym21 0 {Cwall}
Cy22 ym22 0 {Cwall}
Cy23 ym23 0 {Cwall}
Cy24 ym24 0 {Cwall}
Cy25 ym25 0 {Cwall}
Cy26 ym26 0 {Cwall}
Cy27 ym27 0 {Cwall}
Cy28 ym28 0 {Cwall}
Cy29 ym29 0 {Cwall}
Cy30 ym30 0 {Cwall}
Cy31 ym31 0 {Cwall}
Cy32 ym32 0 {Cwall}
Cy33 ym33 0 {Cwall}
Cy34 ym34 0 {Cwall}
Cy35 ym35 0 {Cwall}
Cy36 ym36 0 {Cwall}
Cy37 ym37 0 {Cwall}
Cy38 ym38 0 {Cwall}
Cy39 ym39 0 {Cwall}
Cy40 y2 0 {Cwall/2}
Ky1 Ly1 Ly2 {tie}
Ky2 Ly2 Ly3 {tie}
Ky3 Ly3 Ly4 {tie}
Ky4 Ly4 Ly5 {tie}
Ky5 Ly5 Ly6 {tie}
Ky6 Ly6 Ly7 {tie}
Ky7 Ly7 Ly8 {tie}
Ky8 Ly8 Ly9 {tie}
Ky9 Ly9 Ly10 {tie}
Ky10 Ly10 Ly11 {tie}
Ky11 Ly11 Ly12 {tie}
Ky12 Ly12 Ly13 {tie}
Ky13 Ly13 Ly14 {tie}
Ky14 Ly14 Ly15 {tie}
Ky15 Ly15 Ly16 {tie}
Ky16 Ly16 Ly17 {tie}
Ky17 Ly17 Ly18 {tie}
Ky18 Ly18 Ly19 {tie}
Ky19 Ly19 Ly20 {tie}
Ky20 Ly20 Ly21 {tie}
Ky21 Ly21 Ly22 {tie}
Ky22 Ly22 Ly23 {tie}
Ky23 Ly23 Ly24 {tie}
Ky24 Ly24 Ly25 {tie}
Ky25 Ly25 Ly26 {tie}
Ky26 Ly26 Ly27 {tie}
Ky27 Ly27 Ly28 {tie}
Ky28 Ly28 Ly29 {tie}
Ky29 Ly29 Ly30 {tie}
Ky30 Ly30 Ly31 {tie}
Ky31 Ly31 Ly32 {tie}
Ky32 Ly32 Ly33 {tie}
Ky33 Ly33 Ly34 {tie}
Ky34 Ly34 Ly35 {tie}
Ky35 Ly35 Ly36 {tie}
Ky36 Ly36 Ly37 {tie}
Ky37 Ly37 Ly38 {tie}
Ky38 Ly38 Ly39 {tie}
Ky39 Ly39 Ly40 {tie}
.ends TIED40

* ---- both lines end in their own ohms. V(E) = joules burnt in the end of the line you drove, V(E2) = in the other one
.subckt ENDS x y E E2
RX x 0 {Zpart}
RY y 0 {Zpart}
B1 0 E I=V(x)*V(x)/{Zpart}/({UNIT}*{SLOW})
C1 E 0 1
R1 E 0 1e15
B2 0 E2 I=V(y)*V(y)/{Zpart}/({UNIT}*{SLOW})
C2 E2 0 1
R2 E2 0 1e15
.ends ENDS

* ---- a coil with next to no loss. The small resistor only keeps rings of coils from upsetting the start of a run
.subckt COIL a b params: lh=1
L1 a m {lh} Rser=1u Rpar=1e15
R1 m b {Zpart*1e-9}
.ends COIL

* ---- one step of an ordinary ladder: half a wall, a seam, half a wall
.subckt STEP a b params: cc=1 ll=1
Ca a 0 {cc*Cwall/2}
Ls a b {ll*Lseam} Rser=1u Rpar=1e15
Cb b 0 {cc*Cwall/2}
.ends STEP

* ---- sheet M3: a wave shut in its own length while that length grows by a share "by" between t1 and t2. Coil and capacitor grow in step: more of the same line
* V(swing) the wave. V(keeps) what it still holds, V(paid) what went to whoever stretches, both as shares of what it began with
.subckt GROWS swing keeps paid params: by=0.1 beat=1 t1=20 t2=60
Bs s 0 V=1+{by}*0.5*(1-cos(TwoPi/2*min(1,max(0,(time-{t1})/({t2}-{t1})))))
Bg g 0 V={by}*0.5*TwoPi/2/({t2}-{t1})*sin(TwoPi/2*min(1,max(0,(time-{t1})/({t2}-{t1}))))
Cx x 0 1 IC=1
Cy y 0 1 IC=0
Bx x 0 I=TwoPi*{beat}*V(y)/V(s)
By 0 y I=TwoPi*{beat}*V(x)/V(s)
Ew swing 0 x 0 1
Bk keeps 0 V=(V(x)*V(x)+V(y)*V(y))/V(s)
Bp 0 paid I=(V(x)*V(x)+V(y)*V(y))*V(g)/(V(s)*V(s))
Cp paid 0 1 IC=0
Rp paid 0 1e15
.ends GROWS

* ---- sheet M4: one electron as a capacitor. 1 V = 1 m/s, farads = kilograms x 1e30, amperes = newtons x 1e30, joules x 1e30. Seconds are the real ones here
* A new jolt every Tk seconds. Size fixed by watts, sign and size out of a fixed list: cos(2 pi k n^2 / 1009), k = 1 to 50, and its quarter-turn twin.
* It looks random, and after 1009 jolts a hundred electrons stand for endlessly many (a Gauss sum), so the last reading is no matter of luck
.param Me=9.1093837139e-31     ; kg
.param Tk=1                    ; s between jolts on this sheet
.subckt JOLTED speed sum params: kk=1 twin=0 watts=0
Cm speed 0 {Me*1e30} IC=0
Bj 0 speed I={sqrt(4*Me*1e30*watts*1e30/Tk)}*cos(TwoPi*({kk}*floor(time/{Tk})*floor(time/{Tk})/1009+{twin}/4))
Rs speed 0 1e15
Be 0 sum I=0.5*{Me*1e30}*V(speed)*V(speed)
.ends JOLTED
.subckt CROWD100 speed1 mean params: watts=0
* a hundred electrons that never meet. V(mean) = joules x 1e30 that one of them has, on the average
X1 speed1 mean JOLTED kk=1 twin=0 watts={watts}
X2 s2 mean JOLTED kk=1 twin=1 watts={watts}
X3 s3 mean JOLTED kk=2 twin=0 watts={watts}
X4 s4 mean JOLTED kk=2 twin=1 watts={watts}
X5 s5 mean JOLTED kk=3 twin=0 watts={watts}
X6 s6 mean JOLTED kk=3 twin=1 watts={watts}
X7 s7 mean JOLTED kk=4 twin=0 watts={watts}
X8 s8 mean JOLTED kk=4 twin=1 watts={watts}
X9 s9 mean JOLTED kk=5 twin=0 watts={watts}
X10 s10 mean JOLTED kk=5 twin=1 watts={watts}
X11 s11 mean JOLTED kk=6 twin=0 watts={watts}
X12 s12 mean JOLTED kk=6 twin=1 watts={watts}
X13 s13 mean JOLTED kk=7 twin=0 watts={watts}
X14 s14 mean JOLTED kk=7 twin=1 watts={watts}
X15 s15 mean JOLTED kk=8 twin=0 watts={watts}
X16 s16 mean JOLTED kk=8 twin=1 watts={watts}
X17 s17 mean JOLTED kk=9 twin=0 watts={watts}
X18 s18 mean JOLTED kk=9 twin=1 watts={watts}
X19 s19 mean JOLTED kk=10 twin=0 watts={watts}
X20 s20 mean JOLTED kk=10 twin=1 watts={watts}
X21 s21 mean JOLTED kk=11 twin=0 watts={watts}
X22 s22 mean JOLTED kk=11 twin=1 watts={watts}
X23 s23 mean JOLTED kk=12 twin=0 watts={watts}
X24 s24 mean JOLTED kk=12 twin=1 watts={watts}
X25 s25 mean JOLTED kk=13 twin=0 watts={watts}
X26 s26 mean JOLTED kk=13 twin=1 watts={watts}
X27 s27 mean JOLTED kk=14 twin=0 watts={watts}
X28 s28 mean JOLTED kk=14 twin=1 watts={watts}
X29 s29 mean JOLTED kk=15 twin=0 watts={watts}
X30 s30 mean JOLTED kk=15 twin=1 watts={watts}
X31 s31 mean JOLTED kk=16 twin=0 watts={watts}
X32 s32 mean JOLTED kk=16 twin=1 watts={watts}
X33 s33 mean JOLTED kk=17 twin=0 watts={watts}
X34 s34 mean JOLTED kk=17 twin=1 watts={watts}
X35 s35 mean JOLTED kk=18 twin=0 watts={watts}
X36 s36 mean JOLTED kk=18 twin=1 watts={watts}
X37 s37 mean JOLTED kk=19 twin=0 watts={watts}
X38 s38 mean JOLTED kk=19 twin=1 watts={watts}
X39 s39 mean JOLTED kk=20 twin=0 watts={watts}
X40 s40 mean JOLTED kk=20 twin=1 watts={watts}
X41 s41 mean JOLTED kk=21 twin=0 watts={watts}
X42 s42 mean JOLTED kk=21 twin=1 watts={watts}
X43 s43 mean JOLTED kk=22 twin=0 watts={watts}
X44 s44 mean JOLTED kk=22 twin=1 watts={watts}
X45 s45 mean JOLTED kk=23 twin=0 watts={watts}
X46 s46 mean JOLTED kk=23 twin=1 watts={watts}
X47 s47 mean JOLTED kk=24 twin=0 watts={watts}
X48 s48 mean JOLTED kk=24 twin=1 watts={watts}
X49 s49 mean JOLTED kk=25 twin=0 watts={watts}
X50 s50 mean JOLTED kk=25 twin=1 watts={watts}
X51 s51 mean JOLTED kk=26 twin=0 watts={watts}
X52 s52 mean JOLTED kk=26 twin=1 watts={watts}
X53 s53 mean JOLTED kk=27 twin=0 watts={watts}
X54 s54 mean JOLTED kk=27 twin=1 watts={watts}
X55 s55 mean JOLTED kk=28 twin=0 watts={watts}
X56 s56 mean JOLTED kk=28 twin=1 watts={watts}
X57 s57 mean JOLTED kk=29 twin=0 watts={watts}
X58 s58 mean JOLTED kk=29 twin=1 watts={watts}
X59 s59 mean JOLTED kk=30 twin=0 watts={watts}
X60 s60 mean JOLTED kk=30 twin=1 watts={watts}
X61 s61 mean JOLTED kk=31 twin=0 watts={watts}
X62 s62 mean JOLTED kk=31 twin=1 watts={watts}
X63 s63 mean JOLTED kk=32 twin=0 watts={watts}
X64 s64 mean JOLTED kk=32 twin=1 watts={watts}
X65 s65 mean JOLTED kk=33 twin=0 watts={watts}
X66 s66 mean JOLTED kk=33 twin=1 watts={watts}
X67 s67 mean JOLTED kk=34 twin=0 watts={watts}
X68 s68 mean JOLTED kk=34 twin=1 watts={watts}
X69 s69 mean JOLTED kk=35 twin=0 watts={watts}
X70 s70 mean JOLTED kk=35 twin=1 watts={watts}
X71 s71 mean JOLTED kk=36 twin=0 watts={watts}
X72 s72 mean JOLTED kk=36 twin=1 watts={watts}
X73 s73 mean JOLTED kk=37 twin=0 watts={watts}
X74 s74 mean JOLTED kk=37 twin=1 watts={watts}
X75 s75 mean JOLTED kk=38 twin=0 watts={watts}
X76 s76 mean JOLTED kk=38 twin=1 watts={watts}
X77 s77 mean JOLTED kk=39 twin=0 watts={watts}
X78 s78 mean JOLTED kk=39 twin=1 watts={watts}
X79 s79 mean JOLTED kk=40 twin=0 watts={watts}
X80 s80 mean JOLTED kk=40 twin=1 watts={watts}
X81 s81 mean JOLTED kk=41 twin=0 watts={watts}
X82 s82 mean JOLTED kk=41 twin=1 watts={watts}
X83 s83 mean JOLTED kk=42 twin=0 watts={watts}
X84 s84 mean JOLTED kk=42 twin=1 watts={watts}
X85 s85 mean JOLTED kk=43 twin=0 watts={watts}
X86 s86 mean JOLTED kk=43 twin=1 watts={watts}
X87 s87 mean JOLTED kk=44 twin=0 watts={watts}
X88 s88 mean JOLTED kk=44 twin=1 watts={watts}
X89 s89 mean JOLTED kk=45 twin=0 watts={watts}
X90 s90 mean JOLTED kk=45 twin=1 watts={watts}
X91 s91 mean JOLTED kk=46 twin=0 watts={watts}
X92 s92 mean JOLTED kk=46 twin=1 watts={watts}
X93 s93 mean JOLTED kk=47 twin=0 watts={watts}
X94 s94 mean JOLTED kk=47 twin=1 watts={watts}
X95 s95 mean JOLTED kk=48 twin=0 watts={watts}
X96 s96 mean JOLTED kk=48 twin=1 watts={watts}
X97 s97 mean JOLTED kk=49 twin=0 watts={watts}
X98 s98 mean JOLTED kk=49 twin=1 watts={watts}
X99 s99 mean JOLTED kk=50 twin=0 watts={watts}
X100 s100 mean JOLTED kk=50 twin=1 watts={watts}
Rm mean 0 0.01
.ends CROWD100

* ---- sheet M5: three ways to get one very small winding ratio
.subckt STAGES61 in out params: tie=2.5896e-19 off=0
* sixty-one stages in a row. Each: a winding that gives a little less than half, a seam's coil, a wall's capacitor. off = every winding wrong by this share
.param ra={exp(log(tie)/61)*(1+off)}
X1 in 0 a1 0 WIND n={ra}
L1 a1 n1 {Lseam} Rser=1u Rpar=1e15
C1 n1 0 {Cwall}
X2 n1 0 a2 0 WIND n={ra}
L2 a2 n2 {Lseam} Rser=1u Rpar=1e15
C2 n2 0 {Cwall}
X3 n2 0 a3 0 WIND n={ra}
L3 a3 n3 {Lseam} Rser=1u Rpar=1e15
C3 n3 0 {Cwall}
X4 n3 0 a4 0 WIND n={ra}
L4 a4 n4 {Lseam} Rser=1u Rpar=1e15
C4 n4 0 {Cwall}
X5 n4 0 a5 0 WIND n={ra}
L5 a5 n5 {Lseam} Rser=1u Rpar=1e15
C5 n5 0 {Cwall}
X6 n5 0 a6 0 WIND n={ra}
L6 a6 n6 {Lseam} Rser=1u Rpar=1e15
C6 n6 0 {Cwall}
X7 n6 0 a7 0 WIND n={ra}
L7 a7 n7 {Lseam} Rser=1u Rpar=1e15
C7 n7 0 {Cwall}
X8 n7 0 a8 0 WIND n={ra}
L8 a8 n8 {Lseam} Rser=1u Rpar=1e15
C8 n8 0 {Cwall}
X9 n8 0 a9 0 WIND n={ra}
L9 a9 n9 {Lseam} Rser=1u Rpar=1e15
C9 n9 0 {Cwall}
X10 n9 0 a10 0 WIND n={ra}
L10 a10 n10 {Lseam} Rser=1u Rpar=1e15
C10 n10 0 {Cwall}
X11 n10 0 a11 0 WIND n={ra}
L11 a11 n11 {Lseam} Rser=1u Rpar=1e15
C11 n11 0 {Cwall}
X12 n11 0 a12 0 WIND n={ra}
L12 a12 n12 {Lseam} Rser=1u Rpar=1e15
C12 n12 0 {Cwall}
X13 n12 0 a13 0 WIND n={ra}
L13 a13 n13 {Lseam} Rser=1u Rpar=1e15
C13 n13 0 {Cwall}
X14 n13 0 a14 0 WIND n={ra}
L14 a14 n14 {Lseam} Rser=1u Rpar=1e15
C14 n14 0 {Cwall}
X15 n14 0 a15 0 WIND n={ra}
L15 a15 n15 {Lseam} Rser=1u Rpar=1e15
C15 n15 0 {Cwall}
X16 n15 0 a16 0 WIND n={ra}
L16 a16 n16 {Lseam} Rser=1u Rpar=1e15
C16 n16 0 {Cwall}
X17 n16 0 a17 0 WIND n={ra}
L17 a17 n17 {Lseam} Rser=1u Rpar=1e15
C17 n17 0 {Cwall}
X18 n17 0 a18 0 WIND n={ra}
L18 a18 n18 {Lseam} Rser=1u Rpar=1e15
C18 n18 0 {Cwall}
X19 n18 0 a19 0 WIND n={ra}
L19 a19 n19 {Lseam} Rser=1u Rpar=1e15
C19 n19 0 {Cwall}
X20 n19 0 a20 0 WIND n={ra}
L20 a20 n20 {Lseam} Rser=1u Rpar=1e15
C20 n20 0 {Cwall}
X21 n20 0 a21 0 WIND n={ra}
L21 a21 n21 {Lseam} Rser=1u Rpar=1e15
C21 n21 0 {Cwall}
X22 n21 0 a22 0 WIND n={ra}
L22 a22 n22 {Lseam} Rser=1u Rpar=1e15
C22 n22 0 {Cwall}
X23 n22 0 a23 0 WIND n={ra}
L23 a23 n23 {Lseam} Rser=1u Rpar=1e15
C23 n23 0 {Cwall}
X24 n23 0 a24 0 WIND n={ra}
L24 a24 n24 {Lseam} Rser=1u Rpar=1e15
C24 n24 0 {Cwall}
X25 n24 0 a25 0 WIND n={ra}
L25 a25 n25 {Lseam} Rser=1u Rpar=1e15
C25 n25 0 {Cwall}
X26 n25 0 a26 0 WIND n={ra}
L26 a26 n26 {Lseam} Rser=1u Rpar=1e15
C26 n26 0 {Cwall}
X27 n26 0 a27 0 WIND n={ra}
L27 a27 n27 {Lseam} Rser=1u Rpar=1e15
C27 n27 0 {Cwall}
X28 n27 0 a28 0 WIND n={ra}
L28 a28 n28 {Lseam} Rser=1u Rpar=1e15
C28 n28 0 {Cwall}
X29 n28 0 a29 0 WIND n={ra}
L29 a29 n29 {Lseam} Rser=1u Rpar=1e15
C29 n29 0 {Cwall}
X30 n29 0 a30 0 WIND n={ra}
L30 a30 n30 {Lseam} Rser=1u Rpar=1e15
C30 n30 0 {Cwall}
X31 n30 0 a31 0 WIND n={ra}
L31 a31 n31 {Lseam} Rser=1u Rpar=1e15
C31 n31 0 {Cwall}
X32 n31 0 a32 0 WIND n={ra}
L32 a32 n32 {Lseam} Rser=1u Rpar=1e15
C32 n32 0 {Cwall}
X33 n32 0 a33 0 WIND n={ra}
L33 a33 n33 {Lseam} Rser=1u Rpar=1e15
C33 n33 0 {Cwall}
X34 n33 0 a34 0 WIND n={ra}
L34 a34 n34 {Lseam} Rser=1u Rpar=1e15
C34 n34 0 {Cwall}
X35 n34 0 a35 0 WIND n={ra}
L35 a35 n35 {Lseam} Rser=1u Rpar=1e15
C35 n35 0 {Cwall}
X36 n35 0 a36 0 WIND n={ra}
L36 a36 n36 {Lseam} Rser=1u Rpar=1e15
C36 n36 0 {Cwall}
X37 n36 0 a37 0 WIND n={ra}
L37 a37 n37 {Lseam} Rser=1u Rpar=1e15
C37 n37 0 {Cwall}
X38 n37 0 a38 0 WIND n={ra}
L38 a38 n38 {Lseam} Rser=1u Rpar=1e15
C38 n38 0 {Cwall}
X39 n38 0 a39 0 WIND n={ra}
L39 a39 n39 {Lseam} Rser=1u Rpar=1e15
C39 n39 0 {Cwall}
X40 n39 0 a40 0 WIND n={ra}
L40 a40 n40 {Lseam} Rser=1u Rpar=1e15
C40 n40 0 {Cwall}
X41 n40 0 a41 0 WIND n={ra}
L41 a41 n41 {Lseam} Rser=1u Rpar=1e15
C41 n41 0 {Cwall}
X42 n41 0 a42 0 WIND n={ra}
L42 a42 n42 {Lseam} Rser=1u Rpar=1e15
C42 n42 0 {Cwall}
X43 n42 0 a43 0 WIND n={ra}
L43 a43 n43 {Lseam} Rser=1u Rpar=1e15
C43 n43 0 {Cwall}
X44 n43 0 a44 0 WIND n={ra}
L44 a44 n44 {Lseam} Rser=1u Rpar=1e15
C44 n44 0 {Cwall}
X45 n44 0 a45 0 WIND n={ra}
L45 a45 n45 {Lseam} Rser=1u Rpar=1e15
C45 n45 0 {Cwall}
X46 n45 0 a46 0 WIND n={ra}
L46 a46 n46 {Lseam} Rser=1u Rpar=1e15
C46 n46 0 {Cwall}
X47 n46 0 a47 0 WIND n={ra}
L47 a47 n47 {Lseam} Rser=1u Rpar=1e15
C47 n47 0 {Cwall}
X48 n47 0 a48 0 WIND n={ra}
L48 a48 n48 {Lseam} Rser=1u Rpar=1e15
C48 n48 0 {Cwall}
X49 n48 0 a49 0 WIND n={ra}
L49 a49 n49 {Lseam} Rser=1u Rpar=1e15
C49 n49 0 {Cwall}
X50 n49 0 a50 0 WIND n={ra}
L50 a50 n50 {Lseam} Rser=1u Rpar=1e15
C50 n50 0 {Cwall}
X51 n50 0 a51 0 WIND n={ra}
L51 a51 n51 {Lseam} Rser=1u Rpar=1e15
C51 n51 0 {Cwall}
X52 n51 0 a52 0 WIND n={ra}
L52 a52 n52 {Lseam} Rser=1u Rpar=1e15
C52 n52 0 {Cwall}
X53 n52 0 a53 0 WIND n={ra}
L53 a53 n53 {Lseam} Rser=1u Rpar=1e15
C53 n53 0 {Cwall}
X54 n53 0 a54 0 WIND n={ra}
L54 a54 n54 {Lseam} Rser=1u Rpar=1e15
C54 n54 0 {Cwall}
X55 n54 0 a55 0 WIND n={ra}
L55 a55 n55 {Lseam} Rser=1u Rpar=1e15
C55 n55 0 {Cwall}
X56 n55 0 a56 0 WIND n={ra}
L56 a56 n56 {Lseam} Rser=1u Rpar=1e15
C56 n56 0 {Cwall}
X57 n56 0 a57 0 WIND n={ra}
L57 a57 n57 {Lseam} Rser=1u Rpar=1e15
C57 n57 0 {Cwall}
X58 n57 0 a58 0 WIND n={ra}
L58 a58 n58 {Lseam} Rser=1u Rpar=1e15
C58 n58 0 {Cwall}
X59 n58 0 a59 0 WIND n={ra}
L59 a59 n59 {Lseam} Rser=1u Rpar=1e15
C59 n59 0 {Cwall}
X60 n59 0 a60 0 WIND n={ra}
L60 a60 n60 {Lseam} Rser=1u Rpar=1e15
C60 n60 0 {Cwall}
X61 n60 0 a61 0 WIND n={ra}
L61 a61 n61 {Lseam} Rser=1u Rpar=1e15
C61 n61 0 {Cwall}
Eo out 0 n61 0 1
.ends STAGES61
.subckt BUCKED in out params: tie=1e-9 off=0
* two windings that buck each other, all but a share "tie". off = the first one wrong by this share
E1 out m in 0 {1+off}
E2 m 0 in 0 {tie-1}
.ends BUCKED
'''
open(KIT+'medium.lib','w').write(LIB)
def head(name,title,lines): return '* material-%s.txt   %s. Swap this file in a bench and the bench runs the other material.\n'%(name,title)+''.join('* '+l+'\n' for l in lines)
def row10(steps,comment,extra=None):
    """ten voxels of light's two sideways lines. steps: text lines with {a},{b} filled in for x and y line"""
    o=['.subckt ROW10 x1 y1 x2 y2 params: from=0','* '+comment]
    for q in 'xy':
        n=len(steps); nm=lambda i:'%s1'%q if i==0 else '%s2'%q if i==n else '%sm%d'%(q,i)
        for i,s in enumerate(steps): o+=[t.replace('@a',nm(i)).replace('@b',nm(i+1)).replace('@i','%s%d'%(q,i)) for t in (s if isinstance(s,list) else [s])]
    return '\n'.join(o+['.ends ROW10'])
CUBE=r'''.subckt CELL side1 side2 push
* one cube of an endless net, seen by one wave that is "cells" cubes long. Three walls, three seams. Each seam's coil is fed by two walls.
* The windings' ratios are 2 sin(half the wave's turn from cube to cube), so this is exact and not a shortcut.
.param nn={sqrt(nx**2+ny**2+nz**2)} pp={sqrt(px**2+py**2+pz**2)}
.param ux={nx/nn} uy={ny/nn} uz={nz/nn} ax={px/pp} ay={py/pp} az={pz/pp}
.param bx={uy*az-uz*ay} by={uz*ax-ux*az} bz={ux*ay-uy*ax} kk={TwoPi/cells}
@S
Cx wx 0 {Cwall}
Cy wy 0 {Cwall}
Cz wz 0 {Cwall}
Rx wx 0 {Zpart*1e8}
Ry wy 0 {Zpart*1e8}
Rz wz 0 {Zpart*1e8}
@X
* seam along x: fed by the walls y and z, and so on round
Lx lx 0 {Lseam} Rser=1u Rpar=1e15
Xx1 wz 0 lx mx WIND n={sy}
Xx2 wy 0 mx ox WIND n={-sz}
Rox ox 0 {Zpart*1e-8}
Ly ly 0 {Lseam} Rser=1u Rpar=1e15
Xy1 wx 0 ly my WIND n={sz}
Xy2 wz 0 my oy WIND n={-sx}
Roy oy 0 {Zpart*1e-8}
Lz lz 0 {Lseam} Rser=1u Rpar=1e15
Xz1 wy 0 lz mz WIND n={sx}
Xz2 wx 0 mz oz WIND n={-sy}
Roz oz 0 {Zpart*1e-8}
* the three handles: ideal windings that push the walls with an even field
X11 wx 0 side1 h11 WIND n={ax}
X12 wy 0 h11 h12 WIND n={ay}
X13 wz 0 h12 0 WIND n={az}
X21 wx 0 side2 h21 WIND n={bx}
X22 wy 0 h21 h22 WIND n={by}
X23 wz 0 h22 0 WIND n={bz}
X31 wx 0 push h31 WIND n={ux}
X32 wy 0 h31 h32 WIND n={uy}
X33 wz 0 h32 0 WIND n={uz}
.ends CELL'''
PLAIN='.param sx={2*sin(kk*ux/2)} sy={2*sin(kk*uy/2)} sz={2*sin(kk*uz/2)}'
cube=lambda S=PLAIN,X='* (nothing more at the walls)':CUBE.replace('@S',S).replace('@X',X)
LADDER=row10(['X@i @a @b STEP']*10,'ten cubes in a row: ten coils, ten capacitors in each line. Lumped, no loss')
DEF=dict(grow=0,jolts=0)
def flags(atoms=0,jolt='0',note=''): return '.param atoms_follow=%d        ; 1: atoms stretch along with space (sheet M3)\n.param jolt_watts=%s        ; watts that one electron gets out of nowhere (sheet M4)'%(atoms,jolt)
W={}
import box64
BX=box64.boxes()
def charged(kind='rows',extra=None,note='',box=None):
    n,walls,side,P=box or BX[kind]; pl=[int(x) for x in np.linspace(0,n-1,8).round()]
    o=['.subckt CHARGED J params: place=1','* one whole charge on one voxel of a box of %d that closes on itself, taken out evenly everywhere. |V(J)| in .ac = joules that its field holds. Eight places to try'%n]+(['* '+note] if note else [])
    for i in range(n):
        s='+max(0,1-abs(place-%d))'%(pl.index(i)+1) if i in pl else ''
        o+=['I%d 0 v%d AC {Wtest*(-1/%d%s)}'%(i,i,n,s),'Rg%d v%d 0 {Zpart*1e12}'%(i,i)]
    for k,(i,j,C) in enumerate(walls):
        if i==j: continue
        o.append('Cw%d v%d v%d {%s*Cwall}'%(k,i,j,f(C)))
        if extra: o+=extra(k,i,j,C)
    o+=['* all that lies outside the box: one capacitor in series','If 0 far AC {Wtest}','Cfar far 0 {%s*Cwall}'%f(side/0.225785),'Rgf far 0 {Zpart*1e12}']+([x.replace('@','far') for x in extra(None,None,None,side/0.225785)] if extra else [])
    for p,i in enumerate(pl): o.append('E%d_%d %s %s v%d 0 {0.5*Qe**2*SLOW*max(0,1-abs(place-%d))}'%(p+1,p,'J' if p==0 else 'j%d'%p,'j%d'%(p+1),i,p+1))
    o+=['Ef j8 0 far 0 {0.5*Qe**2*SLOW}','.ends CHARGED']; return '\n'.join(o)
def put(name,title,lines,*parts): W[name]='%s%s\n'%(head(name,title,lines),'\n\n'.join(parts))
# ----------------------------------------------------------------------------------------------- the kinds
SMOOTH=r'''.subckt CELL side1 side2 push
* one wave of light on a smooth line, closed on itself. No cell, so width is only a ruler here
T1 side1 0 side1 0 Td={cells*width/Cl*SLOW} Z0={Zpart}
R1 side1 0 {Zpart*1e8}
T2 side2 0 side2 0 Td={cells*width/Cl*SLOW} Z0={Zpart}
R2 side2 0 {Zpart*1e8}
* no line for a push-pull wave: the field only stands there, like a charged capacitor
C3 push 0 {Cwall}
R3 push 0 {Zpart*1e8}
.ends CELL'''
SROW=r'''.subckt ROW10 x1 y1 x2 y2 params: from=0
* ten widths of smooth line, both sideways waves. Distributed, no loss
Tx x1 0 x2 0 Td={10*width/Cl*SLOW} Z0={Zpart}
Ty y1 0 y2 0 Td={10*width/Cl*SLOW} Z0={Zpart}
.ends ROW10'''
put('smooth','smooth space',['No parts. Distributed, no loss, alike both ways, small signal and large. One number for light: its ohms (1/137).','The same circuit serves for LINKS LAID ON A SPACE and, at the ports, for STRINGS: nothing here can tell them apart. The links themselves and a string\'s higher notes aren\'t drawn.'],flags(),SMOOTH,SROW)
put('rows','neat rows',['Cubes. A capacitor on every wall, a coil round every seam, nothing inside a cube. Lumped, no loss, alike both ways, linear.'],flags(),cube(),LADDER,charged())
KV=kelvin(2**(1/3)); 
OURS=r'''.subckt LAYER a b
* one layer of our foam, straight along a square wall: a bridged T. Two coils with a capacitor in the middle, a third coil across both
.param A0=1.25992105          ; distance between two layers of the same kind, in widths
Ca a 0 {3/8*A0*Cwall/2}
L1 a m {A0/2*Lseam} Rser=1u Rpar=1e15
Cm m 0 {A0/8*Cwall}
L2 m b {A0/2*Lseam} Rser=1u Rpar=1e15
Cb b 0 {3/8*A0*Cwall/2}
L3 a t {A0*Lseam} Rser=1u Rpar=1e15
R3 t b {Zpart*1e-8}
.ends LAYER'''
put('ours','our voxels, as a foam of equal voxels with 14 walls each (Kelvin)',['7 walls and 12 seams for each voxel. Wall capacitor = eps x wall / distance: 0.4725 of a cube\'s for the 8 six-sided walls, 0.1575 for the 6 square ones.','Seam coil = mu x loop / seam: 1.2599 of a cube\'s. Lumped, no loss, alike both ways, linear.','NOT IN HERE: the foam\'s motion, and the rule at each corner that gives an electron its minus sign.'],flags(),cell(KV,'CELL','one voxel with 7 walls and 12 seams, two phases (c and s) because the wave turns from voxel to voxel'),OURS,
    row10(['X@i @a @b LAYER']*16,'16 layers = 10.079 widths').replace('* 16 layers = 10.079 widths','* 16 layers = 10.079 widths, so light needs 0.8 percent longer than for 10'),charged('ours'))
put('flashes','flashes',['Light: a smooth line, as far as anybody has shown. An electron gets a jolt from every flash it meets.','6.4e-28 W is the MOST that one electron in a trap allows. The kind itself does not say how hard.'],flags(jolt='6.4e-28'),SMOOTH,SROW)
SW=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
def beads():
    o=['.subckt CELL side1 side2 push','* one bead of an endless net. Its three speeds are three voltages, its mass three capacitors, each spring a coil: 6 near and 12 next neighbors, all alike',
       '.param nn={sqrt(nx**2+ny**2+nz**2)} pp={sqrt(px**2+py**2+pz**2)}','.param ux={nx/nn} uy={ny/nn} uz={nz/nn} ax={px/pp} ay={py/pp} az={pz/pp}','.param bx={uy*az-uz*ay} by={uz*ax-ux*az} bz={ux*ay-uy*ax} kk={TwoPi/cells}']
    for q in 'xyz': o+=['C%s w%s 0 {Cwall}'%(q,q),'R%s w%s 0 {Zpart*1e8}'%(q,q)]
    for i,r in enumerate(SW):
        n=np.sqrt(sum(x*x for x in r)); o.append('.param t%d={2*sin(kk*(%d*ux+(%d)*uy+(%d)*uz)/2)}'%(i,*r)); o.append('L%d s%d_0 0 {Lseam} Rser=1u Rpar=1e15'%(i,i)); k=0
        nz=[(q,x/n) for q,x in zip('xyz',r) if x]
        for q,x in nz: k+=1; o.append('X%d_%d w%s 0 s%d_%d s%d_%d WIND n={%s*t%d}'%(i,k,q,i,k-1,i,k,f(x),i))
        o.append('R%d s%d_%d 0 {Zpart*1e-8}'%(i,i,k))
    return '\n'.join(o+CUBE.split('\n')[-10:])
put('swinging','light as the parts\' own swinging: beads on springs',['A capacitor in every bead and a coil on every spring, so the parts sit in other places than in light\'s own net. Lumped, no loss. OUT: it carries three waves. In a free springy solid alike in every direction the third is at least 1.15 times as fast as light. One whose springs all pull, held at the far ends, gets round that for endlessly small pushes only (material-held.txt). Beads that resist only turning would give neat rows\' circuit, but each needs something like a flywheel (sheet M7).'],flags(),beads(),LADDER)
def held():
    o=['* a spring that pulls less the further it is drawn: a coil of MINUS lh henries from a to ground, written as lh farads behind two gyrators. R1 gives it the loss of a plus coil with the sign turned: without it a .tran of this cell would grow','.subckt LESS a params: lh=1','Ga1 0 q a 0 1','C1 q 0 {lh}','R1 q 0 {1/(1u+2e-8*Zpart)}','Ga2 0 a q 0 1','.ends LESS','']
    b=beads().split('\n'); i=next(k for k,l in enumerate(b) if l.startswith('.param t0')); j=next(k for k,l in enumerate(b) if l.startswith('X11 ')); o+=b[:i]; o[9]='* one bead of an endless net. Its three speeds are three voltages, its mass three capacitors. Every spring pulls: sideways it has the stiffness of its pull (a coil for each of the two sideways directions)'
    o.insert(10,'* 6 near springs: the same pull however far they are drawn, so nothing along the spring, 2 Lseam sideways. 12 diagonal ones: a pull that falls as 1 / length, so -4 Lseam along the spring (LESS), 4 Lseam sideways')
    for i,r in enumerate(SW):
        n=np.array(r)/np.sqrt(sum(x*x for x in r)); near=i<3; e=[np.eye(3)[k] for k in range(3) if k!=i] if near else [np.cross(n,np.eye(3)[[k for k in range(3) if r[k]==0][0]]),np.eye(3)[[k for k in range(3) if r[k]==0][0]]]
        o.append('.param t%d={2*sin(kk*(%d*ux+(%d)*uy+(%d)*uz)/2)}'%(i,*r))
        for h,(v,part) in enumerate([(e[0],2 if near else 4),(e[1],2 if near else 4)]+([] if near else [(n,-4)])):
            m='%d%s'%(i,'pqn'[h]); o.append('L%s s%s_0 0 {%d*Lseam} Rser=1u Rpar=1e15'%(m,m,part) if part>0 else 'X%s s%s_0 LESS params: lh={%d*Lseam}'%(m,m,-part)); k=0
            for q,x in zip('xyz',v):
                if abs(x)>1e-9: k+=1; o.append('X%s_%d w%s 0 s%s_%d s%s_%d WIND n={%s*t%d}'%(m,k,q,m,k-1,m,k,f(x),i))
            o.append('R%s s%s_%d 0 {Zpart*1e-8}'%(m,m,k))
    return '\n'.join(o+b[j:])
put('held','beads whose springs all pull, held at the far ends (Kelvin\'s labile ether of 1888)',['Every spring pulls, so the whole would shrink to nothing if let go. Its walls have to be held in place, and what holds them pulls with 1.5 times the beads\' mass x light\'s pace squared (per volume). Then an endlessly small push along the way costs next to nothing, and',
    'only two waves run like light, alike in every direction. The third has pace nought: 20 voxels long it swings at 0.078 of light\'s beat along 1 1 0 and 0.052 along 1 1 1, 200 voxels long at 0.0079 and 0.0052 (start the sweep of M1 at 0.002 to see it). No endlessly small wave grows, at any length.',
    'A FINITE PUSH RUNS AWAY, and this linear bench can\'t show it. At rest the pull between two layers is at its peak, so a gap that gets wider pulls less. In a body N voxels wide, held at all its walls, a push-pull strain of some 20 / N^2 is enough: 2e-61 for a meter. So this isn\'t yet a way round the third wave of material-swinging.txt.',
    'No other springs whose pull changes smoothly mend that, whatever their number and reach, as long as each joins two beads and a cell holds one bead (sums and proof: check/held_far.py). An extra pull on every spring that grows as the 1.5 power of its stretch helps some: broad pushes with strains of 0.3 then fall back to rest. Layers crowded along a face diagonal still run away from about 0.3, whatever the size.',
    'And light\'s own noise, which strains the springs far more than any field does, rounds that kink off, so the third wave gets a pace again (rough sum). What might mend it: a body whose energy goes as the sum of its three main stretches. Nobody has built that from springs here.',
    'Only M1 uses the minus coils. M2, M3 and M4 run plain rows, which is right for sideways waves along 1 0 0. Space can only grow here by adding beads: stretched, the third wave gets a pace.',
    'The near springs alone store 1.5 times the beads\' mass x light\'s pace squared. The pressure is negative, like dark energy\'s. Whoever moves the walls out pays.',
    'Lumped, no loss, linear. The springs\' settings are chosen by hand so that it comes out. In this net a charge\'s field has to be a stream of beads and a magnet\'s a twist, because a twist has no ends for a charge. The stream strains the net until it runs away. Not drawn. Known mechanics (Kelvin claimed it for endlessly small motion only).'],flags(),held(),LADDER)
FM=foam(8,5); FM['n']=8
import uneven
rng=np.random.default_rng(5); FM['pos']=list(rng.random((8,3))*2.0)
put('uneven','an uneven foam that stands still',['Eight voxels of random shape, repeated. %d walls and %d seams. Every wall and seam gets its value from its own shape, as in the even nets.'%(len(FM['links']),len(FM['loops'])),'Lumped, no loss, alike both ways, linear. A charge held on it costs more on one voxel than on the next (sheet M6). STRUCK on paper where voxels lie by chance: voxels that differ push an electron\'s two halves apart, by way of its own field (tests 6 and 9 of the project\'s plan). A pattern whose pushes cancel between neighbors, as golden-ratio rows may, isn\'t struck.'],flags(),cell(FM,'CELL','eight voxels of random shape, two phases (c and s)'),
    row10(['X@i @a @b STEP cc=%s ll=%s'%(f(x),f(x)) for x in np.array([1.31,.72,.95,1.22,.61,1.05,1.38,.83,.77,1.16])],'ten voxels of uneven length, each part by its own length'),charged('uneven',note='another foam than the one in CELL: 64 voxels of random shape\n* where their middles are, in widths, in a box of 4 x 4 x 4'+''.join('\n* middles: '+'; '.join('%.9g %.9g %.9g'%tuple(x) for x in BX['uneven'][3][k:k+4]) for k in range(0,64,4))))
put('stretch','a fixed number of parts that stretch',['Rows whose parts grow with space, while their settings stay put. OUT that way: atoms stretch along, so no light gets redder. If the settings move in step so that atoms keep their size (atoms_follow=0), light reddens as measured.'],flags(atoms=1),cube(),LADDER,charged())
open(KIT+'__names','w').write('')
def dump():
    for k,v in W.items(): open(KIT+'material-%s.txt'%k,'w').write(v)
HOLDS=r"""* holds.lib   for sheet M9b: two of the things that could stand behind one wall. Units of the sheet's own: 1 V for 1 s = h/e, one whole turn
* TIPS   flywheels in gimbals, as on sheet M7, but with 1 F and with units in which a quarter turn takes 1.57 x room seconds at 1 V. A gyrator whose grip falls off as
*        the cosine of the gimbals' angle, with a coil of 1 H (the gimbals' inertia) behind it
.subckt TIPS p angle params: room=1
BT p x V=cos(V(angle))*I(VG)
VT x 0 0
BG g1 0 V=cos(V(angle))*I(VT)
VG g1 g2 0
L1 g2 0 1 Rser=1u Rpar=1e15
BA 0 angle I=I(VG)/{room}
CA angle 0 1
RA angle 0 1e12
.ends TIPS

* GRIP   voxels that grip what streams through the wall. steps = how far it has come, in whole steps (volts summed over time). The grip pulls back as the sine of
*        that, so it lets go and catches again after each step. It stores and gives back, it burns nothing. The same as a Josephson junction across the wall
.subckt GRIP p steps params: pull=0.8
BS 0 steps I=V(p)
CS steps 0 1
RS steps 0 1e12
BP p 0 I={pull}*sin(6.283185307179586*V(steps))
.ends GRIP
"""
if __name__=='__main__':
    open(KIT+'holds.lib','w').write(HOLDS)
    import tricks; tricks.add(W,put,cube,LADDER,row10,flags,cell,diamond,CUBE,charged,BX); dump(); import os; os.remove(KIT+'__names'); print({k:len(v.splitlines()) for k,v in W.items()})
