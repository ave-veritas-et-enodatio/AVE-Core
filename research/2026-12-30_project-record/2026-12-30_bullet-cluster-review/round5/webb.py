# every reading of the rule against three lenses that also use multiple images of one background galaxy:
#   C25  Cha et al. 2025 (2503.21870), radii 80/100/150 from Table I of 2606.19454
#   R26  2601.22245, Fig. 8, read off the picture (webb2_curves.py); R21 the older Hubble one in the same figure
# weights in 1e13 suns inside 80, 100, 150, 250 kpc of the brightest galaxies
# The big cluster has two. Clowe's Table 2, and so main_gal here, is the northern one (R.A. 06:58:35.3): C25's row 'north'.
# R26's figure gives only the southern one (its BCG1), so its 'big' numbers are for that galaxy. In C25 the two are alike to 2 % at 100 kpc.
import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import json, numpy as np, bullet_check as B, per_galaxy as PG
HERE='/mnt/project-files/bullet-cluster-review'
P,G,A0,SC=B.POS,B.G,B.A0,B.SIGMA_C
D=7.5; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
R=(80,100,150,250)
LENS={'C25':{'small':(3.11,4.09,5.79,8.70),'big':(3.38,4.86,8.98,15.9)},
      'R26':{'small':(3.53,4.95,8.80,17.85),'big':(3.94,5.78,11.38,26.08)},
      'R21':{'small':(3.53,4.96,8.83,17.29),'big':(3.82,5.57,10.84,23.39)}}
ERR={'small':(.14,.25,.67,1.3),'big':(.12,.24,.70,1.4)}
rows=[]
def w(k,s,a,X=None,Y=None):
    X,Y=(XX,YY) if X is None else (X,Y)
    return float(k[np.hypot(X-P[s][0],Y-P[s][1])<a].mean())*np.pi*SC*a*a/1e13
def show(tag,k,X=None,Y=None):
    s=[w(k,'sub_gal',a,X,Y) for a in R]; b=[w(k,'main_gal',a,X,Y) for a in R]
    kb,ks=b[1]*1e13/(np.pi*SC*1e4),s[1]*1e13/(np.pi*SC*1e4)
    rows.append(dict(case=tag,small=[round(v,2) for v in s],big=[round(v,2) for v in b],k_big=round(kb,3),k_small=round(ks,3)))
    f=lambda v,L:' '.join(f'{a/b:4.2f}' for a,b in zip(v,L))
    print(f"{tag:56s} k {kb:.2f} {ks:.2f} | small {np.round(s,2)} of C25 {f(s,LENS['C25']['small'])} of R26 {f(s,LENS['R26']['small'])} | big {np.round(b,1)} of C25 {f(b,LENS['C25']['big'])} of R26 {f(b,LENS['R26']['big'])}",flush=True)
c=np.pi*1e4*SC/1e13
for n,L in LENS.items(): print(n,'strengths within 100 kpc: big %.2f, small %.2f'%(L['big'][1]/c,L['small'][1]/c))
gas,stars,_=B.build()
for case,name in (('newton','plain gravity'),('all','rule, all visible matter'),('all_4',"rule, July's way"),('stars','rule, stars only')):
    show(name,B.kappa_map(case,gas,stars,[],xs,ys))
src=open(HERE+'/real_galaxies.py').read().split('\nres = {')[0]
RG={'__file__':HERE+'/real_galaxies.py','__name__':'rg'}; exec(compile(src,'real_galaxies.py','exec'),RG)
vis,gh=PG.lens_of_gas(gas,stars); H={'listed':RG['build']('listed',2.0)[0]}; RG['w'][:]=1.0; H['with the faint tail']=RG['build']('all',2.0)[0]
for n,h in H.items():
    show(f'every galaxy ({n}), none for the gas',vis+h,PG.XX,PG.YY); show(f'every galaxy ({n}) and each gas cloud',vis+h+gh,PG.XX,PG.YY)
# the ceiling, 0.62 a0 everywhere round each cluster's center, read as a law for one place, plus the visible matter
class Tab:
    def __init__(s,r,m): s.r,s.m=r,m
    def menc(s,r): return np.interp(r,s.r,s.m)
rr=np.concatenate([[0.0],np.logspace(-1,np.log10(6000),3000)])
newton=lambda L:B.kappa_map('newton',L,[],[],xs,ys)
base=newton(B.strip(gas+stars))
for eb,es in ((1500.,800.),(3000.,2000.)):
    q=lambda e:Tab(rr,.62*A0*np.minimum(rr,e)**2/G)
    show(f'ceiling round both centers, edges {eb:.0f} and {es:.0f}',base+newton([(P['main_gal'],1.,q(eb)),(P['sub_gal'],1.,q(es))]))
def heavy(fb,fs):
    st=[(c_,m*(fb if l=='main stars' else fs if l=='sub stars' else 1),p,l) for c_,m,p,l in stars]
    return B.kappa_map('all',gas,st,[],xs,ys)
for fb,fs in ((8,8),(20,20),(30,30),(30,20),(46,30),(46,46),(55,55),(60,60),(70,70)): show(f'all visible matter, stars x{fb} big, x{fs} small',heavy(fb,fs))
json.dump(rows,open(HERE+'/out/round5_webb.json','w'),indent=0)
