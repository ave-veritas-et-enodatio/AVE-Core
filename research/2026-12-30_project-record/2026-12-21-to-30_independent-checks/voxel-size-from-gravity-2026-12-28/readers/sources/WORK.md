# WORK (sources check) started Mon Dec 28 02:38:59 UTC 2026
Mon Dec 28 02:41:13 UTC 2026  note read whole (299 lines). curl to arxiv/scispace refused by the session's network settings (403) -> WebFetch only (a small model reads the page; quotes under 125 chars).
First pass, all links open and are the right papers, except author label: 0710.4344 is Dvali AND REDI, not Dvali alone.
- Visser s.4 p.7: "Assume kappa ~ M_Planck; so there is an explicit cutoff at the Planck scale." OK word for word.
- Volovik s.I: "the gravitational coupling 1/G can be zero and even negative" OK; eq (1) G^-1 = G0^-1 + (L^2/12pi)(n0 + n1/2 - 4 n1)
- Atkins-Calmet: "This excludes |xi| > 2.6e15 at the 95% C.L." OK
- Lazar s.IV.A: "numerical integration yields a variance of 0.1790" OK
- Cox et al s.2.2: Kelvin ~5.306 OK
- Kraynik s.III + IV: E = 5.330 +- 0.006 OK
- Blas-Lim s.3.4.2: |Gc/GN - 1| < 0.13 from BBN (citing Carroll-Lim)
Mon Dec 28 02:42:29 UTC 2026  second pass
- Blas-Lim eq (49): bound is on Gc (weight of matter in the EXPANSION) against GN, from nucleosynthesis; 2014/15. LATER AND TIGHTER: Alvey+ 2020 1910.10730 G_BBN/G0 = 0.99 +0.06 -0.05 (2 sigma); Wen+ 2023/24 2311.03028, 2412.09568 G_cosmo/G_N = 0.9914 +- 0.0045 (Planck18), Omega_g=-0.0067+-0.0029 with DESI; Frusciante-Benetti 2020 2005.14705 (theory with a still frame, after GW170817): Gc/GN-1 < 0.0019 to 0.0044 at 95%; Lamine+ 2024 2407.15553 G=6.75+-0.12 (1.8%).
- Volovik: sentence speaks of made-up universes; eq (1) also has G0^-1 ("fundamental" + gravitons); no Standard Model numbers on the page, so 4+45-48 is the note's own.
- Visser: the quoted words are item 4 of Sakharov's list of ASSUMPTIONS, one of four ways he compares.
- TA 2311.14231: 244 +-29 (stat) +51 -76 (syst) EeV; photon excluded 99.986%; classifier cannot tell proton from nuclei; iron heaviest discussed.
- Note's sec 14 "51 J" = 3.2e20 eV = Fly's Eye 1991, not the 2.4e20 eV of 2021 (39 J).
Mon Dec 28 02:43:38 UTC 2026  SIGN SUM (code/signs.py, signs.txt). By hand on R x S^3, R=6/r^2, V=2pi^2 r^3, half a beat for each wave, rate damped by f(w/L), J = integral of x f(x) dx:
 light 2(k^2-1) ways at k/r: E/V = L^4 K3/(2pi^2) - R L^2 J/(12 pi^2)  -> 1/G = +4*(4J) L^2/12pi
 plain wave k^2 ways at sqrt(k^2-1)/r: + R L^2 J/(48 pi^2) -> 1/G = -1*(4J)
 Weyl: 2(j^2-1/4) at j/r, minus sign: -1*(4J).  tied plain wave (1/6): 0.
 cut same for all observers (proper time): x f = x erfc x - exp(-x^2)/sqrt(pi), J = -1/4 -> +1, +1, -4 = Volovik (1), number and all.
 any damping 0<=f<=1: J>0 -> ALL signs turn: light +, plain -, Weyl -. Known particles 4+45-48=+1 -> -1.
 cut by COUNT (same number of waves in each room, sharp): light -8, plain +2 -> turns back. Sharp cut at one rate: light +8, plain -2.
(ii) searches so far: 3. Leads to open: Perko "surface tension of spacetime" (APS 2017 + J.Phys.Conf.Ser), Samuel-Sinha cond-mat/0603804, hep-th/9204039.
Mon Dec 28 02:44:49 UTC 2026  (ii) 11 web searches so far on G from tension/foam (one of them on signs). Found, nearest: Aurilia-Smailagic-Spallucci hep-th/9204039: ONE free closed membrane, tension 1/l_m^3 ~ (Planck mass)^3, 1/(16 pi G)=a/l_m^2, a never worked out, no foam. Perko 2017/2019/2023: spacetime with surface tension, G put in. Samuel-Sinha: analogy tension<->cosmological constant. Thrussell Dec 2026 (alphaxiv, not refereed): G=6pi/L^2 from one field with a hard cut on round three-spheres; no foam.
- sign of light's share: Donnelly-Wall 1206.5831 dispute the minus sign (2D: positive; higher dims left open). Volovik himself: s.III "the contribution of the fluctuating n1 vector fields can be different from the negative contribution".
- Higgs later: 1901.06532 xi > 3.7e15 excluded (95%, run 1+2); Xianyu-Ren-He 1305.0251 |xi|<2.7e15 at 3 sigma. Same size.
- Unger-Farrar 2312.13273: as iron (2.12+-0.25)e20 eV; Fly's Eye "nominally 320 EeV".
Mon Dec 28 02:46:14 UTC 2026  DONE. (ii): 18 web searches, 14 pages opened, nothing found that works G out from the tension of a foam. Note itself (result_after.md) nowhere makes that claim (grep).
 Not reachable: doi 10.3390/quantum8040109 (Kulkarni 2026, "Vacuum Fluctuations as the Stiffness of Spacetime: Induced Regge Gravity on the Selection-Stitch Lattice") - lattice noise by its title. CERN timeline page (login).
 UH nuclei: 2405.17409 (PRL May 2026): "The nature of the particle is unclear at present."
 Energies: 2.44e20 eV = 39.1 J; as iron 2.12e20 = 34.0 J; 3.2e20 = 51.3 J.
 Dvali-Redi credit the bound to Dvali 0706.2050; they write L_G ~ M_P/sqrt(N), no formula for a length.
 All quotes were read through WebFetch (a small model), never on a PDF of mine. Visser, Volovik, Kraynik, Modes-Kamien, Blas-Lim read twice or more; the others once.
