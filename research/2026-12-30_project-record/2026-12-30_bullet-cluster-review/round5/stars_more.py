import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
P,SC=B.POS,B.SIGMA_C; D=10.; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
e=lambda k,c,a,b: k[((XX-c[0])/a)**2+((YY-c[1])/b)**2<1].mean()
A=np.pi*SC/1e13
T=np.array([4.3,2.1,16.3,10.8]); E=np.array([.2,.2,.9,.6])
gas,stars,_=B.build()
def show(tag,k):
    w=np.array([e(k,P['sub_gal'],80,80)*6400,e(k,P['sub_gas'],80,80)*6400,e(k,P['main_gal'],125,250)*31250,e(k,P['main_gas'],125,250)*31250])*A
    b156=e(k,P['main_gal'],125,156)/e(k,P['main_gas'],125,156); b2=e(k,P['main_gal'],125,125)/e(k,P['main_gas'],125,125)
    print(f"{tag:30s} k {e(k,P['main_gal'],100,100):.2f} {e(k,P['sub_gal'],100,100):.2f} weights {w.round(1)} errors from Bradac {((w-T)/E).round(1)} ratios small {w[0]/w[1]:.2f} big {w[2]/w[3]:.2f}, big with 125x156 kpc {b156:.2f}",flush=True)
for c in ('newton','all','all_4','stars'): show(c,B.kappa_map(c,gas,stars,[],xs,ys))
for f in (8,30,35,40,45,50,60,80,100,150): show(f'all, stars x{f}',B.kappa_map('all',gas,[(c,m*f,p,l) for c,m,p,l in stars],[],xs,ys))
