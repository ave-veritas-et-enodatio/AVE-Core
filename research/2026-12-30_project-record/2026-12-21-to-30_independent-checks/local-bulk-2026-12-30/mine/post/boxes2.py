import csv,collections
rows=list(csv.DictReader(open('/home/user/audit62/src/local-bulk/cells-local-bulk.tsv'),delimiter='\t'))
old={}
for l in open('/home/user/audit62/src/cells.tsv'):
    p=l.rstrip('\n').split('\t')
    if len(p)>2: old[(p[0],p[1])]=p[2]
b={(r['line'],r['kind']):r['from'] for r in rows}
def show(b,t):
    print(t, '39 put in:',dict(collections.Counter(b[k] for k in b if old.get(k)=='in')), 'n',sum(old.get(k)=='in' for k in b))
    for k in ['smooth','ours','rows','flashes','readings','links','strings']:
        print('   ',k,dict(collections.Counter(v for (l,kk),v in b.items() if kk==k)))
print('marks',collections.Counter(old.values()))
show(b,'step 15')
mv={('5','readings'):'half',('5','strings'):'half',('5','links'):'half',('6','smooth'):'half',('6','ours'):'half',('7','links'):'half',('7','readings'):'fundamental',('8','strings'):'open'}
b1=dict(b); b1.update(mv); show(b1,'moves, line 1 stays told')
b2=dict(b1); b2.update({('1',k):'emergent' for k in ('smooth','links','strings')}); show(b2,'moves with line 1')
for k in list(mv)+[('1','smooth'),('1','links'),('1','strings')]: print(k,'old map mark',old.get(k),'was',b[k])
