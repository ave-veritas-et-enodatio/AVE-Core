# 2601.22245 Table 3: gas fractions in 250 kpc circles: 0.10 round the small cluster's brightest galaxy (BCG3), 0.15 round its gas;
# in the big one 0.12 round the northern bright galaxy (BCG2, main_gal here), 0.10 round the southern one (BCG1) and 0.16 round the gas.
# With the gas model of this folder that gives a second galaxies-over-gas number, for these larger, overlapping circles.
import sys; sys.path.insert(0,'/mnt/project-files/bullet-cluster-review'); sys.dont_write_bytecode=True
import numpy as np, bullet_check as B
P,SC=B.POS,B.SIGMA_C; D=7.5; xs,ys=np.arange(-1150,951,D),np.arange(-800,751,D); XX,YY=np.meshgrid(xs,ys)
w=lambda k,s,a:float(k[np.hypot(XX-P[s][0],YY-P[s][1])<a].mean())*np.pi*SC*a*a/1e13
gas,stars,_=B.build(); g=B.kappa_map('newton',gas,[],[],xs,ys)
q={s:w(g,s,250) for s in P}; print('gas within 250 kpc, 1e13 suns',{s:round(v,2) for s,v in q.items()})
print('lens, galaxies over gas in 250 kpc circles: small %.2f, big %.2f'%((q['sub_gal']/.10)/(q['sub_gas']/.15),(q['main_gal']/.12)/(q['main_gas']/.16)))
S=((B.ra0-38.3)*15*B.cosd*B.SCALE,(B.de0-85.9)*B.SCALE); gs=float(g[np.hypot(XX-S[0],YY-S[1])<250].mean())*np.pi*SC*62500/1e13; print('round the southern bright galaxy: gas %.2f, galaxies over gas %.2f'%(gs,(gs/.10)/(q['main_gas']/.16)))
for c in ('all','all_4','stars'):
    k=B.kappa_map(c,gas,stars,[],xs,ys); print(c,'small %.2f, big %.2f'%(w(k,'sub_gal',250)/w(k,'sub_gas',250),w(k,'main_gal',250)/w(k,'main_gas',250)))
import per_galaxy as PG
HERE='/mnt/project-files/bullet-cluster-review'
src=open(HERE+'/real_galaxies.py').read().split('\nres = {')[0]
RG={'__file__':HERE+'/real_galaxies.py','__name__':'rg'}; exec(compile(src,'real_galaxies.py','exec'),RG)
vis,gh=PG.lens_of_gas(gas,stars); H={'listed':RG['build']('listed',2.0)[0]}; RG['w'][:]=1.0; H['with the faint tail']=RG['build']('all',2.0)[0]
v=lambda k,s,a:float(k[np.hypot(PG.XX-P[s][0],PG.YY-P[s][1])<a].mean())
for n,h in H.items():
    for t,k in (('none for the gas',vis+h),('and each gas cloud',vis+h+gh)):
        print('every galaxy',n,t,'small %.2f, big %.2f'%(v(k,'sub_gal',250)/v(k,'sub_gas',250),v(k,'main_gal',250)/v(k,'main_gas',250)))
for fb,fs in ((46,30),(46,46),(55,55)):
    k=B.kappa_map('all',gas,[(c,m*(fb if l=='main stars' else fs if l=='sub stars' else 1),p,l) for c,m,p,l in stars],[],xs,ys); print('stars',fb,fs,'small %.2f, big %.2f'%(w(k,'sub_gal',250)/w(k,'sub_gas',250),w(k,'main_gal',250)/w(k,'main_gas',250)))
