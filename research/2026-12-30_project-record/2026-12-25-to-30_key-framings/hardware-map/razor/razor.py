# Occam's razor table. Usage: python3 -I razor.py cells.tsv answers.tsv
import csv,sys
C=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))
cells={(int(r['line']),r['kind']):r['mark'] for r in C}
state={(int(r['line']),r['kind']):r['state'] for r in C}
# 2026-12-30, 17:50Z: the marks go by meter readings now. A rule of the 17 goes off where at least one reading of its line is met and everything that's met comes out by itself (rule.md, at the end)
M={}
for r in csv.DictReader(open(sys.argv[3],encoding='utf-8'),delimiter='\t'): M.setdefault((int(r['line']),r['kind']),[]).append(r['mark'])
def byitself(l,k):
    met=[m for m in M[l,'smooth' if k=='links_on' else k] if m in('itself','in','trim')]
    return bool(met) and all(m=='itself' for m in met)
ans={(int(r['line']),r['kind']):r for r in csv.DictReader(open(sys.argv[2],encoding='utf-8'),delimiter='\t')}
kinds=['smooth','links_on','strings','readings','rows','flashes','ours']
lines=[1,2,3,4,5,6,7,9,10,11,12,13,14,15,16]   # 14 to 16 since 2026-12-30 15:40Z (Grant's card tap)
# numbers on top of the 26, at the depth of neat rows (pages-for-each-kind/result.md, checked)
# rows: spacing, which rows, how strongly an electron steps, and since step 14 (2026-12-29 20:01 UTC) how many stages; what's kept per stage takes the place of the electron's weight
top={'smooth':0,'links_on':0,'strings':1,'readings':2,'rows':4,'flashes':3,'ours':4}
# which of the 17 rules belongs to which line of the spec (tracker)
rule_line={'only differences count':4,'a full turn of the phase is no turn':4,'one top speed for everything':3,'in is stored plus out':1,
 "Planck's constant ties energy to rate, charge to phase":7,'the bias of 174 GeV':11,'only the same count on all three phases can be alone':12,
 'the weak force grips only the left half':11,'one pace runs everything at a place':9,'gravity reads only changes':6,
 'only the whole has a state, states add like waves, odds by the square':10,'nothing favors a direction in space':3,"gravity's own law":9,
 'the weak force has waves of its own':11,'color has eight waves':12,'which particles there are, an electron is two halves':5,'three times over':13}
assert len(rule_line)==17
def mark(l,k):
    # links laid on a space that's there run what smooth space runs (links-up-close/result.md); gravity's law comes out once the balance is put in
    return cells[l,'smooth'] if k=='links_on' else cells[l,k]
for l in lines:
    for k in kinds:
        a=ans[l,k]['answer']; assert a in('none','own','owed'),(l,k,a)
        m=mark(l,k)
        # the rule: open or failing lines are owed, and lines that come out by themselves cost nothing
        # (since the check, Z4: unless a rule of the 17 covers the line already, because nothing is charged twice)
        if m in('open','fails'): assert a=='owed' or ans[l,k]['words'].startswith('one of the 17'),(l,k,m,a)
        if byitself(l,k): assert a=='none' or k=='strings' and l==7,(l,k,m,a)
        if a=='owed' and m not in('open','fails'): print('  owed although the mark is "%s": line %d, %s: %s'%(m,l,k,ans[l,k]['words']))
print()
print('lines: met / in part / trimmed / missed / open, of 16')
print('%-9s %-14s %7s %5s %5s %5s %5s | %s'%('kind','lines','numbers','own','owed','out','calc','count'))
res={}
for k in kinds:
    kk='smooth' if k=='links_on' else k; st=[state[l,kk] for l in range(1,17)]
    runs=' / '.join(str(sum(s in g for s in st)) for g in (('put in','comes out'),('in part',),('trimmed',),('misses',),('open',)))
    own=sum(ans[l,k]['answer']=='own' for l in lines); owed=sum(ans[l,k]['answer']=='owed' for l in lines)
    out=[r for r,l in rule_line.items() if byitself(l,k)]
    if k=='links_on': out=["gravity's own law"]
    # one job, one entry (rule.md, 8; put to every kind alike since the check of 2026-12-30, 14:36 UTC):
    # rows: their own rules on lines 2 and 3 do what these two of the 17 say. ours: a wall is a capacitor and reads only a difference
    if k=='rows': out=['only differences count','one top speed for everything']
    if k=='ours': out=['only differences count']
    # strings: one pace follows from gravity's own law, as it does on smooth space, so it stays on every list (a pick, the two blind readers split)
    # line 7 since the settled marks (2026-12-30, 18:06Z): the electron's weight waits there now, and the three readings that are left follow from line 3, as they do on smooth space.
    # Planck's constant isn't what comes out, so its rule stays on every list by the same pick (rule.md, 8). By the letter of rule 3 it would go off, and strings would stand one lower
    if k=='strings': assert set(out)=={"gravity's own law",'one pace runs everything at a place',"Planck's constant ties energy to rate, charge to phase"},out; out=["gravity's own law"]
    n=26+top[k]; count=43+top[k]+own+owed-len(out); res[k]=count
    print('%-9s %-14s %7d %5d %5d %5d %5d | %d   (rules put in or owed: %d) out: %s'%(k,runs,n,own,owed,len(out),0,count,17-len(out)+own+owed,', '.join(out) or '-'))
print()
print('to draw level with smooth space:',{k:res[k]-res['smooth'] for k in kinds})
print('ours in full: numbers %d, rules put in %d, lines nobody has %d'%(36,40,sum(ans[l,'ours']['answer']=='owed' for l in lines)))
print('strings if somebody found the shape: %d entries (all 26 numbers would follow)'%(res['strings']-26))
# how far the picture hangs on single picks: numbers as the two blind readers of the pages had them
blind={'smooth':(28,28),'strings':(28,30),'readings':(30,30),'rows':(31,33),'flashes':(30,32),'ours':(30,31)}
for i in (0,1):
    print('with blind reader %d on the numbers:'%(i+1),{k:res[k]-26-top[k]+blind[k][i] for k in blind})
