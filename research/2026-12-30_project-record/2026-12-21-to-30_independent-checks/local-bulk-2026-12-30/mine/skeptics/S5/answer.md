# S5 on X8 (the deep stack)

**X8: STANDS WITH CHANGES.** "Some 10^34 layers for the 120" has to go, but three of its own lines say too much. Sums: `sums.py`, dice: `cat.py`, `cat120.py`. What the papers say comes from P2 and P4.

## (a) What n counts: STANDS
2^120/120 = 1.1e34. With n = 1e23 the depth has 3e22 digits, with 1e58 it has 3e57. Sharper: by the paper's "perhaps" (S n far above 2^120, n = all qubits of the region) it's 2e12 layers for Avogadro's number, and less than one for 1e58.
One slip in SAYS: the page's "if" goes on "out of a deep stack of plain bits". Quote it whole.

## (b) The cat: right, two words wrong
Cheap for all settings? Yes, for any direction on each single qubit, in any order. Once some are read, what's left is always a|00..0> + b|11..1>, so one running message of two angles is enough. Against the exact odds for 3, 6 and 10 qubits the miss is zero with unrounded angles, and at most 0.3 percent with 10 bits an angle. For 120 qubits with 10 bits: 1.2 percent at worst for sideways settings, 0.07 percent for random directions. The lab's own error is 3 points. Message, setting and dice take some 50 to 100 bits a qubit.
Fed into a deep random circuit it stops being cheap, but then it's no cat any more.
Changes:
- "whatever n is": the bits grow with the logarithm of n. Say "hardly more for larger n".
- "whose hidden signals outrun light": not needed for this run. Light crosses a chip in some 0.1 ns, and reading a qubit takes about a microsecond (from memory). Faster than light is needed only if the qubits sit far apart and the settings are picked late.

## 1e26 layers for 103 qubits: right as a sum, not as a demand
2^103/103 x 0.001 = 1.0e26. A second way: to hold any state of 103 qubits at fidelity F takes at least 2^103 x log2(1/(1-F)) bits. That's 1.4e26 layers. So the size is right for a general state. But:
1. The 0.001 is an estimate (P2). As far as I know nobody has worked out the right answers for 103 qubits, so a stack that's too shallow wouldn't have been noticed.
2. "No shortcut (nobody has proved that there's none)" is wrong for layers. A shortcut is known: add up the paths one by one. That takes few layers and very many steps. Cutting the chip in halves brings 1e29 layers down to some 1e14, again for more steps. What's unproved is that no way is cheap in both.
3. 103 is the largest by qubits, perhaps not by this yardstick. 98 qubits with 2e-3 an operation and 26 full layers would have a fidelity of some 0.08 (my guess), and that gives 3e26.
4. The paper speaks of "high fidelity", and 0.001 isn't.
So keep it in the list with these conditions, and off the page.

## (c) Columns: the point is right, its number needs two conditions
1e58 columns on a square centimeter: right (1e-4 / 1e-62). 2^192 = 6e57 fits.
- "Any state of up to 192 qubits" holds at one bit a number, which gives a fidelity of 0.5 at best. For 99 percent it's some 190.
- The depth is an extra direction, so a chip counts by volume: a square centimeter, half a millimeter thick, has 5e85 columns, enough for some 284 qubits.
- It's a different machine from the paper's. There more parts make it worse. Say so.

## New wording for X8 (b), end, and (c)
"(b) The 120 are a cat. Plain bits that signal to each other copy its results with some 50 to 100 bits a qubit, and hardly more for larger n. A deep random circuit would ask for more. A stack that holds the whole state of the largest one (103 qubits, fidelity estimated at 0.001) needs some 1e26 layers at one column a qubit. Fewer layers do if it may take far more steps.
(c) One column a qubit is a pick. If parts may share the work, one layer under a square centimeter (parts 1e-31 m) holds some 190 qubits. In the paper's own version more parts ask for more depth. So the answer runs from less than one layer to a number with 3e57 digits, and no number belongs on the page."

## The sentence for the page
"The 120 that a lab has linked need no deep stack: plain bits that signal to each other can copy their results (by hand)."
And before it "computers that run deep circuits on enough qubits would go wrong", in place of "with enough linked qubits".
For line 10's box: "At the edge of a deep stack of plain bits, with signals far faster than light. Nobody can say how deep, and its authors call their own version implausible for our universe."

## What the list missed
- The page's ways around Bell are "hidden signals at least 5 million times faster than light, or the deep stack". That's no "or": the stack needs such signals, too (result.md, line 10; P2, 1c). X4(b) should say so.
- 1e34 stands in three places: the paragraph on the quantum rule, line 10's box, and result.md section 1. Name all.
