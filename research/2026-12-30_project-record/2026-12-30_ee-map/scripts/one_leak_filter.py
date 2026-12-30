"""Do all slow (weak) leaks run through one high-pass filter with its corner at the W's own frequency?
Measured in: weights, lifetimes, branching shares (PDG 2026 table and PDG listings), G_F from the muon only,
mixing factors ("turns ratios") V, g_A. Predicted: every other leak. No fit.
Law below the corner: rate = G_F^2 E^5/(192 pi^3) per pair of loads, times the turns ratio squared, times a
shape factor worked out for each kind of leak. Above the corner: G_F M^3/(8 pi sqrt2) (top quark).
Energy: each leak's energy in = weight lost; out = the same in the products. Gap: none.
"""
import math
from particle import Particle
hbar=6.582119569e-22 # MeV s
GF=1.1663788e-11     # MeV^-2
al=1/137.035999177
Vud,Vus,Vcb,Vcs,Vtb,Vub=0.97367,0.22431,0.0411,0.975,1.01,0.00382
Vtb=0.99912
m=lambda i: Particle.from_pdgid(i).mass
W=lambda i: Particle.from_pdgid(i).width
me,mmu,mtau=m(11),m(13),m(15)
MW=m(24)
F=lambda x:1-8*x+8*x**3-x**4-12*x*x*math.log(x)
base=lambda E: GF**2*E**5/(192*math.pi**3)
def tau_of(G): return hbar/G
out=[]
def add(name,E,V2,meas,pred,note): out.append((name,E,V2,meas,pred,note))
# muon, calibrator
rc=1+al/(2*math.pi)*(25/4-math.pi**2)
G=base(mmu)*F(me**2/mmu**2)*rc
add('muon',mmu-me,1,W(13),G,'sets G_F')
for br,ml,n in((0.1782,me,'tau to electron'),(0.1739,mmu,'tau to muon')):
    G=base(mtau)*F(ml**2/mtau**2)*(1+3/5*mtau**2/MW**2)*rc
    add(n,mtau-ml,1,W(15)*br,G,'')
# neutron: phase space integral with Coulomb (Fermi) function, point nucleus
from scipy.integrate import quad
def f_n(E0,Z=1):
    W0=E0/me
    def fermi(w):
        p=math.sqrt(w*w-1); eta=2*math.pi*al*Z*w/p
        return eta/(1-math.exp(-eta))
    return quad(lambda w: math.sqrt(w*w-1)*w*(W0-w)**2*fermi(w),1,W0)[0]
mn,mp=m(2112),m(2212)
gA=1.2754
D=mn-mp; E0=(mn**2-mp**2+me**2)/(2*mn)
f=f_n(E0)
G=GF**2*me**5/(2*math.pi**3)*Vud**2*(1+3*gA**2)*f
add('neutron',D,Vud**2,W(2112),G,'f=%.4f, small loop corrections left out'%f)
# pion beta decay pi+ -> pi0 e nu
D=m(211)-m(111)
# textbook form with every recoil term and the 3.3 % loop part (hep-ex/0312030, eq. 1); put right 2026-12-30, audit thread
eps=(me/D)**2
fpi=math.sqrt(1-eps)*(1-4.5*eps-4*eps**2+7.5*eps**2*math.log((1+math.sqrt(1-eps))/math.sqrt(eps))-3/7*D**2/(m(211)+m(111))**2)
G=GF**2*Vud**2/(30*math.pi**3)*(1-D/2/m(211))**3*D**5*fpi*1.033
add('pion+ to pion0',D,Vud**2,W(211)*1.036e-8,G,'two units of isospin, (f+)^2*2')
# hyperons: (f1, g1/f1) Cabibbo 2003 fits, leading recoil correction
hyp=[('Lambda to proton',3122,2212,8.34e-4,-math.sqrt(1.5),0.718),
     ('Sigma- to neutron',3112,2112,1.017e-3,-1.0,-0.340),
     ('Xi- to Lambda',3312,3122,5.63e-4,math.sqrt(1.5),0.25)]
for n,a,b,br,f1,r in hyp:
    M,Mb=m(a),m(b); D=M-Mb; beta=D/M
    G=GF**2*Vus**2*D**5/(60*math.pi**3)*f1**2*((1-1.5*beta+6/7*beta**2)+3*r**2*(1-1.5*beta+4/7*beta**2))   # 12/7 belongs outside the factor 3 (hep-ph/0307298, eq. 40); put right 2026-12-30, audit thread
    add(n,D,Vus**2,W(a)*br,G,'')
# K+ -> pi0 e nu
G=GF**2*m(321)**5/(192*math.pi**3)*0.5*1.0232*(Vus*0.9698*1.016)**2*0.15936
add('K+ to pion0',m(321)-m(111),Vus**2,W(321)*0.0507,G,'')
# charm and bottom, quark weights (kinetic scheme-ish)
mc,ms,mb,mcb=1.50,0.10,4.65,1.20
G=GF**2*(mc*1e3)**5/(192*math.pi**3)*Vcs**2*F((ms/mc)**2)
add('D0 (charm) to e',m(421)-m(321),Vcs**2,W(421)*0.0649,G,'rough: charm taken as 1.50 GeV')
add('D+ (charm) to e',m(411)-m(311),Vcs**2,W(411)*0.1607,G,'rough: charm taken as 1.50 GeV')
G=GF**2*(mb*1e3)**5/(192*math.pi**3)*Vcb**2*F((mcb/mb)**2)
add('B0 (bottom) to e',m(511)-m(411),Vcb**2,W(511)*0.1033,G,'rough: bottom 4.65, charm 1.20 GeV')
add('B+ (bottom) to e',m(521)-m(421),Vcb**2,W(521)*0.1099,G,'rough')
# top above the corner, one of nine loads
mt=m(6); x=(MW/mt)**2; als=0.108
G=GF*mt**3/(8*math.pi*math.sqrt(2))*Vtb**2*(1-x)**2*(1+2*x)*(1-2*als/3/math.pi*(2*math.pi**2/3-2.5))
add('top quark to W',mt-MW,Vtb**2,W(6),G,'above the corner; measured +-0.17 GeV or so')
if __name__=='__main__':
    print('corner f = %.3e Hz'%(MW*1e6/4.135667696e-15))
    print(f"{'leak':20s}{'E MeV':>10s}{'rate/s meas':>13s}{'pred':>11s}{'pred/meas':>10s}{'meas/V2':>11s}{'line E^5':>11s}{'ratio':>8s}")
    for n,E,V2,me_,pr,note in out:
        print(f"{n:20s}{E:10.4g}{me_/hbar:13.4g}{pr/hbar:11.4g}{pr/me_:10.3f}{me_/hbar/V2:11.4g}{base(E)/hbar:11.4g}{me_/V2/base(E):8.2f}  {note}")
    lo=min(o[3]/o[2] for o in out if 'top' not in o[0]); hi=max(o[3]/o[2] for o in out if 'top' not in o[0])
    print('span of rates below the corner: 10^%.1f; with top 10^%.1f'%(math.log10(hi/lo),math.log10(out[-1][3]/lo)))
