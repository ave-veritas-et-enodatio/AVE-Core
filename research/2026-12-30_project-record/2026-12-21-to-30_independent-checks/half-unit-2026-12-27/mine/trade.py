"""Part 1: the trade by way of the empty corner, exact."""
import sympy as sp, itertools
p=sp.symbols('phi',real=True); C,S=sp.cos(p/2),sp.sin(p/2)
sg=[sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-sp.I],[sp.I,0]]),sp.Matrix([[1,0],[0,-1]])]
T=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
def U(n,h=1): return C*sp.eye(2)-h*sp.I*S*sum((sp.Rational(1)*x*s for x,s in zip(n,sg)),sp.zeros(2))/sp.sqrt(3)
g=(1+2*sp.cos(p))/3
for h in (1,-1):
    for a,b,c in itertools.permutations(range(4),3):
        X=U(T[b],h).H*U(T[c],h)*U(T[a],h).H*U(T[b],h)*U(T[c],h).H*U(T[a],h)
        d=sp.simplify(sp.expand_trig(X.trace()/2-(-1+6*g**2-4*g**3)))
        if sp.simplify(sp.expand(sp.expand_trig(d)))!=0: print("differs",h,a,b,c,d)
print("scalar part = -1+6g^2-4g^3 for all 24 choices and both hands")
G=sp.symbols('G'); print(sp.factor(-1+6*G**2-4*G**3),[sp.N(sp.acos((3*r-1)/2)*180/sp.pi) for r in (sp.Rational(1,2),)])
