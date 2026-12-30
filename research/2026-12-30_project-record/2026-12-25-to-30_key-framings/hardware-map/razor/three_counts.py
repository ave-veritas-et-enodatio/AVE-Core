# The razor table after its independent check. Usage: python3 -I after_check.py
# own and owed by line for the three counts, off = rules of the 17 that come out; numbers on top are the same for all three (given to the readers)
import math
# since step 14 (metamaterials, checked 2026-12-29 20:01 UTC) rows run line 7 by a stack of stages: one more number (how many stages), and for the two readers, who had no rule on that line, one more rule
top=dict(smooth=0,links_on=0,strings=1,readings=2,rows=4,flashes=3,ours=4)
# (own, owed, off)
first ={'smooth':(0,0,0),'links_on':(2,1,1),'strings':(1,2,2),'readings':(3,5,0),'rows':(4,4,0),'flashes':(1,9,2),'ours':(8,2,0)}
mended={**first,'strings':(1,2,1),'rows':(4,3,2),'flashes':(0,8,2),'readings':(2,5,0),'ours':(8,1,1)}   # Z4: a line that one of the 17 covers isn't charged twice; and one job, one entry (2026-12-30, local-bulk/questions.md, R1): rows' own rule on line 3 takes 'one top speed for everything' off, flashes 6 and readings 9 are covered by the 17. Since the check of step 15 (2026-12-30, 14:36 UTC): 'only differences count' goes off for rows and ours (their own rules on line 2 do it), and 'one pace runs everything' is back on for strings (it follows from gravity's law on smooth space, too)
R1={'smooth':(0,0,0),'links_on':(1,0,1),'strings':(0,2,3),'readings':(1,3,0),'rows':(2,3,0),'flashes':(0,6,2),'ours':(3,2,2)}   # ours since the check of step 15: this reader's own rules on line 9 (gravity's own law once more) and on line 2 (no wall pulls harder because of where it looks = nothing favors a direction) are two of the 17
R2={'smooth':(0,0,0),'links_on':(1,0,1),'strings':(0,2,2),'readings':(1,6,0),'rows':(3,3,1),'flashes':(0,9,2),'ours':(4,3,2)}   # rows: this reader has a rule of their own on line 3, too, so the same one goes off. R1 has none there, so nothing changes. ours since the check of step 15: the same two as in R1. Its owed entry on line 3 stays, as every owed entry does (the check's second read, 2026-12-30, 15:05 UTC)
# lines 14 to 16 since 2026-12-30, 15:40Z (Grant's card tap): three directions are told on every kind (one own entry each), and nobody has lines 15 and 16 (two owed each).
# Put to all three counts alike by the rule. The two readers answered 13 lines only. The first count stays as it was.
for t in (mended,R1,R2):
    for k in t: o,w,f=t[k]; t[k]=(o+1,w+2,f)
# marks by meter readings, 2026-12-30, 17:50Z: flashes' two rules on line 3 go back on in all three counts (only waves without spin have been shown to run there), and line 14 goes from own to owed where it's open
for t in (mended,R1,R2):
    o,w,f=t['flashes']; assert f==2; t['flashes']=(o,w,0)
    for k in ('flashes','readings','ours'): o,w,f=t[k]; t[k]=(o-1,w+1,f)
o,w,f=mended['ours']; mended['ours']=(o-1,w+1,f)            # line 1, first count only (the readers had their own answers there)
o,w,f=mended['readings']; mended['readings']=(o-1,w+1,f)    # line 7, first count only
# the marks as the independent check settled them, 2026-12-30, 18:06Z: line 10 on flashes is put in now, by the quantum rule that's one of the 17, so its owed entry goes, in all three counts
for t in (mended,R1,R2): o,w,f=t['flashes']; t['flashes']=(o,w-1,f)
trim=dict(smooth=55,links_on=55,strings=None,readings=None,rows=None,flashes=None,ours=196)   # digits of the trims, graded-by-readings/digits.py; None: the lines that would show one are open
BASE=c0=46   # smooth space with 16 lines (43 with 13)
def c(t,k):
    o,w,f=t[k]; return 43+(3 if t is first and k=='rows' else top[k])+o+w-f   # the first count stays as it was
rng=lambda v:'%d'%min(v) if min(v)==max(v) else '%d to %d'%(min(v),max(v))
print('%-9s %-9s %-10s %-10s %-9s %-12s %-16s %s'%('kind','numbers','rules in','owed','in all','without owed','owed/gap','(first count, mended, R1, R2)'))
for k in top:
    T=[mended,R1,R2]
    rules=[17-t[k][2]+t[k][0] for t in T]; owed=[t[k][1] for t in T]; allc=[c(t,k) for t in T]; wo=[a-b for a,b in zip(allc,owed)]
    share=['%.0f%%'%(100*(o-2)/(a-BASE)) if a>BASE else '-' for o,a in zip(owed,allc)]   # both beyond what smooth space has
    assert all(26+top[k]+r+o==a for r,o,a in zip(rules,owed,allc))
    print('%-9s %-9d %-10s %-10s %-9s %-12s %-16s %s'%(k,26+top[k],rng(rules),rng(owed),rng(allc),rng(wo),' '.join(share),(c(first,k),c(mended,k),c(R1,k),c(R2,k))))
print('a kind nobody ever looked at:',43+15)
print('digits of the trims (3.3 bits each):',{k:(v if v is None else '%d digits, %.0f bits'%(v,v*math.log2(10))) for k,v in trim.items()})
print('one shape: 10^500 = %.0f bits, 10^272000 = %.0f bits; the 26 numbers as measured %.0f to %.0f bits'%(500*math.log2(10),272000*math.log2(10),79*math.log2(10),235*math.log2(10)))
print('strings with the shape found:',[c(t,'strings')-26 for t in (mended,R1,R2)])
# if the parts of the rows are plain, with whole-number steps, and follow one rule (cond-mat/0407140), light, whole charge and half units come from that:
# off go 'only differences count' and 'a full turn of the phase is no turn' (that's what whole steps are), and in the first count light's own rule on line 2
sw={'mended':(4,5,3),'R1':(3,5,2),'R2':(4,5,3)}
print('rows out of plain parts with whole-number steps:',{n:43+top['rows']+o+w-f for n,(o,w,f) in sw.items()})
