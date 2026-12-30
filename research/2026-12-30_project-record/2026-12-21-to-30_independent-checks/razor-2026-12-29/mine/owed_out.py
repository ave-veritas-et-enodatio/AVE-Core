# the map's own count with the owed entries left out, and what naming one shape costs in yes-or-no answers
import csv,math
a=list(csv.DictReader(open('/home/user/audit59/src/answers.tsv'),delimiter='\t'))
c=dict(smooth=43,links_on=45,strings=45,readings=53,rows=54,flashes=54,ours=57)
for k in c: print(k,c[k],'owed',sum(r['kind']==k and r['answer']=='owed' for r in a),'without',c[k]-sum(r['kind']==k and r['answer']=='owed' for r in a))
print('10^500:',500*math.log2(10),'10^272000:',272000*math.log2(10),'26 numbers:',(500-421)*math.log2(10),(500-265)*math.log2(10))
