# Our own look at the shell: energy rule and momentum rule on ONE slice of even swelling K, extra weight c (= 3(lambda-1)), G = 1.
# inside: r'^2 = 1 + Q s^2 (s = r/R, Q = R^2 K^2 (1+c/2)/9);  shell: rest mass m, rapidity x against the slice normal, p = m/R.
# outside: F(s) = 1 + Q s^2 + p^2 sinh^2 x / s^4 - (2 sqrt(1+Q) p cosh x - p^2)/s ; r'(just outside) = sqrt(1+Q) - p cosh x
# claim: a slice that reaches far away needs p cosh x < 2 sqrt(1+Q).
import sympy as sp, math, random
r,R,K,c,C,M,m,x=sp.symbols('r R K c C M m x',real=True)
F=1-2*M/r+sp.Rational(1,18)*c*K**2*r**2+(K/3-C/r**3)**2*r**2
q=K**2/9*(1+c/2); rin=sp.sqrt(1+q*R**2); rout=rin-m*sp.cosh(x)/R
Ms=sp.solve(F.subs(r,R)-rout**2,M)[0]
s,p,Q=sp.symbols('s p Q',positive=True)
G=1+Q*s**2+p**2*sp.sinh(x)**2/s**4-(2*sp.sqrt(1+Q)*p*sp.cosh(x)-p**2)/s
d=F.subs(M,Ms).subs(C,-m*R*sp.sinh(x)).subs(r,s*R)-G.subs({p:m/R,Q:q*R**2})
print('F in the short form, difference:',sp.simplify(sp.expand(d.rewrite(sp.exp))))
# numbers: random states, test if a slice reaches out, record the largest p cosh x / sqrt(1+Q)
def reaches(p,x,Q):
    w=math.sqrt(1+Q); ch=math.cosh(x); sh2=math.sinh(x)**2; b=2*w*p*ch-p*p
    f=lambda s:1+Q*s*s+p*p*sh2/s**4-b/s
    def minpos(a):  # min of f over s>a : s f is convex? check on a grid with refinement
        N=4000; best=9e9; 
        for i in range(N+1):
            s_=a*(1e4)**(i/N); v=f(s_); best=min(best,v)
        return best
    if p*ch<w: return minpos(1.0)>0
    # inward: first root below 1
    s_=1.0
    while s_>1e-4:
        s2=s_*0.998
        if f(s2)<=0:
            lo,hi=s2,s_
            for _ in range(60):
                mid=(lo+hi)/2
                if f(mid)<=0: lo=mid
                else: hi=mid
            return minpos(hi*1.0001)>0
        s_=s2
    return False
random.seed(1); mx=0; n=0
for _ in range(6000):
    p=10**random.uniform(-2,2); x=random.uniform(-5,5); Q=10**random.uniform(-6,4)
    if reaches(p,x,Q):
        n+=1; mx=max(mx,p*math.cosh(x)/math.sqrt(1+Q))
print('random states 6000, reach out:',n,' largest p cosh x/sqrt(1+Q):',round(mx,4),'(claim: below 2)')
