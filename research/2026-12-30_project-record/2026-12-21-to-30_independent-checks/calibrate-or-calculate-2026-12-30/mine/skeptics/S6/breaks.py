"""make the four breaks of D19, one copy each"""
import shutil, os, re
B='/home/user/audit63/sk/S6/'
def sub(d,f,a,b,n=1):
    p=B+d+'/'+f; s=open(p).read(); assert s.count(a)>=1,(d,f,a,s.count(a)); s=s.replace(a,b) if n==0 else s.replace(a,b,n); open(p,'w').write(s)
def mk(d):
    if os.path.exists(B+d): shutil.rmtree(B+d)
    shutil.copytree('/home/user/audit63/src3',B+d,ignore=shutil.ignore_patterns('__pycache__')); return d
# 1 color tied to the weak force by a fixed factor, where the strengths are used: at the top's scale on every kind
d=mk('b1'); sub(d,'engine/vacuum.py','    n = S.numbers(z); f = S.follows',"    z = dict(z, g3=z['g2']*Z0['g3']/Z0['g2'])                       # BREAK 1\n    n = S.numbers(z); f = S.follows")
# 2 the electron's tie typed in, on every kind
d=mk('b2'); sub(d,'engine/vacuum.py','    n = S.numbers(z); f = S.follows',"    z = dict(z, y_me=Z0['y_me'])                       # BREAK 2\n    n = S.numbers(z); f = S.follows")
# 3 the trough's steepness typed in on smooth space
d=mk('b3'); sub(d,'engine/vacuum.py',"d['weakloop'], d['colorloop'], d['steep'], d['trough']/_gev(c, h, G)","d['weakloop'], d['colorloop'], Z0['lam'], d['trough']/_gev(c, h, G)")
# 4 the Higgs from the top by a picked factor
d=mk('b4'); sub(d,'engine/software.py',"    l = z['lam'] / TROUGH; n['higgs'] = sqrt(2*l) * v if l > 0 else -sqrt(-2*l) * v","    n['higgs'] = 125.13/172.60 * n['top']                       # BREAK 4")
