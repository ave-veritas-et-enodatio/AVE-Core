# my own quick look at the cosmic ray bound for iron: same formula as be_bundle.py, but the light quantum may not carry more push than one nucleon has
import numpy as np
from scipy.special import beta
HC,MN=1.973269804e-7,0.93827209e9
up=2*beta(3.7,4.3)/beta(.7,4.3)+beta(3.7,5.5)/beta(.7,5.5)
for E in (3.2e20,2.44e20,1e20):
  for A,nm in ((1,'proton'),(4,'helium'),(14,'nitrogen'),(56,'iron')):
    for cap,what in ((1,'theirs: up to all the push'),(1/A,'capped at one nucleon')):
        r=[]
        for c in (1/12,1/18):
            y=np.linspace(1e-6,.9999*cap,400001); gain=c*(y**3-up/A**2*(1-(1-y)**3)); need=(A*MN)**2/(2*E**2)*y/(1-y); ok=gain>0
            r.append(HC/E*np.sqrt((need[ok]/gain[ok]).min()) if ok.any() else np.nan)
        # one nucleon alone at E/A
        e=E/A; y=np.linspace(1e-4,.9999,100001); g=(y**3-up*(1-(1-y)**3))/12; n=MN**2/(2*e**2)*y/(1-y); ok=g>0
        print(f'{E:.2e} {nm:8s} {what:28s} edge {r[0]:.1e} body {r[1]:.1e} m; free nucleon at E/A edge {HC/e*np.sqrt((n[ok]/g[ok]).min()):.1e}')
