import Confine.Network

/-!
# Which kind of part holds

The endless cubic grid in three dimensions, with one link between each two neighbouring nodes.  One
unit of current is fed in at a node `A` and drawn out at a node `B`, and Kirchhoff's law holds at every
node.  The cost of a link is heat per second if the link is a resistor, and stored energy if it is a
coil or a capacitor; the theorems only use the cost law of a link.

* `resistor_grid_lets_go`: if a link costs `R` times the square of its current, one unit can go from any
  node to any other for at most `4 R`, however far apart they are.
* `threshold_grid_holds`: if a link costs at least `V` times the size of its current, one unit costs at
  least `V` for every step between the two nodes.
* `threshold_needed`: on this grid a threshold is needed as well.  A cost law that holds with a pull `V`
  charges at least `V/k` for the weak current `1/k`, or the current would spread over many rows.
* `whole_units_hold`: resistors hold too if a link can only carry a whole number of units, and the counts
  stand still.

This file is about ordinary current, not about color.  It says which property of a part decides: whether
a weak flow through it is cheap.  Counts that jump at random are not covered: light's units stay whole
on every grid, and it lets go.

None of this is new.  The first theorem is Pólya's theorem on random walks in three dimensions, said for
resistors.  The flow and its cost are in Doyle and Snell, "Random walks and electric networks" (1984);
Levin and Peres read the flow as Pólya's urn.
-/

open Finset

namespace Confine

/-- a node of the endless cubic grid -/
abbrev Node := ℤ × ℤ × ℤ

/-- one step along direction `i` -/
def cubic : Fin 3 → Node ≃ Node
  | 0 => (Equiv.addRight (1:ℤ)).prodCongr (Equiv.refl _)
  | 1 => (Equiv.refl _).prodCongr ((Equiv.addRight (1:ℤ)).prodCongr (Equiv.refl _))
  | 2 => (Equiv.refl _).prodCongr ((Equiv.refl _).prodCongr (Equiv.addRight (1:ℤ)))

/-- the coordinate along direction `i` -/
def coord : Fin 3 → Node → ℤ
  | 0 => fun q => q.1
  | 1 => fun q => q.2.1
  | 2 => fun q => q.2.2

/-- the layer of a node -/
def layer (q : Node) : ℤ := q.1 + q.2.1 + q.2.2

/-- all coordinates at least zero -/
def Corner (q : Node) : Prop := 0 ≤ q.1 ∧ 0 ≤ q.2.1 ∧ 0 ≤ q.2.2

instance : DecidablePred Corner := fun _ => inferInstanceAs (Decidable (_ ∧ _ ∧ _))

/-- the weight of layer `s` -/
noncomputable def layerWt (s : ℤ) : ℝ := 2 / ((s:ℝ) * (s + 1) * (s + 2))

/-- The spreading current from the origin.  Link `(i, q)` runs from the node before `q` to `q`.  In the
corner where all coordinates are at least zero it carries `2 q_i / (s (s+1) (s+2))`, `s` the layer of
`q`: the current is spread evenly over the nodes of each layer. -/
noncomputable def spread (i : Fin 3) (q : Node) : ℝ :=
  if Corner q then (coord i q : ℝ) * layerWt (layer q) else 0

lemma layerWt_step {s : ℤ} (hs : 0 < s) : ((s:ℝ) + 3) * layerWt (s + 1) = s * layerWt s := by
  have : (0:ℝ) < s := by exact_mod_cast hs
  unfold layerWt
  push_cast
  field_simp
  ring

lemma layer_cubic (i : Fin 3) (q : Node) : layer (cubic i q) = layer q + 1 := by
  obtain ⟨a, b, c⟩ := q
  fin_cases i <;> simp [layer, cubic] <;> ring

lemma coord_cubic (i : Fin 3) (q : Node) : coord i (cubic i q) = coord i q + 1 := by
  obtain ⟨a, b, c⟩ := q
  fin_cases i <;> simp [coord, cubic]

lemma corner_cubic (i : Fin 3) (q : Node) (h : ¬ Corner q) (h' : Corner (cubic i q)) :
    coord i (cubic i q) = 0 := by
  obtain ⟨a, b, c⟩ := q
  fin_cases i <;> simp [Corner, coord, cubic] at h h' ⊢ <;> omega

lemma corner_up (i : Fin 3) (q : Node) (h : Corner q) : Corner (cubic i q) := by
  obtain ⟨a, b, c⟩ := q
  fin_cases i <;> simp [Corner, cubic] at h ⊢ <;> omega

/-- Kirchhoff's law for the spreading current: one unit is fed in at the origin, nothing elsewhere -/
lemma spread_kirchhoff (q : Node) :
    ∑ i, (spread i (cubic i q) - spread i q) = if q = 0 then 1 else 0 := by
  by_cases h : Corner q
  · have e : ∀ i, spread i (cubic i q) - spread i q
        = ((coord i q : ℝ) + 1) * layerWt (layer q + 1) - (coord i q : ℝ) * layerWt (layer q) := by
      intro i
      unfold spread
      rw [ite_eq_left (corner_up i q h), ite_eq_left h, coord_cubic, layer_cubic]
      push_cast; ring
    simp_rw [e]
    have hsum : (coord 0 q : ℝ) + coord 1 q + coord 2 q = layer q := by
      simp [coord, layer]
    rw [Fin.sum_univ_three]
    have e2 : ((coord 0 q : ℝ) + 1) * layerWt (layer q + 1) - (coord 0 q : ℝ) * layerWt (layer q)
        + (((coord 1 q : ℝ) + 1) * layerWt (layer q + 1) - (coord 1 q : ℝ) * layerWt (layer q))
        + (((coord 2 q : ℝ) + 1) * layerWt (layer q + 1) - (coord 2 q : ℝ) * layerWt (layer q))
        = ((layer q : ℝ) + 3) * layerWt (layer q + 1) - layer q * layerWt (layer q) := by
      rw [← hsum]; ring
    rw [e2]
    by_cases h0 : q = 0
    · subst h0
      simp [layer, layerWt]; norm_num
    · rw [ite_eq_right h0]
      have : 0 < layer q := by
        obtain ⟨a, b, c⟩ := q
        simp only [Corner] at h
        have : ¬ (a = 0 ∧ b = 0 ∧ c = 0) := fun h' => h0 (by simp [h'.1, h'.2.1, h'.2.2])
        simp only [layer]; omega
      rw [layerWt_step this, sub_self]
  · have hne : q ≠ 0 := by rintro rfl; exact h (by simp [Corner])
    rw [ite_eq_right hne]
    refine Finset.sum_eq_zero fun i _ => ?_
    have e1 : spread i q = 0 := by unfold spread; rw [ite_eq_right h]
    rw [e1, sub_zero]
    unfold spread
    split_ifs with h'
    · rw [corner_cubic i q h h']; simp
    · rfl

/-- the sum over layers: layer `s` has `(s+1)(s+2)/2` nodes, each with a cost of at most
`(s · layerWt s)²`, and everything together stays below one -/
lemma layers_sum (N : ℕ) :
    ∑ s ∈ range (N + 1), ∑ j ∈ range (s + 1), ∑ _x ∈ range (j + 1),
      (((s : ℤ) : ℝ) * layerWt (s : ℤ)) ^ 2 = 1 - 2 / ((N : ℝ) + 2) := by
  have h1 : ∀ s : ℕ, ∑ j ∈ range (s + 1), ((j + 1 : ℕ) : ℝ) = ((s : ℝ) + 1) * (s + 2) / 2 := by
    intro s
    induction s with
    | zero => simp
    | succ s ih => rw [Finset.sum_range_succ, ih]; push_cast; ring
  have h2 : ∀ s : ℕ, ∑ j ∈ range (s + 1), ∑ _x ∈ range (j + 1), (((s : ℤ) : ℝ) * layerWt (s : ℤ)) ^ 2
      = ((s : ℝ) + 1) * (s + 2) / 2 * (((s : ℤ) : ℝ) * layerWt (s : ℤ)) ^ 2 := by
    intro s
    simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    rw [← Finset.sum_mul, h1]
  simp_rw [h2]
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, ih]
    unfold layerWt
    push_cast
    have : (0:ℝ) ≤ N := Nat.cast_nonneg N
    field_simp
    ring

/-- the cost of the current that arrives at one node -/
lemma spread_node (q : Node) :
    ∑ i, spread i q ^ 2 ≤ if Corner q then ((layer q : ℝ) * layerWt (layer q)) ^ 2 else 0 := by
  unfold spread
  split_ifs with h
  · obtain ⟨h1, h2, h3⟩ := h
    have h1' : (0:ℝ) ≤ q.1 := by exact_mod_cast h1
    have h2' : (0:ℝ) ≤ q.2.1 := by exact_mod_cast h2
    have h3' : (0:ℝ) ≤ q.2.2 := by exact_mod_cast h3
    rw [Fin.sum_univ_three]
    simp only [coord, layer]
    push_cast
    have hw := sq_nonneg (layerWt (q.1 + q.2.1 + q.2.2))
    set W := layerWt (q.1 + q.2.1 + q.2.2)
    have e : ((q.1:ℝ) + q.2.1 + q.2.2) ^ 2 * W ^ 2
        - (((q.1:ℝ) * W) ^ 2 + ((q.2.1:ℝ) * W) ^ 2 + ((q.2.2:ℝ) * W) ^ 2)
        = 2 * ((q.1:ℝ) * q.2.1 + q.1 * q.2.2 + q.2.1 * q.2.2) * W ^ 2 := by ring
    have : 0 ≤ 2 * ((q.1:ℝ) * q.2.1 + q.1 * q.2.2 + q.2.1 * q.2.2) * W ^ 2 := by positivity
    rw [mul_pow]
    linarith
  · simp

/-- any finite set of links carries a total cost of at most one -/
lemma spread_cost (F : Finset (Fin 3 × Node)) : ∑ l ∈ F, spread l.1 l.2 ^ 2 ≤ 1 := by
  classical
  -- first all links into the nodes that occur, then only the nodes in the corner
  set T := F.image Prod.snd with hT
  have s1 : ∑ l ∈ F, spread l.1 l.2 ^ 2 ≤ ∑ q ∈ T, ∑ i, spread i q ^ 2 := by
    rw [← Finset.sum_product_right']
    refine Finset.sum_le_sum_of_subset_of_nonneg (fun l hl => ?_) fun _ _ _ => sq_nonneg _
    simp only [Finset.mem_product, Finset.mem_univ, true_and, hT]
    exact Finset.mem_image_of_mem _ hl
  have s2 : ∑ q ∈ T, ∑ i, spread i q ^ 2
      ≤ ∑ q ∈ T.filter Corner, ((layer q : ℝ) * layerWt (layer q)) ^ 2 := by
    rw [Finset.sum_filter]
    exact Finset.sum_le_sum fun q _ => spread_node q
  -- the nodes in the corner, by layers
  obtain ⟨N, hN⟩ : ∃ N : ℕ, ∀ q ∈ T.filter Corner, layer q ≤ N := by
    refine ⟨∑ q ∈ T.filter Corner, (layer q).toNat, fun q hq => ?_⟩
    have h1 := Finset.single_le_sum (f := fun q => (layer q).toNat) (fun _ _ => Nat.zero_le _) hq
    exact (Int.self_le_toNat (layer q)).trans (by exact_mod_cast h1)
  have s3 : ∑ q ∈ T.filter Corner, ((layer q : ℝ) * layerWt (layer q)) ^ 2
      ≤ ∑ t ∈ (range (N + 1)).sigma fun s => (range (s + 1)).sigma fun j => range (j + 1),
          (((t.1 : ℤ) : ℝ) * layerWt (t.1 : ℤ)) ^ 2 := by
    set g : Node → (Σ _ : ℕ, Σ _ : ℕ, ℕ) :=
      fun q => ⟨(layer q).toNat, ⟨(q.1 + q.2.1).toNat, q.1.toNat⟩⟩ with hg
    have inj : Set.InjOn g (T.filter Corner) := by
      intro q hq r hr hqr
      have cq : Corner q := (Finset.mem_filter.1 (Finset.mem_coe.1 hq)).2
      have cr : Corner r := (Finset.mem_filter.1 (Finset.mem_coe.1 hr)).2
      obtain ⟨a, b, c⟩ := q
      obtain ⟨a', b', c'⟩ := r
      simp only [hg, layer, Sigma.mk.injEq, heq_eq_eq] at hqr
      simp only [Corner] at cq cr
      obtain ⟨h1, h2, h3⟩ := hqr
      have e1 : a = a' := by omega
      have e2 : b = b' := by omega
      have e3 : c = c' := by omega
      rw [e1, e2, e3]
    have e : ∑ q ∈ T.filter Corner, ((layer q : ℝ) * layerWt (layer q)) ^ 2
        = ∑ t ∈ (T.filter Corner).image g, (((t.1 : ℤ) : ℝ) * layerWt (t.1 : ℤ)) ^ 2 := by
      rw [Finset.sum_image inj]
      refine Finset.sum_congr rfl fun q hq => ?_
      have cq : Corner q := (Finset.mem_filter.1 hq).2
      have : ((g q).1 : ℤ) = layer q := by
        simp only [hg]
        exact Int.toNat_of_nonneg (by simp only [Corner] at cq; simp only [layer]; omega)
      rw [this]
    rw [e]
    refine Finset.sum_le_sum_of_subset_of_nonneg (fun t ht => ?_) fun _ _ _ => sq_nonneg _
    obtain ⟨q, hq, rfl⟩ := Finset.mem_image.1 ht
    have cq : Corner q := (Finset.mem_filter.1 hq).2
    have hl := hN q hq
    simp only [Corner] at cq
    simp only [layer] at hl
    simp only [hg, Finset.mem_sigma, Finset.mem_range, layer]
    omega
  rw [Finset.sum_sigma] at s3
  simp_rw [Finset.sum_sigma] at s3
  rw [layers_sum] at s3
  have : 0 ≤ 2 / ((N:ℝ) + 2) := by positivity
  linarith

/-! ## The resistor grid -/

lemma cubic_shift (i : Fin 3) (q A : Node) : cubic i q - A = cubic i (q - A) := by
  obtain ⟨a, b, c⟩ := q
  obtain ⟨a', b', c'⟩ := A
  fin_cases i <;> simp [cubic] <;> ring

/-- the cost bound does not depend on where the current starts -/
lemma spread_cost_at (A : Node) (F : Finset (Fin 3 × Node)) :
    ∑ l ∈ F, spread l.1 (l.2 - A) ^ 2 ≤ 1 := by
  classical
  have inj : Function.Injective fun l : Fin 3 × Node => (l.1, l.2 - A) := by
    rintro ⟨i, q⟩ ⟨j, r⟩ h
    simp only [Prod.mk.injEq] at h
    obtain ⟨h1, h2⟩ := h
    simp only [Prod.mk.injEq]
    exact ⟨h1, sub_left_injective h2⟩
  have e : ∑ l ∈ F, spread l.1 (l.2 - A) ^ 2
      = ∑ l ∈ F.image fun l : Fin 3 × Node => (l.1, l.2 - A), spread l.1 l.2 ^ 2 := by
    rw [Finset.sum_image inj.injOn]
  rw [e]
  exact spread_cost _

/-- **A resistor grid lets go.**

The endless cubic grid, every link a resistor `R`.  One unit of current is fed in at node `A` and drawn
out at node `B`.  There is a flow that obeys Kirchhoff's law at every node and costs at most `4 R`,
wherever `A` and `B` are.  (The current that really flows costs the least of all such flows, Thomson's
principle, which is not proved here.)  So a resistor grid does not hold: the cost per step of distance
fades to nothing. -/
theorem resistor_grid_lets_go (R : ℝ) (hR : 0 ≤ R) (A B : Node) :
    ∃ f : Fin 3 → Node → ℝ,
      (∀ q, ∑ i, (f i (cubic i q) - f i q) = (if q = A then 1 else 0) - (if q = B then 1 else 0)) ∧
      Summable (fun l : Fin 3 × Node => R * f l.1 l.2 ^ 2) ∧
      ∑' l : Fin 3 × Node, R * f l.1 l.2 ^ 2 ≤ 4 * R := by
  set f : Fin 3 → Node → ℝ := fun i q => spread i (q - A) - spread i (q - B) with hf
  have hnn : (0 : Fin 3 × Node → ℝ) ≤ fun l => R * f l.1 l.2 ^ 2 := fun l =>
    mul_nonneg hR (sq_nonneg _)
  have hb : ∀ F : Finset (Fin 3 × Node), ∑ l ∈ F, R * f l.1 l.2 ^ 2 ≤ 4 * R := by
    intro F
    have h1 : ∀ l ∈ F, f l.1 l.2 ^ 2
        ≤ 2 * spread l.1 (l.2 - A) ^ 2 + 2 * spread l.1 (l.2 - B) ^ 2 := by
      intro l _
      have := sq_nonneg (spread l.1 (l.2 - A) + spread l.1 (l.2 - B))
      simp only [hf]
      nlinarith
    have h2 := Finset.sum_le_sum h1
    rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at h2
    have h3 := spread_cost_at A F
    have h4 := spread_cost_at B F
    rw [← Finset.mul_sum, mul_comm 4 R]
    exact mul_le_mul_of_nonneg_left (by linarith) hR
  refine ⟨f, fun q => ?_, summable_of_sum_le hnn hb, Real.tsum_le_of_sum_le hnn hb⟩
  have e : ∀ i, f i (cubic i q) - f i q
      = (spread i (cubic i (q - A)) - spread i (q - A))
        - (spread i (cubic i (q - B)) - spread i (q - B)) := by
    intro i
    simp only [hf, cubic_shift]
    ring
  simp_rw [e]
  rw [Finset.sum_sub_distrib, spread_kirchhoff, spread_kirchhoff]
  simp only [sub_eq_zero]

/-! ## A grid of parts with a threshold -/

/-- the number of steps between two nodes -/
def steps (A B : Node) : ℕ :=
  (A.1 - B.1).natAbs + (A.2.1 - B.2.1).natAbs + (A.2.2 - B.2.2).natAbs

lemma steps_cubic (i : Fin 3) (A q : Node) :
    steps A (cubic i q) ≤ steps A q + 1 ∧ steps A q ≤ steps A (cubic i q) + 1 := by
  obtain ⟨a, b, c⟩ := q
  fin_cases i <;> simp [steps, cubic] <;> omega

/-- **A grid of parts with a threshold holds.**

The same endless grid, but a link that carries a current `x` costs `w x`, and a weak current is not
cheap: `w x` is at least `V` times the size of `x`.  Then whatever way the current takes from `A` to `B`,
it costs at least `V` for every step between them.  A part with a fixed voltage drop is the case
`w x = V |x|`. -/
theorem threshold_grid_holds (w : ℝ → ℝ) (V : ℝ) (hV : 0 ≤ V) (hw : ∀ x, V * |x| ≤ w x)
    (A B : Node) (f : Fin 3 → Node → ℝ)
    (hK : ∀ q, ∑ i, (f i (cubic i q) - f i q) = (if q = A then 1 else 0) - (if q = B then 1 else 0))
    (hs : Summable fun l : Fin 3 × Node => w (f l.1 l.2)) :
    V * steps A B ≤ ∑' l : Fin 3 × Node, w (f l.1 l.2) := by
  have hw0 : ∀ x, 0 ≤ w x := fun x => (mul_nonneg hV (abs_nonneg x)).trans (hw x)
  rcases hV.eq_or_lt with rfl | hV'
  · rw [zero_mul]; exact tsum_nonneg fun l => hw0 _
  -- the current itself can be summed
  have hsV : Summable fun l : Fin 3 × Node => V * |f l.1 l.2| :=
    Summable.of_nonneg_of_le (fun l => mul_nonneg hV (abs_nonneg _)) (fun l => hw _) hs
  have hsa : Summable fun l : Fin 3 × Node => |f l.1 l.2| := (summable_mul_left_iff hV'.ne').1 hsV
  have hsi : ∀ i, Summable fun q => |f i q| := fun i =>
    hsa.comp_injective (Prod.mk_right_injective i)
  -- the height: steps from `A`, cut off at the distance of `B`
  set h : Node → ℝ := fun q => ((min (steps A q) (steps A B) : ℕ) : ℝ) with hh
  have hbd : ∀ q, |h q| ≤ steps A B := by
    intro q
    simp only [hh]
    rw [abs_of_nonneg (Nat.cast_nonneg _)]
    exact_mod_cast min_le_right _ _
  have hstep : ∀ i q, |h ((cubic i).symm q) - h q| ≤ 1 := by
    intro i q
    have := steps_cubic i A ((cubic i).symm q)
    rw [Equiv.apply_symm_apply] at this
    simp only [hh]
    rw [abs_le]
    constructor
    · have : min (steps A q) (steps A B) ≤ min (steps A ((cubic i).symm q)) (steps A B) + 1 := by omega
      have : ((min (steps A q) (steps A B) : ℕ) : ℝ)
          ≤ ((min (steps A ((cubic i).symm q)) (steps A B) : ℕ) : ℝ) + 1 := by exact_mod_cast this
      linarith
    · have : min (steps A ((cubic i).symm q)) (steps A B) ≤ min (steps A q) (steps A B) + 1 := by omega
      have : ((min (steps A ((cubic i).symm q)) (steps A B) : ℕ) : ℝ)
          ≤ ((min (steps A q) (steps A B) : ℕ) : ℝ) + 1 := by exact_mod_cast this
      linarith
  have sm : ∀ (i : Fin 3) (g : Node → ℝ), (∃ c, ∀ q, |g q| ≤ c) → Summable fun q => g q * f i q := by
    rintro i g ⟨c, hc⟩
    refine Summable.of_norm_bounded ((hsi i).mul_left c) fun q => ?_
    rw [Real.norm_eq_abs, abs_mul]
    exact mul_le_mul_of_nonneg_right (hc q) (abs_nonneg _)
  have s1 : ∀ i, Summable fun q => h q * f i (cubic i q) := by
    intro i
    have := (cubic i).summable_iff.2 (sm i (fun q => h ((cubic i).symm q)) ⟨_, fun q => hbd _⟩)
    simpa [Function.comp_def] using this
  have s2 : ∀ i, Summable fun q => h q * f i q := fun i => sm i h ⟨_, hbd⟩
  -- one side: the height times what is fed in
  have e1 : ∑ i, ∑' q, (h ((cubic i).symm q) - h q) * f i q = -(steps A B : ℝ) := by
    have e2 : ∀ i, ∑' q, (h ((cubic i).symm q) - h q) * f i q
        = ∑' q, h q * (f i (cubic i q) - f i q) := by
      intro i
      have a1 : ∑' q, h ((cubic i).symm q) * f i q = ∑' q, h q * f i (cubic i q) := by
        rw [← (cubic i).tsum_eq]
        simp
      have a2 := sm i (fun q => h ((cubic i).symm q)) ⟨_, fun q => hbd _⟩
      simp_rw [sub_mul, mul_sub]
      rw [a2.tsum_sub (s2 i), (s1 i).tsum_sub (s2 i), a1]
    simp_rw [e2]
    rw [← Summable.tsum_finsetSum fun i _ => by
      simpa [mul_sub] using (s1 i).sub (s2 i)]
    simp_rw [← Finset.mul_sum, hK, mul_sub]
    have hA : h A = 0 := by
      have : steps A A = 0 := by simp [steps]
      simp only [hh, this, Nat.zero_min, Nat.cast_zero]
    have hB : h B = steps A B := by simp [hh]
    rw [Summable.tsum_sub]
    · simp [hA, hB]
    · exact summable_of_ne_finset_zero (s := {A}) fun q hq => by
        simp only [Finset.mem_singleton] at hq; simp [hq]
    · exact summable_of_ne_finset_zero (s := {B}) fun q hq => by
        simp only [Finset.mem_singleton] at hq; simp [hq]
  -- the other side: at most the total size of the current
  have e3 : ∀ i, -∑' q, (h ((cubic i).symm q) - h q) * f i q ≤ ∑' q, |f i q| := by
    intro i
    rw [← tsum_neg]
    refine Summable.tsum_le_tsum (fun q => ?_) ?_ (hsi i)
    · refine (neg_le_abs _).trans ?_
      rw [abs_mul]
      exact mul_le_of_le_one_left (abs_nonneg _) (hstep i q)
    · exact (sm i (fun q => h ((cubic i).symm q) - h q) ⟨1, hstep i⟩).neg
  have e4 : (steps A B : ℝ) ≤ ∑' l : Fin 3 × Node, |f l.1 l.2| := by
    rw [hsa.tsum_prod, tsum_fintype]
    have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => e3 i
    rw [Finset.sum_neg_distrib, e1, neg_neg] at this
    exact this
  calc V * steps A B ≤ V * ∑' l : Fin 3 × Node, |f l.1 l.2| := mul_le_mul_of_nonneg_left e4 hV
    _ = ∑' l : Fin 3 × Node, V * |f l.1 l.2| := tsum_mul_left.symm
    _ ≤ ∑' l : Fin 3 × Node, w (f l.1 l.2) := hsV.tsum_le_tsum (fun l => hw _) hs

/-- **Resistors hold after all if the current comes in whole units.**

Every link a resistor `R` again, but a link can only carry a whole number of units.  A whole number is
never larger than its square, so a link that carries anything at all costs at least `R`: the count is the
threshold.  Then the cost is at least `R` for every step between `A` and `B`.  This is about one fixed
pattern of counts; it says nothing once the counts jump. -/
theorem whole_units_hold (R : ℝ) (hR : 0 ≤ R) (A B : Node) (n : Fin 3 → Node → ℤ)
    (hK : ∀ q, ∑ i, (n i (cubic i q) - n i q) = (if q = A then 1 else 0) - (if q = B then 1 else 0))
    (hs : Summable fun l : Fin 3 × Node => R * (n l.1 l.2 : ℝ) ^ 2) :
    R * steps A B ≤ ∑' l : Fin 3 × Node, R * (n l.1 l.2 : ℝ) ^ 2 := by
  have e : ∀ m : ℤ, R * max |(m : ℝ)| ((m : ℝ) ^ 2) = R * (m : ℝ) ^ 2 := by
    intro m
    rw [max_eq_right]
    rcases eq_or_ne m 0 with rfl | hm
    · simp
    · have h1 : (1:ℝ) ≤ |(m : ℝ)| := by exact_mod_cast Int.one_le_abs hm
      rw [← sq_abs]
      nlinarith [abs_nonneg (m : ℝ)]
  have hK' : ∀ q, ∑ i, ((n i (cubic i q) : ℝ) - (n i q : ℝ))
      = (if q = A then 1 else 0) - (if q = B then 1 else 0) := by
    intro q
    exact_mod_cast congrArg (Int.cast : ℤ → ℝ) (hK q)
  have := threshold_grid_holds (fun x => R * max |x| (x ^ 2)) R hR
    (fun x => mul_le_mul_of_nonneg_left (le_max_left _ _) hR) A B (fun i q => (n i q : ℝ)) hK'
    (by simpa only [e] using hs)
  simpa only [e] using this

/-! ## A threshold is needed as well

By a reader of the audit thread, also Claude (`independent-audit/confinement-lean-2026-12-30`). -/

section Needed

set_option linter.deprecated false

/-- the rows run from node `0` to node `D` -/
noncomputable def rowAlong (D : ℕ) (a : ℤ) : ℝ := if 1 ≤ a ∧ a ≤ D then 1 else 0
/-- each of `k` rows carries `1/k` -/
noncomputable def rowShare (k : ℕ) (b : ℤ) : ℝ := if 0 ≤ b ∧ b < k then 1 / k else 0
/-- what the feeding wire at either end still carries -/
noncomputable def rowFeed (k : ℕ) (b : ℤ) : ℝ := if 1 ≤ b ∧ b ≤ k then ((k:ℝ) - b) / k else 0
/-- one at the node `a`, nothing elsewhere -/
noncomputable def atNode (a : ℤ) (x : ℤ) : ℝ := if x = a then 1 else 0

lemma rowAlong_step (D : ℕ) (a : ℤ) : rowAlong D (a + 1) - rowAlong D a = atNode 0 a - atNode D a := by
  unfold rowAlong atNode
  split_ifs <;> first | omega | norm_num

lemma rowFeed_step {k : ℕ} (hk : 0 < k) (b : ℤ) : rowFeed k (b + 1) - rowFeed k b = atNode 0 b - rowShare k b := by
  have hk' : (k:ℝ) ≠ 0 := by positivity
  unfold rowFeed rowShare atNode
  by_cases h0 : b = 0
  · subst h0
    simp only [zero_add, le_refl, true_and]
    have h1 : (1:ℤ) ≤ k := by omega
    have h2 : (0:ℤ) < k := by omega
    rw [if_pos h1, if_neg (by omega), if_pos trivial, if_pos h2]
    push_cast; field_simp; ring
  · by_cases h1 : 1 ≤ b ∧ b < k
    · rw [if_pos (by omega), if_pos (by omega), if_neg h0, if_pos (by omega)]
      push_cast; field_simp; ring
    · by_cases h2 : b = k
      · rw [if_neg (by omega), if_pos (by omega), if_neg h0, if_neg (by omega), h2]
        simp
      · rw [if_neg (by omega), if_neg (by omega), if_neg h0, if_neg (by omega)]

/-- a band of `k` parallel lines, each carrying `1/k` of the current -/
noncomputable def band (D k : ℕ) : Fin 3 → Node → ℝ
  | 0 => fun q => rowAlong D q.1 * rowShare k q.2.1 * atNode 0 q.2.2
  | 1 => fun q => (atNode 0 q.1 - atNode D q.1) * rowFeed k q.2.1 * atNode 0 q.2.2
  | 2 => fun _ => 0

lemma band_kirchhoff (D : ℕ) {k : ℕ} (hk : 0 < k) (q : Node) :
    ∑ i, (band D k i (cubic i q) - band D k i q)
      = (if q = (0, 0, 0) then 1 else 0) - (if q = ((D:ℤ), 0, 0) then 1 else 0) := by
  obtain ⟨a, b, c⟩ := q
  rw [Fin.sum_univ_three]
  have e0 : band D k 0 (cubic 0 (a, b, c)) - band D k 0 (a, b, c)
      = (rowAlong D (a + 1) - rowAlong D a) * rowShare k b * atNode 0 c := by simp [band, cubic]; ring
  have e1 : band D k 1 (cubic 1 (a, b, c)) - band D k 1 (a, b, c)
      = (atNode 0 a - atNode D a) * (rowFeed k (b + 1) - rowFeed k b) * atNode 0 c := by simp [band, cubic]; ring
  have e2 : band D k 2 (cubic 2 (a, b, c)) - band D k 2 (a, b, c) = 0 := by simp [band]
  rw [e0, e1, e2, rowAlong_step, rowFeed_step hk]
  have : (atNode 0 a - atNode D a) * rowShare k b * atNode 0 c + (atNode 0 a - atNode D a) * (atNode 0 b - rowShare k b) * atNode 0 c + 0
      = atNode 0 a * atNode 0 b * atNode 0 c - atNode D a * atNode 0 b * atNode 0 c := by ring
  rw [this]
  unfold atNode
  simp only [Prod.mk.injEq]
  congr 1 <;> split_ifs <;> simp_all

lemma band_ne {D k : ℕ} {i : Fin 3} {a b c : ℤ} (h : band D k i (a, b, c) ≠ 0) :
    (i = 0 ∧ (1 ≤ a ∧ a ≤ D) ∧ (0 ≤ b ∧ b < k) ∧ c = 0) ∨
    (i = 1 ∧ (a = 0 ∨ a = D) ∧ (1 ≤ b ∧ b ≤ k) ∧ c = 0) := by
  have x1 : ∀ {p : Prop} [Decidable p] {y : ℝ}, (if p then y else 0) ≠ 0 → p := by
    intro p _ y h; by_contra hp; rw [if_neg hp] at h; exact h rfl
  match i, h with
  | 0, h =>
    left
    have h' : rowAlong D a * rowShare k b * atNode 0 c ≠ 0 := h
    have h1 := left_ne_zero_of_mul (left_ne_zero_of_mul h')
    have h2 := right_ne_zero_of_mul (left_ne_zero_of_mul h')
    have h3 := right_ne_zero_of_mul h'
    exact ⟨rfl, x1 h1, x1 h2, x1 h3⟩
  | 1, h =>
    right
    have h' : (atNode 0 a - atNode D a) * rowFeed k b * atNode 0 c ≠ 0 := h
    have h1 := left_ne_zero_of_mul (left_ne_zero_of_mul h')
    have h2 := right_ne_zero_of_mul (left_ne_zero_of_mul h')
    have h3 := right_ne_zero_of_mul h'
    refine ⟨rfl, ?_, x1 h2, x1 h3⟩
    by_contra hcon
    rw [not_or] at hcon
    apply h1
    unfold atNode
    rw [if_neg hcon.1, if_neg hcon.2, sub_zero]
  | 2, h => exact absurd rfl h

/-- **On this grid a threshold is needed, not only enough.**  If a cost law `w` with `w 0 = 0` makes
the grid hold with a pull `V` (up to a fixed amount `C`), whatever way the current takes, then a link
that carries the weak current `1/k` costs at least `V/k`, for every `k`. -/
theorem threshold_needed (w : ℝ → ℝ) (hw0 : w 0 = 0) (V C : ℝ)
    (hold : ∀ (A B : Node) (f : Fin 3 → Node → ℝ),
      (∀ q, ∑ i, (f i (cubic i q) - f i q) = (if q = A then 1 else 0) - (if q = B then 1 else 0)) →
      Summable (fun l : Fin 3 × Node => w (f l.1 l.2)) →
      V * steps A B - C ≤ ∑' l : Fin 3 × Node, w (f l.1 l.2))
    (k : ℕ) (hk : 0 < k) : V / k ≤ w (1 / k) := by
  classical
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  set E : ℝ := ∑ b ∈ Icc (1:ℤ) k, (w (((k:ℝ) - b) / k) + w (-(((k:ℝ) - b) / k))) with hE
  -- the cost of the band
  have cost : ∀ D : ℕ, 0 < D → V * D - C ≤ D * (k * w (1 / k)) + E := by
    intro D hD
    set s0 : Finset (Fin 3 × Node) := {0} ×ˢ (Icc (1:ℤ) D ×ˢ (Ico (0:ℤ) k ×ˢ {0})) with hs0
    set s1 : Finset (Fin 3 × Node) := {1} ×ˢ (({0, (D:ℤ)} : Finset ℤ) ×ˢ (Icc (1:ℤ) k ×ˢ {0})) with hs1
    have hz : ∀ l ∉ s0 ∪ s1, w (band D k l.1 l.2) = 0 := by
      rintro ⟨i, a, b, c⟩ hl
      have : band D k i (a, b, c) = 0 := by
        by_contra hne
        apply hl
        rcases band_ne hne with ⟨rfl, h1, h2, rfl⟩ | ⟨rfl, h1, h2, rfl⟩
        · refine Finset.mem_union_left _ ?_
          simp only [hs0, Finset.mem_product, Finset.mem_singleton, Finset.mem_Icc, Finset.mem_Ico]
          exact ⟨trivial, h1, h2, trivial⟩
        · refine Finset.mem_union_right _ ?_
          simp only [hs1, Finset.mem_product, Finset.mem_singleton, Finset.mem_Icc,
            Finset.mem_insert]
          exact ⟨trivial, h1, h2, trivial⟩
      show w (band D k i (a, b, c)) = 0
      rw [this, hw0]
    have h1 := hold (0, 0, 0) ((D:ℤ), 0, 0) (band D k) (band_kirchhoff D hk)
      (summable_of_ne_finset_zero hz)
    rw [tsum_eq_sum hz, Finset.sum_union (by
      rw [Finset.disjoint_left]
      rintro ⟨i, q⟩ h2 h3
      simp only [hs0, hs1, Finset.mem_product, Finset.mem_singleton] at h2 h3
      rw [h2.1] at h3; exact absurd h3.1 (by decide))] at h1
    have hst : steps (0, 0, 0) ((D:ℤ), 0, 0) = D := by simp [steps]
    rw [hst] at h1
    have c0 : ∑ l ∈ s0, w (band D k l.1 l.2) = D * (k * w (1 / k)) := by
      have : ∀ l ∈ s0, w (band D k l.1 l.2) = w (1 / k) := by
        rintro ⟨i, a, b, c⟩ hl
        simp only [hs0, Finset.mem_product, Finset.mem_singleton, Finset.mem_Icc,
          Finset.mem_Ico] at hl
        obtain ⟨rfl, ha, hb, rfl⟩ := hl
        simp [band, rowAlong, rowShare, atNode, ha, hb]
      rw [Finset.sum_congr rfl this, Finset.sum_const]
      have : s0.card = D * k := by simp [hs0]
      rw [this, nsmul_eq_mul]; push_cast; ring
    have c1 : ∑ l ∈ s1, w (band D k l.1 l.2) = E := by
      have hne : (0:ℤ) ≠ D := by omega
      rw [hs1, Finset.sum_product, Finset.sum_singleton, Finset.sum_product, Finset.sum_pair hne, hE,
        Finset.sum_add_distrib]
      congr 1
      · rw [Finset.sum_product]
        refine Finset.sum_congr rfl fun b hb => ?_
        rw [Finset.mem_Icc] at hb
        rw [Finset.sum_singleton]
        simp [band, rowFeed, atNode, hb, hne]
      · rw [Finset.sum_product]
        refine Finset.sum_congr rfl fun b hb => ?_
        rw [Finset.mem_Icc] at hb
        rw [Finset.sum_singleton]
        simp [band, rowFeed, atNode, hb, hD.ne']
    rw [c0, c1] at h1
    exact h1
  rw [div_le_iff₀ hk']
  by_contra hcon
  push Not at hcon
  obtain ⟨D, hD⟩ := exists_nat_gt ((C + E) / (V - w (1 / k) * k))
  rw [div_lt_iff₀ (by linarith)] at hD
  have h2 := cost (D + 1) (by omega)
  push_cast at h2
  nlinarith

/-- resistors have no threshold: no pull at all is left -/
theorem resistors_no_pull (R V C : ℝ)
    (hold : ∀ (A B : Node) (f : Fin 3 → Node → ℝ),
      (∀ q, ∑ i, (f i (cubic i q) - f i q) = (if q = A then 1 else 0) - (if q = B then 1 else 0)) →
      Summable (fun l : Fin 3 × Node => R * (f l.1 l.2) ^ 2) →
      V * steps A B - C ≤ ∑' l : Fin 3 × Node, R * (f l.1 l.2) ^ 2) : V ≤ 0 := by
  by_contra hV
  push Not at hV
  have key := threshold_needed (fun x => R * x ^ 2) (by simp) V C hold
  obtain ⟨k, hk⟩ := exists_nat_gt (R / V)
  have h1 := key (k + 1) (by omega)
  have hp : (0:ℝ) < ((k + 1 : ℕ) : ℝ) := by positivity
  rw [div_le_iff₀ hp] at h1
  have e : R * (1 / ((k + 1 : ℕ) : ℝ)) ^ 2 * ((k + 1 : ℕ) : ℝ) = R / ((k + 1 : ℕ) : ℝ) := by
    field_simp
  rw [e, le_div_iff₀ hp] at h1
  rw [div_lt_iff₀ hV] at hk
  push_cast at h1
  nlinarith

end Needed

end Confine
