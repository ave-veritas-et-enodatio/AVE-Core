import csv,math,re,itertools
from collections import Counter
S='/home/user/audit62/src/'; R='/home/user/audit62/run/'
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t'))
# ---- razor
top=dict(smooth=0,links_on=0,strings=1,readings=2,rows=4,flashes=3,ours=4)
src=open(S+'razor/three_counts.py').read(); ns={}
for l in src.splitlines():
    if re.match(r'(first|mended|R1|R2)\s*=',l): exec(l.split('   #')[0],ns)
T={'first':ns['mended'],'R1':ns['R1'],'R2':ns['R2']}
ans=rd(S+'razor/answers.tsv')
for k in top:
    a=Counter(r['answer'] for r in ans if r['kind']==k); print('answers.tsv',k,'own',a['own'],'owed',a['owed'],'vs',T['first'][k])
def out(T,t):
    print('==',t)
    tot={n:{} for n in T}
    for k in top:
        row=[]
        for n in T:
            o,w,f=T[n][k]; rules=17-f+o; al=26+top[k]+rules+w; assert al==43+top[k]+o+w-f; tot[n][k]=al
            row.append((al,rules,w,al-w,al-43,round(100*w/(al-43)) if al>43 else None))
        print('  %-9s all %s rules %s owed %s without %s level %s share %s'%(k,*[tuple(r[i] for r in row) for i in range(6)]))
    for n in T: m=max(tot[n].values()); print('  highest in',n,[k for k in top if tot[n][k]==m],m)
out(T,'as the step has it')
N={n:dict(T[n]) for n in T}
def ch(n,k,own=0,owed=0,off=0): o,w,f=N[n][k]; N[n][k]=(o+own,w+owed,f+off)
ch('first','rows',off=1); ch('first','ours',off=1)
for n in('R1','R2'): ch(n,'ours',off=2)
ch('R2','ours',owed=-1); ch('first','strings',off=-1)
out(N,'the check')
print('strings with shape found:',[43+1+sum(N[n]['strings'][:2])-N[n]['strings'][2]-26 for n in N])
# rule 5 by the letter: owed only where the mark is open or fails
cells={(int(r['line']),r['kind']):r['mark'] for r in rd(S+'cells.tsv')}
for r in ans:
    l,k=int(r['line']),r['kind']; m=cells[l,'smooth' if k=='links_on' else k]
    if r['answer']=='owed' and m not in('open','fails'): print('owed on a line marked',m,':',l,k,'|',r['words'])
# ---- boxes
key=lambda r:(int(r['line']),r['kind'].strip())
M={key(r):r for r in rd(S+'local-bulk/cells-local-bulk.tsv')}; A={key(r):r for r in rd(R+'B1/boxes.tsv')}; B={key(r):r for r in rd(R+'B2/boxes.tsv')}
g=lambda X,k:(X[k]['where'].strip(),X[k]['from'].strip())
J=[k for k in M if g(M,k)[1] not in('open','fails')]; print('judged',len(J),'boxes',len(M),len(A),len(B))
for a,b,n in((M,A,'step-B1'),(M,B,'step-B2'),(A,B,'B1-B2')):
    print(n,'from',sum(g(a,k)[1]==g(b,k)[1] for k in J),'where',sum(g(a,k)[0]==g(b,k)[0] for k in J),'both marks',sum(g(a,k)==g(b,k) for k in J))
print('toss-ups',sum(A[k]['confidence']=='toss-up' for k in J),sum(B[k]['confidence']=='toss-up' for k in J))
mv={(1,'smooth'):'emergent',(1,'links'):'emergent',(1,'strings'):'emergent',(5,'readings'):'half',(5,'strings'):'half',(5,'links'):'half',(6,'smooth'):'half',(6,'ours'):'half',(7,'links'):'half',(7,'readings'):'fundamental',(8,'strings'):'open'}
print('moves',len(mv))
for k,v in mv.items(): print('  ',k,g(M,k)[1],'->',v,'| B1',g(A,k)[1],A[k]['confidence'],'| B2',g(B,k)[1],B[k]['confidence'])
print('both readers off the step, box not moved by the check:')
for k in J:
    if g(A,k)[1]!=g(M,k)[1]!=g(B,k)[1] and k not in mv: print('  ',k,g(M,k)[1],'| B1',g(A,k)[1],A[k]['confidence'],'| B2',g(B,k)[1],B[k]['confidence'])
print('where: both readers off the step, same answer:',[(k,g(M,k)[0],g(A,k)[0]) for k in J if g(A,k)[0]==g(B,k)[0]!=g(M,k)[0]])
new={k:mv.get(k,g(M,k)[1]) for k in M}; keep={**new,**{(1,k):'fundamental' for k in('smooth','links','strings')}}
P=[k for k in M if cells[k]=='in']; print('put in',len(P))
for n,X in(('was',{k:g(M,k)[1] for k in M}),('new',new),('line 1 told',keep)):
    c=Counter(X[k] for k in P); print(n,[c[x] for x in('fundamental','half','emergent','open')])
    print('   ',{kd:[Counter(X[l,kd] for l in range(1,14))[x] for x in('fundamental','half','emergent','open','fails')] for kd in('smooth','ours','rows','flashes','readings','links','strings')})
# ---- rules by place
P=rd(S+'local-bulk/rules-by-place.tsv'); s=set(r['rule'] for r in P if r['ours']=='bulk')|{'o18','o19','o22','o23'}
d1=set('cfghijlmnopq')|{'o5','o18','o22','o23'}; d2=set('cfhjmnopq')|{'o5','o17','o18','o22','o23'}
print('bulk',len(s),len(d1),len(d2),'shared',sorted(s&d1&d2),len(s&d1&d2),'| g off:',len(s-{'g'}))
o=Counter(r['ours'] for r in P); r=Counter(x['rows'] for x in P)
print('ours at the depth of rows: 17+8 =',17+8,'bulk',o['bulk']+2,'| rows',17-r['out']+4,'bulk',r['bulk'],'| after a goes off: ours',24,'rows',19,'(a told on ours/rows:',[ (x['ours'],x['rows']) for x in P if x['rule']=='a'],')')
# ---- loss, stack
c=299792458.;hb=1.054571817e-34;q=1.602176634e-19;yr=3.15576e7;a=1e-31
L=c*13.8e9*yr; print('flat loss a beat %.2e'%(math.log(2)*a/L))
D=29000*c*yr; k=3.7e15*q/(hb*c); sh=math.log(2)*a/D; print('3.7 PeV: ka %.2e, share this light loses a beat at most %.2e, strength of the resistor (share at ka=1) %.2e'%(k*a,sh,sh/(k*a)**2))
print('2^120/120 %.3e; 2^103/103*1e-3 %.3e, whole %.3e'%(2**120/120,2**103/103*1e-3,2**103/103))
for n in(1e23,6.022e23): print('n %.3g: digits of 2^n/n %.3g'%(n,n*math.log10(2)-math.log10(n)))
m=1e-4/a**2; print('columns on a square cm %.1e'%m,[round(math.log2(m/math.log2(1/(1-F))),1) for F in(.5,.9,.99,.999)])
