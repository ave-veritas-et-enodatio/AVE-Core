import re,glob
t=open('/home/user/audit62/out/CHECK.md').read()
src={}
for f in glob.glob('/home/user/audit62/src/**/*',recursive=True)+glob.glob('/home/user/audit62/run/*/answer.md')+glob.glob('/home/user/audit62/sk/*/answer.md'):
    try: s=open(f).read()
    except Exception: continue
    s=s.replace('’',"'").replace('“','"').replace('”','"').replace('\n',' ')
    src[f.replace('/home/user/audit62/','')]=re.sub(r'\s+',' ',s).lower()
T=t.replace('’',"'")
for m in re.finditer(r'"([^"\n]+)"',T):
    q=m.group(1); k=q.strip().rstrip('.,').lower()
    parts=[p.strip() for p in k.split('...') if p.strip()]
    ln=T[:m.start()].count('\n')+1
    hit=[f for f,s in src.items() if all(p in s for p in parts)]
    print(ln,repr(q),'->',hit[:7] if hit else 'NOT FOUND')
