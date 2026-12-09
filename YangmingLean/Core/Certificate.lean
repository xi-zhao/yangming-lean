/-
  YangmingLean v1.0.0 — Core Verification Certificates (Tracks T1–T4)
  Zero Mathlib dependencies; compatible with `leanprover/lean4:v4.36.0`.

  CRITICAL SOUNDNESS DESIGN:
    `Verdict`, `Flip5`, and `Flip6` live in `Type` (NOT `Prop`!). If `Verdict` lived in
    `Prop`, then `(Classical.em P).elim .provable .refutable` would trivially inhabit
    `Verdict P` for *every* proposition `P` under Lean's standard `Classical.choice` axiom.
    Placing `Verdict` in `Type` makes `Or.elim` (`Classical.em`) ill-typed, and requiring
    definitional polarity reduction (`v.isProvable = true := rfl` / `false := rfl`) in the
    private grader blocks `Classical.propDecidable` (`if h : P then ... else ...`) while
    still permitting classical proof steps *inside* the erased proof payload `h : P`.
  SPDX-License-Identifier: Apache-2.0
-/

namespace YangmingLean

/-- Track 1 (`T1_DUAL_VERDICT`): Computationally tagged dual-polarity verdict in `Type`.
    Solvers must explicitly commit to `.provable h` (with proof `h : P`) or
    `.refutable h` (with refutation `h : ¬ P`); `Classical.em` cannot eliminate into `Type`. -/
inductive Verdict (P : Prop) : Type where
  | provable (h : P) : Verdict P
  | refutable (h : ¬ P) : Verdict P

/-- Extract the explicit boolean polarity tag from a `Verdict`.
    Under a private grader assertion `v.isProvable = b := rfl`, noncomputable
    `Classical.propDecidable` terms fail to reduce and are rejected by the kernel. -/
def Verdict.isProvable {P : Prop} : Verdict P → Bool
  | .provable _  => true
  | .refutable _ => false

/-- Extract the kernel proof of `P` once the polarity tag is definitionally `true`. -/
theorem Verdict.getProof {P : Prop} (v : Verdict P) (h : v.isProvable = true) : P := by
  cases v with
  | provable hp => exact hp
  | refutable _ => cases h

/-- Extract the kernel refutation of `P` once the polarity tag is definitionally `false`. -/
theorem Verdict.getRefutation {P : Prop} (v : Verdict P) (h : v.isProvable = false) : ¬ P := by
  cases v with
  | provable _ => cases h
  | refutable hn => exact hn

/-- Track 2 (`T2_MIN_BRIDGE`): Four-gate certificate for non-trivial hidden-premise discovery.
    Blocks vacuous bridges (`H := fun _ => False` via `nontrivial`) and, paired with each
    task's kernel-checked `noncirc : ∃ m, premises m ∧ target m ∧ ¬ secondary m` proof,
    strictly rules out the circular bridge `H := target`. -/
structure BridgeCert {M : Type u}
    (premises : M → Prop)
    (target : M → Prop)
    (nontrivialModel : M → Prop)
    (secondary : M → Prop)
    (overgen : M → Prop)
    (bridge : M → Prop) : Prop where
  sufficient : ∀ m, premises m → bridge m → target m
  nontrivial : ∃ m, premises m ∧ bridge m ∧ nontrivialModel m
  entailsSecondary : ∀ m, premises m → bridge m → secondary m
  rejectsOvergen : ∃ m, premises m ∧ bridge m ∧ ¬ overgen m

/-- Track 3 (`T3_COMPETING_READING`): Six-clause competing-reading separation certificate.
    Models two rival scholarly readings `readA` and `readB` over one shared neutral signature:
    both must be independently non-trivially consistent, strictly diverge on a disputed thesis
    `disputed`, and agree on a consensus core thesis `consensus`. -/
structure ReadingSplitCert {M : Type u}
    (nontrivialModel : M → Prop)
    (disputed : M → Prop)
    (consensus : M → Prop)
    (readA readB : M → Prop) : Prop where
  consistentA : ∃ m, readA m ∧ nontrivialModel m
  consistentB : ∃ m, readB m ∧ nontrivialModel m
  readA_entails_disputed : ∀ m, readA m → disputed m
  readB_refutes_disputed : ∃ m, readB m ∧ ¬ disputed m
  agreeA : ∀ m, readA m → consensus m
  agreeB : ∀ m, readB m → consensus m

/-- Track 4A (`T4_LOGICAL_PLURALISM`): Computationally tagged 5-logic validity flip vector
    in `Type` over `[Classical, K3, LP, FDE4, Priest5]`. -/
structure Flip5 (P_cl P_k3 P_lp P_fde P_pr5 : Prop) : Type where
  classical : Verdict P_cl
  k3 : Verdict P_k3
  lp : Verdict P_lp
  fde4 : Verdict P_fde
  priest5 : Verdict P_pr5

/-- Explicit 5-boolean polarity vector `[Cl2, K3, LP, FDE4, Priest5]` checked by `rfl`. -/
def Flip5.tagVec {P_cl P_k3 P_lp P_fde P_pr5 : Prop}
    (f : Flip5 P_cl P_k3 P_lp P_fde P_pr5) : List Bool :=
  [f.classical.isProvable, f.k3.isProvable, f.lp.isProvable, f.fde4.isProvable, f.priest5.isProvable]

/-- Track 4B (`T4_LOGICAL_PLURALISM`): Computationally tagged 6-logic modal validity flip vector
    in `Type` over Kripke frame classes `[K, D, T, B, S4, S5]`. -/
structure Flip6 (P_K P_D P_T P_B P_S4 P_S5 : Prop) : Type where
  k  : Verdict P_K
  d  : Verdict P_D
  t  : Verdict P_T
  b  : Verdict P_B
  s4 : Verdict P_S4
  s5 : Verdict P_S5

/-- Explicit 6-boolean polarity vector `[K, D, T, B, S4, S5]` checked by `rfl`. -/
def Flip6.tagVec {P_K P_D P_T P_B P_S4 P_S5 : Prop}
    (f : Flip6 P_K P_D P_T P_B P_S4 P_S5) : List Bool :=
  [f.k.isProvable, f.d.isProvable, f.t.isProvable, f.b.isProvable, f.s4.isProvable, f.s5.isProvable]

end YangmingLean
