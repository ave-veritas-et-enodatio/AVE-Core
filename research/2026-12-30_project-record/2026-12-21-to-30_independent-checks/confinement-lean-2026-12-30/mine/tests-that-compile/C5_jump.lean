import Confine.Gap
import Confine.SU
import Confine.Decoy
open Confine

-- (1) If any doubled box fails, the box itself fails. With two coexisting states the leak of
-- large boxes tends to 1/2, so this shows that every even box fails at such a coupling.
theorem C5_doubled_fails (n : ℕ) [NeZero n] (β : ℝ) {L : ℕ} (hL : Even L) (h0 : 0 < L) (j : ℕ)
    (h : 1 / 50 ≤ boxDefect (haarSU n) (wilson n β) (2 ^ j * L)) :
    1 / 50 ≤ boxDefect (haarSU n) (wilson n β) L := by
  by_contra hc
  push Not at hc
  obtain ⟨h1, _, h3⟩ := boxDefect_pow (haarSU n) (wilson_cont n β) (wilson_class n β)
    (wilson_inv n β) hL h0 hc j
  have h4 : (50 * boxDefect (haarSU n) (wilson n β) L) ^ 2 ^ j < 1 :=
    pow_lt_one₀ (by linarith) (by linarith) (by positivity)
  linarith

-- (2) The count theorem needs a commuting group. Both lines should report that no instance exists,
-- so finite groups whose phases mix are not covered.
#check_failure (inferInstance : CommGroup (DihedralGroup 4))
#check_failure (inferInstance : CommGroup (Equiv.Perm (Fin 3)))
#check @count_no_box_passes

-- (3) Shape: the lone share bound is for l x l x w x w with w at least 16 l only.
#check @count_lone_share
#print axioms C5_doubled_fails
