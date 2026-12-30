import csv
S={r['id']:r for r in csv.DictReader(open('/home/user/audit48/theirs/sort.tsv'),delimiter='\t')}
C=list(csv.DictReader(open('/home/user/audit48/map/clashes.tsv'),delimiter='\t'))
N={r['id']:r for r in csv.DictReader(open('/home/user/audit48/theirs/new_lines.tsv'),delimiter='\t')}
print(len(C))
for c in C:
    f=lambda k: (S[k]['proposed']+' | '+S[k].get('to','')) if k in S else ('NEW '+N[k]['for'] if k in N else '-')
    print(c['a'],'/',c['b'],':',f(c['a']),'//',f(c['b']))
