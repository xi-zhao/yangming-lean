/-
  YangmingLean v1.0.0 — Modal-Epistemic Extension (M5 致良知), §227 Sage Omniscience,
  M3 Three-Way Knowledge Split (Huang 2017; Lederman 2022), and M2 Valley Flower (§275).
  Primary witnesses:
    - *Chuanxilu* (《传习录》) §5 (知行合一), §99 (精金喻), §133 (答顾东桥书),
      §226 (一念发动处即行), §227 (圣人无所不知只是知个天理), §275 (岩中花树), §315 (天泉证道).
  Secondary literature:
    - Harvey Lederman (2022), "The Introspective Model of Genuine Knowledge in Wang Yangming",
      *The Philosophical Review* 131(2), doi:10.1215/00318108-9554691.
    - Yong Huang (2017), "Knowing-that, Knowing-how, or Knowing-to? Wang Yangming's Conception
      of Moral Knowledge (Liangzhi)", *Journal of Philosophical Research* 42, pp. 65–94,
      doi:10.5840/jpr2017927112.
  SPDX-License-Identifier: Apache-2.0
-/

namespace YangmingLean.ModalEpistemic

/-! ## Part 1 (M5 致良知): Complete K/D/T/B/S4/S5 Kripke Correspondence Under `SiYu` Obscuration -/

structure EpistemicFrame where
  World : Type
  acc : World → World → Prop     -- agent's epistemic/introspective accessibility relation
  obscured : World → Prop        -- presence of selfish desire (`私欲遮蔽`) at world `w`

/-- *Liangzhi* necessity operator (`□_L p`): `p` holds at all accessible worlds. -/
def LBox (F : EpistemicFrame) (p : F.World → Prop) (w : F.World) : Prop :=
  ∀ u, F.acc w u → p u

/-- Dual epistemic possibility operator (`◇_L p := ∃ u, acc w u ∧ p u`). -/
def LDia (F : EpistemicFrame) (p : F.World → Prop) (w : F.World) : Prop :=
  ∃ u, F.acc w u ∧ p u

/-- Classical dual (`¬ □_L ¬ p`) avoids needing `Classical.choice` in forward proofs. -/
def LNotBoxNot (F : EpistemicFrame) (p : F.World → Prop) (w : F.World) : Prop :=
  ¬ LBox F (fun u => ¬ p u) w

/-! ### Relational Frame Properties -/

def Serial (F : EpistemicFrame) : Prop := ∀ w, ∃ u, F.acc w u
def Reflexive (F : EpistemicFrame) : Prop := ∀ w, F.acc w w
def Symmetric (F : EpistemicFrame) : Prop := ∀ w u, F.acc w u → F.acc u w
def Transitive (F : EpistemicFrame) : Prop := ∀ w u v, F.acc w u → F.acc u v → F.acc w v
def Euclidean (F : EpistemicFrame) : Prop := ∀ w u v, F.acc w u → F.acc w v → F.acc u v

def IsK  (_ : EpistemicFrame) : Prop := True
def IsD  (F : EpistemicFrame) : Prop := Serial F
def IsT  (F : EpistemicFrame) : Prop := Reflexive F
def IsB  (F : EpistemicFrame) : Prop := Reflexive F ∧ Symmetric F
def IsS4 (F : EpistemicFrame) : Prop := Reflexive F ∧ Transitive F
def IsS5 (F : EpistemicFrame) : Prop := Reflexive F ∧ Euclidean F

/-- Effective *liangzhi* under potential `siYu` obscuration: access is veridical when
    unobscured (`¬ F.obscured w → F.acc w w`). -/
def ConditionallyReflexive (F : EpistemicFrame) : Prop :=
  ∀ w, ¬ F.obscured w → F.acc w w

/-! ### Modal Axiom Schemas -/

def AxiomK (F : EpistemicFrame) : Prop :=
  ∀ p q w, LBox F (fun u => p u → q u) w → LBox F p w → LBox F q w

/-- Axiom D (Consistency of moral conscience): `L p → ¬ L (¬ p)`. -/
def AxiomD (F : EpistemicFrame) : Prop :=
  ∀ p w, LBox F p w → ¬ LBox F (fun u => ¬ p u) w

/-- Axiom T (Factivity / Truthfulness): `L p → p`. -/
def AxiomT (F : EpistemicFrame) : Prop :=
  ∀ p w, LBox F p w → p w

/-- Axiom B (Brouwer schema, constructive form): `p → L (¬ L (¬ p))`. -/
def AxiomB (F : EpistemicFrame) : Prop :=
  ∀ p w, p w → LBox F (LNotBoxNot F p) w

/-- Axiom 4 (Positive Introspection / KK, "良知自知"): `L p → L (L p)`. -/
def Axiom4 (F : EpistemicFrame) : Prop :=
  ∀ p w, LBox F p w → LBox F (LBox F p) w

/-- Axiom 5 (Negative Introspection): `¬ L p → L (¬ L p)`. -/
def Axiom5 (F : EpistemicFrame) : Prop :=
  ∀ p w, ¬ LBox F p w → LBox F (fun u => ¬ LBox F p u) w

/-- Secondary reflexivity / shifted factivity (`L (L p → p)`). -/
def AxiomShiftT (F : EpistemicFrame) : Prop :=
  ∀ p w, LBox F (fun u => LBox F p u → p u) w

/-- S5 characteristic collapse schema (`¬ L (¬ L p) → L p`). -/
def Axiom5Dual (F : EpistemicFrame) : Prop :=
  ∀ p w, LNotBoxNot F (LBox F p) w → LBox F p w

/-! ### Exact Sahlqvist / Kripke Frame Correspondences
    Constructive (`[]` axioms) except `axiomB_iff_symmetric` (forward direction) and
    `axiom5Dual_of_euclidean`, which use `Classical.byContradiction`. -/

theorem axiomK_always (F : EpistemicFrame) : AxiomK F :=
  fun _ _ _ hImp hP u hwu => hImp u hwu (hP u hwu)

theorem axiomD_of_serial (F : EpistemicFrame) (hS : Serial F) : AxiomD F := by
  intro p w hLp hLnp
  rcases hS w with ⟨u, hwu⟩
  exact hLnp u hwu (hLp u hwu)

theorem serial_of_reflexive (F : EpistemicFrame) (hR : Reflexive F) : Serial F :=
  fun w => ⟨w, hR w⟩

theorem axiomT_iff_reflexive (F : EpistemicFrame) : AxiomT F ↔ Reflexive F := by
  constructor
  · intro hT w
    exact hT (fun u => F.acc w u) w (fun _ h => h)
  · intro hRef p w hL
    exact hL w (hRef w)

theorem axiomB_iff_symmetric (F : EpistemicFrame) : AxiomB F ↔ Symmetric F := by
  constructor
  · intro hB w u hwu
    exact Classical.byContradiction fun hnuw =>
      hB (fun v => v = w) w rfl u hwu (fun v huv heq => hnuw (heq ▸ huv))
  · intro hSym p w hpw u hwu hLnp
    exact hLnp w (hSym w u hwu) hpw

theorem axiomB_of_symmetric (F : EpistemicFrame) (hSym : Symmetric F) : AxiomB F :=
  fun _ w hpw u hwu hLnp => hLnp w (hSym w u hwu) hpw

theorem symmetric_of_axiomB_dia (F : EpistemicFrame)
    (hB : ∀ p w, p w → LBox F (LDia F p) w) : Symmetric F := by
  intro w u hwu
  rcases hB (fun v => v = w) w rfl u hwu with ⟨v, huv, rfl⟩
  exact huv

theorem axiom4_iff_transitive (F : EpistemicFrame) : Axiom4 F ↔ Transitive F := by
  constructor
  · intro h4 w u v hwu huv
    exact h4 (fun z => F.acc w z) w (fun _ h => h) u hwu v huv
  · intro hTr p w hL u hwu v huv
    exact hL v (hTr w u v hwu huv)

theorem axiom5_of_euclidean (F : EpistemicFrame) (hE : Euclidean F) : Axiom5 F := by
  intro p w hNotL u hwu hLu
  apply hNotL
  intro v hwv
  exact hLu v (hE w u v hwu hwv)

theorem symmetric_of_refl_eucl (F : EpistemicFrame)
    (hR : Reflexive F) (hE : Euclidean F) : Symmetric F :=
  fun w u hwu => hE w u w hwu (hR w)

theorem transitive_of_refl_eucl (F : EpistemicFrame)
    (hR : Reflexive F) (hE : Euclidean F) : Transitive F :=
  fun w u v hwu huv => hE u w v (symmetric_of_refl_eucl F hR hE w u hwu) huv

theorem euclidean_of_sym_trans (F : EpistemicFrame)
    (hS : Symmetric F) (hTr : Transitive F) : Euclidean F :=
  fun w u v hwu hwv => hTr u w v (hS w u hwu) hwv

theorem isS5_implies_isB (F : EpistemicFrame) (h : IsS5 F) : IsB F :=
  ⟨h.1, symmetric_of_refl_eucl F h.1 h.2⟩

theorem isS5_implies_isS4 (F : EpistemicFrame) (h : IsS5 F) : IsS4 F :=
  ⟨h.1, transitive_of_refl_eucl F h.1 h.2⟩

theorem axiom5Dual_of_euclidean (F : EpistemicFrame) (hS : Symmetric F) (hTr : Transitive F) :
    Axiom5Dual F := by
  intro p w hNotLNotL u hwu
  exact Classical.byContradiction fun hnp =>
    hNotLNotL fun v hwv hLv => hnp (hLv u (hTr v w u (hS w v hwv) hwu))

theorem liangzhi_veridical_when_unobscured (F : EpistemicFrame)
    (hCR : ConditionallyReflexive F) (p : F.World → Prop) (w : F.World)
    (hClean : ¬ F.obscured w) (hL : LBox F p w) : p w :=
  hL w (hCR w hClean)

/-- Dynamic purification (`致良知` clearing `siYu` obscuration): refines frame `F` by removing
    all obscuration and ensuring reflexive self-access without altering other transitions. -/
def purify (F : EpistemicFrame) : EpistemicFrame where
  World := F.World
  acc := fun w u => w = u ∨ F.acc w u
  obscured := fun _ => False

theorem purify_restores_factivity (F : EpistemicFrame) : AxiomT (purify F) :=
  (axiomT_iff_reflexive (purify F)).mpr (fun _ => Or.inl rfl)

theorem purify_preserves_transitivity (F : EpistemicFrame) (hTr : Transitive F) :
    Transitive (purify F) := by
  intro w u v hwu huv
  rcases hwu with rfl | hwu
  · exact huv
  · rcases huv with rfl | huv
    · exact Or.inr hwu
    · exact Or.inr (hTr w u v hwu huv)

/-- Purifying a transitive non-Euclidean frame yields `S4` WITHOUT collapsing into `S5`! -/
theorem purify_preserves_s4_without_forcing_s5 :
    ∃ F : EpistemicFrame, Transitive F ∧ ¬ AxiomT F ∧
      IsS4 (purify F) ∧ ¬ Axiom5 (purify F) := by
  let F : EpistemicFrame := {
    World := Bool
    acc := fun w u => w = false ∧ u = true
    obscured := fun _ => True
  }
  have hTr : Transitive F := by
    intro w u v ⟨_, hu⟩ ⟨hu', _⟩
    rw [hu] at hu'; cases hu'
  refine ⟨F, hTr, ?_, ⟨fun _ => Or.inl rfl, purify_preserves_transitivity F hTr⟩, ?_⟩
  · intro hT
    have := (axiomT_iff_reflexive F).mp hT false
    exact Bool.false_ne_true this.2
  · intro h5
    let p : Bool → Prop := fun u => u = true
    have hNotL : ¬ LBox (purify F) p false := by
      intro hL
      have := hL false (Or.inl rfl)
      cases this
    have hLtrue : LBox (purify F) p true := by
      intro u hu
      rcases hu with rfl | ⟨ht, _⟩
      · rfl
      · cases ht
    exact h5 p false hNotL true (Or.inr ⟨rfl, rfl⟩) hLtrue

/-! ### Key Modal Separation Countermodels -/

/-- Countermodel (M5): `ConditionallyReflexive` does NOT entail unconditional `AxiomT` —
    an obscured mind (`obscured w = true`) can entertain a false apparent conviction. -/
theorem obscured_factivity_failure :
    ∃ F : EpistemicFrame, ConditionallyReflexive F ∧ ¬ AxiomT F := by
  let F : EpistemicFrame := {
    World := Bool
    acc := fun w u => match w with
      | true  => u = false
      | false => u = false
    obscured := fun w => w = true
  }
  refine ⟨F, ?_, ?_⟩
  · intro w hClean
    cases w with
    | true => exact False.elim (hClean rfl)
    | false => rfl
  · intro hT
    have hL : LBox F (fun u => u = false) true := fun _ hu => hu
    have hFalse : (true : Bool) = false := hT (fun u => u = false) true hL
    cases hFalse

/-- Countermodel (M5 S4 vs. S5 separation): Positive introspection (`Axiom4`) and
    factivity (`AxiomT`) do NOT entail negative introspection (`Axiom5`). -/
theorem s4_does_not_entail_axiom5 :
    ∃ F : EpistemicFrame, AxiomT F ∧ Axiom4 F ∧ ¬ Axiom5 F := by
  let F : EpistemicFrame := {
    World := Bool
    acc := fun w u => w = false ∨ u = true
    obscured := fun _ => False
  }
  refine ⟨F, ?_, ?_, ?_⟩
  · exact (axiomT_iff_reflexive F).mpr (fun w => by cases w <;> simp [F])
  · exact (axiom4_iff_transitive F).mpr (by
      intro w u v hwu huv
      cases w <;> cases u <;> cases v <;> simp [F] at hwu huv ⊢)
  · intro h5
    let p : Bool → Prop := fun u => u = true
    have hNotL0 : ¬ LBox F p false := by
      intro hL; exact Bool.false_ne_true (hL false (Or.inl rfl))
    have hL1 : LBox F p true := by
      intro u hu
      rcases hu with h | h
      · cases h
      · exact h
    exact (h5 p false hNotL0 true (Or.inr rfl)) hL1

/-- Countermodel: `B` (reflexive + symmetric) does NOT entail `Axiom4` (transitive)!
    3-world path `0 — 1 — 2` (without edge `0 — 2`). -/
inductive W3 where | w0 | w1 | w2 deriving DecidableEq, Repr

theorem b_does_not_entail_axiom4 :
    ∃ F : EpistemicFrame, IsB F ∧ ¬ Axiom4 F := by
  let F : EpistemicFrame := {
    World := W3
    acc := fun w u => w = u ∨ (w = .w0 ∧ u = .w1) ∨ (w = .w1 ∧ u = .w0) ∨
                               (w = .w1 ∧ u = .w2) ∨ (w = .w2 ∧ u = .w1)
    obscured := fun _ => False
  }
  refine ⟨F, ⟨fun _ => Or.inl rfl, ?_⟩, ?_⟩
  · intro w u hwu
    cases w <;> cases u <;> simp [F] at hwu ⊢
  · intro h4
    have hTr := (axiom4_iff_transitive F).mp h4
    have h02 := hTr .w0 .w1 .w2 (by simp [F]) (by simp [F])
    simp [F] at h02

/-- Countermodel: `S4` (reflexive + transitive) does NOT entail `AxiomB` (symmetric)! -/
theorem s4_does_not_entail_axiomB :
    ∃ F : EpistemicFrame, IsS4 F ∧ ¬ AxiomB F := by
  let F : EpistemicFrame := {
    World := Bool
    acc := fun w u => w = false ∨ u = true
    obscured := fun _ => False
  }
  refine ⟨F, ⟨fun w => by cases w <;> simp [F], ?_⟩, ?_⟩
  · intro w u v hwu huv
    cases w <;> cases u <;> cases v <;> simp [F] at hwu huv ⊢
  · intro hB
    have h := hB (fun x => x = false) false rfl true (Or.inr rfl)
    apply h
    intro u hu
    rcases hu with hf | ht
    · cases hf
    · subst ht; intro h; cases h

/-! ## Part 2 (M5 — *Chuanxilu* §227): Normative vs. Empirical Sage Omniscience -/

/-- Models *Chuanxilu* §227: "圣人无所不知，只是知个天理……天下事物，如名物度數、草木鳥獸之類，
    亦何緣能盡知得？" Separates domain-restricted normative omniscience from encyclopedic
    empirical omniscience. -/
structure SageKnowModel where
  Fact : Type
  isHeavenlyPrinciple : Fact → Prop   -- 天理 (moral/normative principle)
  isEmpiricalDetail   : Fact → Prop   -- 名物度数、草木鸟兽 (empirical detail)
  sageKnows           : Fact → Prop

def NormativeOmniscience (m : SageKnowModel) : Prop :=
  ∀ f, m.isHeavenlyPrinciple f → m.sageKnows f

def EncyclopedicOmniscience (m : SageKnowModel) : Prop :=
  ∀ f, m.sageKnows f

theorem sage_normative_not_encyclopedic :
    ∃ m : SageKnowModel,
      NormativeOmniscience m ∧
      (∃ f, m.isHeavenlyPrinciple f) ∧
      (∃ f, m.isEmpiricalDetail f ∧ ¬ m.sageKnows f) ∧
      ¬ EncyclopedicOmniscience m := by
  let m : SageKnowModel := {
    Fact := Bool
    isHeavenlyPrinciple := fun f => f = true
    isEmpiricalDetail := fun f => f = false
    sageKnows := fun f => f = true
  }
  exact ⟨m, fun _ h => h, ⟨true, rfl⟩, ⟨false, rfl, Bool.false_ne_true⟩,
         fun hAll => Bool.false_ne_true (hAll false)⟩

/-! ## Part 3 (M3 — Huang 2017 & Lederman 2022): Knowledge Splits Without Trivial Conjuncts -/

structure MoralKnowModel where
  Act : Type
  knowThat : Act → Prop    -- propositional moral belief (`应该行孝`)
  knowHow  : Act → Prop    -- practical skill / competence (`懂得如何行孝`)
  knowTo   : Act → Prop    -- affective-motivational inclination (`自发欲行孝`, Huang 2017)
  acts     : Act → Prop    -- initiates action (`一念发动即行`)

/-- Three competing operationalizations of genuine knowledge `Zhi` (clean, non-redundant!):
    1. Intellectualist (`knowing-that` alone entails action);
    2. Skill-based (`knowing-that ∧ knowing-how` entails action);
    3. Huang (2017) `knowing-to` (`knowTo` entails action, and presupposes propositional recognition). -/
def Read_KnowingThat (m : MoralKnowModel) : Prop :=
  ∀ x, m.knowThat x → m.acts x

def Read_KnowingHow (m : MoralKnowModel) : Prop :=
  ∀ x, m.knowThat x → m.knowHow x → m.acts x

def Read_KnowingTo (m : MoralKnowModel) : Prop :=
  (∀ x, m.knowTo x → m.acts x) ∧ (∀ x, m.knowTo x → m.knowThat x)

/-- **Strict Three-Way Hierarchy Separation** (Yong Huang 2017 *JPR*):
    1. `Read_KnowingThat` strictly implies `Read_KnowingHow`;
    2. `knowThat ∧ ¬knowHow ∧ ¬acts` separates `KnowingHow` from `KnowingThat`;
    3. `knowThat ∧ knowHow ∧ ¬knowTo ∧ ¬acts` (classic *akrasia*) separates `KnowingTo` from `KnowingHow`! -/
theorem huang2017_three_way_separation :
    (∀ m, Read_KnowingThat m → Read_KnowingHow m) ∧
    (∃ m, Read_KnowingHow m ∧ ¬ Read_KnowingThat m) ∧
    (∃ m, Read_KnowingTo m ∧ ¬ Read_KnowingHow m) := by
  refine ⟨fun m hT x ht _ => hT x ht, ?_, ?_⟩
  · let m1 : MoralKnowModel := {
      Act := Unit
      knowThat := fun _ => True
      knowHow := fun _ => False
      knowTo := fun _ => False
      acts := fun _ => False
    }
    exact ⟨m1, fun _ _ hh => False.elim hh, fun hT => hT () trivial⟩
  · let m2 : MoralKnowModel := {
      Act := Unit
      knowThat := fun _ => True
      knowHow := fun _ => True
      knowTo := fun _ => False
      acts := fun _ => False
    }
    exact ⟨m2, ⟨fun _ hto => False.elim hto, fun _ hto => False.elim hto⟩,
           fun hH => hH () trivial trivial⟩

/-- **Lederman (2022, *The Philosophical Review*) Introspective Model of Genuine Knowledge**:
    Separates ordinary first-order assent (`believe`), experiential/affective acquaintance
    (`acquainted`, cf. "见好色 / 闻恶臭 / 知痛知寒" §5), introspective self-access (`awareOf`),
    and immediate conative response (`responds`). -/
structure IntrospectiveModel where
  Item : Type
  believe    : Item → Prop
  acquainted : Item → Prop   -- direct pain/taste/color/odor experience (§5 必已自痛)
  awareOf    : Item → Prop   -- higher-order introspective grasp
  unblocked  : Item → Prop   -- no nasal blockage / selfish desire (非鼻塞、无私欲)
  responds   : Item → Prop   -- spontaneous liking/disliking (好好色、恶恶臭)

/-- Lederman-style genuine knowledge: direct acquaintance + introspective access + unblocked. -/
def GenuineAcquaintance (m : IntrospectiveModel) (x : m.Item) : Prop :=
  m.acquainted x ∧ m.awareOf x ∧ m.unblocked x

def SmellAnalogyLaw (m : IntrospectiveModel) : Prop :=
  ∀ x, GenuineAcquaintance m x → m.responds x

/-- §5 "如鼻塞人虽见恶臭在前，鼻中不曾闻得，便亦不甚恶": blocked acquaintance fails to elicit
    spontaneous response even when the object is visibly believed present. -/
theorem blocked_nose_countermodel :
    ∃ (m : IntrospectiveModel) (x : m.Item),
      SmellAnalogyLaw m ∧ m.believe x ∧ m.awareOf x ∧ ¬ m.unblocked x ∧ ¬ m.responds x := by
  let m : IntrospectiveModel := {
    Item := Unit
    believe := fun _ => True
    acquainted := fun _ => True
    awareOf := fun _ => True
    unblocked := fun _ => False
    responds := fun _ => False
  }
  exact ⟨m, (), fun _ ⟨_, _, hu⟩ => False.elim hu, trivial, trivial, id, id⟩

/-! ## Part 4 (M2 — *Flowers in the Valley*, §275): Three-Way Reading Separation -/

structure FlowerModel where
  Obj : Type
  existsObj : Obj → Prop
  attended  : Obj → Prop
  knowable  : Obj → Prop    -- possible/in-principle experiential accessibility
  manifest  : Obj → Prop    -- "颜色一时明白起来" (`manifest`) vs "同归于寂" (`¬ manifest`)

/-- 1. Strong Berkeleyan idealism (`esse est percipi`): existence implies actual attention. -/
def Read_Berkeleyan (m : FlowerModel) : Prop :=
  ∀ o, m.existsObj o → m.attended o

/-- 2. Weak epistemic correlationism: existence implies potential knowability (not actual attention). -/
def Read_Correlationist (m : FlowerModel) : Prop :=
  (∀ o, m.attended o → m.knowable o) ∧ (∀ o, m.existsObj o → m.knowable o)

/-- 3. Phenomenological manifestation reading (§275): *luminous clarity* requires attention,
    while mind-independent *existence* does not. -/
def Read_Manifestation (m : FlowerModel) : Prop :=
  ∀ o, m.manifest o ↔ (m.existsObj o ∧ m.attended o)

theorem flower_manifestation_not_berkeleyan :
    ∃ m : FlowerModel, Read_Manifestation m ∧ ¬ Read_Berkeleyan m ∧
      (∃ o, m.existsObj o ∧ ¬ m.attended o ∧ ¬ m.manifest o) := by
  let m : FlowerModel := {
    Obj := Unit
    existsObj := fun _ => True
    attended := fun _ => False
    knowable := fun _ => True
    manifest := fun _ => False
  }
  exact ⟨m, fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩, fun hB => hB () trivial,
         ⟨(), trivial, id, id⟩⟩

theorem flower_three_way_hierarchy :
    (∀ m, (∀ o, m.attended o → m.knowable o) → Read_Berkeleyan m → Read_Correlationist m) ∧
    (∃ m, Read_Correlationist m ∧ Read_Manifestation m ∧ ¬ Read_Berkeleyan m) ∧
    (∃ m, Read_Manifestation m ∧ ¬ Read_Correlationist m) := by
  refine ⟨fun m hAK hB => ⟨hAK, fun o ho => hAK o (hB o ho)⟩, ?_, ?_⟩
  · let m1 : FlowerModel := {
      Obj := Unit, existsObj := fun _ => True, attended := fun _ => False,
      knowable := fun _ => True, manifest := fun _ => False
    }
    exact ⟨m1, ⟨fun _ _ => trivial, fun _ _ => trivial⟩,
           fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩, fun hB => hB () trivial⟩
  · let m2 : FlowerModel := {
      Obj := Unit, existsObj := fun _ => True, attended := fun _ => False,
      knowable := fun _ => False, manifest := fun _ => False
    }
    exact ⟨m2, fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩,
           fun hC => hC.2 () trivial⟩

end YangmingLean.ModalEpistemic
