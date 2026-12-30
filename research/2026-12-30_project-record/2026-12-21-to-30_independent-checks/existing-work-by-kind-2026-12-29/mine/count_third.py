import csv,collections
rd=lambda p: list(csv.DictReader(open(p),delimiter='\t'))
k={r['row']:r for r in rd('mine/P2_key.tsv')}; a={r['row']:r for r in rd('run/P2/answers.tsv')}
c=collections.defaultdict(lambda:[0,0,0,0])
piles=collections.Counter()
for i,r in k.items():
    s=a[i]['pile'].strip().lower(); n = s.startswith('narrow')
    t=c[(r['table'], r['pile'])]; t[0]+=1; t[1]+=n
    piles[(r['pile'],s)]+=1
for q in sorted(c): print(q,c[q][:2])
print(piles)
tot={'findings':(28,215),'closed':(93,592),'tracker':(15,110),'claims':(3,331)}
