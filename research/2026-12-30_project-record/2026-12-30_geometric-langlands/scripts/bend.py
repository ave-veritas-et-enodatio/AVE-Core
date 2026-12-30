"""Swap at large signal: which bend of the line keeps it, and which loads keep it."""
import sympy as s
E=s.symbols('E1:4',real=True); B=s.symbols('B1:4',real=True); a,b,x,y,l=s.symbols('a b x y l',real=True)
Ev=s.Matrix(E); Bv=s.Matrix(B); S=(Ev.dot(Ev)-Bv.dot(Bv))/2; P=Ev.dot(Bv)
L=S+a*S**2+b*P**2
D=s.Matrix([s.diff(L,e) for e in E]); H=-s.Matrix([s.diff(L,q) for q in B])
c=s.expand(D.dot(H)-Ev.dot(Bv))                       # a turn of (E,H) into (B,D) is a symmetry only if this is zero
c4=sum(t for t in s.Add.make_args(c) if not (t.has(a**2) or t.has(b**2) or t.has(a*b)))
print("first-order swap condition D.H - E.B =",s.factor(c4))
# loads: one loop of charged waves (borrowed law: quantum electrodynamics), x = eas (magnet), y = ebs (electric)
half=s.series(x*l*s.coth(x*l)*(y*l)*s.cot(y*l),l,0,5).removeO().coeff(l,4)
zero=s.series(x*l/s.sinh(x*l)*(y*l)/s.sin(y*l),l,0,5).removeO().coeff(l,4)
def ab(expr):   # write as A (x^2-y^2)^2/4*... with S=(y^2-x^2)/2, P=xy
    A,Bc=s.symbols('A Bc'); sol=s.solve(s.Poly(s.expand(expr-(A*((y**2-x**2)/2)**2+Bc*x**2*y**2)),x,y).coeffs(),[A,Bc],dict=True)[0]
    return sol[A],sol[Bc]
A1,B1=ab(-half/8); A0,B0=ab(zero/16)                  # -1/(8 pi^2) and +1/(16 pi^2), common 1/pi^2 dropped
print("electron-like load      a:b =",s.Rational(A1/B1),"  (4 to 7)")
print("spin-less charged load  a:b =",s.Rational(A0/B0),"  (7 to 1)")
print("one electron plus two spin-less partners a:b =",s.Rational((A1+2*A0)/(B1+2*B0)))
u=s.symbols('u',positive=True)
BI=s.series(1/u*(1-s.sqrt(1-2*u*x-u*y**2)),u,0,2).removeO()   # x=S, y=P, u=1/b^2 (P^2/b^4 -> u^2 P^2 /u)
BI2=s.series((1-s.sqrt(1-2*u*x-u**2*y**2))/u,u,0,2).removeO()
print("square-root (Born-Infeld) line, bend terms:",s.expand(BI2-x))
