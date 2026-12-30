import json,re,sys,html
from collections import Counter
L={"a4a45943-eb38":"acts","0ba32b5b-e3e8":"from","e376c65f-4789":"needs","165ea9ff-1504":"know"}
t="".join(p.get("text","") for p in json.load(open(sys.argv[1])) if isinstance(p,dict))
t=t.replace('\\"','"').replace("\\n","\n")
rows=[]
for part in re.split(r"(?=<row id=['\"])",t)[1:]:
    r=part.split("</row>")[0]
    v={L[e]:l for e,l in re.findall(r"<dropdown id=['\"][^'\"]+['\"] enum=['\"]([^'\"]+)['\"] index=['\"]\d+['\"]>([^<]*)</dropdown>",r) if e in L}
    if not v: continue
    c=[html.unescape(re.sub(r'<[^>]+>','',x)).strip() for x in re.split(r"<cell[^>]*>",r)[1:]]
    rid=re.search(r"<row id=['\"]([^'\"]+)",r)[1]
    rows.append((rid,v,c))
print(len(rows))
P=[r for r in rows if r[1]['from']=='Put in']
print('put in',len(P),Counter((r[1]['acts'],r[1]['needs']) for r in P))
for rid,v,c in P: print(rid[-8:],'|',v['acts'],'|',v['needs'],'|',c[0][:260])
