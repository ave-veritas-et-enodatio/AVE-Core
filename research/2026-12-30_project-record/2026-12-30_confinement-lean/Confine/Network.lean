import Mathlib

/-!
# A lone phase on a network, and the wire that must carry it

Nodes `V`, and for each of finitely many directions `i` a permutation `e i` of the nodes.  Link
`(i, q)` runs from the node `(e i)⁻¹ q` to the node `q`.  A current puts an element of a commutative
group (for color: the count modulo three) on each link.  Kirchhoff's law holds at every node.
-/

open Finset

namespace Confine

set_option linter.unusedSectionVars false

section Kirchhoff

variable {V D M : Type*} [Fintype V] [Fintype D] [AddCommGroup M]

/-- **Kirchhoff's law for a region.**  If what flows into every node flows out again, then for every
set `R` of nodes the currents that cross its boundary add up to zero. -/
lemma region_balance (e : D → V ≃ V) (f : D → V → M) (hf : ∀ q, ∑ i, (f i (e i q) - f i q) = 0)
    (R : V → Prop) [DecidablePred R] :
    ∑ i, ∑ q, ((if R ((e i).symm q) then f i q else 0) - (if R q then f i q else 0)) = 0 := by
  have h1 : ∀ i, ∑ q, (if R ((e i).symm q) then f i q else 0)
      = ∑ q, (if R q then f i (e i q) else 0) := by
    intro i
    rw [← Equiv.sum_comp (e i)]
    simp
  have h2 : ∀ i, ∑ q, ((if R ((e i).symm q) then f i q else 0) - (if R q then f i q else 0))
      = ∑ q, (if R q then (f i (e i q) - f i q) else 0) := by
    intro i
    rw [Finset.sum_sub_distrib, h1, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun q _ => ?_
    split_ifs <;> simp
  simp_rw [h2]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun q _ => ?_
  split_ifs with h
  · exact hf q
  · simp

end Kirchhoff

section Wire

variable {V D : Type*}

/-- one step along direction `d.1`, forwards or backwards -/
def stp (e : D → V ≃ V) (d : D × Bool) (q : V) : V := if d.2 then e d.1 q else (e d.1).symm q

/-- the link used by that step -/
def lnk (e : D → V ≃ V) (d : D × Bool) (q : V) : D × V := if d.2 then (d.1, e d.1 q) else (d.1, q)

/-- the two ends of a link -/
def lo (e : D → V ≃ V) (l : D × V) : V := (e l.1).symm l.2

lemma lnk_ends (e : D → V ≃ V) (d : D × Bool) (q : V) :
    (lo e (lnk e d q) = q ∧ (lnk e d q).2 = stp e d q) ∨
      (lo e (lnk e d q) = stp e d q ∧ (lnk e d q).2 = q) := by
  obtain ⟨i, b⟩ := d
  cases b
  · right; simp [lnk, stp, lo]
  · left; simp [lnk, stp, lo]

variable [DecidableEq V] [DecidableEq D]

/-- a wire of `n` different live links starting at `q`, none of them in `γ` -/
def Wire (e : D → V ≃ V) (live : D × V → Prop) : ℕ → V → Finset (D × V) → Prop
  | 0, _, _ => True
  | n + 1, q, γ => ∃ d, live (lnk e d q) ∧ lnk e d q ∉ γ ∧
      Wire e live n (stp e d q) (insert (lnk e d q) γ)

/-- two nodes joined by a live link -/
def liveGraph (e : D → V ≃ V) (live : D × V → Prop) : SimpleGraph V :=
  SimpleGraph.fromRel fun p q => ∃ d, stp e d p = q ∧ live (lnk e d p)

lemma stp_back (e : D → V ≃ V) (d : D × Bool) (p : V) :
    stp e (d.1, !d.2) (stp e d p) = p ∧ lnk e (d.1, !d.2) (stp e d p) = lnk e d p := by
  obtain ⟨i, b⟩ := d
  cases b <;> simp [stp, lnk]

lemma liveGraph_adj {e : D → V ≃ V} {live : D × V → Prop} {p q : V}
    (h : (liveGraph e live).Adj p q) : ∃ d, stp e d p = q ∧ live (lnk e d p) := by
  rw [liveGraph, SimpleGraph.fromRel_adj] at h
  rcases h.2 with h | ⟨d, h1, h2⟩
  · exact h
  · refine ⟨(d.1, !d.2), ?_, ?_⟩
    · rw [← h1]; exact (stp_back e d q).1
    · rw [← h1, (stp_back e d q).2]; exact h2

/-- a path in the graph of live links is a wire -/
lemma wire_of_path {e : D → V ≃ V} {live : D × V → Prop} {u v : V}
    (p : (liveGraph e live).Walk u v) :
    p.IsPath → ∀ n ≤ p.length, ∀ γ : Finset (D × V),
      (∀ l ∈ γ, lo e l ∉ p.support ∨ l.2 ∉ p.support) → Wire e live n u γ := by
  induction p with
  | nil =>
    intro _ n hn γ _
    have : n = 0 := by simpa using hn
    subst this; trivial
  | @cons u u' v h p ih =>
    intro hp n hn γ hγ
    rw [SimpleGraph.Walk.cons_isPath_iff] at hp
    cases n with
    | zero => trivial
    | succ n =>
      obtain ⟨d, h1, h2⟩ := liveGraph_adj h
      have hu' : u' ∈ (SimpleGraph.Walk.cons h p).support := by
        rw [SimpleGraph.Walk.support_cons]
        exact List.mem_cons_of_mem _ p.start_mem_support
      have hu : u ∈ (SimpleGraph.Walk.cons h p).support := SimpleGraph.Walk.start_mem_support _
      refine ⟨d, h2, ?_, ?_⟩
      · intro hmem
        rcases lnk_ends e d u with ⟨a, b⟩ | ⟨a, b⟩ <;> rcases hγ _ hmem with c | c
        · rw [a] at c; exact c hu
        · rw [b, h1] at c; exact c hu'
        · rw [a, h1] at c; exact c hu'
        · rw [b] at c; exact c hu
      · rw [h1]
        refine ih hp.1 n (by simpa using hn) _ ?_
        intro l hl
        rw [Finset.mem_insert] at hl
        rcases hl with rfl | hl
        · rcases lnk_ends e d u with ⟨a, b⟩ | ⟨a, b⟩
          · left; rw [a]; exact hp.2
          · right; rw [b]; exact hp.2
        · have hsub : ∀ x, x ∈ p.support → x ∈ (SimpleGraph.Walk.cons h p).support := by
            intro x hx
            rw [SimpleGraph.Walk.support_cons]
            exact List.mem_cons_of_mem _ hx
          exact (hγ l hl).imp (fun c hc => c (hsub _ hc)) (fun c hc => c (hsub _ hc))

/-- If a height function changes by at most one along live links, a node of height `n` that is
connected to a node of height `0` is reached by a wire of `n` different live links. -/
lemma wire_of_reachable {e : D → V ≃ V} {live : D × V → Prop} (ht : V → ℕ)
    (hh : ∀ p d, live (lnk e d p) → ht (stp e d p) ≤ ht p + 1) {u v : V}
    (hr : (liveGraph e live).Reachable u v) (hu : ht u = 0) :
    Wire e live (ht v) u ∅ := by
  obtain ⟨p, hp⟩ := hr.exists_isPath
  refine wire_of_path p hp _ ?_ ∅ (by simp)
  have : ∀ {u v : V} (p : (liveGraph e live).Walk u v), ht v ≤ ht u + p.length := by
    intro u v p
    induction p with
    | nil => simp
    | @cons u u' v h p ih =>
      obtain ⟨d, h1, h2⟩ := liveGraph_adj h
      have := hh u d h2
      rw [h1] at this
      rw [SimpleGraph.Walk.length_cons]; omega
  have := this p; omega

end Wire

section Line

variable {V D M : Type*} [Fintype V] [Fintype D] [DecidableEq V] [DecidableEq D] [AddCommGroup M]

/-- number of links of a wire -/
lemma wire_card {e : D → V ≃ V} {live : D × V → Prop} [DecidablePred live] :
    ∀ (n : ℕ) (q : V) (γ : Finset (D × V)), (∀ l ∈ γ, live l) → Wire e live n q γ →
      γ.card + n ≤ (Finset.univ.filter live).card := by
  intro n
  induction n with
  | zero =>
    intro q γ hγ _
    exact Finset.card_le_card fun l hl => Finset.mem_filter.mpr ⟨Finset.mem_univ _, hγ l hl⟩
  | succ n ih =>
    intro q γ hγ hw
    obtain ⟨d, h1, h2, h3⟩ := hw
    have := ih _ (insert (lnk e d q) γ) (by
      intro l hl
      rw [Finset.mem_insert] at hl
      rcases hl with rfl | hl
      · exact h1
      · exact hγ l hl) h3
    rw [Finset.card_insert_of_notMem h2] at this
    omega

/-- **A lone phase needs a wire to its return.**

A network with a current `f` that obeys Kirchhoff's law at every node, where `J q` is what is fed in
at node `q` (for color: a count modulo three).  Phase is fed in at node `A`; every other node that
feeds or drains lies at height `R` or more, where the height starts at `0` at `A` and changes by at
most one along each link.  Then at least `R` different links carry current.  This is Kirchhoff's law and
nothing more: it is true of ordinary current too, and it says nothing about the cost of a link. -/
theorem lone_phase_needs_wire (e : D → V ≃ V) (f : D → V → M) (J : V → M)
    [DecidablePred fun l : D × V => f l.1 l.2 ≠ 0]
    (hK : ∀ q, ∑ i, (f i (e i q) - f i q) = J q) {A : V} (hA : J A ≠ 0) (ht : V → ℕ)
    (h0 : ht A = 0) (hh : ∀ (d : D × Bool) (p : V), ht (stp e d p) ≤ ht p + 1) {R : ℕ}
    (hR : ∀ q, q ≠ A → J q ≠ 0 → R ≤ ht q) :
    R ≤ (Finset.univ.filter fun l : D × V => f l.1 l.2 ≠ 0).card := by
  classical
  set live : D × V → Prop := fun l => f l.1 l.2 ≠ 0 with hlive
  set C : V → Prop := fun q => (liveGraph e live).Reachable A q with hC
  -- the cluster of `A` must contain another node that feeds or drains
  have hex : ∃ q, q ≠ A ∧ J q ≠ 0 ∧ C q := by
    by_contra hno
    push Not at hno
    have hzero : ∀ i q, ((if C ((e i).symm q) then f i q else 0) - (if C q then f i q else 0)) = 0 := by
      intro i q
      by_cases hf0 : f i q = 0
      · simp [hf0]
      · have hiff : C ((e i).symm q) ↔ C q := by
          by_cases hne : (e i).symm q = q
          · rw [hne]
          · have hadj : (liveGraph e live).Adj ((e i).symm q) q := by
              rw [liveGraph, SimpleGraph.fromRel_adj]
              refine ⟨hne, Or.inl ⟨(i, true), ?_, ?_⟩⟩
              · simp [stp]
              · simpa [lnk, hlive] using hf0
            exact ⟨fun h => h.trans hadj.reachable, fun h => h.trans hadj.reachable.symm⟩
        by_cases hq : C q
        · rw [ite_eq_left (hiff.mpr hq), ite_eq_left hq, sub_self]
        · rw [ite_eq_right (fun h => hq (hiff.mp h)), ite_eq_right hq, sub_self]
    have hsum : ∑ q, (if C q then J q else 0) = 0 := by
      have h1 : ∀ i, ∑ q, (if C ((e i).symm q) then f i q else 0)
          = ∑ q, (if C q then f i (e i q) else 0) := by
        intro i
        rw [← Equiv.sum_comp (e i)]
        simp
      calc ∑ q, (if C q then J q else 0)
          = ∑ q, ∑ i, (if C q then (f i (e i q) - f i q) else 0) := by
            refine Finset.sum_congr rfl fun q _ => ?_
            split_ifs
            · exact (hK q).symm
            · simp
        _ = ∑ i, ∑ q, (if C q then (f i (e i q) - f i q) else 0) := Finset.sum_comm
        _ = ∑ i, ∑ q, ((if C ((e i).symm q) then f i q else 0) - (if C q then f i q else 0)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.sum_sub_distrib, h1, ← Finset.sum_sub_distrib]
            refine Finset.sum_congr rfl fun q _ => ?_
            split_ifs <;> simp
        _ = 0 := by simp_rw [hzero]; simp
    have hone : ∑ q, (if C q then J q else 0) = J A := by
      rw [Finset.sum_eq_single A]
      · rw [ite_eq_left (SimpleGraph.Reachable.refl A)]
      · intro q _ hq
        by_cases hJ : J q = 0
        · simp [hJ]
        · rw [ite_eq_right (hno q hq hJ)]
      · intro h; exact absurd (Finset.mem_univ A) h
    exact hA (hone.symm.trans hsum)
  obtain ⟨q, hq, hJ, hCq⟩ := hex
  have hw := wire_of_reachable ht (fun p d _ => hh d p) hCq h0
  have := wire_card (live := live) _ _ ∅ (by simp) hw
  simp only [Finset.card_empty, zero_add] at this
  refine (hR q hq hJ).trans (this.trans (le_of_eq ?_))
  congr

/-- **A lone phase without any return is impossible on a finite network.** -/
theorem lone_phase_needs_return (e : D → V ≃ V) (f : D → V → M) (J : V → M)
    (hK : ∀ q, ∑ i, (f i (e i q) - f i q) = J q) {A : V} (hA : J A ≠ 0) :
    ∃ q, q ≠ A ∧ J q ≠ 0 := by
  by_contra hno
  push Not at hno
  have h1 : ∑ q, J q = 0 := by
    simp_rw [← hK]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun i _ => ?_
    rw [Finset.sum_sub_distrib, Equiv.sum_comp (e i) (f i), sub_self]
  rw [Finset.sum_eq_single A (fun q _ hq => hno q hq)
    (fun h => absurd (Finset.mem_univ A) h)] at h1
  exact hA h1

/-- **A balanced three at one node costs nothing.**  Three equal phases of a three-phase count fed
in at the same node add up to zero, and the current that is zero everywhere obeys Kirchhoff's law. -/
theorem balanced_three_free (e : D → V ≃ V) (A : V) :
    ∀ q, ∑ i, ((fun (_ : D) (_ : V) => (0 : ZMod 3)) i (e i q)
        - (fun (_ : D) (_ : V) => (0 : ZMod 3)) i q)
      = (if q = A then (1 : ZMod 3) + 1 + 1 else 0) := by
  intro q
  have : (1 : ZMod 3) + 1 + 1 = 0 := by decide
  simp [this]

/-- One sum, about parallel links: a current `1` that is shared evenly by `a` parallel links in each of
`R` layers costs `R / a` when each link costs the square of its current.  The statement about a whole
grid is `resistor_grid_lets_go` in `Circuit.lean`. -/
theorem linear_circuit_spreads (R a : ℕ) (ha : 0 < a) :
    ∑ _layer : Fin R, ∑ _link : Fin a, ((1 : ℝ) / a) ^ 2 = R / a := by
  have : (a : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr ha.ne'
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp

end Line

end Confine
