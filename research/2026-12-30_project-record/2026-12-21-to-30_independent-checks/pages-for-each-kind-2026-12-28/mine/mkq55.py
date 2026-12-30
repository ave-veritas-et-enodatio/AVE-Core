import json,glob
exec(open('/home/user/audit53/mkq.py').read().split("a=get(")[0])
def get2(start,end,maxn=6000):
    best=None
    for line in open(P):
        if start[:30] not in line: continue
        for s in walk(json.loads(line)):
            i=s.find(start)
            if i<0: continue
            j=s.find(end,i)
            if j<0: continue
            c=s[i:j+len(end)]
            if 900<len(c)<maxn and '\\n' not in c and "find('" not in c:
                best=best or c
    assert best,start; return best
a=get2("One more for your list, beside the step on three directions","wait for your word.")
b=get2("Step 8 of the hardware map is worked and ready for your check","marked as not ruled?")
def sheets(g): return ''.join('\n---\n## '+f.split('/')[-1]+'\n\n'+open(f).read() for f in g)
for d,h,m in(('55','11:48Z',a),('54','11:18Z',b)):
    fs=sorted(glob.glob(f'/home/user/audit{d}/blind/*.md'))
    print(d,len(m),fs)
    open(f'/home/user/audit{d}/out/QUESTION.md','w').write(f'# The message from the author\n\n## 2026-12-28, {h}\n\n{m}\n\n# Question sheets for the readers\n'+sheets(fs))
