import csv,re
ids=[re.search(r'\[(\.\d+)\]',l).group(1) for l in open('/home/user/audit48/src/put_in.md') if re.match(r'\d+\. \[',l)]
S={r['id']:r for r in csv.DictReader(open('/home/user/audit48/theirs/sort.tsv',encoding='utf-8',newline=''),delimiter='\t')}
# tracker paragraph ids vs text ids: match by nearest
num={}
for k in S:
    best=min(ids,key=lambda i:abs(int(i[1:])-int(k[1:]))); num[k]=ids.index(best)+1
assert len(set(num.values()))==45
stay={num[k] for k in S if S[k]['proposed']=='Put in'}; anyv={num[k] for k in S if S[k]['for']=='any'}
R={'byrule':{1,2,3,5,7,8,9,10,15,16,17,18,19,20,21,22,23,25,27,28,29,33,34,36,39,40,42,43,44,45},
'byrow':{1,2,3,5,7,8,9,10,14,16,17,18,19,20,21,22,23,25,27,28,29,30,33,34,36,38,39,40,42,43,44,45},
'smooth':{1,2,3,5,7,8,9,10,14,16,17,18,19,20,21,22,23,25,27,28,29,33,34,36,39,42,43,44,45}}
print('theirs stay',len(stay),sorted(stay),'any',sorted(anyv))
for k,v in R.items(): print(k,len(v),'only theirs',sorted(stay-v),'only reader',sorted(v-stay))
maj={n for n in range(1,46) if sum(n in v for v in R.values())>=2}
print('majority',len(maj),'only theirs',sorted(stay-maj),'only readers',sorted(maj-stay))
print({n:[k for k in num if num[k]==n][0] for n in (4,6,10,12,13,14,15,24,30,31,35,37,38,40,42)})
