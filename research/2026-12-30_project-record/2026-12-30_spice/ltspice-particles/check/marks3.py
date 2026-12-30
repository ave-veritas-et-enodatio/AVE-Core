"""The marks for sheets 14 to 16. Written before any run, from closed formulas and measured numbers, never from a run. 2026-12-30.
Each row: (what, wanted, how far off is allowed, measured value or None, where the wanted value comes from)"""
import numpy as np
s=np.sqrt; W,Z,B=80.3625,91.1879,174.1036; Zown=6.62607015e-34/(2*np.pi*1.602176634e-19**2)
gw,gb=2*(W/B)**2,2*((Z/B)**2-(W/B)**2); Zw,Zb=gw*Zown,gb*Zown; share=gw/(gw+gb)              # share of light's watts on line B (and the share of line B that is light)
def TZ(f): r=s(1-(Z/f)**2); return 4*r/(1+r)**2                                                # the Z's part at a sharp end, over its rest beat
def earth(x):                                                                                  # a second coil, x times as strong, from line B to ground: the two rest beats, GeV
    K=(B**2/2)*np.array([[1,-1],[-1,1+x]]); G=np.diag([s(gw),s(gb)]); return s(np.linalg.eigvalsh(G@K@G))
M14=[('rest beat of the coil and line W alone, GeV',W,.02,80.3625,'told'),
 ('rest beat of the opposite mode, GeV',Z,.02,91.1879,'told'),
 ('volts on line W over volts on line B, far down, at 45 GeV',1.,1e-3,None,'the coil shorts any difference'),
 ('what a neutrino feels there over what an electron feels',0.,1e-3,0.,'half the difference over half the sum'),
 ('share of the watts on line B, far down, at 45 GeV',share,2e-3,1-.23150,'ohms of W over ohms of both'),
 ("light's ohms",1/(1/Zw+1/Zb),1.,376.7303,'the two lines side by side'),
 ('sent in on line B alone at 45 GeV: share that goes on as light',share,5e-3,None,'the part of line B that light is'),
 ('the same at 114 GeV, over the rest beat of the Z',share+(1-share)*TZ(114.),6e-3,None,'light, and most of the Z'),
 ('what goes on and what comes back, over what went in, at 45 GeV',1.,1e-3,None,'no loss'),
 # the two rows on the counter-case first asked for a coil a tenth as strong. Then light weighs 12 GeV and a line of 5 of the Z's widths is too short to stop it. Made as strong as the other coil, and the line 10 widths long, after the first run
 ('with a second coil, to ground and as strong: rest beat of light, GeV',earth(1.)[0],.02,0.,'two coils, two weights'),
 ('with that coil: share that goes on at 5 GeV',0.,1e-3,None,'below its rest beat')]
CH={'light':0,'electron':-1,'proton':1,'neutrino':0}
M15={p:[('one wire: rest beat over the told one',0. if p=='light' else 1.,1e-6,None,'told: 0.26 % step-up a femtometer for the electron'),
 ('one wire: pace over light',1.,1e-6,None,'told'),('one wire: off the straight line in f squared',0.,1e-9,None,'f^2 = f0^2 + (pace / wavelength)^2, exact on lumps')]
 +([] if p=='light' else [('two wires at 0.2 weights of voltage, the second a quarter turn behind',1+.2*CH[p],1e-3,None,'f0 (1 + charge x volts / weight)'),('the same, the second a quarter turn ahead',1-.2*CH[p],1e-3,None,'its opposite'),('two wires without voltage',1.,1e-3,None,'the gyrators do nothing')]) for p in CH}
# ---- sheets 16 and 16b. Own units: one volt = a million volts for each unit of color's flux, one coulomb = one unit of flux, one joule = one MeV. A step is 0.2 fm
# First thought: a price on every wall. Sums before any run (check/star.py) showed that this pulls 1.41 times as hard along a diagonal, so the whole voxel asks the price instead,
# and that three ends then tell two such prices apart. These marks were written after those sums and before the first run of the circuit.
PRICE=180.; STEP=.2                                                                            # told: a string pulls 0.9 GeV per fm
def plain(ends,nx=7,ny=5):
    """the same net with ordinary walls of 1 F: a net of equal conductors, solved as a matrix. ends = two places on the middle row. Returns the share of the flux on the straight row halfway, and the energy"""
    N=nx*ny; k=lambda i,j:j*nx+i; A=np.zeros((N,N)); W=[(k(i,j),k(i+1,j)) for j in range(ny) for i in range(nx-1)]+[(k(i,j),k(i,j+1)) for j in range(ny-1) for i in range(nx)]
    for a,b in W: A[a,a]+=1; A[b,b]+=1; A[a,b]-=1; A[b,a]-=1
    a,b=k(ends[0],ny//2),k(ends[1],ny//2); s_=np.zeros(N); s_[a]=1; s_[b]=-1; v=np.linalg.lstsq(A,s_,rcond=None)[0]; m=(ends[0]+ends[1])//2
    return v[k(m-1,ny//2)]-v[k(m,ny//2)], (v[a]-v[b])/2
LATTICE=1.02/1.025                                                                             # Koma and Koma 2017, table and captions: 1.02(1) GeV/fm for three quarks, 1.025(4) for two
M16=[('two ends 1.2 fm apart: joules (MeV) to make them',6*PRICE,.01*6*PRICE,None,'six steps at the price'),
 ('pull between them, MeV for each fm (from 0.4, 0.8 and 1.2 fm)',900.,9.,900.,'told: the price'),
 ('share of the flux on the straight row, halfway',.99,.01,None,'the same net solved without a circuit'),
 ('pull along a diagonal over the pull along a row',1.,.01,1.,'space is alike in all directions'),
 ('the same when every wall asks for itself',2**.5,.015,1.,'space is alike in all directions'),
 ('ordinary walls: share of the flux on the straight row',plain((0,6))[0],2e-3,None,'the same net solved as a matrix'),
 ('ordinary walls: energy at 1.2 fm over energy at 0.4 fm',plain((0,6))[1]/plain((0,2))[1],5e-3,None,'the same (with the price it is 3)'),
 ('let go: what comes back over what was put in',1.,2e-3,None,'the walls keep it, nothing is lost')]
M16b=[('three ends 0.6 fm from the middle: joules (MeV)',9*PRICE,.015*9*PRICE,None,'a star of three arms, three steps each. No net can do it for less (proof in star.py)'),
 ('pull on each arm over the pull between two ends',1.,.015,LATTICE,'three-quark potential calculated on a lattice, Koma and Koma 2017'),
 ('the same with a rebate where colors cross (plain root)',.8604,.015,LATTICE,'the same source. This small net solved without a circuit gives 0.8604; smooth space lies between 0.927 and 0.943 (smooth.py, smooth2.py)'),
 ('one end alone, no way out: flux that gets in, up to 5,000 volts',0.,1e-3,0.,'no neutral: no color has been seen alone'),
 ('one end alone, neutral wire at the star point 0.6 fm away: joules (MeV) for one unit',3*PRICE,.015*3*PRICE,None,'three steps. It grows with the distance')]
# ---- sheets 16c and 16d. The marks come from marks_slip.py: the lowest energy of the same net, found without a circuit. Vc and Cw are told (pull and depth of a long string between TWO ends, calib.py)
from marks_slip import patch,star,VC,CW
from scipy.optimize import brentq
_s=[patch(n) for n in range(1,7)]; _o=[patch(n,0.) for n in range(1,7)]; _3={n:star(n)[0] for n in(2,3,4)}; _2={n:star(n,two=True)[0] for n in(2,3,4)}
_c=-brentq(lambda q:4*q+1+VC*CW*np.sin(2*np.pi*q),-1,0)                                       # one corner by itself: 4 q + 1 + Vc Cw sin(2 pi q) = 0
M16c=[('two ends %d step%s apart: joules (MeV) put in'%(n,'s' if n>1 else ''),_s[n-1][0],.002*_s[n-1][0],None,'the same net at rest, solved without a circuit') for n in range(1,7)]+[
 ('pull over the last step, MeV for each fm',5*(_s[5][0]-_s[4][0]),5.,900.,'told: Vc and Cw. An endless string pulls 899.6'),
 ('flux in the five middle rows, halfway, ends 6 steps apart',_s[5][1],2e-3,None,'the same net solved without a circuit'),
 ('slip parts out (Vc=0): the same flux',_o[5][1],2e-3,None,'the same'),
 ('slip parts out: pull over the last step, MeV for each fm',5*(_o[5][0]-_o[4][0]),5.,900.,'the same. It fades'),
 ('joules in the walls and slip parts over joules put in',1.,1e-3,None,'nothing else can keep any'),
 ('let go: what comes back over what was put in',1.,2e-3,None,'nothing is burnt but in the drag'),
 ('the new part alone: volts after a quarter of a unit',VC,.1,None,'Vc sin(pi/2)'),('the same: joules after half a unit',VC/np.pi,.1,None,'Vc / pi'),('the same: joules after a whole unit',0.,.02,None,'nought'),
 ('one corner drawn with wire: share that goes the long way round',_c,1e-3,None,'4 q + Vc Cw sin(2 pi q) = 1'),('the same without the slip part',.25,1e-3,None,'three walls in a row against one')]
M16d=[('three ends %d steps from the middle: joules (MeV)'%n,_3[n],.003*_3[n],None,'the same net at rest, solved without a circuit') for n in(2,3,4)]+[('two ends %d steps apart on the same net: joules (MeV)'%(2*n),_2[n],.003*_2[n],None,'the same') for n in(2,3,4)]+[
 ('pull on an arm over pull between two ends, third step',(_3[3]-_3[2])/3/((_2[3]-_2[2])/2),.008,LATTICE,'the same. No rule asks for it. Lattices: long arms, Koma and Koma 2017'),
 ('the same, fourth step',(_3[4]-_3[3])/3/((_2[4]-_2[3])/2),.008,LATTICE,'the same'),
 ('joules in the walls and slip parts over joules put in',1.,1e-3,None,'nothing else can keep any'),('let go: what comes back over what was put in',1.,2e-3,None,'nothing is burnt but in the drag')]
if __name__=='__main__':
    print('ohms of line W %.1f, of line B %.1f ; one coil, real: %.3e H m'%(Zw,Zb,2*Zown*299792458/(2*np.pi*B*1e9*1.602176634e-19/6.62607015e-34)**2)); 
    for r in M14: print('%-70s %.6g +- %.0e   %s'%(r[0],r[1],r[2],'' if r[3] is None else r[3]))
    print('light against 376.73: %.2f %% high ; 1/%.2f'%(100*(1/(1/Zw+1/Zb)/376.730313-1),137.035999*376.730313*(1/Zw+1/Zb)))
    for p,l in M15.items():
        for r in l: print('%-9s %-75s %.6g +- %.0e'%(p,r[0],r[1],r[2]))
    for r in M16+M16b+M16c+M16d: print('%-75s %.6g +- %.0e'%(r[0],r[1],r[2]))
