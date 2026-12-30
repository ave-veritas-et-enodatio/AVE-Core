# how much of the lens the stars' own weight makes when they are 46 to 60 times heavier, and all numbers of such a case
import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
P,SC=B.POS,B.SIGMA_C; D=7.5; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
m=lambda k,s,a,b:float(k[((XX-P[s][0])/a)**2+((YY-P[s][1])/b)**2<1].mean()); W=lambda k,s,a:m(k,s,a,a)*np.pi*SC*a*a/1e13
for core in (30.,60.,100.):
    gas,stars,_=B.build(rc_bullet=core)
    for fb,fs in ((46,30),(46,46),(50,50),(55,55),(60,60)):
        S=[(c,q*(fb if l=='main stars' else fs if l=='sub stars' else 1),p,l) for c,q,p,l in stars]
        k=B.kappa_map('all',gas,S,[],xs,ys); n=B.kappa_map('newton',gas,S,[],xs,ys)
        print(f"core {core:.0f} x{fb},{fs}: within 80 and 100 kpc, small {W(k,'sub_gal',80):.2f} {W(k,'sub_gal',100):.2f} (visible alone {W(n,'sub_gal',80)/W(k,'sub_gal',80):.2f} {W(n,'sub_gal',100)/W(k,'sub_gal',100):.2f}), big {W(k,'main_gal',80):.2f} {W(k,'main_gal',100):.2f} (visible alone {W(n,'main_gal',80)/W(k,'main_gal',80):.2f} {W(n,'main_gal',100)/W(k,'main_gal',100):.2f}) | strengths {m(k,'main_gal',100,100):.2f} {m(k,'sub_gal',100,100):.2f} | galaxies/gas {m(k,'sub_gal',80,80)/m(k,'sub_gas',80,80):.2f} {m(k,'main_gal',125,250)/m(k,'main_gas',125,250):.2f} | 250 kpc small {W(k,'sub_gal',250):.1f} big {W(k,'main_gal',250):.1f}",flush=True)
