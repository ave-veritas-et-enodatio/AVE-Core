# P3. Measured values and the proton

How I read: ten pages opened through the web reader. "Mine" marks my own arithmetic. The newest PDG review online is 2026. The newest FLAG review I found is FLAG 2024 (arXiv 2411.04268).

## 1. PDG values: RIGHT, every one, all in the 2026 edition

| Quantity | Quoted | PDG 2026 | Page |
|---|---|---|---|
| weak share, MS-bar at Z | 0.23122(6) | same | constants table, May 2026 |
| color's strength at Z | 0.1180(9) | same | constants table |
| W | 80.3625(77) GeV | same | constants table |
| Z | 91.1879(20) GeV | same | constants table |
| Higgs | 125.13(11) GeV | same | electroweak review, eq. 10.34 |
| top | 172.60(27) GeV | same, S = 1.5 | quark table |
| tau | 1776.93(9) MeV | same | lepton table |
| up, down, strange | 2.16(7), 4.70(7), 92.9(7) MeV | same | quark table, MS-bar at 2 GeV |
| charm, bottom | 1.2729(45), 4.186(6) GeV | same | quark table, each at its own mass |
| neutrino differences | 7.60(17)e-5, 2.445(23)e-3 eV2 | same | lepton table |
| direct neutrino limit | 0.45 eV | same, 90% CL, tritium | lepton table |
| dark energy | 5.83(16)e-30 g/cm3 | same | astrophysical table, Aug 2025 |

Four notes a reader needs:
- The quark errors (up to bottom) are printed as 90% ranges, not one-sigma errors.
- 172.60 is the top weight "from event kinematics". The pole weight from cross sections is 172.1(6) GeV.
- 2.445e-3 is for normal order. Inverted order gives -2.52(4)e-3.
- The dark energy value is printed in 2026 but rests on Planck 2018.

## 2. On-shell weak share
PDG 2026, table 10.2: 0.22342(9). This is the fit's value. The two measured weights alone give 0.22334(15) (mine). They agree. Say which one is used.

## 3. Proton over Lambda: 2.78 is RIGHT WITH A CHANGE
FLAG 2024, table 2: Lambda MS-bar for three quarks = 338(10) MeV.
938.272 / 338 = 2.776(82) (mine). So 2.78 is what you get by dividing the measured proton by FLAG's Lambda. I can't tell from papers how the program got it. As it stands it is an input with a 3% error, not a result.

A lattice route without the measured proton exists, in two halves:
- RQCD (arXiv 2211.03744): nucleon 941.7(6.5)(7.6) MeV and sqrt(8 t0) = 0.4098(20)(25) fm. The scale is set by the Xi baryon.
- ALPHA (arXiv 2501.06633): Lambda = 343.9(8.4) MeV and sqrt(8 t0) x Lambda = 0.707(15). The scale comes from meson decay constants and hadron masses. The page shows no proton input.

Joined: nucleon / Lambda = 2.77(7), good to about 2.5% (mine; no paper I opened prints this ratio). Most of the error is Lambda's.

It is not "color alone". The sums use measured meson and baryon weights to fix the up, down and strange weights. Taking those quark weights away at first order leaves about 850 MeV, or about 2.5 x Lambda (mine, rough).

Right sentence: "Proton = 2.78(8) x Lambda is the measured proton over FLAG's Lambda. Lattice sums that don't use the proton give 2.77(7), with the light quark weights put in."

An older lattice sum (BMW 2008, arXiv 0906.3599) gives the nucleon near 936 MeV, to about 4%. From memory, not opened.

## 4. Quark weights inside the proton

| Source | sigma pi N (MeV) | sigma s (MeV) |
|---|---|---|
| FLAG 2024, 2+1 quarks | 42.2(2.4) | 44.9(6.4) |
| FLAG 2024, 2+1+1 quarks | 60.9(6.5) | 41.0(8.8) |
| ETMC, Nov 2026 (arXiv 2611.14103) | 53.0(7.6) | 58.2(17.1) |

ETMC quotes 56.0(3.5) MeV from pion scattering. The two FLAG averages for sigma pi N disagree by about 2.7 sigma, so carry a range.

Proton's move if one weight doubles, first order, Lambda for three quarks held (mine):
- up: +1.5% (range 1.5 to 2.2)
- down: +2.9% (range 2.9 to 4.2)
- up and down together: +4.5% (range 4.5 to 6.5)
- strange: +4.8(7)% (4.4 to 6.2 across the table)

The up and down split uses PDG's ratio 0.462 and a small correction from memory (Crivellin, Hoferichter, Procura 2014, not opened). Doubling is a big step, so first order is only a guide.

Charm and bottom, with color's strength at the Z held: "power about 2/27 each at lowest order" is RIGHT for Lambda. Two changes:
- The proton follows with about 0.067, not 0.074, because some 9% of it is light quark weight.
- Higher orders matter. My four-loop run gives Lambda powers of 0.114 (charm) and 0.092 (bottom) if the weight is taken at its own scale, as PDG prints it. If the weight is taken at one fixed scale they are 0.082 and 0.077, close to 2/27.

At lowest order, doubling charm or bottom lifts Lambda by 5.3%. ETMC's direct charm term is 112(38) MeV, or 12(4)% of the proton. That is compatible, but weak as a test.

## 5. 0.3372 x Lambda: RIGHT WITH A CHANGE
PDG 2026: Delta alpha had(5)(MZ) = 0.02760(10), on-shell. A lattice-based value in its table 10.1 is 0.02773(15) (Cè 2022).

0.3372 x 338 MeV = 114 MeV. That is below the pion's weight, so it is no real threshold. It is one number chosen to stand for the whole light quark reading. An error of 0.00010 moves this scale by 3.2% (mine). So the data support 0.337(11), not four digits. The number also changes with the formula it sits in. I did not check the program's formula.

Right sentence: "The light quark scale, 0.337(11) x Lambda, is fitted so that the running matches the measured Delta alpha had = 0.02760(10). It is an input."

## 6. h/2e and h/e squared: RIGHT
PDG 2026 lists h and e as exact, so any mix of only these two is exact in SI units. h/2e = 2.067833848...e-15 Wb. h/e2 = 25812.80745... ohm. The 2019 date is from memory. PDG adds that in natural units e is still measured. So 1/137 is not exact.

## Not checked
FLAG's chapters behind its summary tables, the last part of the RQCD, ALPHA and electroweak texts, and BMW 2008.
