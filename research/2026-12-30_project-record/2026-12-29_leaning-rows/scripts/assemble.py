"""Puts result.md together from its parts and the program's own tables."""
import io, contextlib, numpy as np
buf=io.StringIO()
with contextlib.redirect_stdout(buf): import s5_compare as S
open('out/s5_compare.txt','w').write(buf.getvalue())
P=lambda d,lo=0,hi=1e9: 'width^(%.2f +- %.2f)'%S.law(d,lo,hi)
r3=S.ratios(S.ss,S.csr,S.Wr); m3=S.ratios(S.sm,S.csm,(24,30,36)); l24=S.ratios(S.sn,S.csl,(24,)); l3=S.ratios(S.sn,S.csl,(8,10,12,14,17,20)); r2=S.ratios(S.ps,S.cpr,S.Wpr); l2=S.ratios(S.pn,S.cpl,S.Wp)
s1="**Against the count.** Round holes in space (24 to 100 parts) lie at %.1f to %.1f times the count, holes with three mirrors (24 to 36) at %.1f to %.1f times, lopsided ones of 24 parts at %.1f times. In the plane it's %.1f to %.1f times for lopsided holes (20 to 160) and %.1f to %.1f for round ones (160 to 452). Taken over all its widths, each of these sets lies within 10 percent of the count, the single lopsided width in space within 20. Below some 20 parts in space the inner edge is only two to four parts from the middle, and there the count fails: the holes grow %.0f to %.0f times faster."%(r3[0],r3[1],m3[0],m3[1],l24[0],l2[0],l2[1],r2[0],r2[1],l3[0],l3[1])
s2="**How fast it falls.** In space as %s for lopsided holes from 10 parts on, and as %s for round ones from 24 to 100. The count's own law is -2/3 for wide holes. In the plane as %s for lopsided holes and %s for round ones, where the count's law is -1/3. Shells: %s. Rings: %s."%(P(S.sn,10),P(S.ss),P(S.pn),P(S.ps),P(S.s3),P(S.rd('out/rings2.txt')))
b2=open('result_b2.md').read().replace('@@TABLE@@',open('out/tables.md').read().strip()).replace('@@SENT1@@',s1).replace('@@SENT2@@',s2)
t=open('result_head.md').read()+open('result_b1.md').read()+b2+open('result_b3.md').read()+open('result_tail.md').read()+open('result_pages.md').read()
open('result.md','w').write(t); print(s1); print(s2); print(len(t), t.count('@@'))
