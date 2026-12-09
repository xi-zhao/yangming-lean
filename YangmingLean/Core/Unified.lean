/-
  YangmingLean v1.0.0 — Unified Semantic Kernel for Wang Yangming's Philosophy
  Primary sources: *Chuanxilu* (《传习录》, public domain, 1518–1528) and *Daxuewen* (《大学问》).
  Design rule: Zero global philosophical axioms. All doctrines are explicit predicates over
    one shared `YMModel` carrier structure, supporting joint cross-module consistency auditing
    and exact kernel-verified classification of all 2^12 = 4,096 axiom-switch configurations
    (1,989 consistent / 2,107 inconsistent, 6 strictly minimal MUSes, 48 MCSes: 40 of size 8
    and 8 of size 7).
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Core.Certificate

namespace YangmingLean

/-- Single unified semantic structure spanning all 8 canonical axes (M1–M8) of
    Wang Yangming's philosophy and rival Neo-Confucian / Pre-Qin positions. -/
structure YMModel where
  /-- States of mental activity (substance `体` and aroused intention `意`). -/
  State : Type
  /-- Worldly things / affairs (`物` / `事`). -/
  Thing : Type
  /-- Normative principles / directives (`理` / `事理`). -/
  Norm : Type
  /-- Moral agents / cultivators (`人` / `圣人`). -/
  Agent : Type
  -- M6: Tianquan mental-state structure (《传习录》四句教 §315)
  isTi : State → Prop
  isYi : State → Prop
  good : State → Prop
  evil : State → Prop
  lzGood : State → Prop
  lzEvil : State → Prop
  cultivate : State → Prop
  remove : State → Prop
  -- M1 & M2: Ontology, manifestation, and pattern (心即理 §3 / 岩中花树 §275)
  existsObj : Thing → Prop
  attended : Thing → Prop
  manifest : Thing → Prop
  mindGrounded : Norm → Prop
  -- M3, M4, M5: Epistemology, cultivation time, and action (知行合一 §5 / 格物 §318 / 致良知)
  infoKnow : Nat → Norm → Prop
  liangzhi : Nat → Norm → Prop
  obscured : Nat → Prop
  actsOn : Nat → Norm → Prop
  extSuccess : Nat → Norm → Prop
  feasible : Nat → Norm → Prop
  -- M7: Pure Gold analogy (精金喻：成色 vs 分两 §99)
  purity : Agent → Nat
  capacity : Agent → Nat
  isSage : Agent → Prop
  -- M8: Forming one body & differential care (一体之仁 / 厚薄 §276 vs 兼爱)
  connected : Thing → Thing → Prop
  closer : Thing → Thing → Prop
  priority : Thing → Nat

/-- Neutral baseline constraints shared across competing Song–Ming and comparative readings.
    Excludes degenerate empty models without prejudging any disputed doctrine. -/
structure CoreBackground (m : YMModel) : Prop where
  /-- No single mental state is both good and evil in the same respect. -/
  moralExclusive : ∀ s, ¬ (m.good s ∧ m.evil s)
  /-- Mind-substance (`心之体`) is inhabited. -/
  hasTi : ∃ s, m.isTi s
  /-- Aroused intention (`意之动`) is inhabited. -/
  hasYi : ∃ s, m.isYi s
  /-- *Liangzhi* accurately tracks moral valence on aroused intentions (四句教 S3). -/
  lzTracksValence : ∀ s, m.isYi s → (m.lzGood s ↔ m.good s) ∧ (m.lzEvil s ↔ m.evil s)
  /-- *Gewu* praxis tracks *liangzhi* discrimination on aroused intentions (四句教 S4). -/
  gewuTracksLz : ∀ s, m.isYi s → (m.cultivate s ↔ m.lzGood s) ∧ (m.remove s ↔ m.lzEvil s)
  /-- Phenomenal manifestation (`颜色一时明白`) presupposes existence and attention. -/
  manifestNeedsAttend : ∀ o, m.manifest o → m.existsObj o ∧ m.attended o
  /-- External material success presupposes action onset and situational feasibility. -/
  extSuccessNeedsAct : ∀ t n, m.extSuccess t n → m.actsOn t n ∧ m.feasible t n
  /-- Universal connectedness (`天地万物为一体`, 《大学问》). -/
  oneBodyConnected : ∀ x y, m.connected x y
  /-- At least one pair of beings exhibits a relational closeness ordering (`厚薄`). -/
  hasCloserPair : ∃ x y, m.closer x y
  /-- Normalized purity scale (`成色`, 100 = pure heavenly pattern `纯乎天理`). -/
  purityBounded : ∀ a, m.purity a ≤ 100

/-! ## The 12 Canonical Philosophical Switches (`A0`–`A11`, defining 2^12 = 4,096 theories) -/

inductive Switch where
  | A0_noValenceTi        -- M6: 无善无恶心之体 (§315, §101)
  | A1_valencedYi         -- M6: 有善有恶意之动 (§315, §101)
  | A2_flatTiYi           -- M6: 体用扁平无分 (∀ s, isYi s → isTi s)
  | A3_praxisNeedsValence -- M3×M6: 未遮蔽行动须有善恶可辨之发动意念
  | A4_immediateUnity     -- M3: 知行合一 (真知且无私欲隔断 → 当时即行, §5, §226)
  | A5_unobstructedDelay  -- M3×M4: 存在未遮蔽下“闻见之知而尚未行”(先知后行 / akrasia)
  | A6_knowledgeMonism    -- M3: 知无二知 (否认闻见之知与良知真知之分)
  | A7_activeLiangzhi     -- M5: 良知现成发动 (存在未遮蔽之良知真知)
  | A8_exhaustiveExtGewu  -- M1×M4: 强外在穷理 (真知须先穷尽天下外物, §318)
  | A9_unseenRealism      -- M2: 深山花树实在论 (存在未被观察之物理存在, §275)
  | A10_diffLove          -- M8: 儒家爱有差等 / 厚薄之序 (§276)
  | A11_impartialSym      -- M8: 墨家兼爱无差等 (一体则优先度相等)
  deriving DecidableEq, Repr

/-- Exact semantic clause for each canonical philosophical switch. -/
def switchProp (m : YMModel) : Switch → Prop
  | .A0_noValenceTi =>
      ∀ s, m.isTi s → ¬ m.good s ∧ ¬ m.evil s
  | .A1_valencedYi =>
      (∃ s, m.isYi s ∧ m.good s) ∧ (∃ s, m.isYi s ∧ m.evil s)
  | .A2_flatTiYi =>
      ∀ s, m.isYi s → m.isTi s
  | .A3_praxisNeedsValence =>
      (∃ t n, m.actsOn t n ∧ ¬ m.obscured t) → ∃ s, m.isYi s ∧ (m.good s ∨ m.evil s)
  | .A4_immediateUnity =>
      ∀ t n, m.liangzhi t n → ¬ m.obscured t → m.actsOn t n
  | .A5_unobstructedDelay =>
      ∃ t n, m.infoKnow t n ∧ ¬ m.obscured t ∧ ¬ m.actsOn t n
  | .A6_knowledgeMonism =>
      ∀ t n, m.infoKnow t n → m.liangzhi t n
  | .A7_activeLiangzhi =>
      ∃ t n, m.liangzhi t n ∧ ¬ m.obscured t
  | .A8_exhaustiveExtGewu =>
      (∃ t n, m.liangzhi t n) → ∀ o, m.existsObj o → m.attended o
  | .A9_unseenRealism =>
      ∃ o, m.existsObj o ∧ ¬ m.attended o
  | .A10_diffLove =>
      ∀ x y, m.closer x y → m.priority x > m.priority y
  | .A11_impartialSym =>
      ∀ x y, m.connected x y → m.priority x = m.priority y

/-- A boolean assignment selecting which of the 12 switches are activated. -/
abbrev Config := Switch → Bool

/-- A model satisfies configuration `c` iff `CoreBackground` holds and every enabled
    switch holds on `m`. -/
def Satisfies (c : Config) (m : YMModel) : Prop :=
  CoreBackground m ∧ ∀ sw : Switch, c sw = true → switchProp m sw

/-- General (unbounded-domain!) consistency of configuration `c`. -/
def Consistent (c : Config) : Prop :=
  ∃ m : YMModel, Satisfies c m

/-- Helper: check if every switch in list `core` is enabled in `c`. -/
def containsAll (c : Config) : List Switch → Bool
  | [] => true
  | sw :: rest => c sw && containsAll c rest

/-! ## All 6 Minimal Unsatisfiable Cores (MUSes) — Canonical IDs `MUS-1`..`MUS-6` -/

/-- `MUS-1` (size 3, M6): Flat Tianquan Four-Sentences paradox `{A0, A1, A2}`. -/
def mus1_Tianquan : List Switch :=
  [.A0_noValenceTi, .A1_valencedYi, .A2_flatTiYi]

/-- `MUS-2` (size 5, cross-module M3×M5×M6): Donglin / Qian Dehong critique of radical *Siwu*
    `{A0, A2, A3, A4, A7}`. -/
def mus2_DonglinCritique : List Switch :=
  [.A0_noValenceTi, .A2_flatTiYi, .A3_praxisNeedsValence, .A4_immediateUnity, .A7_activeLiangzhi]

/-- `MUS-3` (size 3, M3×M4): Unity of knowledge & action trilemma `{A4, A5, A6}`. -/
def mus3_ZhiXingTrilemma : List Switch :=
  [.A4_immediateUnity, .A5_unobstructedDelay, .A6_knowledgeMonism]

/-- `MUS-4` (size 3, cross-module M2×M4×M5): Bamboo *gewu* × valley flower × *liangzhi*
    `{A7, A8, A9}`. -/
def mus4_BambooFlowerLiangzhi : List Switch :=
  [.A7_activeLiangzhi, .A8_exhaustiveExtGewu, .A9_unseenRealism]

/-- `MUS-5` (size 4, cross-module M2×M3×M4): Knowledge monism × bamboo *gewu* × valley flower
    `{A5, A6, A8, A9}`. -/
def mus5_MonismBambooFlower : List Switch :=
  [.A5_unobstructedDelay, .A6_knowledgeMonism, .A8_exhaustiveExtGewu, .A9_unseenRealism]

/-- `MUS-6` (size 2, M8): *One Body* differential love vs. Mohist impartiality `{A10, A11}`. -/
def mus6_LoveConflict : List Switch :=
  [.A10_diffLove, .A11_impartialSym]

def allMUSes : List (List Switch) :=
  [mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
   mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict]

/-- Decidable syntactic criterion: `c` avoids every one of the 6 MUSes. -/
def musFree (c : Config) : Bool :=
  !(containsAll c mus1_Tianquan) &&
  !(containsAll c mus2_DonglinCritique) &&
  !(containsAll c mus3_ZhiXingTrilemma) &&
  !(containsAll c mus4_BambooFlowerLiangzhi) &&
  !(containsAll c mus5_MonismBambooFlower) &&
  !(containsAll c mus6_LoveConflict)

/-- Pure boolean version of `musFree` taking 12 `Bool` arguments for fast kernel proofs. -/
def musFreeB (b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 : Bool) : Bool :=
  !(b0 && b1 && b2) &&
  !(b0 && b2 && b3 && b4 && b7) &&
  !(b4 && b5 && b6) &&
  !(b7 && b8 && b9) &&
  !(b5 && b6 && b8 && b9) &&
  !(b10 && b11)

theorem musFree_eq_musFreeB (c : Config) :
    musFree c = musFreeB (c .A0_noValenceTi) (c .A1_valencedYi) (c .A2_flatTiYi)
      (c .A3_praxisNeedsValence) (c .A4_immediateUnity) (c .A5_unobstructedDelay)
      (c .A6_knowledgeMonism) (c .A7_activeLiangzhi) (c .A8_exhaustiveExtGewu)
      (c .A9_unseenRealism) (c .A10_diffLove) (c .A11_impartialSym) := by
  simp only [musFree, musFreeB, mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
    mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict,
    containsAll, Bool.and_true, Bool.and_assoc]

/-! ### Unconditional Unsatisfiability of Each MUS (holds over ALL models, finite or infinite) -/

theorem unsat_mus1 (m : YMModel) (_ : CoreBackground m)
    (h0 : switchProp m .A0_noValenceTi)
    (h1 : switchProp m .A1_valencedYi)
    (h2 : switchProp m .A2_flatTiYi) : False := by
  rcases h1.1 with ⟨s, hYi, hGood⟩
  exact (h0 s (h2 s hYi)).1 hGood

/-- Cross-module 5-way MUS (M3 × M5 × M6): reproduces the Qian Dehong / Donglin School
    critique of radical flat *Siwu* (四无). -/
theorem unsat_mus2 (m : YMModel) (_ : CoreBackground m)
    (h0 : switchProp m .A0_noValenceTi)
    (h2 : switchProp m .A2_flatTiYi)
    (h3 : switchProp m .A3_praxisNeedsValence)
    (h4 : switchProp m .A4_immediateUnity)
    (h7 : switchProp m .A7_activeLiangzhi) : False := by
  rcases h7 with ⟨t, n, hLZ, hUnobs⟩
  have hAct : m.actsOn t n := h4 t n hLZ hUnobs
  rcases h3 ⟨t, n, hAct, hUnobs⟩ with ⟨s, hYi, hVal⟩
  have hNeu := h0 s (h2 s hYi)
  cases hVal with
  | inl hg => exact hNeu.1 hg
  | inr he => exact hNeu.2 he

theorem unsat_mus3 (m : YMModel) (_ : CoreBackground m)
    (h4 : switchProp m .A4_immediateUnity)
    (h5 : switchProp m .A5_unobstructedDelay)
    (h6 : switchProp m .A6_knowledgeMonism) : False := by
  rcases h5 with ⟨t, n, hInfo, hUnobs, hNoAct⟩
  exact hNoAct (h4 t n (h6 t n hInfo) hUnobs)

theorem unsat_mus4 (m : YMModel) (_ : CoreBackground m)
    (h7 : switchProp m .A7_activeLiangzhi)
    (h8 : switchProp m .A8_exhaustiveExtGewu)
    (h9 : switchProp m .A9_unseenRealism) : False := by
  rcases h7 with ⟨t, n, hLZ, _⟩
  rcases h9 with ⟨o, hEx, hNotAtt⟩
  exact hNotAtt (h8 ⟨t, n, hLZ⟩ o hEx)

theorem unsat_mus5 (m : YMModel) (_ : CoreBackground m)
    (h5 : switchProp m .A5_unobstructedDelay)
    (h6 : switchProp m .A6_knowledgeMonism)
    (h8 : switchProp m .A8_exhaustiveExtGewu)
    (h9 : switchProp m .A9_unseenRealism) : False := by
  rcases h5 with ⟨t, n, hInfo, _, _⟩
  rcases h9 with ⟨o, hEx, hNotAtt⟩
  exact hNotAtt (h8 ⟨t, n, h6 t n hInfo⟩ o hEx)

theorem unsat_mus6 (m : YMModel) (hB : CoreBackground m)
    (h10 : switchProp m .A10_diffLove)
    (h11 : switchProp m .A11_impartialSym) : False := by
  rcases hB.hasCloserPair with ⟨x, y, hCl⟩
  have hGt : m.priority x > m.priority y := h10 x y hCl
  have hEq : m.priority x = m.priority y := h11 x y (hB.oneBodyConnected x y)
  omega

/-- Generic downward-soundness: if `musFree c = false`, then `¬ Consistent c`. -/
theorem not_consistent_of_not_musFree (c : Config) (h : musFree c = false) :
    ¬ Consistent c := by
  rintro ⟨m, hB, hSat⟩
  simp only [musFree, mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
    mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict,
    containsAll, Bool.and_true, Bool.and_eq_false_iff, Bool.not_eq_false',
    Bool.and_eq_true] at h
  rcases h with ((((⟨h0, h1, h2⟩ | ⟨h0, h2, h3, h4, h7⟩) | ⟨h4, h5, h6⟩) | ⟨h7, h8, h9⟩) | ⟨h5, h6, h8, h9⟩) | ⟨h10, h11⟩
  · exact unsat_mus1 m hB (hSat _ h0) (hSat _ h1) (hSat _ h2)
  · exact unsat_mus2 m hB (hSat _ h0) (hSat _ h2) (hSat _ h3) (hSat _ h4) (hSat _ h7)
  · exact unsat_mus3 m hB (hSat _ h4) (hSat _ h5) (hSat _ h6)
  · exact unsat_mus4 m hB (hSat _ h7) (hSat _ h8) (hSat _ h9)
  · exact unsat_mus5 m hB (hSat _ h5) (hSat _ h6) (hSat _ h8) (hSat _ h9)
  · exact unsat_mus6 m hB (hSat _ h10) (hSat _ h11)

/-! ## Constructive Finite Model Builder: COMPLETENESS (`musFree c = true → Consistent c`) -/

inductive CState where | ti | goodYi | evilYi deriving DecidableEq, Repr
inductive CThing where | kinFlower | grassFlower deriving DecidableEq, Repr
inductive CNorm  where | hearsay | innate deriving DecidableEq, Repr
inductive CAgent where | yao | yanHui deriving DecidableEq, Repr

/-- Parametric finite `YMModel` witnessing satisfaction for EVERY `musFree` configuration `c`.
    Carrier cardinalities: `|State| = 3`, `|Thing| = 2`, `|Norm| = 2`, `|Agent| = 2`. -/
def canonicalModel (c : Config) : YMModel :=
  let noVal : Bool := c .A0_noValenceTi && c .A2_flatTiYi
  let agentPurity : CAgent → Nat := fun _ => 100
  {
    State := CState
    Thing := CThing
    Norm  := CNorm
    Agent := CAgent
    isTi := fun s => if c .A2_flatTiYi then True else s = .ti
    isYi := fun s => s = .goodYi ∨ s = .evilYi
    good := fun s => noVal = false ∧ s = .goodYi
    evil := fun s => noVal = false ∧ s = .evilYi
    lzGood := fun s => noVal = false ∧ s = .goodYi
    lzEvil := fun s => noVal = false ∧ s = .evilYi
    cultivate := fun s => noVal = false ∧ s = .goodYi
    remove := fun s => noVal = false ∧ s = .evilYi
    existsObj := fun _ => True
    attended := fun o => match o with
      | .kinFlower => True
      | .grassFlower => !(c .A9_unseenRealism)
    manifest := fun o => o = .kinFlower
    mindGrounded := fun _ => True
    infoKnow := fun t n => t = 0 ∧ n = .hearsay ∧ c .A5_unobstructedDelay = true
    liangzhi := fun t n =>
      (t = 0 ∧ n = .innate ∧ c .A7_activeLiangzhi = true) ∨
      (t = 0 ∧ n = .hearsay ∧ c .A5_unobstructedDelay = true ∧ c .A6_knowledgeMonism = true)
    obscured := fun _ => False
    actsOn := fun t n =>
      t = 0 ∧ n = .innate ∧ c .A7_activeLiangzhi = true ∧ c .A4_immediateUnity = true
    extSuccess := fun _ _ => False
    feasible := fun _ _ => False
    purity := agentPurity
    capacity := fun a => match a with | .yao => 10000 | .yanHui => 5000
    isSage := fun a => agentPurity a = 100
    connected := fun _ _ => True
    closer := fun x y => x = .kinFlower ∧ y = .grassFlower
    priority := fun o =>
      if c .A10_diffLove then
        match o with | .kinFlower => 2 | .grassFlower => 1
      else 1
  }

theorem canonicalModel_bg (c : Config) : CoreBackground (canonicalModel c) where
  moralExclusive := by
    intro s ⟨⟨_, hg⟩, ⟨_, he⟩⟩
    rw [hg] at he; cases he
  hasTi := ⟨.ti, by simp [canonicalModel]⟩
  hasYi := ⟨.goodYi, Or.inl rfl⟩
  lzTracksValence := fun _ _ => ⟨Iff.rfl, Iff.rfl⟩
  gewuTracksLz := fun _ _ => ⟨Iff.rfl, Iff.rfl⟩
  manifestNeedsAttend := by
    intro o hm
    simp only [canonicalModel] at hm ⊢
    rw [hm]; exact ⟨trivial, trivial⟩
  extSuccessNeedsAct := fun _ _ hf => False.elim hf
  oneBodyConnected := fun _ _ => trivial
  hasCloserPair := ⟨.kinFlower, .grassFlower, rfl, rfl⟩
  purityBounded := fun _ => Nat.le_refl 100

/-- **MASTER COMPLETENESS THEOREM**: Every `musFree` configuration `c` is satisfied by the
    explicit finite model `canonicalModel c` (proving the small-model property `(3,2,2,2)`). -/
theorem consistent_of_musFree (c : Config) (h : musFree c = true) : Consistent c := by
  refine ⟨canonicalModel c, canonicalModel_bg c, ?_⟩
  simp only [musFree, mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
    mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict,
    containsAll, Bool.and_true, Bool.and_eq_true, Bool.not_eq_true',
    Bool.and_eq_false_iff] at h
  rcases h with ⟨⟨⟨⟨⟨hm1, hm2⟩, hm3⟩, hm4⟩, hm5⟩, hm6⟩
  intro sw hsw
  cases sw with
  | A0_noValenceTi =>
    intro s hs
    simp only [canonicalModel] at hs ⊢
    cases hA2 : c .A2_flatTiYi with
    | true => simp [hsw]
    | false =>
      simp only [hA2, Bool.false_eq_true, ↓reduceIte] at hs
      rw [hs]
      constructor <;> (rintro ⟨_, hc⟩; cases hc)
  | A1_valencedYi =>
    have hNoVal : (c .A0_noValenceTi && c .A2_flatTiYi) = false := by
      cases h0 : c .A0_noValenceTi <;> cases h2 : c .A2_flatTiYi <;> simp_all
    exact ⟨⟨.goodYi, Or.inl rfl, hNoVal, rfl⟩, ⟨.evilYi, Or.inr rfl, hNoVal, rfl⟩⟩
  | A2_flatTiYi =>
    intro s _; simp [canonicalModel, hsw]
  | A3_praxisNeedsValence =>
    rintro ⟨t, n, hAct, _⟩
    simp only [canonicalModel] at hAct ⊢
    rcases hAct with ⟨_, _, h7, h4⟩
    have hNoVal : (c .A0_noValenceTi && c .A2_flatTiYi) = false := by
      cases h0 : c .A0_noValenceTi <;> cases h2 : c .A2_flatTiYi <;> simp_all
    exact ⟨.goodYi, Or.inl rfl, Or.inl ⟨hNoVal, rfl⟩⟩
  | A4_immediateUnity =>
    intro t n hLZ _
    simp only [canonicalModel] at hLZ ⊢
    rcases hLZ with ⟨ht, hn, h7⟩ | ⟨_, _, h5, h6⟩
    · exact ⟨ht, hn, h7, hsw⟩
    · simp_all
  | A5_unobstructedDelay =>
    refine ⟨0, .hearsay, ⟨rfl, rfl, hsw⟩, fun hf => hf, ?_⟩
    simp [canonicalModel]
  | A6_knowledgeMonism =>
    intro t n hInfo
    simp only [canonicalModel] at hInfo ⊢
    rcases hInfo with ⟨ht, hn, h5⟩
    exact Or.inr ⟨ht, hn, h5, hsw⟩
  | A7_activeLiangzhi =>
    exact ⟨0, .innate, Or.inl ⟨rfl, rfl, hsw⟩, fun hf => hf⟩
  | A8_exhaustiveExtGewu =>
    rintro ⟨t, n, hLZ⟩ o _
    simp only [canonicalModel] at hLZ ⊢
    cases o with
    | kinFlower => trivial
    | grassFlower =>
      rcases hLZ with ⟨_, _, h7⟩ | ⟨_, _, h5, h6⟩
      · cases h9 : c .A9_unseenRealism <;> simp_all
      · cases h9 : c .A9_unseenRealism <;> simp_all
  | A9_unseenRealism =>
    refine ⟨.grassFlower, trivial, ?_⟩
    simp [canonicalModel, hsw]
  | A10_diffLove =>
    intro x y ⟨hx, hy⟩
    simp [canonicalModel, hsw, hx, hy]
  | A11_impartialSym =>
    intro x y _
    have h10 : c .A10_diffLove = false := by
      cases hA10 : c .A10_diffLove <;> simp_all
    simp [canonicalModel, h10]

/-- **COMPLETE EXACT CLASSIFICATION THEOREM** (all 2^12 = 4,096 theories, arbitrary models):
    A switch configuration `c` is consistent over the class of ALL `YMModel` structures
    (finite or infinite!) if and only if it avoids the exact 6 Minimal Unsatisfiable Cores. -/
theorem consistent_iff_musFree (c : Config) : Consistent c ↔ musFree c = true := by
  constructor
  · intro hCon
    cases hm : musFree c with
    | true => rfl
    | false => exact False.elim (not_consistent_of_not_musFree c hm hCon)
  · exact consistent_of_musFree c

/-- **Reiter Hitting-Set Duality**: `c` is consistent iff the set of *dropped* switches
    `{sw | c sw = false}` hits every one of the 6 MUSes. -/
theorem consistent_iff_dropsHitAllMUSes (c : Config) :
    Consistent c ↔ allMUSes.all (fun core => core.any (fun sw => !c sw)) = true := by
  rw [consistent_iff_musFree]
  simp only [musFree, allMUSes, mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
    mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict,
    containsAll, List.all_cons, List.all_nil, List.any_cons, List.any_nil,
    Bool.and_true, Bool.or_false, Bool.not_and, Bool.and_assoc]

/-- Certified decision procedure returning `Verdict (Consistent c)` for EVERY `c`. -/
def decide_consistent (c : Config) : Verdict (Consistent c) :=
  match hm : musFree c with
  | true  => .provable (consistent_of_musFree c hm)
  | false => .refutable (not_consistent_of_not_musFree c hm)

/-! ## Strict Minimality of All 6 MUSes & Exact Kernel Counts (Zero `native_decide`!) -/

def cfgOfList (l : List Switch) : Config := fun sw => l.contains sw

theorem mus_all_strictly_minimal :
    allMUSes.all (fun core =>
      !(musFree (cfgOfList core)) &&
      core.all (fun sw => musFree (cfgOfList (core.erase sw)))) = true := by
  decide

def allSwitches : List Switch :=
  [.A0_noValenceTi, .A1_valencedYi, .A2_flatTiYi, .A3_praxisNeedsValence,
   .A4_immediateUnity, .A5_unobstructedDelay, .A6_knowledgeMonism, .A7_activeLiangzhi,
   .A8_exhaustiveExtGewu, .A9_unseenRealism, .A10_diffLove, .A11_impartialSym]

def switchIdx : Switch → Nat
  | .A0_noValenceTi => 0 | .A1_valencedYi => 1 | .A2_flatTiYi => 2
  | .A3_praxisNeedsValence => 3 | .A4_immediateUnity => 4 | .A5_unobstructedDelay => 5
  | .A6_knowledgeMonism => 6 | .A7_activeLiangzhi => 7 | .A8_exhaustiveExtGewu => 8
  | .A9_unseenRealism => 9 | .A10_diffLove => 10 | .A11_impartialSym => 11

def decodeConfig (mask : Nat) : Config := fun sw =>
  ((mask >>> switchIdx sw) &&& 1) == 1

def enabledCount (c : Config) : Nat :=
  allSwitches.foldr (fun sw acc => (if c sw then 1 else 0) + acc) 0

def enableSwitch (c : Config) (sw : Switch) : Config :=
  fun x => if x == sw then true else c x

/-- Decidable Maximal Consistent Subset (MCS) predicate. -/
def isMCS (c : Config) : Bool :=
  musFree c && allSwitches.all (fun sw => c sw || !(musFree (enableSwitch c sw)))

/-- Semantic characterization of `isMCS`: `c` is consistent, and turning on ANY disabled
    switch breaks consistency over the entire class of `YMModel`s. -/
theorem isMCS_iff_semantic (c : Config) :
    isMCS c = true ↔
      Consistent c ∧ ∀ sw : Switch, c sw = false → ¬ Consistent (enableSwitch c sw) := by
  simp only [isMCS, Bool.and_eq_true, List.all_eq_true, Bool.or_eq_true, Bool.not_eq_true']
  constructor
  · rintro ⟨hm, hmax⟩
    refine ⟨consistent_of_musFree c hm, fun sw hfalse => ?_⟩
    have hmem : sw ∈ allSwitches := by cases sw <;> simp [allSwitches]
    rcases hmax sw hmem with ht | hbad
    · rw [hfalse] at ht; cases ht
    · exact not_consistent_of_not_musFree _ hbad
  · rintro ⟨hcon, hmax⟩
    refine ⟨(consistent_iff_musFree c).mp hcon, fun sw _ => ?_⟩
    cases hs : c sw with
    | true => exact Or.inl rfl
    | false =>
      right
      cases hm : musFree (enableSwitch c sw) with
      | false => rfl
      | true => exact False.elim (hmax sw hs (consistent_of_musFree _ hm))

/-- Exact pair-wise Hamming distance between two 12-switch doctrinal profiles. -/
def hammingDist (c1 c2 : Config) : Nat :=
  allSwitches.foldr (fun sw acc => (if c1 sw != c2 sw then 1 else 0) + acc) 0

/-- Sum a `Nat`-valued predicate over all `2^12 = 4,096` bit-vectors using a factored
    binary tree (`boolSum12`), enabling instant axiom-free kernel verification! -/
def sumBool (f : Bool → Nat) : Nat := f false + f true

def boolSum12 (f : Bool → Bool → Bool → Bool → Bool → Bool →
                   Bool → Bool → Bool → Bool → Bool → Bool → Nat) : Nat :=
  sumBool fun b0 => sumBool fun b1 => sumBool fun b2 => sumBool fun b3 =>
  sumBool fun b4 => sumBool fun b5 => sumBool fun b6 => sumBool fun b7 =>
  sumBool fun b8 => sumBool fun b9 => sumBool fun b10 => sumBool fun b11 =>
    f b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11

def boolCount12 (b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 : Bool) : Nat :=
  (if b0 then 1 else 0) + (if b1 then 1 else 0) + (if b2 then 1 else 0) +
  (if b3 then 1 else 0) + (if b4 then 1 else 0) + (if b5 then 1 else 0) +
  (if b6 then 1 else 0) + (if b7 then 1 else 0) + (if b8 then 1 else 0) +
  (if b9 then 1 else 0) + (if b10 then 1 else 0) + (if b11 then 1 else 0)

def isMCSB (b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 : Bool) : Bool :=
  musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 &&
  (b0 || !(musFreeB true b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11)) &&
  (b1 || !(musFreeB b0 true b2 b3 b4 b5 b6 b7 b8 b9 b10 b11)) &&
  (b2 || !(musFreeB b0 b1 true b3 b4 b5 b6 b7 b8 b9 b10 b11)) &&
  (b3 || !(musFreeB b0 b1 b2 true b4 b5 b6 b7 b8 b9 b10 b11)) &&
  (b4 || !(musFreeB b0 b1 b2 b3 true b5 b6 b7 b8 b9 b10 b11)) &&
  (b5 || !(musFreeB b0 b1 b2 b3 b4 true b6 b7 b8 b9 b10 b11)) &&
  (b6 || !(musFreeB b0 b1 b2 b3 b4 b5 true b7 b8 b9 b10 b11)) &&
  (b7 || !(musFreeB b0 b1 b2 b3 b4 b5 b6 true b8 b9 b10 b11)) &&
  (b8 || !(musFreeB b0 b1 b2 b3 b4 b5 b6 b7 true b9 b10 b11)) &&
  (b9 || !(musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 true b10 b11)) &&
  (b10 || !(musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 true b11)) &&
  (b11 || !(musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 true))

theorem isMCS_eq_isMCSB (c : Config) :
    isMCS c = isMCSB (c .A0_noValenceTi) (c .A1_valencedYi) (c .A2_flatTiYi)
      (c .A3_praxisNeedsValence) (c .A4_immediateUnity) (c .A5_unobstructedDelay)
      (c .A6_knowledgeMonism) (c .A7_activeLiangzhi) (c .A8_exhaustiveExtGewu)
      (c .A9_unseenRealism) (c .A10_diffLove) (c .A11_impartialSym) := by
  simp only [isMCS, isMCSB, allSwitches, List.all_cons, List.all_nil, Bool.and_true,
    musFree_eq_musFreeB, enableSwitch, Bool.and_assoc]
  rfl

def countConsistent : Nat :=
  boolSum12 fun b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 =>
    if musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 then 1 else 0

def countConsistentOfSize (k : Nat) : Nat :=
  boolSum12 fun b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 =>
    if musFreeB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 &&
       (boolCount12 b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 == k)
    then 1 else 0

def countMCS : Nat :=
  boolSum12 fun b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 =>
    if isMCSB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 then 1 else 0

def countMCSOfSize (k : Nat) : Nat :=
  boolSum12 fun b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 =>
    if isMCSB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 &&
       (boolCount12 b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 == k)
    then 1 else 0

/-- **KERNEL-VERIFIED EXACT ATLAS COUNT (`[]` axioms, ZERO `native_decide`!)**:
    Exactly **1,989** of the 4,096 axiom configurations are consistent, and **2,107** are UNSAT. -/
theorem countConsistent_eq : countConsistent = 1989 := by decide

theorem countInconsistent_eq : 4096 - countConsistent = 2107 := by
  rw [countConsistent_eq]

/-- **KERNEL-VERIFIED EXACT MCS COUNT**: Exactly **48** Maximal Consistent Subsets exist:
    **40** of size 8/12 and **8** of size 7/12 (and **0** of any other size)! -/
theorem countMCS_eq : countMCS = 48 := by decide
theorem countMCS_size8_eq : countMCSOfSize 8 = 40 := by decide
theorem countMCS_size7_eq : countMCSOfSize 7 = 8 := by decide

theorem total_configs_eq :
    (boolSum12 fun _ _ _ _ _ _ _ _ _ _ _ _ => 1) = 4096 := by decide

/-! ## Named Historical & Contemporary Scholarly Profiles (Kernel-Verified!) -/

/-- Wang Yangming / Qian Dehong ("四有" stratified Ti–Yong + unity of genuine knowing &
    acting + realism about unseen valley flower + universal *liangzhi* + differential love). -/
def profile_Yangming_QianDehong : Config := cfgOfList
  [.A0_noValenceTi, .A1_valencedYi, .A3_praxisNeedsValence, .A4_immediateUnity,
   .A5_unobstructedDelay, .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]

/-- Radical Wang Ji ("四无": flat Ti=Yi without good/evil in aroused intention;
    must drop BOTH `A1` and `A3` to keep active `liangzhi` + unity consistent!). -/
def profile_WangJi_Siwu : Config := cfgOfList
  [.A0_noValenceTi, .A2_flatTiYi, .A4_immediateUnity,
   .A5_unobstructedDelay, .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]

/-- Zhu Xi (moral-realist / sequential `先知后行`: rejects `A0` no-good-evil substance,
    maintains stratified `未发/已发` (`¬A2`), rejects zero-delay `A4`, keeps `A5, A6, A7, A9, A10`).
    Size 7/12 — note it is NOT maximal because turning on `A2` stays consistent (no `A0`). -/
def profile_ZhuXi_Sequential : Config := cfgOfList
  [.A1_valencedYi, .A3_praxisNeedsValence, .A5_unobstructedDelay, .A6_knowledgeMonism,
   .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]

/-- Donglin / Liu Zongzhou critique (rejects `A0` "neither good nor evil mind-substance"
    to preserve `A1`, `A2` Ti–Yi unity, `A3` concrete praxis, `A4`, `A7`). -/
def profile_Donglin_GoodSubstance : Config := cfgOfList
  [.A1_valencedYi, .A2_flatTiYi, .A3_praxisNeedsValence, .A4_immediateUnity,
   .A5_unobstructedDelay, .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]

/-- Strong Socratic Intellectualism (accepts unity `A4` + monism `A6`, so must reject `A5` akrasia). -/
def profile_Socratic_Intellectualism : Config := cfgOfList
  [.A0_noValenceTi, .A1_valencedYi, .A3_praxisNeedsValence, .A4_immediateUnity,
   .A6_knowledgeMonism, .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]

/-- Berkeleyan Idealist Strawman of *Flowers in the Valley* (drops `A9` unseen realism,
    which allows even exhaustive externalist `A8` to coexist with active `liangzhi` `A7`). -/
def profile_Berkeleyan_Strawman : Config := cfgOfList
  [.A0_noValenceTi, .A1_valencedYi, .A3_praxisNeedsValence, .A4_immediateUnity,
   .A5_unobstructedDelay, .A7_activeLiangzhi, .A8_exhaustiveExtGewu, .A10_diffLove]

/-- Mohist Impartial Care variant (replaces `A10` differential love with `A11` impartial symmetry). -/
def profile_Mohist_Impartial : Config := cfgOfList
  [.A1_valencedYi, .A3_praxisNeedsValence, .A5_unobstructedDelay, .A6_knowledgeMonism,
   .A7_activeLiangzhi, .A9_unseenRealism, .A11_impartialSym]

/-- **Donglin Incompatibility Corollary (`MUS-2`)**: Taking Wang Ji's `Siwu` (`A0, A2, A4, A7`)
    and re-attaching concrete valence-requiring *gewu* praxis (`A3`) is UNSAT. -/
theorem wangJi_plus_praxis_inconsistent :
    ¬ Consistent (cfgOfList [.A0_noValenceTi, .A2_flatTiYi, .A3_praxisNeedsValence,
                             .A4_immediateUnity, .A7_activeLiangzhi, .A9_unseenRealism, .A10_diffLove]) :=
  not_consistent_of_not_musFree _ (by decide)

/-- **Flat Four Sentences Incompatibility (`MUS-1`)**. -/
theorem flat_four_sentences_inconsistent :
    ¬ Consistent (cfgOfList [.A0_noValenceTi, .A1_valencedYi, .A2_flatTiYi,
                             .A3_praxisNeedsValence, .A4_immediateUnity, .A7_activeLiangzhi,
                             .A9_unseenRealism, .A10_diffLove]) :=
  not_consistent_of_not_musFree _ (by decide)

/-- **Bamboo *Gewu* Predicament (`MUS-4`, §318)**: active *liangzhi* + exhaustive externalist
    investigation + unobserved valley flower is UNSAT. -/
theorem bamboo_gewu_predicament_inconsistent :
    ¬ Consistent (cfgOfList [.A1_valencedYi, .A3_praxisNeedsValence, .A5_unobstructedDelay,
                             .A7_activeLiangzhi, .A8_exhaustiveExtGewu, .A9_unseenRealism, .A10_diffLove]) :=
  not_consistent_of_not_musFree _ (by decide)

theorem historical_profiles_all_consistent :
    Consistent profile_Yangming_QianDehong ∧
    Consistent profile_WangJi_Siwu ∧
    Consistent profile_ZhuXi_Sequential ∧
    Consistent profile_Donglin_GoodSubstance ∧
    Consistent profile_Socratic_Intellectualism ∧
    Consistent profile_Berkeleyan_Strawman ∧
    Consistent profile_Mohist_Impartial :=
  ⟨consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide),
   consistent_of_musFree _ (by decide)⟩

/-- `Wang Ji (Siwu)` is strictly maximal (an MCS!) at size 7/12 — one of the 8 size-7 MCSes! -/
theorem wangJi_strictly_maximal_at_seven :
    enabledCount profile_WangJi_Siwu = 7 ∧
    isMCS profile_WangJi_Siwu = true := by
  decide

/-- `Yangming / Qian Dehong (四有)` is strictly maximal at size 8/12 — one of the 40 size-8 MCSes! -/
theorem yangming_strictly_maximal_at_eight :
    enabledCount profile_Yangming_QianDehong = 8 ∧
    isMCS profile_Yangming_QianDehong = true := by
  decide

/-- `Zhu Xi (先知后行)` with stratified *weifa/yifa* (`¬A2`) is consistent at size 7/12 and
    strictly extends to an 8/12 MCS when `A2` is added (since `A0` is off). -/
theorem zhuXi_extends_to_mcs_via_A2 :
    enabledCount profile_ZhuXi_Sequential = 7 ∧
    isMCS profile_ZhuXi_Sequential = false ∧
    isMCS (enableSwitch profile_ZhuXi_Sequential .A2_flatTiYi) = true := by
  decide

/-- Certified pairwise Hamming distances from Wang Yangming (`四有`) to rival profiles. -/
theorem hamming_distances_from_yangming :
    hammingDist profile_Yangming_QianDehong profile_WangJi_Siwu = 3 ∧
    hammingDist profile_Yangming_QianDehong profile_ZhuXi_Sequential = 3 ∧
    hammingDist profile_Yangming_QianDehong profile_Donglin_GoodSubstance = 2 ∧
    hammingDist profile_Yangming_QianDehong profile_Socratic_Intellectualism = 2 ∧
    hammingDist profile_Yangming_QianDehong profile_Berkeleyan_Strawman = 2 ∧
    hammingDist profile_Yangming_QianDehong profile_Mohist_Impartial = 5 := by
  decide

/-- **Exact cardinality bound (no 9-switch theory is consistent)**:
    4 pairwise-disjoint MUSes (`MUS-1, MUS-3, MUS-4, MUS-6`) force ≥ 4 dropped switches! -/
theorem consistent_card_le_eight (c : Config) (h : Consistent c) : enabledCount c ≤ 8 := by
  have hm := (consistent_iff_musFree c).mp h
  simp only [musFree, mus1_Tianquan, mus2_DonglinCritique, mus3_ZhiXingTrilemma,
    mus4_BambooFlowerLiangzhi, mus5_MonismBambooFlower, mus6_LoveConflict,
    containsAll, Bool.and_true, Bool.and_eq_true, Bool.not_eq_true',
    Bool.and_eq_false_iff] at hm
  rcases hm with ⟨⟨⟨⟨⟨hm1, _⟩, hm3⟩, hm4⟩, _⟩, hm6⟩
  have d1 : (if c .A0_noValenceTi then 1 else 0) + (if c .A1_valencedYi then 1 else 0) +
            (if c .A2_flatTiYi then 1 else 0) ≤ 2 := by
    cases h0 : c .A0_noValenceTi <;> cases h1 : c .A1_valencedYi <;> cases h2 : c .A2_flatTiYi <;> simp_all
  have d3 : (if c .A4_immediateUnity then 1 else 0) + (if c .A5_unobstructedDelay then 1 else 0) +
            (if c .A6_knowledgeMonism then 1 else 0) ≤ 2 := by
    cases h4 : c .A4_immediateUnity <;> cases h5 : c .A5_unobstructedDelay <;> cases h6 : c .A6_knowledgeMonism <;> simp_all
  have d4 : (if c .A7_activeLiangzhi then 1 else 0) + (if c .A8_exhaustiveExtGewu then 1 else 0) +
            (if c .A9_unseenRealism then 1 else 0) ≤ 2 := by
    cases h7 : c .A7_activeLiangzhi <;> cases h8 : c .A8_exhaustiveExtGewu <;> cases h9 : c .A9_unseenRealism <;> simp_all
  have d6 : (if c .A10_diffLove then 1 else 0) + (if c .A11_impartialSym then 1 else 0) ≤ 1 := by
    cases h10 : c .A10_diffLove <;> cases h11 : c .A11_impartialSym <;> simp_all
  have dA3 : (if c .A3_praxisNeedsValence then 1 else 0) ≤ 1 := by
    cases c .A3_praxisNeedsValence <;> decide
  unfold enabledCount allSwitches
  simp only [List.foldr_cons, List.foldr_nil]
  omega

/-- Every MCS has cardinality strictly `7` or `8` (proved across all 4,096 configs!). -/
theorem mcs_card_seven_or_eight (c : Config) (h : isMCS c = true) :
    enabledCount c = 7 ∨ enabledCount c = 8 := by
  have hAll : ∀ b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 : Bool,
      isMCSB b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 = true →
      boolCount12 b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 = 7 ∨
      boolCount12 b0 b1 b2 b3 b4 b5 b6 b7 b8 b9 b10 b11 = 8 := by
    decide
  rw [isMCS_eq_isMCSB] at h
  have hcnt : enabledCount c = boolCount12 (c .A0_noValenceTi) (c .A1_valencedYi) (c .A2_flatTiYi)
      (c .A3_praxisNeedsValence) (c .A4_immediateUnity) (c .A5_unobstructedDelay)
      (c .A6_knowledgeMonism) (c .A7_activeLiangzhi) (c .A8_exhaustiveExtGewu)
      (c .A9_unseenRealism) (c .A10_diffLove) (c .A11_impartialSym) := by
    unfold enabledCount allSwitches boolCount12
    simp only [List.foldr_cons, List.foldr_nil]
    omega
  rw [hcnt]
  exact hAll _ _ _ _ _ _ _ _ _ _ _ _ h

/-- **M7 Pure Gold Orthogonality Theorem** (《传习录》精金喻 §99): `canonicalModel` exhibits
    two sages of identical maximal purity (100 = 足色纯乎天理) whose capacities strictly differ
    (Yao 10,000 vs. Yan Hui 5,000). -/
theorem pure_gold_orthogonality :
    ∃ (m : YMModel) (a b : m.Agent),
      CoreBackground m ∧ m.isSage a ∧ m.isSage b ∧
      m.purity a = m.purity b ∧ m.capacity a ≠ m.capacity b :=
  ⟨canonicalModel profile_Yangming_QianDehong, .yao, .yanHui,
   canonicalModel_bg _, rfl, rfl, rfl, by decide⟩

end YangmingLean
