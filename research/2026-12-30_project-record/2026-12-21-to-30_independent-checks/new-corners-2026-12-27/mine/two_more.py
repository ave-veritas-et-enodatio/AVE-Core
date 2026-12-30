# do electrons themselves turn a corner over? lowest levels by sorts with 0,1,2,3 electrons more than positrons (no cost for being wound up), and the share of wrong ones with a cost
from nk import *
x=float(sys.argv[1]); mx=int(sys.argv[2]); tp=float(sys.argv[3])
for Q in (0,1,2,3):
    p=PK(*ports(2,(0,0,1,1)),mx=mx+(Q&1),Q=(Q,),bg=(1 if Q&1 else 0))   # an odd number needs one standing end elsewhere, here at corner 0
    e={}
    for h in (15,14,11,12,10,9,0): e[format(h,'04b')]=p.sorts([h]).low(0,x,tp=tp,tol=1e-5)[0][0]
    print("four corners x %g t' %+.2f, at most %d ends, %d electrons more: all right %.4f, others above it: %s"%(x,tp,mx+(Q&1),Q,e['1111'],{k:round(v-e['1111'],4) for k,v in e.items() if k!='1111'}),flush=True)
