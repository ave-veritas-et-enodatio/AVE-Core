from math import *
l10=log10
print("2^120/120=%.3g  2^120=%.3g"%(2**120/120,2**120))
for n in (1e23,6.022e23,1e58): print("n=%g digits of 2^n/n: %.3g"%(n,n*l10(2)-l10(n)))
for n in (120,6.022e23,1e58): print("changed model, n~=120, n=%g: S>>%.3g"%(n,2**120/n))
print("--- F*2^n/n, and bound log2(1/(1-F))*2^n/n")
for name,n,F in [("Google67",67,1.5e-3),("Google70",70,2e-3),("Google103",103,1e-3),("ZCZ83",83,2.5e-4),("H2 56",56,.1),("Helios98 est",98,exp(-49*26*2e-3)),("103 whole",103,1),("Syc53",53,2e-3)]:
    b=log2(1/(1-F))*2**n/n if F<1 else float('nan')
    print("%-14s F=%.3g  F2^n/n=%.3g  bound=%.3g"%(name,F,F*2**n/n,b))
# keep the biggest amplitudes: f(1+ln1/f)=F
F=1e-3;lo,hi=1e-9,1e-3
for _ in range(200):
    m=sqrt(lo*hi)
    if m*(1+log(1/m))<F: lo=m
    else: hi=m
print("fraction of biggest amplitudes for F=.001: %.3g"%m)
print("sqrt memory (two halves) 103: 2^52/103=%.3g layers"%(2**52/103))
print("circuit text 103*40*3 bits=",103*40*3,"per column",120)
M=1e-4/1e-62
print("columns per cm2 %.3g, log2 %.2f"%(M,log2(M)))
for F in (.5,.9,.99,.999): print("F",F,"bits/amp %.2f"%log2(1/(1-F)),"qubits in one layer %.2f"%log2(M/log2(1/(1-F))))
V=1e-4*5e-4/1e-93
print("columns in chip volume 1cm2 x .5mm: %.3g log2 %.1f"%(V,log2(V)))
c=2.998e8
print("mesh routing 2 sides at light pace: %.3g s"%(2*1e29*1e-31/c), " 2.5 cm at c: %.3g s"%(0.025/c), "300 m at c %.3g s"%(300/c))
