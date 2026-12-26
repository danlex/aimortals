/-
The algebra of threes: x = ((y ◇ x) ◇ x) ◇ (z ◇ ((z ◇ x) ◇ z))

Lean 4, no Mathlib. Check with:  lean AlgebraOfThrees.lean
The three long proofs were found by E prover and translated step by step by `e2lean.py`.
Each step lists the exact instances it uses, and Lean's kernel checks it.
-/
set_option linter.unusedVariables false
namespace AlgebraOfThrees

class Magma (α : Type u) where
  op : α → α → α
infixl:65 " ◇ " => Magma.op

variable {α : Type u} [Magma α]

/-- The one law. -/
def Law (α : Type u) [Magma α] : Prop := ∀ x y z : α, x = ((y ◇ x) ◇ x) ◇ (z ◇ ((z ◇ x) ◇ z))

/-- Squaring. -/
def S (x : α) : α := x ◇ x


theorem square_cube (law : Law α) (x : α) : S (S (S x)) = x := by
  have s3 : ∀ x1 x2 x3 : α, x1 = ((x2 ◇ x1) ◇ x1) ◇ (x3 ◇ ((x3 ◇ x1) ◇ x3)) := fun x1 x2 x3 => law x1 x2 x3
  have s4 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x3 ◇ ((x3 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x3)) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x1) ◇ x2)) ((x ◇ x1) ◇ x1) x3
    have h1 := s3 x1 x x2
    grind only
  have s5 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s4 x1 x2 ((x3 ◇ x1) ◇ x1)
    have h1 := s3 x1 x3 x2
    grind only
  have s6 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x1 = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s5 x1 x2 x1
    have h1 := s3 x1 x1 x1
    grind only
  have s7 : ∀ x1 x2 x3 : α, ((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 (x2 ◇ (x1 ◇ ((x1 ◇ x2) ◇ x1))) x3
    have h1 := s6 x2 x1
    grind only
  have s8 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s4 x1 x2 x1
    have h1 := s6 x1 x2
    grind only
  have s9 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 (x3 ◇ ((x3 ◇ x2) ◇ x3))
    have h1 := s7 x3 x2 x3
    grind only
  have s10 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s11 : ∀ x1 x2 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s12 : ∀ x1 x2 x3 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2 x3; 
    have h0 := s5 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) x3
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s13 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)
    have h1 := s9 (x3 ◇ ((x3 ◇ x2) ◇ x3)) x2 x3
    grind only
  have s14 : ∀ x1 x2 x3 x4 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (((x4 ◇ x3) ◇ x3) ◇ (x3 ◇ ((x4 ◇ x3) ◇ x3))) = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3 x4; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x3) ◇ x2)) x1 ((x4 ◇ x3) ◇ x3)
    have h1 := s3 x3 x4 x2
    grind only
  have s15 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ x1 = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s6 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s16 : ∀ x1 x2 : α, (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2) ◇ (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s10 (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2))
    have h1 := s11 x2 x1
    have h2 := s12 x2 x1 (x1 ◇ ((x1 ◇ x2) ◇ x1))
    have h3 := s13 (x1 ◇ ((x1 ◇ x2) ◇ x1)) x2 x1
    grind only
  have s17 : ∀ x1 x2 x3 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ x3 = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s14 x1 x2 x3 (x3 ◇ ((x ◇ ((x ◇ x3) ◇ x)) ◇ x3))
    have h1 := s15 x3 x
    have h2 := s16 x x3
    grind only
  have s18 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2))
    have h1 := s16 x3 x2
    grind only
  have s19 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x1 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s6 (x2 ◇ (((x ◇ ((x ◇ x2) ◇ x)) ◇ x2) ◇ x2)) ((x1 ◇ x2) ◇ x2)
    have h1 := s18 x1 x2 x
    have h2 := s12 x2 x x1
    have h3 := s16 x x2
    grind only
  have s20 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 ((x3 ◇ x2) ◇ x2) (x2 ◇ ((x3 ◇ x2) ◇ x2))
    have h1 := s19 x3 x2
    grind only
  have s21 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s20 x1 x2 ((x ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3))) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)))
    have h1 := s17 x x3 x2
    grind only
  have s23 : ∀ x1 : α, x1 ◇ ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s8 ((x1 ◇ x1) ◇ x1) x1
    have h1 := s21 x1 x1 x1
    grind only
  have s25 : ∀ x1 : α, x1 ◇ ((x1 ◇ x1) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s6 ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) x1
    have h1 := s23 x1
    have h2 := s7 x1 x1 x1
    grind only
  have s27 : ∀ x1 : α, (x1 ◇ x1) ◇ (x1 ◇ x1) = (x1 ◇ x1) ◇ x1 := by
    intro x1; 
    have h0 := s10 x1 x1
    have h1 := s25 x1
    grind only
  have s28 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ x2) = x2 := by
    intro x1 x2; 
    have h0 := s21 x1 x2 x2
    have h1 := s23 x2
    grind only
  have h1 := s27 x; have h2 := s28 x x; have h3 := s27 (x ◇ x); unfold S; grind only

theorem no_absorb (law : Law α) {x y : α} (h : x ◇ y = y) (z : α) : x = z := by
  have s3 : ∀ x1 x2 x3 : α, x1 = ((x2 ◇ x1) ◇ x1) ◇ (x3 ◇ ((x3 ◇ x1) ◇ x3)) := fun x1 x2 x3 => law x1 x2 x3
  have s4 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x3 ◇ ((x3 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x3)) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x1) ◇ x2)) ((x ◇ x1) ◇ x1) x3
    have h1 := s3 x1 x x2
    grind only
  have s5 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s4 x1 x2 ((x3 ◇ x1) ◇ x1)
    have h1 := s3 x1 x3 x2
    grind only
  have s6 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x1 = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s5 x1 x2 x1
    have h1 := s3 x1 x1 x1
    grind only
  have s7 : ∀ x1 x2 x3 : α, ((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 (x2 ◇ (x1 ◇ ((x1 ◇ x2) ◇ x1))) x3
    have h1 := s6 x2 x1
    grind only
  have s8 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s4 x1 x2 x1
    have h1 := s6 x1 x2
    grind only
  have s9 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 (x3 ◇ ((x3 ◇ x2) ◇ x3))
    have h1 := s7 x3 x2 x3
    grind only
  have s10 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s11 : ∀ x1 x2 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s12 : ∀ x1 x2 x3 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2 x3; 
    have h0 := s5 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) x3
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s13 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)
    have h1 := s9 (x3 ◇ ((x3 ◇ x2) ◇ x3)) x2 x3
    grind only
  have s14 : ∀ x1 x2 x3 x4 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (((x4 ◇ x3) ◇ x3) ◇ (x3 ◇ ((x4 ◇ x3) ◇ x3))) = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3 x4; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x3) ◇ x2)) x1 ((x4 ◇ x3) ◇ x3)
    have h1 := s3 x3 x4 x2
    grind only
  have s15 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ x1 = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s6 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s16 : ∀ x1 x2 : α, (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2) ◇ (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s10 (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2))
    have h1 := s11 x2 x1
    have h2 := s12 x2 x1 (x1 ◇ ((x1 ◇ x2) ◇ x1))
    have h3 := s13 (x1 ◇ ((x1 ◇ x2) ◇ x1)) x2 x1
    grind only
  have s17 : ∀ x1 x2 x3 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ x3 = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s14 x1 x2 x3 (x3 ◇ ((x ◇ ((x ◇ x3) ◇ x)) ◇ x3))
    have h1 := s15 x3 x
    have h2 := s16 x x3
    grind only
  have s18 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2))
    have h1 := s16 x3 x2
    grind only
  have s19 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x1 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s6 (x2 ◇ (((x ◇ ((x ◇ x2) ◇ x)) ◇ x2) ◇ x2)) ((x1 ◇ x2) ◇ x2)
    have h1 := s18 x1 x2 x
    have h2 := s12 x2 x x1
    have h3 := s16 x x2
    grind only
  have s20 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 ((x3 ◇ x2) ◇ x2) (x2 ◇ ((x3 ◇ x2) ◇ x2))
    have h1 := s19 x3 x2
    grind only
  have s22 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s20 x1 x2 ((x ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3))) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)))
    have h1 := s17 x x3 x2
    grind only
  have s24 : ∀ x1 : α, x1 ◇ ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s8 ((x1 ◇ x1) ◇ x1) x1
    have h1 := s22 x1 x1 x1
    grind only
  have s25 : x ◇ y = y := h
  have s26 : ∀ x1 : α, x1 ◇ ((x1 ◇ x1) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s6 ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) x1
    have h1 := s24 x1
    have h2 := s7 x1 x1 x1
    grind only
  have s27 : ∀ x1 x2 x3 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x3 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x3) ◇ x2)) x1 x3
    have h1 := s6 x3 x2
    grind only
  have s28 : (y ◇ y) ◇ (y ◇ (y ◇ y)) = y := by
    
    have h0 := s19 x y
    have h1 := s25
    grind only
  have s29 : ∀ x1 : α, (y ◇ y) ◇ (y ◇ ((x1 ◇ y) ◇ y)) = y := by
    intro x1; 
    have h0 := s20 x y x1
    have h1 := s25
    grind only
  have s30 : ∀ x1 : α, (x1 ◇ x1) ◇ (x1 ◇ x1) = (x1 ◇ x1) ◇ x1 := by
    intro x1; 
    have h0 := s10 x1 x1
    have h1 := s26 x1
    grind only
  have s31 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ ((x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s4 x1 x2 (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2)))
    have h1 := s27 x1 x2 x1
    grind only
  have s32 : ∀ x1 : α, ((x1 ◇ y) ◇ y) ◇ (y ◇ (y ◇ y)) = y := by
    intro x1; 
    have h0 := s17 x1 (y ◇ y) (y ◇ (y ◇ y))
    have h1 := s28
    grind only
  have s33 : (y ◇ y) ◇ y = y := by
    
    have h0 := s29 y
    have h1 := s26 y
    have h2 := s30 y
    grind only
  have s34 : ∀ x1 : α, x1 ◇ (x1 ◇ (x1 ◇ x1)) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s31 ((x1 ◇ x1) ◇ x1) x1
    have h1 := s26 x1
    have h2 := s3 x1 x1 x1
    grind only
  have s35 : ∀ x1 : α, (y ◇ y) ◇ (x1 ◇ ((x1 ◇ y) ◇ x1)) = y := by
    intro x1; 
    have h0 := s3 y x x1
    have h1 := s25
    grind only
  have s36 : y ◇ y = y := by
    
    have h0 := s32 y
    have h1 := s33
    have h2 := s34 y
    grind only
  have s37 : ∀ x1 : α, y ◇ (x1 ◇ ((x1 ◇ y) ◇ x1)) = y := by
    intro x1; 
    have h0 := s35 x1
    have h1 := s36
    grind only
  have s38 : ∀ x1 : α, x1 ◇ ((x1 ◇ y) ◇ x1) = y := by
    intro x1; 
    have h0 := s6 y x1
    have h1 := s37 x1
    have h2 := s36
    grind only
  have s39 : ∀ x1 x2 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ (x1 ◇ ((x2 ◇ x1) ◇ x1)) = x1 := by
    intro x1 x2; 
    have h0 := s6 (x1 ◇ ((x2 ◇ x1) ◇ x1)) ((x ◇ x1) ◇ x1)
    have h1 := s20 x x1 x2
    have h2 := s19 x x1
    grind only
  have s40 : ∀ x1 : α, (y ◇ ((x1 ◇ y) ◇ y)) ◇ y = y := by
    intro x1; 
    have h0 := s38 (y ◇ ((x1 ◇ y) ◇ y))
    have h1 := s39 y x1
    grind only
  have s41 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ x2) = x2 := by
    intro x1 x2; 
    have h0 := s22 x1 x2 x2
    have h1 := s24 x2
    grind only
  have s42 : ∀ x1 : α, y ◇ ((x1 ◇ y) ◇ y) = y := by
    intro x1; 
    have h0 := s6 ((x1 ◇ y) ◇ y) y
    have h1 := s40 x1
    have h2 := s41 x1 y
    have h3 := s36
    grind only
  have s43 : ∀ x1 : α, (x1 ◇ y) ◇ y = y := by
    intro x1; 
    have h0 := s39 ((x1 ◇ y) ◇ y) y
    have h1 := s42 x1
    have h2 := s19 x1 y
    have h3 := s36
    grind only
  have s44 : ∀ x1 : α, (x1 ◇ y) ◇ (y ◇ (x1 ◇ y)) = y := by
    intro x1; 
    have h0 := s38 (x1 ◇ y)
    have h1 := s43 x1
    grind only
  have s45 : ∀ x1 : α, y ◇ (y ◇ (x1 ◇ y)) = y := by
    intro x1; 
    have h0 := s17 x (x1 ◇ y) (y ◇ (x1 ◇ y))
    have h1 := s44 x1
    have h2 := s43 x
    grind only
  have s46 : ∀ x1 : α, y ◇ ((y ◇ x1) ◇ y) = y ◇ x1 := by
    intro x1; 
    have h0 := s17 y y x1
    have h1 := s45 (y ◇ x1)
    grind only
  have s47 : ∀ x1 : α, y ◇ x1 = y := by
    intro x1; 
    have h0 := s8 ((y ◇ x1) ◇ y) y
    have h1 := s46 x1
    have h2 := s44 (y ◇ x1)
    have h3 := s36
    grind only
  have s49 : ∀ x1 : α, y = x1 := by
    intro x1; 
    have h0 := s7 y x1 x
    have h1 := s47 ((y ◇ x1) ◇ y)
    have h2 := s47 x1
    have h3 := s47 (x ◇ ((x ◇ x1) ◇ x))
    grind only
  have h1 := s49 x; have h2 := s49 z; grind only

theorem no_commute (law : Law α) {x y : α} (h : x ◇ y = y ◇ x) : x = y := by
  have s3 : ∀ x1 x2 x3 : α, x1 = ((x2 ◇ x1) ◇ x1) ◇ (x3 ◇ ((x3 ◇ x1) ◇ x3)) := fun x1 x2 x3 => law x1 x2 x3
  have s4 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x3 ◇ ((x3 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x3)) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x1) ◇ x2)) ((x ◇ x1) ◇ x1) x3
    have h1 := s3 x1 x x2
    grind only
  have s5 : ∀ x1 x2 x3 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s4 x1 x2 ((x3 ◇ x1) ◇ x1)
    have h1 := s3 x1 x3 x2
    grind only
  have s6 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ x1 = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s5 x1 x2 x1
    have h1 := s3 x1 x1 x1
    grind only
  have s7 : ∀ x1 x2 x3 : α, ((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 (x2 ◇ (x1 ◇ ((x1 ◇ x2) ◇ x1))) x3
    have h1 := s6 x2 x1
    grind only
  have s8 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s4 x1 x2 x1
    have h1 := s6 x1 x2
    grind only
  have s9 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 (x3 ◇ ((x3 ◇ x2) ◇ x3))
    have h1 := s7 x3 x2 x3
    grind only
  have s10 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s11 : ∀ x1 x2 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2; 
    have h0 := s8 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s12 : ∀ x1 x2 x3 : α, (x1 ◇ (((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1)) ◇ (((x3 ◇ x1) ◇ x1) ◇ (x1 ◇ ((x3 ◇ x1) ◇ x1))) = ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) ◇ x1 := by
    intro x1 x2 x3; 
    have h0 := s5 x1 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) x3
    have h1 := s9 (x2 ◇ ((x2 ◇ x1) ◇ x2)) x1 x2
    grind only
  have s13 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s3 x2 x1 ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)
    have h1 := s9 (x3 ◇ ((x3 ◇ x2) ◇ x3)) x2 x3
    grind only
  have s14 : ∀ x1 x2 x3 x4 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (((x4 ◇ x3) ◇ x3) ◇ (x3 ◇ ((x4 ◇ x3) ◇ x3))) = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3 x4; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x3) ◇ x2)) x1 ((x4 ◇ x3) ◇ x3)
    have h1 := s3 x3 x4 x2
    grind only
  have s15 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)) ◇ x1 = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s6 x1 (x2 ◇ ((x2 ◇ x1) ◇ x2))
    have h1 := s7 x2 x1 x2
    grind only
  have s16 : ∀ x1 x2 : α, (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2) ◇ (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s10 (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2)) (x2 ◇ (((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ x2))
    have h1 := s11 x2 x1
    have h2 := s12 x2 x1 (x1 ◇ ((x1 ◇ x2) ◇ x1))
    have h3 := s13 (x1 ◇ ((x1 ◇ x2) ◇ x1)) x2 x1
    grind only
  have s17 : ∀ x1 x2 x3 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ x3 = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s14 x1 x2 x3 (x3 ◇ ((x ◇ ((x ◇ x3) ◇ x)) ◇ x3))
    have h1 := s15 x3 x
    have h2 := s16 x x3
    grind only
  have s18 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2) (x2 ◇ (((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) ◇ x2))
    have h1 := s16 x3 x2
    grind only
  have s19 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x1 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2; 
    have h0 := s6 (x2 ◇ (((x ◇ ((x ◇ x2) ◇ x)) ◇ x2) ◇ x2)) ((x1 ◇ x2) ◇ x2)
    have h1 := s18 x1 x2 x
    have h2 := s12 x2 x x1
    have h3 := s16 x x2
    grind only
  have s20 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ x2) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s17 x1 ((x3 ◇ x2) ◇ x2) (x2 ◇ ((x3 ◇ x2) ◇ x2))
    have h1 := s19 x3 x2
    grind only
  have s21 : ∀ x1 x2 x3 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2)) = x2 := by
    intro x1 x2 x3; 
    have h0 := s20 x1 x2 ((x ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3))) ◇ (x3 ◇ ((x3 ◇ x2) ◇ x3)))
    have h1 := s17 x x3 x2
    grind only
  have s22 : ∀ x1 : α, x1 ◇ ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s8 ((x1 ◇ x1) ◇ x1) x1
    have h1 := s21 x1 x1 x1
    grind only
  have s23 : ∀ x1 : α, x1 ◇ ((x1 ◇ x1) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s6 ((x1 ◇ ((x1 ◇ x1) ◇ x1)) ◇ x1) x1
    have h1 := s22 x1
    have h2 := s7 x1 x1 x1
    grind only
  have s24 : ∀ x1 x2 x3 : α, ((x1 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) ◇ (x3 ◇ (x2 ◇ ((x2 ◇ x3) ◇ x2))) = x2 ◇ ((x2 ◇ x3) ◇ x2) := by
    intro x1 x2 x3; 
    have h0 := s3 (x2 ◇ ((x2 ◇ x3) ◇ x2)) x1 x3
    have h1 := s6 x3 x2
    grind only
  have s25 : ∀ x1 : α, (x1 ◇ x1) ◇ (x1 ◇ x1) = (x1 ◇ x1) ◇ x1 := by
    intro x1; 
    have h0 := s10 x1 x1
    have h1 := s23 x1
    grind only
  have s26 : ∀ x1 x2 x3 : α, ((x1 ◇ ((x1 ◇ x2) ◇ x1)) ◇ x2) ◇ ((x3 ◇ ((x3 ◇ x2) ◇ x3)) ◇ x2) = x2 := by
    intro x1 x2 x3; 
    have h0 := s7 x1 x2 (x3 ◇ ((x3 ◇ x2) ◇ x3))
    have h1 := s7 x3 x2 x3
    grind only
  have s27 : ∀ x1 x2 : α, (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ ((x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2))) = x2 ◇ ((x2 ◇ x1) ◇ x2) := by
    intro x1 x2; 
    have h0 := s4 x1 x2 (x1 ◇ (x2 ◇ ((x2 ◇ x1) ◇ x2)))
    have h1 := s24 x1 x2 x1
    grind only
  have s28 : ∀ x1 : α, (x1 ◇ (x1 ◇ x1)) ◇ (x1 ◇ (x1 ◇ x1)) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s8 x1 x1
    have h1 := s23 x1
    grind only
  have s29 : ∀ x1 x2 x3 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ (x3 ◇ ((x3 ◇ x1) ◇ x3)) = x1 := by
    intro x1 x2 x3; 
    have h0 := s4 (x1 ◇ ((x2 ◇ x1) ◇ x1)) ((x ◇ x1) ◇ x1) x3
    have h1 := s20 x x1 x2
    have h2 := s19 x x1
    grind only
  have s30 : ∀ x1 x2 : α, x1 ◇ ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1) = x1 ◇ x1 := by
    intro x1 x2; 
    have h0 := s25 ((x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1)
    have h1 := s26 x2 x1 x2
    grind only
  have s31 : ∀ x1 : α, x1 ◇ (x1 ◇ (x1 ◇ x1)) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s27 ((x1 ◇ x1) ◇ x1) x1
    have h1 := s23 x1
    have h2 := s3 x1 x1 x1
    grind only
  have s32 : ∀ x1 : α, (x1 ◇ x1) ◇ (x1 ◇ (x1 ◇ x1)) = (x1 ◇ x1) ◇ x1 := by
    intro x1; 
    have h0 := s25 (x1 ◇ (x1 ◇ x1))
    have h1 := s28 x1
    have h2 := s25 x1
    grind only
  have s34 : ∀ x1 x2 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ (x1 ◇ x1) = x1 := by
    intro x1 x2; 
    have h0 := s29 x1 x2 x1
    have h1 := s23 x1
    grind only
  have s35 : ∀ x1 : α, (x1 ◇ (x1 ◇ x1)) ◇ ((x1 ◇ x1) ◇ x1) = x1 ◇ x1 := by
    intro x1; 
    have h0 := s30 (x1 ◇ (x1 ◇ x1)) x1
    have h1 := s31 x1
    have h2 := s23 x1
    have h3 := s32 x1
    have h4 := s28 x1
    grind only
  have s36 : ∀ x1 x2 : α, ((x1 ◇ x2) ◇ x2) ◇ (x2 ◇ x2) = x2 := by
    intro x1 x2; 
    have h0 := s21 x1 x2 x2
    have h1 := s22 x2
    grind only
  have s37 : ∀ x1 x2 : α, (x1 ◇ x1) ◇ x1 = (x2 ◇ ((x2 ◇ x1) ◇ x2)) ◇ x1 := by
    intro x1 x2; 
    have h0 := s10 x1 x2
    have h1 := s30 x1 x2
    have h2 := s25 x1
    grind only
  have s38 : ∀ x1 x2 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ (x1 ◇ ((x2 ◇ x1) ◇ x1)) = x1 := by
    intro x1 x2; 
    have h0 := s6 (x1 ◇ ((x2 ◇ x1) ◇ x1)) ((x ◇ x1) ◇ x1)
    have h1 := s20 x x1 x2
    have h2 := s19 x x1
    grind only
  have s40 : ∀ x1 : α, x1 ◇ (x1 ◇ x1) = x1 := by
    intro x1; 
    have h0 := s34 (x1 ◇ (x1 ◇ x1)) (x1 ◇ (x1 ◇ x1))
    have h1 := s28 x1
    have h2 := s32 x1
    have h3 := s35 x1
    have h4 := s36 x1 x1
    grind only
  have s41 : ∀ x1 x2 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) = x1 := by
    intro x1 x2; 
    have h0 := s8 (x1 ◇ ((x2 ◇ x1) ◇ x1)) ((x ◇ x1) ◇ x1)
    have h1 := s20 x x1 x2
    have h2 := s19 x x1
    grind only
  have s42 : ∀ x1 x2 : α, ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1) ◇ x1 = (x1 ◇ x1) ◇ x1 := by
    intro x1 x2; 
    have h0 := s37 x1 (x1 ◇ ((x2 ◇ x1) ◇ x1))
    have h1 := s38 x1 x2
    grind only
  have s43 : x ◇ y = y ◇ x := h
  have s44 : ∀ x1 x2 : α, (x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1 = (x1 ◇ x1) ◇ x1 := by
    intro x1 x2; 
    have h0 := s40 ((x1 ◇ ((x2 ◇ x1) ◇ x1)) ◇ x1)
    have h1 := s41 x1 x2
    have h2 := s42 x1 x2
    grind only
  have s45 : ∀ x1 : α, ((x1 ◇ x) ◇ x) ◇ (y ◇ ((x ◇ y) ◇ y)) = x := by
    intro x1; 
    have h0 := s3 x x1 y
    have h1 := s43
    grind only
  have s46 : ∀ x1 x2 : α, x1 ◇ ((x2 ◇ x1) ◇ x1) = x1 ◇ x1 := by
    intro x1 x2; 
    have h0 := s6 ((x2 ◇ x1) ◇ x1) x1
    have h1 := s44 x1 x2
    have h2 := s23 x1
    have h3 := s36 x2 x1
    grind only
  have s47 : (y ◇ ((x ◇ y) ◇ y)) ◇ x = (x ◇ x) ◇ x := by
    
    have h0 := s37 x y
    have h1 := s43
    grind only
  have s48 : ∀ x1 : α, ((x1 ◇ x) ◇ x) ◇ (y ◇ y) = x := by
    intro x1; 
    have h0 := s45 x1
    have h1 := s46 y x
    grind only
  have s49 : ∀ x1 x2 : α, (x1 ◇ ((x1 ◇ (x2 ◇ x2)) ◇ x1)) ◇ (x2 ◇ x2) = x2 := by
    intro x1 x2; 
    have h0 := s37 (x2 ◇ x2) x1
    have h1 := s25 x2
    have h2 := s36 x2 x2
    grind only
  have s50 : (y ◇ y) ◇ x = (x ◇ x) ◇ x := by
    
    have h0 := s47
    have h1 := s46 y x
    grind only
  have s51 : y ◇ y = x ◇ y := by
    
    have h0 := s7 x (y ◇ y) ((x ◇ x) ◇ x)
    have h1 := s48 x
    have h2 := s49 x y
    have h3 := s20 x x x
    have h4 := s43
    grind only
  have s52 : (x ◇ y) ◇ x = (x ◇ x) ◇ x := by
    
    have h0 := s50
    have h1 := s51
    grind only
  have s53 : ∀ x1 : α, ((x1 ◇ y) ◇ y) ◇ (x ◇ x) = y := by
    intro x1; 
    have h0 := s3 y x1 x
    have h1 := s52
    have h2 := s23 x
    grind only
  have s54 : ∀ x1 : α, ((x1 ◇ y) ◇ y) ◇ (x ◇ y) = y := by
    intro x1; 
    have h0 := s3 y x1 y
    have h1 := s51
    have h2 := s46 y x
    grind only
  have s55 : x ◇ y = x ◇ x := by
    
    have h0 := s7 x (x ◇ x) ((x ◇ y) ◇ y)
    have h1 := s53 x
    have h2 := s49 x x
    have h3 := s46 y x
    have h4 := s51
    have h5 := s54 x
    grind only
  have s56 : y ◇ y = x ◇ x := by
    
    have h0 := s51
    have h1 := s55
    grind only
  have h1 := s49 x; have h2 := s49 y; have h3 := s56; grind only

/-- In a model with two different elements, nothing is its own square. -/
theorem no_idempotent (law : Law α) {a b : α} (hab : a ≠ b) (x : α) : x ◇ x ≠ x := fun h =>
  hab ((no_absorb law h a).symm.trans (no_absorb law h b))

/-- So squaring moves every element round a cycle of three different elements. -/
theorem three_cycle (law : Law α) {a b : α} (hab : a ≠ b) (x : α) :
    S x ≠ x ∧ S (S x) ≠ x ∧ S (S x) ≠ S x ∧ S (S (S x)) = x := by
  have f := no_idempotent law hab
  refine ⟨f x, fun h => f x ?_, f (S x), square_cube law x⟩
  have h3 := square_cube law x
  rw [h] at h3
  exact h3

/-- A list without repeats, closed under a map whose cycles all have length 3, has length divisible by 3. -/
theorem cycles_of_three {β : Type u} [DecidableEq β] (f : β → β) (h3 : ∀ x, f (f (f x)) = x)
    (h1 : ∀ x, f x ≠ x) : ∀ (n : Nat) (L : List β), L.length = n → L.Nodup → (∀ x ∈ L, f x ∈ L) → 3 ∣ n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro L hn hd hc
    match L, hn with
    | [], hn => exact ⟨0, by simpa using hn.symm⟩
    | x :: M, hn =>
      have h2 : f (f x) ≠ x := fun h => h1 x (by have := h3 x; rw [h] at this; exact this)
      have inj : ∀ a b, f a = f b → a = b := fun a b h => by rw [← h3 a, ← h3 b, h]
      have m0 : x ∈ x :: M := List.mem_cons_self
      have m1 : f x ∈ (x :: M).erase x := (hd.mem_erase_iff).2 ⟨h1 x, hc _ m0⟩
      have d1 := hd.erase x
      have m2 : f (f x) ∈ ((x :: M).erase x).erase (f x) :=
        (d1.mem_erase_iff).2 ⟨h1 _, (hd.mem_erase_iff).2 ⟨h2, hc _ (hc _ m0)⟩⟩
      have d2 := d1.erase (f x)
      have l1 := List.length_erase_of_mem m0
      have l2 := List.length_erase_of_mem m1
      have l3 := List.length_erase_of_mem m2
      have p1 := List.length_pos_of_mem m1
      have p2 := List.length_pos_of_mem m2
      have p0 := List.length_pos_of_mem m0
      have key := ih (n - 3) (by omega) ((((x :: M).erase x).erase (f x)).erase (f (f x)))
        (by omega) (d2.erase _) (by
          intro y hy
          rw [d2.mem_erase_iff, d1.mem_erase_iff, hd.mem_erase_iff] at hy ⊢
          obtain ⟨a, b, c, d⟩ := hy
          exact ⟨fun h => b (inj _ _ h), fun h => c (inj _ _ h),
            fun h => a (by rw [← h, h3]), hc y d⟩)
      omega

/-- The size of a finite model with at least two elements is a multiple of three. -/
theorem size_dvd (n : Nat) [Magma (Fin n)] (law : Law (Fin n)) (hn : 2 ≤ n) : 3 ∣ n := by
  have hab : (⟨0, by omega⟩ : Fin n) ≠ ⟨1, by omega⟩ := by simp
  have mem : ∀ x : Fin n, x ∈ List.finRange n := fun x =>
    List.mem_iff_getElem.2 ⟨x.1, by simp, by simp⟩
  have nd : (List.finRange n).Nodup := by
    unfold List.Nodup
    rw [List.pairwise_iff_getElem]
    intro i j hi hj hij
    simp [Fin.ext_iff]
    omega
  exact cycles_of_three S (square_cube law) (fun x => (three_cycle law hab x).1) n (List.finRange n)
    (List.length_finRange) nd (fun x _ => mem _)

/-- Same block: the smallest model. -/
def B : Fin 3 → Fin 3 → Fin 3
  | 0, 0 => 1 | 0, 1 => 0 | 0, 2 => 1
  | 1, 0 => 2 | 1, 1 => 2 | 1, 2 => 1
  | 2, 0 => 2 | 2, 1 => 0 | 2, 2 => 0

/-- Different blocks: `true` means the left element's block. -/
def D : Fin 3 → Fin 3 → Bool × Fin 3
  | 0, 0 => (false, 1) | 0, 1 => (true, 1) | 0, 2 => (false, 1)
  | 1, 0 => (true, 2) | 1, 1 => (false, 0) | 1, 2 => (false, 0)
  | 2, 0 => (false, 2) | 2, 1 => (false, 2) | 2, 2 => (true, 0)

/-- Any set `ι` of blocks of three gives a magma. -/
def Blocks (ι : Type u) := ι × Fin 3

instance (ι : Type u) [DecidableEq ι] : Magma (Blocks ι) where
  op p q := if p.1 = q.1 then (p.1, B p.2 q.2)
    else (if (D p.2 q.2).1 then p.1 else q.1, (D p.2 q.2).2)

/-- It always satisfies the law, so every multiple of three is the size of a model. -/
theorem blocks_law (ι : Type u) [DecidableEq ι] : Law (Blocks ι) := by
  have e : ∀ i : Fin 3, i = 0 ∨ i = 1 ∨ i = 2 := by decide
  rintro ⟨i, a⟩ ⟨j, b⟩ ⟨k, c⟩
  by_cases h1 : i = j <;> by_cases h2 : i = k <;> by_cases h3 : j = k <;>
    rcases e a with rfl | rfl | rfl <;> rcases e b with rfl | rfl | rfl <;>
    rcases e c with rfl | rfl | rfl <;>
    simp_all [Magma.op, B, D, eq_comm]

end AlgebraOfThrees

#print axioms AlgebraOfThrees.no_absorb
#print axioms AlgebraOfThrees.no_commute
#print axioms AlgebraOfThrees.three_cycle
#print axioms AlgebraOfThrees.size_dvd
#print axioms AlgebraOfThrees.blocks_law

