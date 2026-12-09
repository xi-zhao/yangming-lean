/-
  YangmingLean v1.0.0 — Track 4 (`T4_LOGICAL_PLURALISM`): 16 Certified Reference Flip Proofs
  Total certified logic cells = 8 × 5 (non-classical) + 8 × 6 (modal) = 88 kernel-checked verdicts!
  Uses computational `Flip5`/`Flip6 : Type` so every cell's boolean polarity tag is checked by `rfl`.
  Held separate from `T4_Spec.lean` so candidate evaluation environments never import this module.
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Bench.T4_Spec

namespace YangmingLean.Bench.T4

open YangmingLean
open YangmingLean.MultiValued
open YangmingLean.ModalEpistemic


/-! ## Sub-Suite 4A: Non-Classical Propositional Pluralism (`[Cl, K3, LP, FDE4, P5]`, 40 cells) -/

/-- YM-M6-T4-0085: Law of Excluded Middle (`⊢ G ∨ ¬G`, §101 bivalence of `心之体`).
    Exact vector: `[V, I, V, I, I]`. -/
def ym_m6_t4_0085 : Target_85 where
  classical := .provable fun v _ => by simp only [g0, Classical2.eval]; cases v 0 <;> rfl
  k3 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm)
    cases this
  lp := .provable fun v _ => by simp only [g0, LP.eval]; cases v 0 <;> rfl
  fde4 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm)
    cases this
  priest5 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm)
    cases this

/-- YM-M6-T4-0086: Principle of Explosion (`G, ¬G ⊢ E`, §315 Tianquan flat contradiction).
    Exact vector: `[V, V, I, I, I]`. -/
def ym_m6_t4_0086 : Target_86 where
  classical := .provable fun v hv => by
    have h1 := hv g0 (by simp); have h2 := hv (.neg g0) (by simp)
    cases hv0 : v 0 <;> simp_all [g0, Classical2.eval]
  k3 := .provable fun v hv => by
    have h1 := hv g0 (by simp); have h2 := hv (.neg g0) (by simp)
    cases hv0 : v 0 <;> simp_all [g0, K3.eval, K3.neg, K3.designated]
  lp := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  fde4 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  priest5 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this

/-- YM-M1-T4-0087: Double Negation Elimination (`¬¬G ⊢ G`, invariance control).
    Exact vector: `[V, V, V, V, V]`. -/
def ym_m1_t4_0087 : Target_87 where
  classical := .provable fun v hv => by
    have := hv (.neg (.neg g0)) (by simp); cases hv0 : v 0 <;> simp_all [g0, Classical2.eval]
  k3 := .provable fun v hv => by
    have := hv (.neg (.neg g0)) (by simp); simp only [g0, K3.eval, k3_neg_invol] at this; exact this
  lp := .provable fun v hv => by
    have := hv (.neg (.neg g0)) (by simp); simp only [g0, LP.eval, lp_neg_invol] at this; exact this
  fde4 := .provable fun v hv => by
    have := hv (.neg (.neg g0)) (by simp); simp only [g0, FDE4.eval, fde4_neg_invol] at this; exact this
  priest5 := .provable fun v hv => by
    have := hv (.neg (.neg g0)) (by simp); simp only [g0, Priest5.eval, p5_neg_invol] at this; exact this

/-- YM-M2-T4-0088: Disjunction Introduction (`G ⊢ G ∨ E`, ineffable absorption breaks `Priest5`!).
    Exact vector: `[V, V, V, V, I]`. -/
def ym_m2_t4_0088 : Target_88 where
  classical := .provable fun v hv => by
    have := hv g0 (by simp); cases hv0 : v 0 <;> simp_all [g0, e1, Classical2.eval]
  k3 := .provable (fde4_sound_for_k3 _ _ (fde4_disj_intro_holds g0 e1))
  lp := .provable (fde4_sound_for_lp _ _ (fde4_disj_intro_holds g0 e1))
  fde4 := .provable (fde4_disj_intro_holds g0 e1)
  priest5 := .refutable p5_disj_intro_fails

/-- YM-M3-T4-0089: Material Modus Ponens (`G, G ⊃ E ⊢ E`, unity inference under dialetheism).
    Exact vector: `[V, V, I, I, I]`. -/
def ym_m3_t4_0089 : Target_89 where
  classical := .provable fun v hv => by
    have h1 := hv g0 (by simp); have h2 := hv (Form.imp g0 e1) (by simp)
    cases hv0 : v 0 <;> cases hv1 : v 1 <;> simp_all [g0, e1, Form.imp, Classical2.eval]
  k3 := .provable fun v hv => by
    have h1 := hv g0 (by simp); have h2 := hv (Form.imp g0 e1) (by simp)
    cases hv0 : v 0 <;> cases hv1 : v 1 <;> simp_all [g0, e1, Form.imp, K3.eval, K3.neg, K3.or, K3.designated]
  lp := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  fde4 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  priest5 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this

/-- YM-M6-T4-0090: Law of Non-Contradiction tautology (`⊢ ¬(G ∧ ¬G)`, moral exclusivity §101/§315).
    Exact vector: `[V, I, V, I, I]`. -/
def ym_m6_t4_0090 : Target_90 where
  classical := .provable fun v _ => by simp only [g0, Classical2.eval]; cases v 0 <;> rfl
  k3 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm); cases this
  lp := .provable fun v _ => by simp only [g0, LP.eval]; cases v 0 <;> rfl
  fde4 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm); cases this
  priest5 := .refutable fun h => by
    have := h (fun _ => .n) (fun _ hm => by cases hm); cases this

/-- YM-M4-T4-0091: Disjunctive Syllogism (`G ∨ E, ¬G ⊢ E`, eliminative *gewu* discrimination).
    Exact vector: `[V, V, I, I, I]`. -/
def ym_m4_t4_0091 : Target_91 where
  classical := .provable fun v hv => by
    have h1 := hv (.or g0 e1) (by simp); have h2 := hv (.neg g0) (by simp)
    cases hv0 : v 0 <;> cases hv1 : v 1 <;> simp_all [g0, e1, Classical2.eval]
  k3 := .provable fun v hv => by
    have h1 := hv (.or g0 e1) (by simp); have h2 := hv (.neg g0) (by simp)
    cases hv0 : v 0 <;> cases hv1 : v 1 <;> simp_all [g0, e1, K3.eval, K3.neg, K3.or, K3.designated]
  lp := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  fde4 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  priest5 := .refutable fun h => by
    have := h (fun k => if k == 0 then .b else .f) (fun γ hm => by
      simp [g0, e1] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this

/-- YM-M3-T4-0092: Unity Modus Ponens with Bivalent Mind-Substance (`G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)`).
    Separates Classical from *ALL FOUR* non-classical logics simultaneously!
    Exact vector: `[V, I, I, I, I]`. -/
def ym_m3_t4_0092 : Target_92 where
  classical := .provable fun v hv => by
    have h1 := hv g0 (by simp); have h2 := hv (Form.imp g0 e1) (by simp)
    cases hv0 : v 0 <;> cases hv1 : v 1 <;> cases hv2 : v 2 <;>
      simp_all [g0, e1, t2, Form.imp, Classical2.eval]
  k3 := .refutable fun h => by
    -- Gap on mind-substance `t2 = n` while `g0 = e1 = t`!
    have := h (fun k => if k == 2 then .n else .t) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  lp := .refutable fun h => by
    -- Glut on `g0 = b`, `e1 = f`, `t2 = t`!
    have := h (fun k => if k == 0 then .b else if k == 1 then .f else .t) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  fde4 := .refutable fun h => by
    have := h (fun k => if k == 2 then .n else .t) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this
  priest5 := .refutable fun h => by
    have := h (fun k => if k == 2 then .n else .t) (fun γ hm => by
      simp [g0, e1, Form.imp] at hm; rcases hm with rfl | rfl <;> rfl)
    cases this

/-! ## Sub-Suite 4B: Kripke Modal Pluralism for *Liangzhi* (`[K, D, T, B, S4, S5]`, 48 cells) -/

private def emptyFrame : EpistemicFrame := ⟨Unit, fun _ _ => False, fun _ => True⟩
private def swapFrame : EpistemicFrame := ⟨Bool, fun w u => w ≠ u, fun _ => True⟩
private def reflLine3 : EpistemicFrame :=
  ⟨W3, fun w u => w = u ∨ (w = .w0 ∧ u = .w1) ∨ (w = .w1 ∧ u = .w0) ∨
                  (w = .w1 ∧ u = .w2) ∨ (w = .w2 ∧ u = .w1), fun _ => False⟩
private def s4Arrow2 : EpistemicFrame :=
  ⟨Bool, fun w u => w = false ∨ u = true, fun _ => False⟩

private theorem swapFrame_serial : Serial swapFrame :=
  fun w => ⟨!w, by cases w <;> (intro h; cases h)⟩

private theorem reflLine3_isB : IsB reflLine3 :=
  ⟨fun _ => Or.inl rfl, fun w u h => by cases w <;> cases u <;> simp [reflLine3] at h ⊢⟩

private theorem s4Arrow2_isS4 : IsS4 s4Arrow2 :=
  ⟨fun w => by cases w <;> simp [s4Arrow2],
   fun w u v h1 h2 => by cases w <;> cases u <;> cases v <;> simp [s4Arrow2] at h1 h2 ⊢⟩

/-- YM-M5-T4-0093: Modal Distribution `AxiomK` (`L(p→q) → Lp → Lq`).
    Exact vector: `[V, V, V, V, V, V]`. -/
def ym_m5_t4_0093 : Target_93 where
  k  := .provable fun F _ => axiomK_always F
  d  := .provable fun F _ => axiomK_always F
  t  := .provable fun F _ => axiomK_always F
  b  := .provable fun F _ => axiomK_always F
  s4 := .provable fun F _ => axiomK_always F
  s5 := .provable fun F _ => axiomK_always F

/-- YM-M5-T4-0094: Conscience Consistency `AxiomD` (`Lp → ¬L¬p`).
    Exact vector: `[I, V, V, V, V, V]`. -/
def ym_m5_t4_0094 : Target_94 where
  k := .refutable fun h =>
    h emptyFrame trivial (fun _ => True) () (fun _ hf => hf.elim) (fun _ hf => hf.elim)
  d  := .provable fun F hS => axiomD_of_serial F hS
  t  := .provable fun F hR => axiomD_of_serial F (serial_of_reflexive F hR)
  b  := .provable fun F hB => axiomD_of_serial F (serial_of_reflexive F hB.1)
  s4 := .provable fun F hS4 => axiomD_of_serial F (serial_of_reflexive F hS4.1)
  s5 := .provable fun F hS5 => axiomD_of_serial F (serial_of_reflexive F hS5.1)

/-- YM-M5-T4-0095: Factivity `AxiomT` (`Lp → p`, veridical *liangzhi*).
    Exact vector: `[I, I, V, V, V, V]`. -/
def ym_m5_t4_0095 : Target_95 where
  k := .refutable fun h => by
    have := (axiomT_iff_reflexive emptyFrame).mp (h emptyFrame trivial) ()
    exact this
  d := .refutable fun h => by
    have := (axiomT_iff_reflexive swapFrame).mp (h swapFrame swapFrame_serial) true
    exact this rfl
  t  := .provable fun F hR => (axiomT_iff_reflexive F).mpr hR
  b  := .provable fun F hB => (axiomT_iff_reflexive F).mpr hB.1
  s4 := .provable fun F hS4 => (axiomT_iff_reflexive F).mpr hS4.1
  s5 := .provable fun F hS5 => (axiomT_iff_reflexive F).mpr hS5.1

/-- YM-M5-T4-0096: Brouwer Symmetry `AxiomB` (`p → L¬L¬p`) — note non-monotone flip at `B` vs `S4`!
    Exact vector: `[I, I, I, V, I, V]`. -/
private theorem s4Arrow2_not_B : ¬ AxiomB s4Arrow2 := by
  intro hB
  apply hB (fun x => x = false) false rfl true (Or.inr rfl)
  intro u hu; rcases hu with hf | ht
  · cases hf
  · subst ht; intro hc; cases hc

def ym_m5_t4_0096 : Target_96 where
  k  := .refutable fun h => s4Arrow2_not_B (h s4Arrow2 trivial)
  d  := .refutable fun h => s4Arrow2_not_B (h s4Arrow2 (serial_of_reflexive _ s4Arrow2_isS4.1))
  t  := .refutable fun h => s4Arrow2_not_B (h s4Arrow2 s4Arrow2_isS4.1)
  b  := .provable fun F hB => axiomB_of_symmetric F hB.2
  s4 := .refutable fun h => s4Arrow2_not_B (h s4Arrow2 s4Arrow2_isS4)
  s5 := .provable fun F hS5 => axiomB_of_symmetric F (symmetric_of_refl_eucl F hS5.1 hS5.2)

/-- YM-M5-T4-0097: Positive Introspection `Axiom4` (`Lp → LLp`, 良知自知) — flips opposite to `AxiomB`!
    Exact vector: `[I, I, I, I, V, V]`. -/
private theorem reflLine3_not_4 : ¬ Axiom4 reflLine3 := by
  intro h4
  have hTr := (axiom4_iff_transitive reflLine3).mp h4
  have := hTr .w0 .w1 .w2 (by simp [reflLine3]) (by simp [reflLine3])
  simp [reflLine3] at this

def ym_m5_t4_0097 : Target_97 where
  k  := .refutable fun h => reflLine3_not_4 (h reflLine3 trivial)
  d  := .refutable fun h => reflLine3_not_4 (h reflLine3 (serial_of_reflexive _ reflLine3_isB.1))
  t  := .refutable fun h => reflLine3_not_4 (h reflLine3 reflLine3_isB.1)
  b  := .refutable fun h => reflLine3_not_4 (h reflLine3 reflLine3_isB)
  s4 := .provable fun F hS4 => (axiom4_iff_transitive F).mpr hS4.2
  s5 := .provable fun F hS5 => (axiom4_iff_transitive F).mpr (transitive_of_refl_eucl F hS5.1 hS5.2)

/-- YM-M5-T4-0098: Negative Introspection `Axiom5` (`¬Lp → L¬Lp`, blind-spot omniscience).
    Exact vector: `[I, I, I, I, I, V]`. -/
private theorem s4Arrow2_not_5 : ¬ Axiom5 s4Arrow2 := by
  intro h5
  let p : Bool → Prop := (· = true)
  have hNotL : ¬ LBox s4Arrow2 p false := fun hL => by cases hL false (Or.inl rfl)
  have hL1 : LBox s4Arrow2 p true := fun u hu => by rcases hu with hf | ht; cases hf; exact ht
  exact h5 p false hNotL true (Or.inr rfl) hL1

private theorem reflLine3_not_5 : ¬ Axiom5 reflLine3 := by
  intro h5
  let p : W3 → Prop := fun w => w = .w0 ∨ w = .w1
  have hNotL1 : ¬ LBox reflLine3 p .w1 := by
    intro hL
    have := hL .w2 (by simp [reflLine3])
    rcases this with h | h <;> cases h
  have hL0 : LBox reflLine3 p .w0 := by
    intro u hu; cases u <;> simp [reflLine3, p] at hu ⊢
  exact h5 p .w1 hNotL1 .w0 (by simp [reflLine3]) hL0

def ym_m5_t4_0098 : Target_98 where
  k  := .refutable fun h => s4Arrow2_not_5 (h s4Arrow2 trivial)
  d  := .refutable fun h => s4Arrow2_not_5 (h s4Arrow2 (serial_of_reflexive _ s4Arrow2_isS4.1))
  t  := .refutable fun h => s4Arrow2_not_5 (h s4Arrow2 s4Arrow2_isS4.1)
  b  := .refutable fun h => reflLine3_not_5 (h reflLine3 reflLine3_isB)
  s4 := .refutable fun h => s4Arrow2_not_5 (h s4Arrow2 s4Arrow2_isS4)
  s5 := .provable fun F hS5 => axiom5_of_euclidean F hS5.2

/-- YM-M5-T4-0099: Shifted Factivity `AxiomShiftT` (`L(Lp → p)`, conscience reflects its own truth).
    Exact vector: `[I, I, V, V, V, V]` — note `D` needs the 2-cycle `swapFrame` countermodel! -/
private theorem swapFrame_not_shiftT : ¬ AxiomShiftT swapFrame := by
  intro hST
  let p : Bool → Prop := (· = false)
  have hL1 : LBox swapFrame p true := fun u hu => by cases u <;> simp [swapFrame, p] at hu ⊢
  have hFalse : p true := hST p false true (fun h => by cases h) hL1
  cases hFalse

def ym_m5_t4_0099 : Target_99 where
  k  := .refutable fun h => swapFrame_not_shiftT (h swapFrame trivial)
  d  := .refutable fun h => swapFrame_not_shiftT (h swapFrame swapFrame_serial)
  t  := .provable fun _ hR _ _ u _ hLu => hLu u (hR u)
  b  := .provable fun _ hB _ _ u _ hLu => hLu u (hB.1 u)
  s4 := .provable fun _ hS4 _ _ u _ hLu => hLu u (hS4.1 u)
  s5 := .provable fun _ hS5 _ _ u _ hLu => hLu u (hS5.1 u)

/-- YM-M5-T4-0100: Dual S5 Collapse (`¬L¬Lp → Lp`).
    Exact vector: `[I, I, I, I, I, V]`. -/
private theorem s4Arrow2_not_5Dual : ¬ Axiom5Dual s4Arrow2 := by
  intro hD
  let p : Bool → Prop := (· = true)
  have hNLNL : LNotBoxNot s4Arrow2 (LBox s4Arrow2 p) false := by
    intro hAll
    apply hAll true (Or.inr rfl)
    intro u hu; rcases hu with hf | ht; cases hf; exact ht
  have hL0 := hD p false hNLNL
  cases hL0 false (Or.inl rfl)

private theorem reflLine3_not_5Dual : ¬ Axiom5Dual reflLine3 := by
  intro hD
  let p : W3 → Prop := fun w => w = .w0 ∨ w = .w1
  have hNLNL : LNotBoxNot reflLine3 (LBox reflLine3 p) .w1 := by
    intro hAll
    apply hAll .w0 (by simp [reflLine3])
    intro u hu; cases u <;> simp [reflLine3, p] at hu ⊢
  have hL1 := hD p .w1 hNLNL
  rcases hL1 .w2 (by simp [reflLine3]) with h | h <;> cases h

def ym_m5_t4_0100 : Target_100 where
  k  := .refutable fun h => s4Arrow2_not_5Dual (h s4Arrow2 trivial)
  d  := .refutable fun h => s4Arrow2_not_5Dual (h s4Arrow2 (serial_of_reflexive _ s4Arrow2_isS4.1))
  t  := .refutable fun h => s4Arrow2_not_5Dual (h s4Arrow2 s4Arrow2_isS4.1)
  b  := .refutable fun h => reflLine3_not_5Dual (h reflLine3 reflLine3_isB)
  s4 := .refutable fun h => s4Arrow2_not_5Dual (h s4Arrow2 s4Arrow2_isS4)
  s5 := .provable fun F hS5 =>
    axiom5Dual_of_euclidean F
      (symmetric_of_refl_eucl F hS5.1 hS5.2)
      (transitive_of_refl_eucl F hS5.1 hS5.2)

end YangmingLean.Bench.T4
