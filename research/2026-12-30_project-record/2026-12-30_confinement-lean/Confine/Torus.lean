import Confine.Slices

/-!
# The four-dimensional periodic box with a three-phase twist

`torZ μG s z a b c d` is Wilson's partition function on the periodic grid of size
`a × b × c × d`, with every plaquette of the stack at the last position of the `(0,1)` plane
multiplied by the central element `z` ('t Hooft's twist).
-/

open MeasureTheory Finset

namespace Confine

set_option linter.unusedSectionVars false

/-- points of the four-dimensional box -/
abbrev Site (a b c d : ℕ) := Fin a × Fin b × Fin c × Fin d

/-- one step in each of the four directions, periodic -/
def tsh (a b c d : ℕ) : Fin 4 → Site a b c d → Site a b c d
  | 0, (t, x, y, w) => (finRotate a t, x, y, w)
  | 1, (t, x, y, w) => (t, finRotate b x, y, w)
  | 2, (t, x, y, w) => (t, x, finRotate c y, w)
  | 3, (t, x, y, w) => (t, x, y, finRotate d w)

variable {G : Type*} [Group G]

/-- the twist: a factor `z` on the plaquettes `(0,1)` at the last position of both coordinates,
for all positions in the other two directions -/
def ttw (a b c d : ℕ) (z : G) (p : Site a b c d) (μ ν : Fin 4) : G :=
  if p.1.val + 1 = a ∧ p.2.1.val + 1 = b then
    (if μ = 0 ∧ ν = 1 then z else if μ = 1 ∧ ν = 0 then z⁻¹ else 1) else 1

/-- the partition function of the twisted four-dimensional box -/
noncomputable def torZ [MeasurableSpace G] (μG : Measure G) (s : G → ℝ) (z : G)
    (a b c d : ℕ) : ℝ :=
  partZ μG (tsh a b c d) s (ttw a b c d z)

/-- the part of the twist that depends on the plane -/
def planeTw (z : G) (μ ν : Fin 4) : G :=
  if μ = 0 ∧ ν = 1 then z else if μ = 1 ∧ ν = 0 then z⁻¹ else 1

lemma ttw_eq (a b c d : ℕ) (z : G) (p : Site a b c d) (μ ν : Fin 4) :
    ttw a b c d z p μ ν = if p.1.val + 1 = a ∧ p.2.1.val + 1 = b then planeTw z μ ν else 1 := rfl

section Symmetry

variable [MeasurableSpace G] {μG : Measure G} [IsProbabilityMeasure μG]

/-- exchanging directions 0 and 1 inverts the twist -/
theorem torZ_swap01 (s : G → ℝ) (z : G) (a b c d : ℕ) :
    torZ μG s z a b c d = torZ μG s z⁻¹ b a c d := by
  unfold torZ
  let e : Site a b c d ≃ Site b a c d :=
    ⟨fun p => (p.2.1, p.1, p.2.2.1, p.2.2.2), fun p => (p.2.1, p.1, p.2.2.1, p.2.2.2),
      fun p => rfl, fun p => rfl⟩
  refine partZ_congr e (Equiv.swap 0 1) ?_ ?_
  · intro μ x
    fin_cases μ <;> rfl
  · intro x μ ν
    have h : ((e x).1.val + 1 = b ∧ (e x).2.1.val + 1 = a) ↔
        (x.1.val + 1 = a ∧ x.2.1.val + 1 = b) := and_comm
    have h2 : planeTw z⁻¹ (Equiv.swap 0 1 μ) (Equiv.swap 0 1 ν) = planeTw z μ ν := by
      unfold planeTw
      fin_cases μ <;> fin_cases ν <;> simp [Equiv.swap_apply_def]
    rw [ttw_eq, ttw_eq, h2]
    simp only [h]

/-- exchanging directions 2 and 3 changes nothing -/
theorem torZ_swap23 (s : G → ℝ) (z : G) (a b c d : ℕ) :
    torZ μG s z a b c d = torZ μG s z a b d c := by
  unfold torZ
  let e : Site a b c d ≃ Site a b d c :=
    ⟨fun p => (p.1, p.2.1, p.2.2.2, p.2.2.1), fun p => (p.1, p.2.1, p.2.2.2, p.2.2.1),
      fun p => rfl, fun p => rfl⟩
  refine partZ_congr e (Equiv.swap 2 3) ?_ ?_
  · intro μ x
    fin_cases μ <;> rfl
  · intro x μ ν
    have h2 : planeTw z (Equiv.swap 2 3 μ) (Equiv.swap 2 3 ν) = planeTw z μ ν := by
      unfold planeTw
      fin_cases μ <;> fin_cases ν <;> simp [Equiv.swap_apply_def]
    rw [ttw_eq, ttw_eq, h2]
    rfl

lemma ttw_one (a b c d : ℕ) (p : Site a b c d) (μ ν : Fin 4) :
    ttw a b c d (1 : G) p μ ν = 1 := by
  unfold ttw; split_ifs <;> simp

/-- without a twist, directions 1 and 2 can be exchanged as well -/
theorem torZ_swap12 (s : G → ℝ) (a b c d : ℕ) :
    torZ μG s 1 a b c d = torZ μG s 1 a c b d := by
  unfold torZ
  let e : Site a b c d ≃ Site a c b d :=
    ⟨fun p => (p.1, p.2.2.1, p.2.1, p.2.2.2), fun p => (p.1, p.2.2.1, p.2.1, p.2.2.2),
      fun p => rfl, fun p => rfl⟩
  refine partZ_congr e (Equiv.swap 1 2) ?_ ?_
  · intro μ x
    fin_cases μ <;> rfl
  · intro x μ ν
    rw [ttw_one, ttw_one]

end Symmetry

section Directions

/-- direction 0 is time, the others are space -/
def dir0 : Fin 4 ≃ Option (Fin 3) where
  toFun := ![none, some 0, some 1, some 2]
  invFun := fun o => match o with
    | none => 0
    | some i => i.succ
  left_inv := by decide
  right_inv := by decide

/-- direction 2 is time, the others are space -/
def dir2 : Fin 4 ≃ Option (Fin 3) where
  toFun := ![some 0, some 1, none, some 2]
  invFun := fun o => match o with
    | none => 2
    | some i => ![0, 1, 3] i
  left_inv := by decide
  right_inv := by decide

/-- a step in the three-dimensional cross-section -/
def sh3 (b c d : ℕ) : Fin 3 → Fin b × Fin c × Fin d → Fin b × Fin c × Fin d
  | 0, (x, y, w) => (finRotate b x, y, w)
  | 1, (x, y, w) => (x, finRotate c y, w)
  | 2, (x, y, w) => (x, y, finRotate d w)

/-- the closing factor on the links in direction 0 of the cross-section at its last position:
the "three-phase shift" of one slice -/
def seam (b c d : ℕ) (z : G) (p : Fin b × Fin c × Fin d) (i : Fin 3) : G :=
  if p.1.val + 1 = b ∧ i = 0 then z else 1

/-- the twist seen by a slice that contains both directions 0 and 1 -/
def tw3 (a b d : ℕ) (z : G) (p : Fin a × Fin b × Fin d) (i j : Fin 3) : G :=
  if p.1.val + 1 = a ∧ p.2.1.val + 1 = b then
    (if i = 0 ∧ j = 1 then z else if i = 1 ∧ j = 0 then z⁻¹ else 1) else 1

variable [MeasurableSpace G] {μG : Measure G} [IsProbabilityMeasure μG]

/-- the box cut into slices across direction 0 -/
theorem torZ_slice0 (s : G → ℝ) (z : G) (n b c d : ℕ) :
    torZ μG s z (n + 1) b c d
      = partZ μG (slSh n (sh3 b c d)) s (slTw n (fun _ _ _ => 1) (seam b c d z)) := by
  unfold torZ
  refine partZ_congr (Equiv.refl _) dir0 ?_ ?_
  · intro μ x
    obtain ⟨t, x, y, w⟩ := x
    fin_cases μ
    · simp [tsh, slSh, dir0]
    · rfl
    · rfl
    · rfl
  · intro x μ ν
    obtain ⟨t, x, y, w⟩ := x
    have ht : (t = Fin.last n) ↔ (t.val + 1 = n + 1) := by
      rw [Fin.ext_iff, Fin.val_last]; omega
    unfold ttw
    fin_cases μ <;> fin_cases ν <;> simp [dir0, slTw, seam, ht, ite_and]
    split_ifs <;> simp

/-- the box cut into slices across direction 2 -/
theorem torZ_slice2 (s : G → ℝ) (z : G) (a b n d : ℕ) :
    torZ μG s z a b (n + 1) d
      = partZ μG (slSh n (sh3 a b d)) s (slTw n (tw3 a b d z) (fun _ _ => 1)) := by
  unfold torZ
  let e : Site a b (n + 1) d ≃ Fin (n + 1) × (Fin a × Fin b × Fin d) :=
    ⟨fun p => (p.2.2.1, p.1, p.2.1, p.2.2.2), fun p => (p.2.1, p.2.2.1, p.1, p.2.2.2),
      fun p => rfl, fun p => rfl⟩
  refine partZ_congr e dir2 ?_ ?_
  · intro μ x
    obtain ⟨t, x, y, w⟩ := x
    fin_cases μ
    · rfl
    · rfl
    · simp [tsh, slSh, dir2, e]
    · rfl
  · intro x μ ν
    obtain ⟨t, x, y, w⟩ := x
    unfold ttw
    fin_cases μ <;> fin_cases ν <;> simp [dir2, slTw, tw3, e]

end Directions

end Confine
