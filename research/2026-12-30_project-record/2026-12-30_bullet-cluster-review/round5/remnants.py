import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
P,SC=B.POS,B.SIGMA_C; D=10.; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
e=lambda k,c,a,b: k[((XX-c[0])/a)**2+((YY-c[1])/b)**2<1].mean()
W=lambda k,s,R: e(k,P[s],R,R)*np.pi*R*R*SC/1e13
JW={'main_gal':{80:(3.38,.18),100:(4.75,.35),150:(8.42,.86),250:(16.7,1.4)},'sub_gal':{80:(3.11,.14),100:(4.09,.25),150:(5.79,.67),250:(8.7,1.3)}}
for core in (30.,60.,100.):
    gas,stars,_=B.build(rc_bullet=core)
    if core==60.: print('stars in 100 kpc, my model, 1e12:',_['stars_fit_1e12'],[ (l,'%.2e'%m,p.rc) for c,m,p,l in stars])
    for fb,fs in ((1,1),(16,12),(30,20),(46,30),(46,46),(60,40)):
        S=[(c,m*(fb if l=='main stars' else fs),p,l) for c,m,p,l in stars]
        k=B.kappa_map('all',gas,S,[],xs,ys)
        r=e(k,P['sub_gal'],80,80)/e(k,P['sub_gas'],80,80), e(k,P['main_gal'],125,250)/e(k,P['main_gas'],125,250)
        b=[W(k,'sub_gal',80),W(k,'sub_gas',80)]; b2=[e(k,P[s],125,250)*np.pi*125*250*SC/1e13 for s in ('main_gal','main_gas')]
        print(f"bullet core {core:.0f} stars x{fb},{fs}: strengths {e(k,P['main_gal'],100,100):.2f} {e(k,P['sub_gal'],100,100):.2f} | galaxies/gas {r[0]:.2f} {r[1]:.2f} | weights in Bradac's regions {np.round(b,1)} {np.round(b2,1)}")
        for s in JW: print('      ',s,'  '.join(f"{R}: {W(k,s,R):.2f} ({(W(k,s,R)-v)/u:+.1f} errors)" for R,(v,u) in JW[s].items()),flush=True)
