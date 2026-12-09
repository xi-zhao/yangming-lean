/-
  YangmingLean v1.0.0 — Multi-Valued & Non-Classical Semantic Engine
  Supports 5 propositional object logics:
    1. Classical (2-valued bivalent: `{false, true}`)
    2. K3 (Strong Kleene 3-valued paracomplete: `{t, f, n}` — truth-value gaps, e.g. 无善无恶)
    3. LP (Priest's Logic of Paradox 3-valued paraconsistent: `{t, f, b}` — truth-value gluts)
    4. FDE4 (Belnap–Dunn 4-valued: `{t, f, b, n}` — both gaps and gluts)
    5. Priest5 (FDE_e 5-valued: `{t, f, b, n, e}` — absorbing undesignated "ineffable" value `e`)
  Primary motivation: *Chuanxilu* §101 ("无善无恶者理之静"), §315 (Tianquan Four Sentences &
    Buddhist/Chan comparison), and Priest (2010) *The Logic of the Catuṣkoṭi*.
  SPDX-License-Identifier: Apache-2.0
-/

namespace YangmingLean.MultiValued

/-- Propositional object-language syntax with material conditional defined as `¬a ∨ b`. -/
inductive Form where
  | atom (n : Nat) : Form
  | neg (a : Form) : Form
  | and (a b : Form) : Form
  | or (a b : Form) : Form
  deriving DecidableEq, Repr

/-- Material conditional sugar `a ⊃ b := ¬a ∨ b`. -/
def Form.imp (a b : Form) : Form := .or (.neg a) b

/-! ### 1. Classical 2-valued evaluation -/
namespace Classical2

def eval (v : Nat → Bool) : Form → Bool
  | .atom k => v k
  | .neg x => !(eval v x)
  | .and x y => eval v x && eval v y
  | .or x y => eval v x || eval v y

def entails (Γ : List Form) (φ : Form) : Prop :=
  ∀ v : Nat → Bool, (∀ γ ∈ Γ, eval v γ = true) → eval v φ = true

def valid (φ : Form) : Prop := entails [] φ

end Classical2

/-- 2. Strong Kleene `K3` (paracomplete: truth-value gap `n` models unvalenced `无善无恶`). -/
inductive K3Val where | t | f | n deriving DecidableEq, Repr

namespace K3

def designated : K3Val → Bool
  | .t => true
  | .f | .n => false

def neg : K3Val → K3Val
  | .t => .f
  | .f => .t
  | .n => .n

def and : K3Val → K3Val → K3Val
  | .f, _ | _, .f => .f
  | .t, x | x, .t => x
  | .n, .n => .n

def or : K3Val → K3Val → K3Val
  | .t, _ | _, .t => .t
  | .f, x | x, .f => x
  | .n, .n => .n

def eval (v : Nat → K3Val) : Form → K3Val
  | .atom k => v k
  | .neg x => neg (eval v x)
  | .and x y => and (eval v x) (eval v y)
  | .or x y => or (eval v x) (eval v y)

def entails (Γ : List Form) (φ : Form) : Prop :=
  ∀ v : Nat → K3Val, (∀ γ ∈ Γ, designated (eval v γ) = true) → designated (eval v φ) = true

def valid (φ : Form) : Prop := entails [] φ

end K3

/-- 3. Priest's Logic of Paradox `LP` (paraconsistent: dialetheic glut `b` designated). -/
inductive LPVal where | t | f | b deriving DecidableEq, Repr

namespace LP

def designated : LPVal → Bool
  | .t | .b => true
  | .f => false

def neg : LPVal → LPVal
  | .t => .f
  | .f => .t
  | .b => .b

def and : LPVal → LPVal → LPVal
  | .f, _ | _, .f => .f
  | .t, x | x, .t => x
  | .b, .b => .b

def or : LPVal → LPVal → LPVal
  | .t, _ | _, .t => .t
  | .f, x | x, .f => x
  | .b, .b => .b

def eval (v : Nat → LPVal) : Form → LPVal
  | .atom k => v k
  | .neg x => neg (eval v x)
  | .and x y => and (eval v x) (eval v y)
  | .or x y => or (eval v x) (eval v y)

def entails (Γ : List Form) (φ : Form) : Prop :=
  ∀ v : Nat → LPVal, (∀ γ ∈ Γ, designated (eval v γ) = true) → designated (eval v φ) = true

def valid (φ : Form) : Prop := entails [] φ

end LP

/-- 4. Belnap–Dunn four-valued First-Degree Entailment `FDE4` (`t, f, b, n`). -/
inductive FDE4Val where | t | f | b | n deriving DecidableEq, Repr

namespace FDE4

def designated : FDE4Val → Bool
  | .t | .b => true
  | .f | .n => false

def neg : FDE4Val → FDE4Val
  | .t => .f
  | .f => .t
  | .b => .b
  | .n => .n

def and : FDE4Val → FDE4Val → FDE4Val
  | .f, _ | _, .f => .f
  | .t, x | x, .t => x
  | .b, .b => .b
  | .n, .n => .n
  | .b, .n | .n, .b => .f

def or : FDE4Val → FDE4Val → FDE4Val
  | .t, _ | _, .t => .t
  | .f, x | x, .f => x
  | .b, .b => .b
  | .n, .n => .n
  | .b, .n | .n, .b => .t

def eval (v : Nat → FDE4Val) : Form → FDE4Val
  | .atom k => v k
  | .neg x => neg (eval v x)
  | .and x y => and (eval v x) (eval v y)
  | .or x y => or (eval v x) (eval v y)

def entails (Γ : List Form) (φ : Form) : Prop :=
  ∀ v : Nat → FDE4Val, (∀ γ ∈ Γ, designated (eval v γ) = true) → designated (eval v φ) = true

def valid (φ : Form) : Prop := entails [] φ

end FDE4

/-- 5. Priest's five-valued `Priest5` (`FDE_e`, Priest 2010): infectious undesignated `e`
    representing ineffability ("不可说 / 离言绝相"). -/
inductive P5Val where | t | f | b | n | e deriving DecidableEq, Repr

namespace Priest5

def designated : P5Val → Bool
  | .t | .b => true
  | .f | .n | .e => false

def neg : P5Val → P5Val
  | .t => .f
  | .f => .t
  | .b => .b
  | .n => .n
  | .e => .e

def and : P5Val → P5Val → P5Val
  | .e, _ | _, .e => .e
  | .f, _ | _, .f => .f
  | .t, x | x, .t => x
  | .b, .b => .b
  | .n, .n => .n
  | .b, .n | .n, .b => .f

def or : P5Val → P5Val → P5Val
  | .e, _ | _, .e => .e
  | .t, _ | _, .t => .t
  | .f, x | x, .f => x
  | .b, .b => .b
  | .n, .n => .n
  | .b, .n | .n, .b => .t

def eval (v : Nat → P5Val) : Form → P5Val
  | .atom k => v k
  | .neg x => neg (eval v x)
  | .and x y => and (eval v x) (eval v y)
  | .or x y => or (eval v x) (eval v y)

def entails (Γ : List Form) (φ : Form) : Prop :=
  ∀ v : Nat → P5Val, (∀ γ ∈ Γ, designated (eval v γ) = true) → designated (eval v φ) = true

def valid (φ : Form) : Prop := entails [] φ

end Priest5

/-! ### Reusable Fundamental Algebraic Properties of the 5 Logics -/

theorem k3_neg_invol (x : K3Val) : K3.neg (K3.neg x) = x := by cases x <;> rfl
theorem lp_neg_invol (x : LPVal) : LP.neg (LP.neg x) = x := by cases x <;> rfl
theorem fde4_neg_invol (x : FDE4Val) : FDE4.neg (FDE4.neg x) = x := by cases x <;> rfl
theorem p5_neg_invol (x : P5Val) : Priest5.neg (Priest5.neg x) = x := by cases x <;> rfl

theorem k3_desig_and (x y : K3Val) :
    K3.designated (K3.and x y) = (K3.designated x && K3.designated y) := by
  cases x <;> cases y <;> rfl

theorem lp_desig_and (x y : LPVal) :
    LP.designated (LP.and x y) = (LP.designated x && LP.designated y) := by
  cases x <;> cases y <;> rfl

theorem fde4_desig_and (x y : FDE4Val) :
    FDE4.designated (FDE4.and x y) = (FDE4.designated x && FDE4.designated y) := by
  cases x <;> cases y <;> rfl

theorem p5_desig_and (x y : P5Val) :
    Priest5.designated (Priest5.and x y) = (Priest5.designated x && Priest5.designated y) := by
  cases x <;> cases y <;> rfl

/-- Key structural theorem: `Priest5` breaks Disjunction Introduction (`p ⊢ p ∨ q`) because
    an ineffable disjunct `q = e` infects `t ∨ e = e` (unlike `Classical`, `K3`, `LP`, `FDE4`!). -/
theorem p5_disj_intro_fails :
    ¬ Priest5.entails [.atom 0] (.or (.atom 0) (.atom 1)) := by
  intro h
  have := h (fun k => if k == 0 then .t else .e) (by
    intro γ hγ; simp at hγ; subst hγ; rfl)
  simp [Priest5.eval, Priest5.or, Priest5.designated] at this

theorem fde4_disj_intro_holds (p q : Form) :
    FDE4.entails [p] (.or p q) := by
  intro v hv
  have hp : FDE4.designated (FDE4.eval v p) = true := hv p (by simp)
  simp only [FDE4.eval]
  cases hvp : FDE4.eval v p <;> cases hvq : FDE4.eval v q <;> simp_all [FDE4.or, FDE4.designated]

/-- Embedding theorem: `FDE4` entails `φ` implies both `K3` and `LP` entail `φ` (for `K3`
    via `t ↦ t, f ↦ f, n ↦ n`, and for `LP` via `t ↦ t, f ↦ f, b ↦ b`). -/
def k3ToFde : K3Val → FDE4Val | .t => .t | .f => .f | .n => .n
def lpToFde : LPVal → FDE4Val | .t => .t | .f => .f | .b => .b

theorem eval_k3ToFde (v : Nat → K3Val) (φ : Form) :
    FDE4.eval (fun k => k3ToFde (v k)) φ = k3ToFde (K3.eval v φ) := by
  induction φ with
  | atom k => rfl
  | neg a ih => simp only [FDE4.eval, K3.eval, ih]; cases K3.eval v a <;> rfl
  | and a b iha ihb =>
    simp only [FDE4.eval, K3.eval, iha, ihb]
    cases K3.eval v a <;> cases K3.eval v b <;> rfl
  | or a b iha ihb =>
    simp only [FDE4.eval, K3.eval, iha, ihb]
    cases K3.eval v a <;> cases K3.eval v b <;> rfl

theorem eval_lpToFde (v : Nat → LPVal) (φ : Form) :
    FDE4.eval (fun k => lpToFde (v k)) φ = lpToFde (LP.eval v φ) := by
  induction φ with
  | atom k => rfl
  | neg a ih => simp only [FDE4.eval, LP.eval, ih]; cases LP.eval v a <;> rfl
  | and a b iha ihb =>
    simp only [FDE4.eval, LP.eval, iha, ihb]
    cases LP.eval v a <;> cases LP.eval v b <;> rfl
  | or a b iha ihb =>
    simp only [FDE4.eval, LP.eval, iha, ihb]
    cases LP.eval v a <;> cases LP.eval v b <;> rfl

theorem fde4_sound_for_k3 (Γ : List Form) (φ : Form) (h : FDE4.entails Γ φ) :
    K3.entails Γ φ := by
  intro v hv
  have hres := h (fun k => k3ToFde (v k)) (by
    intro γ hγ
    rw [eval_k3ToFde]
    have := hv γ hγ
    cases hval : K3.eval v γ <;> simp_all [k3ToFde, K3.designated, FDE4.designated])
  rw [eval_k3ToFde] at hres
  cases hval : K3.eval v φ <;> simp_all [k3ToFde, K3.designated, FDE4.designated]

theorem fde4_sound_for_lp (Γ : List Form) (φ : Form) (h : FDE4.entails Γ φ) :
    LP.entails Γ φ := by
  intro v hv
  have hres := h (fun k => lpToFde (v k)) (by
    intro γ hγ
    rw [eval_lpToFde]
    have := hv γ hγ
    cases hval : LP.eval v γ <;> simp_all [lpToFde, LP.designated, FDE4.designated])
  rw [eval_lpToFde] at hres
  cases hval : LP.eval v φ <;> simp_all [lpToFde, LP.designated, FDE4.designated]

end YangmingLean.MultiValued
