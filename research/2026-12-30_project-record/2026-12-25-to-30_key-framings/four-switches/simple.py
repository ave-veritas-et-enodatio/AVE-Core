P_w=1769.0; P_n=619e3
def j(p): return f"{p:.3f} pairs = {p*P_w:,.0f} J widest = {p*P_n/1e3:,.0f} kJ at 1e-31"
print("lead C-D 0.05..0.09:", j(0.05), "|", j(0.09), "| 30,56 kJ ->", 30e3/P_n, 56e3/P_n, 30e3/P_n*P_w, 56e3/P_n*P_w)
print("E above D 0.19..0.21:", j(0.19), "|", j(0.21))
print("one seat for all, 3 kinds:", j(0.642))
print("B lone electron, Kelvin foam:", [j(p) for p in (1.65,1.04,0.71,0.37,0.35)])
print("B, four ports:", [j(p) for p in (1.60,0.95,0.61,0.23)])
print("one seat to four 0.36..0.39:", j(0.36), "|", j(0.39))
def zero(xs,ys):
    for (a,b),(c,d) in zip(zip(xs,ys),list(zip(xs,ys))[1:]):
        if b*d<0: return a+(c-a)*b/(b-d)
xs=[3,2.25,2,1.75,1.5]
print("zero Kelvin mine", zero(xs,[0.7729,0.2274,0.0674,-0.0800,-0.21]), "check", zero(xs,[0.80,0.27,0.11,-0.02,-0.16]))
print("zero ports  mine", zero(xs,[0.7279,0.1622,-0.0094,-0.1702,-0.32]), "check", zero(xs,[0.77,0.22,0.06,-0.08,-0.22]))
for p in (1.79,2.01): print("price", j(p))
print("price with Grant's rule 3:", j(3))
# by hand, dear ends: 4 seams, each kind 4 ways a seam, each way 1/(2x)
x=1.0
for name,share in (("flip rule",1/4),("two of three positions",1/2),("one switch a kind",1.0)):
    print(name,"silences",4*4*share/(2*x),"/x, gets back 2/x, left",4*4*share/(2*x)-2/x,"/x")
print("states: 3*3=",3*3," 2^4=",2**4, " 24 kinds:",24*4,24*2, " step ratio 0.9/0.75 =",0.9/0.75, "1/0.75=",1/0.75)
print("excl. lead in E (Kelvin) 0.030..0.076:", j(0.030), j(0.076), " ports:", j(0.005), j(0.014))
