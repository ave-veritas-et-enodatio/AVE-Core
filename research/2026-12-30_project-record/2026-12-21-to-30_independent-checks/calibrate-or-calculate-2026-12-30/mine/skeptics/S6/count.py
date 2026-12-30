import csv, json, collections, sys
d=sys.argv[1]
rows=list(csv.reader(open(d+'/tests.tsv'),delimiter='\t')); H=rows[0]; R=rows[1:]
D=json.load(open(d+'/data.json')); grp={k['name']:k['group'] for k in D['kinds']}; idn={k['name']:k['id'] for k in D['kinds']}; base={k['name']:k.get('base') for k in D['kinds']}
c=collections.Counter(); per=collections.defaultdict(collections.Counter); cell={}
for r in R:
    for h,v in zip(H[1:],r[1:]):
        s=v.split(':')[0]; t=h.split()[0]; c[s]+=1; per[t][s]+=1; cell[(r[0],t)]=(s,v)
print(len(R),dict(c)); print({t:dict(x) for t,x in per.items()})
P=lambda t,f=lambda n:True: sum(1 for (n,q),v in cell.items() if q==t and v[0]=='pass' and f(n))
real=lambda n:grp[n]=='real'
parts={'T8':P('T8'),'T10':P('T10'),'T13':P('T13'),'T12 real':P('T12',real),'T3 nets':sum(1 for (n,q),v in cell.items() if q=='T3' and v[0]=='pass' and 'neighbors and loops' in v[1]),'T9 smooth':P('T9',lambda n:idn[n] in('smooth','links_on'))}
print(parts,sum(parts.values()))
print('T9 passes on',[idn[n] for (n,q),v in cell.items() if q=='T9' and v[0]=='pass'])
tr=[n for n in base if base[n]]; print(len(tr),[idn[n] for n in tr])
allp=sum(1 for (n,q),v in cell.items() if n in tr and v[0]=='pass'); print('passes on the kinds with base',allp)
same=0; diff=[]
nm={v:k for k,v in idn.items()}
for n in tr:
    for t in per:
        a=cell[(n,t)]; b=cell[(nm[base[n]],t)]
        if a[0]=='pass':
            if a[1]==b[1]: same+=1
            else: diff.append((idn[n],t,a[1][:110]))
print('same text as base',same,'different text',len(diff)); print(collections.Counter(x[1] for x in diff))
for k in D['kinds']:
    if k.get('base'): pass
dd=sum(1 for k in D['kinds'] if k.get('base') for t,v in k['tests'].items() if v[0]=='pass'); print('data.json: tests sent for based kinds that pass',dd, 'left out', sum(13-len(k['tests']) for k in D['kinds'] if k.get('base')))
cf=0
cant=lambda n,t: t in('T8','T10','T13') or (t=='T12' and real(n)) or (t=='T3' and 'neighbors and loops' in cell[(n,t)][1]) or (t=='T9' and idn[n] in('smooth','links_on'))
print('cant fail AND repeat',sum(1 for (n,t),v in cell.items() if v[0]=='pass' and cant(n,t) and n in tr and cell[(nm[base[n]],t)][1]==v[1]))
print('union',sum(1 for (n,t),v in cell.items() if v[0]=='pass' and (cant(n,t) or (n in tr and cell[(nm[base[n]],t)][1]==v[1]))))
