# how many times heavier than Clowe's count the stars of each cluster have to be to meet the James Webb weights within 80 and 100 kpc,
# AVE-Core's rule on all visible matter; big cluster at its northern bright galaxy (main_gal)
import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
from scipy.optimize import least_squares
P,SC=B.POS,B.SIGMA_C; D=7.5; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
m=lambda k,s,a,b:float(k[((XX-P[s][0])/a)**2+((YY-P[s][1])/b)**2<1].mean()); W=lambda k,s,a:m(k,s,a,a)*np.pi*SC*a*a/1e13
gas,stars,_=B.build()
def lens(q): return B.kappa_map('all',gas,[(c,w*(q[0] if l=='main stars' else q[1] if l=='sub stars' else 1),p,l) for c,w,p,l in stars],[],xs,ys)
T={'first James Webb lens':((3.38,.12),(4.86,.24),(3.11,.14),(4.09,.25)),
   'second one (its big-cluster numbers are for the southern galaxy, 5 % errors taken)':((3.94,.20),(5.78,.29),(3.53,.18),(4.95,.25))}
for n,t in T.items():
    f=least_squares(lambda q:[(v-a)/e for v,(a,e) in zip((lambda k:(W(k,'main_gal',80),W(k,'main_gal',100),W(k,'sub_gal',80),W(k,'sub_gal',100)))(lens(q)),t)],[55.,55.],diff_step=.02,max_nfev=20)
    k=lens(f.x); print(f"{n}: stars x{f.x[0]:.0f} (big), x{f.x[1]:.0f} (small), errors left {np.round(f.fun,1)}; strengths {m(k,'main_gal',100,100):.2f} {m(k,'sub_gal',100,100):.2f}; galaxies over gas {m(k,'sub_gal',80,80)/m(k,'sub_gas',80,80):.2f} {m(k,'main_gal',125,250)/m(k,'main_gas',125,250):.2f}")
