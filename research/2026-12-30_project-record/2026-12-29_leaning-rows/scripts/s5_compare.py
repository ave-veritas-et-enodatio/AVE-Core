"""S5, the end of it. Rates of the fastest growing level (x edge radius / c), lean at most 1.5, against a count with nothing fitted.
COUNT: only waves that run straight in and out gain without end at slow beats, at BOTH edges of the stretch where the lean is past one: gain of one round = (R/r1)^(d-1) kap1 kap2/(pi beat)^2 (loopgain.py, loopcut.py, gain_checks.py).
On straight rows the short part of the way throws them among all rho levels, and they get a turn in the straight lane once every 2 pi rho. So growth = gain/(2 pi rho), the gain taken at the growing wave's own beat.
rho by volume from rho.py: 0.4944 W in the plane, 0.0995 W^2 in space, W = edge radius in parts. A round hole splits the levels into classes; its straight waves share 1/8 (plane) or 1/48 (space) of them, and the mirror planes add some: x 1.22 and x (1 + 35/W), read off the number of levels the sums find.
The counts, in the grids' own frames, are from counts.py (out/counts_*.json), the wide ones from wide.py and chartdata.py."""
import numpy as np, os, re, json
def rd(*fs,tag=None,ok=lambda l:True):
    d=[]
    for f in fs:
        if os.path.exists(f):
            for l in open(f):
                t=l.split()
                if len(t)>4 and t[3]=='fastest' and (tag is None or tag in l) and ok(l): d.append((float(t[0]),float(t[4]),float(t[1]),float(t[2])))
    # one hole may have been searched twice, near beat 0 and near 0.3 c/R: keep the faster level of the two
    best={}
    for r in d: best[(r[0],r[2],r[3])]=max(r[1],best.get((r[0],r[2],r[3]),0))
    return np.array([(k[0],v,k[1],k[2]) for k,v in best.items()]).reshape(-1,4)
def mid(d,R):
    g=d[abs(d[:,0]-R)<1e-9,1]; return (np.exp(np.log(g).mean()),g.min(),g.max(),len(g)) if len(g) else None
def law(d,lo=0,hi=1e9):
    m=(d[:,0]>=lo)&(d[:,0]<=hi); X=np.log(d[m,0]);Y=np.log(d[m,1]);x=X-X.mean();p=(x*Y).sum()/(x*x).sum();r=Y-Y.mean()-p*x;return p,np.sqrt((r**2).sum()/(len(X)-2)/(x*x).sum())
C={}
for f in ('out/counts_space.json','out/counts_plane.json'): C[f[11:16]]=json.load(open(f))
cnt=lambda where,kind: (lambda W: C[where].get('%s %g'%(kind,W),[None])[0])
csr,csl,csm,cpr,cpl=cnt('space','round'),cnt('space','lopsided'),cnt('space','mirrors'),cnt('plane','round'),cnt('plane','lopsided')
def tab(nm,d,c,ring,Rs):
    print(nm); print('   width | rows: middle (from to), holes tried | count | rows/count | rings or shells')
    for R in Rs:
        a=mid(d,R)
        if a and c(R): b=ring.get(R); print('   %5g | %.3f (%.3f %.3f), %d | %.3f | %.2f | %s'%(R,*a,c(R),a[0]/c(R),'%.3f'%b if b else '-'))
ri={r[0]:r[1] for r in rd('out/rings2.txt')}; sh={}
for l in open('out/shells3.txt'):
    m=re.match(r'shells R=(\d+): .*middle ([\d.]+)',l)
    if m: sh[float(m[1])]=float(m[2])
pn=rd('out/big.txt','out/plane_n0.txt',ok=lambda l:l.split()[1]=='1.5'); ps=rd('out/plane_s.txt')
sn=rd('out/lop_all.txt','out/fast_n.txt','out/fast_n140.txt',tag='no symmetry'); ss=rd('out/fast_sm.txt','out/fast_sm100.txt',tag='full symmetry'); sm=rd('out/fast_sm.txt','out/lop_m.txt',tag='mirrors')
Wp=(20,28,40,56,80,113,160); Wpr=(160,226,320,452); Wl=(8,10,12,14,17,20,24); Wr=(24,28,34,42,50,60,70,85,100); Wm=(14,17,20,24,30,36)
if __name__=='__main__' or True:
    tab('PLANE, lopsided holes (no symmetry)',pn,cpl,ri,Wp); print('   falls as width^(%.2f +- %.2f)'%law(pn))
    tab('PLANE, perfectly round holes',ps,cpr,ri,Wpr); print('   falls as width^(%.2f +- %.2f)'%law(ps))
    print('   rings: width^(%.2f +- %.2f), 14 to 1280'%law(rd('out/rings2.txt')))
    tab('SPACE, lopsided holes (no symmetry)',sn,csl,sh,Wl); print('   falls as width^(%.2f +- %.2f) from 10 parts on'%law(sn,10))
    tab('SPACE, three mirrors only (1 in 8)',sm,csm,sh,Wm)
    tab('SPACE, perfectly round holes',ss,csr,sh,Wr); print('   falls as width^(%.2f +- %.2f), 24 to 100'%law(ss))
    s3=np.array([(k,v,0,0) for k,v in sh.items()]); print('   shells: width^(%.2f +- %.2f), %g to %g'%(*law(s3),s3[:,0].min(),s3[:,0].max()))
def ratios(d,c,Rs):
    q=[mid(d,R)[0]/c(R) for R in Rs if mid(d,R) and c(R)]; return min(q),max(q),float(np.exp(np.mean(np.log(q))))
for nm,d,c,Rs in (('space round 24 to 100',ss,csr,Wr),('space mirrors 24 to 36',sm,csm,(24,30,36)),('space lopsided 24',sn,csl,(24,)),('space lopsided 8 to 20',sn,csl,(8,10,12,14,17,20)),('plane lopsided',pn,cpl,Wp),('plane round',ps,cpr,Wpr)): print('rows/count, %s: from %.2f to %.2f, middle %.2f'%(nm,*ratios(d,c,Rs)))
G=6.67430e-11;c0=2.99792458e8;Ms=1.98847e30
r=2*G*67.9*Ms/c0**2; W=r/1e-31; w=2*np.pi*250; lo=27/4*(w*r/c0)**2; li=2*np.pi*0.0112*4*np.pi*W**2; print('a 250 Hz wave at 68 suns: %.1f lanes lead outside, %.1e run round inside: a first echo has %.0e of the energy'%(lo,li,lo/li))
# tables for the note
def row(R,cells): return '| %g | '%R+' | '.join(cells)+' |'
def c_(d,R,cn):
    a=mid(d,R); return ('%.3f (%d)'%(a[0],a[3]) if a else '', '%.3f'%cn(R) if a and cn(R) else '')
with open('out/tables.md','w') as f:
    f.write('**In space**\n\n| Edge radius in parts | Straight rows, lopsided hole | count | Straight rows, round hole | count | Shells |\n|---|---|---|---|---|---|\n')
    for R in sorted(set(sn[:,0])|set(ss[:,0])): f.write(row(R,[*c_(sn,R,csl),*c_(ss,R,csr),'%.3f'%sh[R] if R in sh else ''])+'\n')
    f.write('\n**In the plane**\n\n| Edge radius in parts | Straight rows, lopsided hole | count | Straight rows, round hole | count | Rings (one hole each) |\n|---|---|---|---|---|---|\n')
    for R in sorted(set(pn[:,0])|set(ps[:,0])):
        if R in (10,14): continue
        f.write(row(R,[*c_(pn,R,cpl),*c_(ps,R,cpr),'%.3f'%ri[R] if R in ri else ''])+'\n')
    f.write('\n(In brackets: how many holes were tried.)\n')
