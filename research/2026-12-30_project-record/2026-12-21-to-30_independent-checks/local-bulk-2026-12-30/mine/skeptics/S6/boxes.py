import csv,re
from collections import Counter
B='/home/user/audit62/'
rd=lambda p:{(int(r['line']),r['kind'].strip()):r for r in csv.DictReader(open(B+p,encoding='utf-8'),delimiter='\t')}
M=rd('src/local-bulk/cells-local-bulk.tsv'); b1=rd('run/B1/boxes.tsv'); b2=rd('run/B2/boxes.tsv'); O=rd('src/cells.tsv')
kinds=['smooth','ours','rows','flashes','readings','links','strings']; F=['fundamental','half','emergent','open','fails']
m={k:M[k]['from'] for k in M}; x={k:b1[k]['from'].strip() for k in M}; y={k:b2[k]['from'].strip() for k in M}
J=[k for k in M if m[k] not in('open','fails')]
def kappa(a,b):
    n=len(J); po=sum(a[k]==b[k] for k in J)/n; pe=sum(sum(a[k]==c for k in J)*sum(b[k]==c for k in J) for c in F)/n/n
    return round(po*n),round((po-pe)/(1-pe),2)
print('judged',len(J),'agree, kappa: map-B1',kappa(m,x),'map-B2',kappa(m,y),'B1-B2',kappa(x,y))
print('toss-ups',sum(b1[k]['confidence']=='toss-up' for k in J),sum(b2[k]['confidence']=='toss-up' for k in J))
print('FROM: both readers off the map, same answer:',[(k,m[k],x[k]) for k in J if m[k]!=x[k]==y[k]])
print('FROM: both off, answers differ:',[(k,m[k],x[k],y[k]) for k in J if m[k]!=x[k]!=y[k]!=m[k]])
print('FROM: one off:',[(k,m[k],x[k],y[k]) for k in J if (m[k]!=x[k])!=(m[k]!=y[k])])
print('WHERE: both off, same answer:',[(k,M[k]['where'],b1[k]['where']) for k in J if M[k]['where']!=b1[k]['where'].strip()==b2[k]['where'].strip()])
# how many of the fact lines carried the verdict word
rows=list(csv.reader(open(B+'blind/FACTS.tsv',encoding='utf-8'),delimiter='\t'))[1:]
fct={(int(r[0]),r[1]):r[2] for r in rows}
w=re.compile(r'\b(told|put in|built in|put on|picking|picked|picks|written in|by hand|come out|comes out|follow|follows|calculated|come with|comes with)\b',re.I)
print('judged boxes whose fact line has a verdict word:',sum(bool(w.search(fct[k])) for k in J),'of',len(J))
def show(name,ch):
    n=dict(m); n.update(ch)
    p=[k for k in O if O[k]['mark']=='in']; c=Counter(n[k] for k in p)
    print('\n'+name,'| of the',len(p),'put in:',[c[f] for f in F])
    for kd in kinds:
        a=[sum(m[l,kd]==f for l in range(1,14)) for f in F]; b=[sum(n[l,kd]==f for l in range(1,14)) for f in F]
        print('  %-9s'%kd,a,'->',b,'' if a==b else '*')
f,h,e,o=F[:4]
line1={(1,'smooth'):e,(1,'links'):e,(1,'strings'):e}
line5={(5,'strings'):h,(5,'readings'):h,(5,'links'):h}
line6={(6,'smooth'):h,(6,'ours'):h}
rest={(7,'readings'):f,(8,'strings'):o}
fixed={(7,'smooth'):e,(7,'links'):e}; settled={(7,'links'):h}
show('as it stands',{})
show('all moves, line 7 by the rule as fixed',{**line1,**line5,**line6,**rest,**fixed})
show('all moves, line 7 as settled later',{**line1,**line5,**line6,**rest,**settled})
show('fixed, but line 1 stays told',{**line5,**line6,**rest,**fixed})
show('settled, line 1 stays told',{**line5,**line6,**rest,**settled})
show('fixed + toss-ups rows 1 grows, rows 5 half',{**line1,**line5,**line6,**rest,**fixed,(1,'rows'):e,(5,'rows'):h})
show('draft X10 as worded (line 1 on 4 kinds; 6 smooth; 7 smooth grows; 5 strings, readings; 7 readings told; 8 strings open)',{**line1,(1,'rows'):e,(6,'smooth'):h,(7,'smooth'):e,(5,'strings'):h,(5,'readings'):h,**rest})
