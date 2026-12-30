"""my own: (1) a springy wall that only has to rest, (2) straight or curved fits on the author's own rows, (3) film plus what it seals in"""
import json, numpy as np
D='/home/user/audit47/full/research/2026-12-23_spherical-voxel-working-scripts/gravitysize/out/'
N=11.6494; A1=2.65737; X=lambda k: 7.0898*np.sqrt(k) if k>0 else float('nan')
for K in (10,60,200):
    d=json.load(open(D+f'even_{K}.json')); F=d['fits']; q=['walls','walls x span','walls x span^2']
    m=[F[i]['flat'] for i in q]; s=[F[i]['slope'] for i in q]; e0=F['noise, whole lines']['flat']; kn=-F['noise, whole lines']['slope']
    print(f'evened {K}: flat {np.round(m,4)}, slopes {np.round(s,4)}, noise {e0:.2f}, light share {kn:.3f} = {X(kn):.2f}')
    for st in (6.25,10,19):
        c2=st*N/(2*A1)
        c0,c1=np.linalg.solve([[m[0],m[1]],[2*m[0],3*m[1]]],[-e0-c2*m[2],e0-4*c2*m[2]])
        k0=-(c0*s[0]+c1*s[1]+c2*s[2])
        # one favorite length: c2 A (l-l0)^2 with rest at its own room incl. noise: c0=c2 l0^2, c1=-2 c2 l0: 2 m0 l0^2 - 6 m1 l0 + 4 m2 = e0/c2
        r=np.roots([2*m[0],-6*m[1],4*m[2]-e0/c2]); out=[]
        for l0 in r:
            c=(c2*l0*l0,-2*c2*l0,c2); out.append((float(np.real(l0)),float(-(c[0]*s[0]+c[1]*s[1]+c[2]*s[2])),float(c[0]*m[0]+c[1]*m[1]+c[2]*m[2]+e0)))
        # any level L at rest: E0+E1+E2 = L - e0
        lev=[]
        for L in (0,.5*e0,e0,2*e0):
            a0,a1=np.linalg.solve([[m[0],m[1]],[2*m[0],3*m[1]]],[L-e0-c2*m[2],e0-4*c2*m[2]]); lev.append(round(-(a0*s[0]+a1*s[1]+c2*s[2]),3))
        print(f'  stiff {st}: c0 {c0:.1f} c1 {c1:.1f} c2 {c2:.1f} level nought: {k0:+.3f} -> {X(kn+k0):.2f}; one favorite length: '+', '.join(f'l0 {a:.3f} {b:+.3f} level {c:.1f} -> {X(kn+b):.2f}' for a,b,c in out)+f'; levels 0, e0/2, e0, 2e0: {lev}')
print('film with a trapped plain wave (ball, hard walls, 0.753 per cent):')
for K,b in ((60,.1740),(10,.1773),(200,.1836)):
    kn=-json.load(open(D+f'even_{K}.json'))['fits']['noise, whole lines']['slope']
    for f in (.85,2,4,5,7):
        w=b*f; t=.00753*(2*f-1)*N; print(f'  {K} f {f}: film {w:.2f}, sealed {t:.2f}, light {kn:.2f}: law {100*(w+t)/(w+t+kn):.0f} per cent, {X(w+t+kn):.1f}')
w=.1822*7;t=.00753*13*N; print('as they fell f 7',X(w+t+1.705), (w+t)/(w+t+1.705)); 
for b,kn in ((.1740,1.375),(.1822,1.705)): print('even at f =', (kn+.00753*N)/(b+2*.00753*N))
print('fits, order 1, 2, 3 on the eight means:')
for K in (0,10,60,200):
    d=json.load(open(D+f'even_{K}.json'))
    for nm in ('noise, whole lines','noise, springs','walls'):
        if nm not in d['names']: continue
        i=d['names'].index(nm); x=np.array(d['x']); y=np.array([r[i] for r in d['mean']],float); e=np.array([r[i] for r in d['error']],float)
        ok=np.isfinite(y)&(e>0)&np.isfinite(e); out=[]
        if ok.sum()<5: print(K,nm,'few',ok.sum()); continue
        for o in (1,2,3):
            M=np.vander(x[ok],o+1,increasing=True)/e[ok][:,None]; C=np.linalg.inv(M.T@M); c=C@M.T@(y[ok]/e[ok]); chi=((M@c-y[ok]/e[ok])**2).sum(); out.append(f'{-c[1]:.4f}+-{C[1,1]**.5:.4f} (chi {chi:.1f}/{ok.sum()-o-1})')
        print(f'  {K:3d} {nm:20s}',' | '.join(out))
