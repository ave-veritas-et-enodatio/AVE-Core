import re
p='/home/user/audit51/out/CHECK.md'; t=open('/home/user/audit51/out/draft4.md').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
def cut(a,b,new):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]); i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
# head
r("took in what you had added since (`result.md`, \"Two readings\", and two sentences on the page).","took in what you had added since (`result.md`, \"Two readings\"; on the page two sentences and the paragraph \"Both roads are one equation\").")
r("and three for a last look.","three for a last look, and two after that for what you had added.")
r("so compare a sentence with the paper before you print it as a quotation.","so compare a sentence with the paper before you print it as a quotation. *Ready wording for the page* stands in `PAGE-TEXTS.md` next to this file, with what each piece replaces.")
r("What a growing universe does to a body you found yourself while we were at it, and we agree (N3).","What a growing universe does to a body you found yourself while we were at it, and we agree. Only a difference in price can't be what drives the vacuum, as framing 73 now says (N3).")
# N1
r("Other cuts give 2.0 to 3.6 sigma. That's their standard run. For your law,","That's their standard run, and other cuts of the data give 2.0 to 3.6 sigma. For your law,")
r("The page's \"at most\" can't be promised any more.","The page's \"at most\" can't be promised any more. Framing 73 repeats the 0.4 percent.")
cut("*For the page,* after \"1.01 times","|\n| **N2**","*Page texts:* B1 to B3 ")
# N2
r("(G4: \"strongly coupled\", \"it isn't safe\", and soft spot 3).","(G4: \"strongly coupled\", \"it isn't safe\", and soft spot 3), and framing 73 names the strong coupling in its last lines. This tab doesn't.")
cut("*The link:* as your soft spot 3","\"Every body that stands alone\" rests on","*The link:* 2103.00929 goes case by case and has no sentence on every body. In its abstract it says that the law \"cannot be equivalent to general relativity, even in vacuum\". Your soft spot 3 has that second part, the page has neither. ")
cut("*For the page,* in place of the paragraph's first sentences","|\n| **N3**","*Page texts:* A1 to A4 ")
# N3
r("| **N3** | agreed |","| **N3** | agreed, but for one sentence |")
cut("*On \"one price\":*","*Holes:*","""*On "one price":* the sum is right, one more voxel costs the same everywhere. What you draw from it isn't: "That's an answer to what framing 73 left open, what drives the vacuum: a difference in that price", and framing 73 now says the same, a little below its older "So what drives it is open again". In this law there's never such a difference, at any place or beat, because the pace sags at once so that there's none. The case that framing 73 holds against the older answer settles it: a hole that was always there keeps its full drain with that cost at zero everywhere, like a current in a superconducting loop that needs no voltage. We worked that exactly, for any extra weight (93 percent sure). So the older sentence is the right one. *Three smaller things there:* the cost is zero not only "with nothing growing" but whenever the growth rate doesn't change. While growth slows, as now, it's minus the average energy of matter, some −2.4 × 10⁻¹⁰ J per cubic meter. "One price" is taken already, for the one put in by hand (framings 5 and 15, and the map), so give this one another name. And 7 × 10⁻¹⁸ a second goes with 4.5 billion years, for 4.8 it's 6.6 × 10⁻¹⁸. *McVittie:* right, we got 3H exactly, outside of 2GM/c². The solution also carries over to your law with an extra weight. It says nothing about the inside of a star or an atom, that comes from your equation. """)
r("*3/4 of the radius* (`result.md`, G4) is","*3/4 of the radius* (`result.md`, G4, and framing 73) is")
cut("*For the page,* after \"4.8 billion years","|\n| **N4**","*Page texts:* F1 to F3 ")
# N4
r("The doc has the cure, springs that slow down with the pace (\"How the sag pays\"), and the toy doesn't.","Framing 21 has the cure, springs that slow down with the pace (\"How the sag pays\"), and the toy doesn't.")
cut("*For the page,* in place of the whole paragraph","|\n| **N5**","*Page texts:* E1 and E2 ")
# N5
r("and now it has nothing on it.","and now that paragraph has nothing on it.")
cut("*For the page:* \"A circuit needs no master clock","|\n| **N6**","*Page texts:* C1 and C2 ")
# N6
r("So make it two rows.","So make it two rows (D7).")
cut("*For the page, on the proof*","|\n| **N7**","*Page texts:* D1 to D8 ")
# N7
r("so the doorway is a case of \"nearly\", too |","so the doorway is a case of \"nearly\", too. *Page text:* G |")
# N8
r("The doc has an older reading of the same star.","Framing 21 has an older reading of the same star.")
# N9
cut("*For the page:* \"The lightest thing","*Motion of electrons","*Page text:* H. ")
r("The equation for swelling and pace, in general, but for the sign of P.","The equation for swelling and pace, in general, but for the sign of P. So the page's new paragraph \"Both roads are one equation\" holds. Its \"exact algebra\" is for a simple case only, as `result.md` says, but one of us got the equation without any symmetry.")
r("Nobody has read a paper whole and by eye.","Nobody has read a paper whole and by eye. The two readers at the end took your equation as given.")
r("which is where the 4.2 comes from.","which is where the 4.2 comes from.")
open(p,'w').write(t)
assert 'For the page' not in t, [m.start() for m in re.finditer('For the page',t)]
