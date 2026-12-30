import Confine.PairSU

/-!
# Color read as balanced three-phase

A loop of color wires is a matrix `g` in `SU(3)`; its three eigenvalues are three phases whose product
is one.  A single color source reads the trace, which is the sum of the three phases, that is three
times their zero-sequence (common-mode) part.  Theorem `reads_zero_iff_balanced`: the reading is zero
exactly when the three phases are the balanced set `1, ω, ω²`, a third of a turn apart.
-/

open Matrix Polynomial

namespace Confine

/-- the characteristic polynomial of a three by three matrix -/
lemma charpoly_three (M : Matrix (Fin 3) (Fin 3) ℂ) :
    M.charpoly = X ^ 3 - C M.trace * X ^ 2 + C M.adjugate.trace * X - C M.det := by
  rw [Matrix.charpoly, Matrix.det_fin_three, Matrix.trace_fin_three, Matrix.trace_fin_three,
    Matrix.det_fin_three, Matrix.adjugate_fin_three]
  simp
  ring

/-- for a color matrix the middle coefficient is the conjugate of the trace -/
lemma adjugate_trace_SU3 (g : SU 3) :
    (g : Matrix (Fin 3) (Fin 3) ℂ).adjugate.trace = (starRingEnd ℂ) (tr g) := by
  have hdet : (g : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := (Matrix.mem_specialUnitaryGroup_iff.mp g.2).2
  have hu : (g : Matrix (Fin 3) (Fin 3) ℂ) * star (g : Matrix (Fin 3) (Fin 3) ℂ) = 1 :=
    Matrix.mem_unitaryGroup_iff.mp (Matrix.mem_specialUnitaryGroup_iff.mp g.2).1
  have hadj : (g : Matrix (Fin 3) (Fin 3) ℂ).adjugate = star (g : Matrix (Fin 3) (Fin 3) ℂ) := by
    calc (g : Matrix (Fin 3) (Fin 3) ℂ).adjugate
        = (g : Matrix (Fin 3) (Fin 3) ℂ).adjugate *
            ((g : Matrix (Fin 3) (Fin 3) ℂ) * star (g : Matrix (Fin 3) (Fin 3) ℂ)) := by
          rw [hu, mul_one]
      _ = star (g : Matrix (Fin 3) (Fin 3) ℂ) := by
          rw [← mul_assoc, Matrix.adjugate_mul, hdet, one_smul, one_mul]
  rw [hadj, Matrix.star_eq_conjTranspose, Matrix.trace_conjTranspose]
  rfl

/-- the characteristic polynomial of a color matrix is fixed by its trace alone -/
lemma charpoly_SU3 (g : SU 3) :
    (g : Matrix (Fin 3) (Fin 3) ℂ).charpoly
      = X ^ 3 - C (tr g) * X ^ 2 + C ((starRingEnd ℂ) (tr g)) * X - 1 := by
  have hdet : (g : Matrix (Fin 3) (Fin 3) ℂ).det = 1 := (Matrix.mem_specialUnitaryGroup_iff.mp g.2).2
  rw [charpoly_three, adjugate_trace_SU3, hdet, map_one]
  rfl

/-- a third of a turn -/
noncomputable def third : ℂ := Complex.exp (2 * Real.pi * Complex.I / 3)

lemma third_primitive : IsPrimitiveRoot third 3 := by
  have := Complex.isPrimitiveRoot_exp 3 (by norm_num)
  simpa [third] using this

lemma third_cube : third ^ 3 = 1 := third_primitive.pow_eq_one

lemma third_sum : 1 + third + third ^ 2 = 0 := by
  have h := third_primitive.geom_sum_eq_zero (by norm_num : 1 < 3)
  simpa [Finset.sum_range_succ] using h

/-- the balanced set as a polynomial: `(X - 1)(X - ω)(X - ω²) = X³ - 1` -/
lemma balanced_poly :
    (X - C 1) * (X - C third) * (X - C (third ^ 2)) = (X ^ 3 - 1 : ℂ[X]) := by
  have h1 : (C (1 + third + third ^ 2) : ℂ[X]) = 0 := by rw [third_sum, map_zero]
  have h3 : (C (third ^ 3) : ℂ[X]) = 1 := by rw [third_cube, map_one]
  simp only [map_add, map_one, map_pow] at h1 h3 ⊢
  linear_combination (-X ^ 2 + C third * X) * h1 - h3

/-- **Zero reading means balanced three-phase.**  A color loop has trace zero if and only if its
three phases are `1, ω, ω²`, a third of a turn apart. -/
theorem reads_zero_iff_balanced (g : SU 3) :
    tr g = 0 ↔ (g : Matrix (Fin 3) (Fin 3) ℂ).charpoly
      = (X - C 1) * (X - C third) * (X - C (third ^ 2)) := by
  rw [balanced_poly, charpoly_SU3]
  constructor
  · intro h; rw [h]; simp
  · intro h
    have := congrArg (fun p : ℂ[X] => p.coeff 2) h
    simpa [coeff_X, coeff_one, coeff_C] using this

/-- **A balanced loop does not notice a whole-third turn**: with trace zero, the loop and the loop
turned by a third have the same three phases. -/
theorem balanced_ignores_third (g : SU 3) (h : tr g = 0) :
    ((phase 3 * g : SU 3) : Matrix (Fin 3) (Fin 3) ℂ).charpoly
      = (g : Matrix (Fin 3) (Fin 3) ℂ).charpoly := by
  have h2 : tr (phase 3 * g) = 0 := by
    have e : tr (phase 3 * g) = Complex.exp (2 * Real.pi * Complex.I / (3:ℕ)) * tr g := by
      unfold tr phase
      simp [Matrix.trace_smul]
    rw [e, h, mul_zero]
  rw [charpoly_SU3, charpoly_SU3, h, h2]

end Confine
