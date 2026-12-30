# Where are the rules told? Usage: python3 -I place.py rules-by-place.tsv      (put right after the check of 2026-12-30, 14:36 UTC)
import csv,sys,collections
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))
assert [r['rule'] for r in R]==list('abcdefghijklmnopq')
kinds=['smooth','links_on','strings','readings','rows','flashes','ours']
for k in kinds:
    c=collections.Counter(r[k] for r in R); assert sum(c.values())==17
    print('%-9s'%k,dict(c),'| bulk only:',''.join(r['rule'] for r in R if r[k]=='bulk'),'| missing:',''.join(r['rule'] for r in R if r[k]=='missing'),'| out:',''.join(r['rule'] for r in R if r[k]=='out'))
# our own 40, straight from the rules tracker (d71/rules.tsv: comes from, needs voxels, acts at)
any17=dict(voxel=2,wall=2,everywhere=6,bulk=7); own23=dict(voxel=4,wall=3,ring=6,corner=6,bulk=4)
assert sum(any17.values())==17 and sum(own23.values())==23
# one of the tracker's two voxel rules of the 17 says that no voxel has a state of its own, only the whole has one (.3097): that's told to the whole
place=2+2+4+3+6+6-1; print('ours in full: told to a voxel, wall, seam or corner',place,'| to the whole',1,'| at every size',6,'| to the bulk only',7+4,'| together',place+1+6+11)
assert place+1+6+11==40
# the tracker's seven bulk rules of the 17, by letter, have to be the ones marked bulk here
assert ''.join(r['rule'] for r in R if r['ours']=='bulk')=='cfgjmno'
print('ours, to the bulk only, by who sorts: 11 here, 14 and 16 by the two blind readers, 10 if g follows on ours as it does on rows. The three sorts share nine')
# rows: 17 minus the two that their own rules do (a, c), plus four rules of their own (light on links, line 3, line 5, line 7), all told to parts
rows=collections.Counter(r['rows'] for r in R); assert rows['out']==2
n=rows['part']+4+rows['whole']+rows['follows']+rows['missing']
print('rows (first count): told to a part',rows['part']+4,'| to the whole',rows['whole'],'| follows',rows['follows'],'| missing altogether',rows['missing'],'| together',n); assert n==19
# ours cut to the depth of rows: rule a goes off (their wall does its job), and eight rules of its own come on, two of them told to the bulk (space grows by new voxels; as many go out as come in)
o=collections.Counter(r['ours'] for r in R)
n=o['part']-1+6+o['everywhere']+o['whole']+o['bulk']+2
print('ours at the depth of rows: told to a part',o['part']-1+6,'| at every size',o['everywhere'],'| to the whole',o['whole'],'| to the bulk only',o['bulk']+2,'| together',n); assert n==24
