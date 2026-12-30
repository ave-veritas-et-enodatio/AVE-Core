# Small sums behind the pages for the six other kinds of hardware. Plain numpy, no network.
import numpy as np
hbar=1.054571817e-34; c=2.99792458e8; e=1.602176634e-19; kB=1.380649e-23
a=1e-31
hc=hbar*c
print("hbar c / a at 1e-31 m: %.1f J"%(hc/a))
# 1. light's own noise in neat rows (cubes): w = (2c/a) sqrt(sum sin^2(k_i a/2)), two waves, half a quantum each
# energy per cube = 2 * 1/2 * hbar <w> = hbar c/a * 2 <sqrt(sum sin^2(q_i/2))>
def mean(n):
    q=(np.arange(n)+0.5)*2*np.pi/n
    s=np.sin(q/2)**2
    S=s[:,None,None]+s[None,:,None]+s[None,None,:]
    return np.sqrt(S).mean()
for n in (40,80,160,240):
    m=mean(n); print("grid %d: <sqrt> = %.6f, noise per cube = %.5f hbar c/a = %.4e J at 1e-31 m"%(n,m,2*m,2*m*hc/a))
# check another way: dice
rng=np.random.default_rng(1); q=rng.uniform(0,2*np.pi,(2_000_000,3)); v=2*np.sqrt((np.sin(q/2)**2).sum(1))
print("dice: %.4f +- %.4f"%(v.mean(), v.std()/np.sqrt(len(v))))
# a wave one part long and hbar c over the width
print("a wave one part long: %.3e J; hbar c/a: %.3e J; hardest ray 51 J: factors %.0f and %.0f"%(2*np.pi*hc/a,hc/a,2*np.pi*hc/a/51,hc/a/51))
# same factors at 3.7e-31 and at the Planck length
for w in (3.7e-31,1.616e-35):
    print("width %.3e m: hbar c/a %.3e J"%(w,hc/w))
# 2. strings: what broken partners leave: (1 TeV)^4 against dark energy's level
lev=5.25e-10 # J/m3
def rho(E_eV): return (E_eV*e)**4/(hc**3)
for E in (1e12,2.3e12):
    print("noise of order (%.1f TeV)^4: %.2e J/m3, over the level by 10^%.1f"%(E/1e12,rho(E),np.log10(rho(E)/lev)))
print("dark energy's level as an energy: %.2f meV"%(((lev*hc**3)**0.25)/e*1e3))
# 3. melting color's vacuum and the bias
for name,E in (("color",156.5e6),("bias",159.5e9)):
    print("%s melts at %.4g eV = %.2e K"%(name,E,E*e/kB))
g=106.75
T=159.5e9*e
print("heat at the bias' melting point: %.1e J/m3 (g=106.75)"%(np.pi**2/30*g*T**4/hc**3))
# 4. Higgs weight: gap
for th,er in ((129.6,1.5),(126.0,2.2)):
    print("said %.1f +- %.1f, measured 125.2: %.1f of its own errors"%(th,er,(th-125.2)/er))
# 5. Casimir plates
for d in (1e-6,1e-7):
    print("plates %.0e m apart pull with %.2e Pa"%(d,np.pi**2*hc/(240*d**4)))
# 6. ours: noise per voxel and per rows' cube beside each other
print("ours 3.7e6 J a voxel, rows %.3g J a cube for light alone"%(2*mean(160)*hc/a))
# 7. the leak into the grain of space (arXiv 1711.05183, their formula as read): Lambda = 16 alpha sqrt(5 pi^3/g) mt^4 T^3/(mp^5 hbar^2) eps(T)
mt,T,mp=173.0,100.0,1.2209e19
pre=16*np.sqrt(5*np.pi**3/100)*mt**4*T**3/mp**5   # GeV^2, times alpha*eps
H0=67.4e3/3.0857e22*hbar/(e*1e9)                  # GeV
Lam=3*H0**2*0.685
print("leak: Lambda/(alpha eps) = %.2e GeV^2, measured Lambda = %.2e GeV^2, so alpha*eps = %.2e"%(pre,Lam,Lam/pre))
for eps in (1e-4,2.7e-4,1e-3): print("   eps=%.1e -> Lambda = %.1f alpha Lambda_measured, alpha needed %.2f"%(eps,pre*eps/Lam,Lam/pre/eps))
print("   the same at T=159.5 GeV and equal eps: alpha smaller by %.1f"%((159.5/100)**3))
# loss today for water, alpha=1/4: 1e-70 g/(cm3 s)
print("   water loses %.1e J a second and cubic meter"%(0.25*1e-70*1e-3*1e6*c**2))
# 8. pairs of kinds told apart by each line, with the six boxes filled
import csv
rows=[r for r in csv.reader(open('/mnt/project-files/key-framings/hardware-map/cells.tsv'),delimiter='\t')][1:]
new={('1','readings'):'open',('7','readings'):'open',('8','readings'):'open',('13','readings'):'hand',('8','links'):'open',('8','strings'):'hand'}
m={}
for r in rows: m[(r[0],r[1])]=new.get((r[0],r[1]),r[2])
kinds=['smooth','strings','links','rows','ours','readings','flashes']
print("runs:",{k:sum(m[(str(l),k)] in('in','itself') for l in range(1,14)) for k in kinds})
print("by hand:",{k:sum(m[(str(l),k)]=='hand' for l in range(1,14)) for k in kinds})
print("open:",{k:sum(m[(str(l),k)]=='open' for l in range(1,14)) for k in kinds})
print("itself:",{k:sum(m[(str(l),k)]=='itself' for l in range(1,14)) for k in kinds})
import itertools
print("pairs told apart:",{l:sum(m[(str(l),a_)]!=m[(str(l),b_)] for a_,b_ in itertools.combinations(kinds,2)) for l in range(1,14)})
# 9. how many digits do the 26 numbers have, as measured? digits = -log10(relative error), errors from memory (PDG)
err={'1/137':1.5e-10,'electron':3e-10,'bias':5e-7,'dark energy':1.3e-2,'muon':2.2e-8,'tau':5e-5,'up':3e-2,'down':1.5e-2,'strange':9e-3,'charm':3.6e-3,'bottom':1.7e-3,'top':1.7e-3,
 'nu diff 1':2.5e-2,'nu diff 2':1e-2,'Higgs':9e-4,'color':7.6e-3,'weak (Z)':2.3e-5,'q-mix 1':3e-3,'q-mix 2':1.5e-2,'q-mix 3':6e-2,'q-mix 4':3e-2,'nu-mix 1':3e-2,'nu-mix 2':2.5e-2,'nu-mix 3':4e-2,'nu-mix 4':1.5e-1}
d={k:-np.log10(v) for k,v in err.items()}
print("digits in the 26 numbers as measured: %.0f (one neutrino weight unknown)"%sum(d.values()))
