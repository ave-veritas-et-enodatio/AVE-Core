# Where are the rules told? Usage: python3 -I place.py rules-by-place.tsv
import csv,sys,collections
R=list(csv.DictReader(open(sys.argv[1],encoding='utf-8'),delimiter='\t'))
assert [r['rule'] for r in R]==list('abcdefghijklmnopq')
kinds=['smooth','links_on','strings','readings','rows','flashes','ours']
for k in kinds:
    c=collections.Counter(r[k] for r in R); assert sum(c.values())==17
    print('%-9s'%k,dict(c),'| bulk only:',''.join(r['rule'] for r in R if r[k]=='bulk'),'| out:',''.join(r['rule'] for r in R if r[k]=='out'))
# our own 40, straight from the rules tracker (d71/rules.tsv: comes from, needs voxels, acts at)
any17=dict(voxel=2,wall=2,everywhere=6,bulk=7); own23=dict(voxel=4,wall=3,ring=6,corner=6,bulk=4)
assert sum(any17.values())==17 and sum(own23.values())==23
place=2+2+4+3+6+6; print('ours in full: told to a voxel, wall, seam or corner',place,'| at every size',6,'| to the bulk only',7+4,'| together',place+6+11)
assert place+6+11==40
# the tracker's seven bulk rules of the 17, by letter, have to be the ones marked bulk here
assert ''.join(r['rule'] for r in R if r['ours']=='bulk')=='cfgjmno'
# rows: 17 minus the one their own rule does, plus four rules of their own (light on links, line 3, line 5, line 7), all told to parts
rows=collections.Counter(r['rows'] for r in R)
print('rows (first count): told to a part',rows['part']+4,'| to the whole',rows['whole'],'| to the bulk only',rows['bulk'],'| follows',rows['follows'],'| together',rows['part']+4+rows['whole']+rows['bulk']+rows['follows'])
# ours cut to the depth of rows: eight rules of its own, two of them told to the bulk (space grows by new voxels; as many go out as come in)
o=collections.Counter(r['ours'] for r in R)
print('ours at the depth of rows: told to a part',o['part']+6,'| at every size',o['everywhere'],'| to the whole',o['whole'],'| to the bulk only',o['bulk']+2,'| together',o['part']+6+o['everywhere']+o['whole']+o['bulk']+2)
