"""The final run: every material on the same sheets, next to the marks. Seven parts that don't depend on each other: python mfinal.py 1 .. 7, then python mtable.py"""
import sys, json, time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from mbench import *; import mmarks as K
TMP=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tmp','')
ALL=[m for m in ALL if m!='held']                              # the newest material runs in part 6
HEAVY=['ours','uneven','t1-leaning','t2-pumped-ohms','t2-pumped-matched','t5-nonlinear']
NEXT=[('coils that don\'t feel each other',0),('next coils tied, +0.1',.1),('next coils tied, -0.1',-.1)]                            # sheet M2b
def rows_m1(m,d,cells,r):
    k=K.m1(m,d,cells); o=[]
    if r is None or k is None: return o
    if m in('ours','uneven','t11b-four-ports','flywheels') and r[0] and r[1]:              # which of the two swings along which handle is no matter: slower one first
        u=r[0]+r[1]; r=[[min(u)],[max(u)],r[2]]; k=tuple(sorted(k[:2]))+(k[2],)
    for i,n in enumerate(('one sideways wave','the other sideways wave')): o.append(('M1',m,'%s along %s, %d voxels long: pace over smooth'%(n,d,cells),r[i][0] if r[i] else None,k[i],3e-5))
    if cells==20: o.append(('M1',m,'push-pull wave along %s, %d voxels long: beat over smooth, or none'%(d,cells),r[2][0] if r[2] else None,k[2],3e-5))
    return o
def rows_m2(m,r):
    k=K.m2(m); o=[]
    if r is None or k is None: return o
    for i,way in enumerate(('upper line, to the right','upper line, to the left','lower line, to the right')):
        for n,t,tol in(('thru','share that gets through',.002),('other','share that changes line',.002),('back','share that comes back',.002),('gap','burnt (+) or pumped in (-)',.002),('late','lateness, smooth line = 1',.001)):
            if n=='late' and k[i][n] is None: continue
            o.append(('M2',m,'%s: %s'%(way,t),r[i][n],k[i][n],tol))
    return o
def part(p):
    J=[]
    if p==1: J=[('M0',M0,(d,c)) for d in DIR for c in(20,200)]+[('M1',M1,(m,d,20)) for m in ALL if m not in('uneven','ours') for d in DIR]+[('M1',M1,(m,d,200,401,(.97,1.005))) for m in('rows','t11b-four-ports') for d in DIR]+[('M3',M3,(m,)) for m in ALL]+[('M5',M5,(x,)) for x in(0,1e-6)]+[('M4',M4,(m,)) for m in('smooth','flashes')]
    if p==2: J=[('M1',M1,('ours',d,c)+((1601,(.3,1.9)) if c==20 else (401,(.97,1.005)))) for d in DIR for c in(20,200)]+[('M1',M1,('uneven',d,c)+((49,(.9960,.9980)) if c==20 else (13,(.99,1.01)))) for d in DIR for c in(20,200)]+[('M6',M6,(m,)) for m in ALL]
    if p==3: J=[('M2',M2,(m,)) for m in ALL if m not in HEAVY]+[('M2',M2,(m,)) for m in('ours','uneven','t1-leaning')]
    if p==4: J=[('M2',M2,(m,)) for m in('t2-pumped-ohms','t2-pumped-matched','t5-nonlinear')]
    if p==5: J=[('M1',M1,('flywheels',d,c)+((1601,(.3,1.9)) if c==20 else (401,(.97,1.005)))) for d in DIR for c in(20,200)]
    if p==6: J=[('M2b',M2b,()),('M8',M8,())]+[('M1',M1,('held',d,c)) for d in DIR for c in(20,200)]+[('low',M1,('held',d,c,1601,(.4/c,2.4/c))) for d in DIR for c in(20,200)]+[('M2',M2,('held',)),('M3',M3,('held',)),('M4',M4,('held',))]
    if p==7: J=[('M9',M9,()),('M9b',M9b,())]
    t0=time.time(); R=par(timed,[(f,)+a for _,f,a in J],4); o=[]
    for (s,f,a),(r,t) in zip(J,R):
        if isinstance(r,str): print(s,a,r); o.append((s,str(a[0]),'RUN',None,0,0)); continue
        if s=='M2b':
            for (what,_),x,k in zip(NEXT,r,K.m2b()): o+=[(s,'rows',what+': '+t,x[n],k[n],tol) for n,t,tol in(('thru','share that gets through',.002),('back','share that comes back',.002),('late','lateness, smooth line = 1',.001))]
            continue
        if s=='M9':
            k=K.m9(); W=dict(water='water',cold='a liquid without friction',jelly='jelly')
            for n,t in W.items(): o+=[(s,t,'share that goes straight through the middle',r['mid'][n],k['mid'][n],1e-5),(s,t,'share along the rim',r['rim'][n],k['rim'][n],1e-5),(s,t,'microjoules that the pump has paid by 1.9 s',r['paid'][n],k['paid'][n],1e-4*k['paid'][n]),(s,t,'and by 2.9 s, after letting go',r['end'][n],k['end'][n],1e-4*k['paid'][n])]
            o.append((s,'water','share half a second after its pump stops',r['later'],k['later'],1e-5)); continue
        if s=='M9b':
            k=K.m9b(); o+=[(s,m,t,r[n],k[n],tol) for m,n,t,tol in(('spring','spring','volts after 4 s',1e-4),('two wheels','wheels','volts after 4 s',1e-4),('two wheels','turned','whole turns after 4 s',5e-4),('gimbals','gone','seconds until the push back is gone',3e-4),('gripped stream, strong','strong_least','least volts while it runs on',3e-4),('gripped stream, strong','streamed','whole steps after 4 s',5e-4),('gripped stream, weak','caught','seconds until it is caught',3e-4),('gripped stream, weak','weak_least','volts at the end of its swing back',2e-4))]; continue
        if s=='M8':
            got,k,_=r; o+=[(s,m,t,got[n],k[n],tol) for m,n,t,tol in(('list A','first','the first clean tone, in beats of one link',2e-4),('list A','second','the second clean tone',3e-4),('list A','nine','how many clean tones, over the whole span',0),('list A','off_a','largest miss from the same list as a matrix, over the peak',1e-6),('list B','lowest','the lowest tone',2e-4),('list B','many','tones below list A\'s first',0),('list B','off_b','largest miss from the same list as a matrix, over the peak',1e-6),('A and B','mean','the mean of both readings: largest miss from the matrices',1e-6))]
            continue
        if s=='M0': u=K.unit(K.DIR[a[0]][0]); k=2*np.pi/a[1]; o.append((s,'rows (drawn open)','along %s, %d voxels long: pace over smooth'%a,r[-1],np.linalg.norm(2*np.sin(k*u/2))/k,3e-5))
        if s=='M1': o+=rows_m1(a[0],a[1],a[2],r) if a[0]!='held' else rows_m1(a[0],a[1],a[2],[r[0],r[1],r[2]])[:2]
        if s=='low': k=K.m1(*a[:3])[2]; o.append(('M1',a[0],'push-pull wave along %s, %d voxels long, sweep started near nought: beat over smooth, or none'%(a[1],a[2]),r[2][0] if r[2] else None,k if k>1e-6 else None,3e-5)); continue
        if s=='M2': o+=rows_m2(a[0],r)
        if s=='M3': k=K.m3(a[0]); o+=[(s,a[0],t,r[n],k[n],1e-4) for n,t in(('redder','light\'s beat over the atom\'s, after space grew by a tenth'),('keeps','what light keeps of its energy'),('paid','what goes to whoever stretches'))]
        if s=='M4': k=K.m4(a[0]); o.append((s,a[0],'watts that one electron gets out of nowhere',r['watts'],k,.01*k+1e-40))
        if s=='M5': k=K.m5(a[0]); o+=[(s,t,'weight over the right one, every part wrong by %g'%a[0],r[n],k[n],1e-6*k[n]) for n,t in(('one','one number (smooth)'),('stack','sixty-one stages (rows)'),('bucked','two that buck, for a ratio of 1e-9 (ours)'))]
        if s=='M6' and r is not None: k=K.m6(a[0]); o+=[(s,a[0],'joules of a whole charge on voxel %d of 8'%(i+1),r[i],k[i],2e-4*k[i]) for i in range(8)]
    if p==5: a,b,_=M7rows(); o+=[(sh,'flywheels',n,v,w_,tol) for sh,M,r in(('M7',K.m7(),a),('M7b',K.m7b(),b)) for (n,w_,tol),v in zip(M,r)]
    json.dump([[x if not isinstance(x,(np.floating,)) else float(x) for x in q] for q in o],open(TMP+'mfinal_%d.json'%p,'w')); print('part',p,len(J),'runs',len(o),'readings','%.0f s'%(time.time()-t0))
if __name__=='__main__': part(int(sys.argv[1]))
