/-
  YangmingLean v1.0.0 — Philological Translation & Modeling-Decision Sensitivity Audit
  Audits rival translation glosses side-by-side over shared neutral carriers so modeling
  decisions remain explicit and machine-checked rather than silently hard-coded:
    1. `格物` (*Ge Wu*, §7, §133, §318): Zhu Xi ("investigate"), Yangming ("rectify"), Sima Guang ("ward off").
    2. `亲民` vs. `新民` (*Qin Min* vs. *Xin Min*, §1 & *Daxuewen*): symmetric vs. asymmetric relation.
    3. `心即理` vs. `心与理` vs. `五伯` (*Five Hegemons*, §3, §32, §33, §321).
  SPDX-License-Identifier: Apache-2.0
-/

namespace YangmingLean.TranslationAudit

/-! ## 1. Three Rival Glosses of `格物` (*Ge Wu*) -/

structure GewuLexModel where
  Thing : Type
  Intention : Type
  externalThing : Thing → Prop
  exhausted     : Thing → Prop
  engaged       : Thing → Prop
  rectified     : Intention → Prop
  hasAffair     : Intention → Thing → Prop
  attainsZhi    : Prop

/-- Zhu Xi gloss (`格 = 至/穷`): attaining knowledge requires exhausting external things. -/
def Gloss_ZhuXi_Investigate (m : GewuLexModel) : Prop :=
  m.attainsZhi → ∀ o, m.externalThing o → m.exhausted o

/-- Wang Yangming gloss (`格 = 正`, §7/§318): attaining knowledge requires rectifying aroused
    intentions (compatible with unexhausted external things!). -/
def Gloss_Yangming_Rectify (m : GewuLexModel) : Prop :=
  m.attainsZhi ↔ ∀ i, m.rectified i

/-- Sima Guang gloss (`格 = 捍御`, rejecting external contact): attaining knowledge requires
    disengaging from all external things. -/
def Gloss_SimaGuang_WardOff (m : GewuLexModel) : Prop :=
  m.attainsZhi → ∀ o, m.externalThing o → ¬ m.engaged o

/-- Pairwise strict independence: all three glosses yield genuinely distinct theorem sets
    when `attainsZhi` holds over inhabited external things (Yangming ≠ Zhu Xi,
    Yangming ≠ Sima Guang, Zhu Xi ≠ Sima Guang, Sima Guang ≠ Zhu Xi, and
    `ZhuXi ∧ SimaGuang ⊬ Yangming`). -/
theorem gewu_three_glosses_distinct :
    (∃ m, Gloss_Yangming_Rectify m ∧ m.attainsZhi ∧ ¬ Gloss_ZhuXi_Investigate m) ∧
    (∃ m, Gloss_Yangming_Rectify m ∧ Gloss_ZhuXi_Investigate m ∧ m.attainsZhi ∧ ¬ Gloss_SimaGuang_WardOff m) ∧
    (∃ m, Gloss_SimaGuang_WardOff m ∧ m.attainsZhi ∧ ¬ Gloss_ZhuXi_Investigate m) ∧
    (∃ m, Gloss_ZhuXi_Investigate m ∧ Gloss_SimaGuang_WardOff m ∧ m.attainsZhi ∧ ¬ Gloss_Yangming_Rectify m) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Yangming holds (rectified intention, engaged with unexhausted bamboo), Zhu Xi fails
    let m1 : GewuLexModel := {
      Thing := Unit, Intention := Unit,
      externalThing := fun _ => True, exhausted := fun _ => False,
      engaged := fun _ => True, rectified := fun _ => True,
      hasAffair := fun _ _ => True, attainsZhi := True
    }
    exact ⟨m1, ⟨fun _ _ => trivial, fun _ => trivial⟩, trivial, fun hZ => hZ trivial () trivial⟩
  · -- Yangming and Zhu Xi hold while active engagement ("事上磨练") refutes Sima Guang
    let m2 : GewuLexModel := {
      Thing := Unit, Intention := Unit,
      externalThing := fun _ => True, exhausted := fun _ => True,
      engaged := fun _ => True, rectified := fun _ => True,
      hasAffair := fun _ _ => True, attainsZhi := True
    }
    exact ⟨m2, ⟨fun _ _ => trivial, fun _ => trivial⟩, fun _ _ _ => trivial, trivial,
           fun hS => hS trivial () trivial trivial⟩
  · -- Sima Guang holds (disengaged from unexhausted things), Zhu Xi fails
    let m3 : GewuLexModel := {
      Thing := Unit, Intention := Unit,
      externalThing := fun _ => True, exhausted := fun _ => False,
      engaged := fun _ => False, rectified := fun _ => True,
      hasAffair := fun _ _ => False, attainsZhi := True
    }
    exact ⟨m3, fun _ _ _ he => he, trivial, fun hZ => hZ trivial () trivial⟩
  · -- Both Zhu Xi and Sima Guang externally satisfied while intention stays unrectified
    let m4 : GewuLexModel := {
      Thing := Unit, Intention := Unit,
      externalThing := fun _ => True, exhausted := fun _ => True,
      engaged := fun _ => False, rectified := fun _ => False,
      hasAffair := fun _ _ => False, attainsZhi := True
    }
    exact ⟨m4, fun _ _ _ => trivial, fun _ _ _ he => he, trivial, fun hY => hY.mp trivial ()⟩

/-! ## 2. `亲民` (Wang Yangming, *Ancient Text Daxue*) vs. `新民` (Zhu Xi, *Daxue Zhangju*) -/

structure PeopleModel where
  Person : Type
  rel : Person → Person → Prop    -- civic/moral relation (loving-kinship vs. top-down renovating)
  rank : Person → Nat

/-- *Qinmin* (`亲民`, filial/one-body kinship): reflexive & symmetric mutual bond. -/
def Read_QinMin (m : PeopleModel) : Prop :=
  (∀ x, m.rel x x) ∧ (∀ x y, m.rel x y → m.rel y x) ∧ (∃ x y, x ≠ y ∧ m.rel x y)

/-- *Xinmin* (`新民`, strict top-down renovation): asymmetric (higher moral exemplar renews lower). -/
def Read_XinMin (m : PeopleModel) : Prop :=
  (∀ x y, m.rel x y → m.rank x > m.rank y) ∧ (∃ x y, m.rel x y)

theorem qinmin_xinmin_incompatible (m : PeopleModel) :
    ¬ (Read_QinMin m ∧ Read_XinMin m) := by
  rintro ⟨⟨hRef, _, ⟨x, _, _, _⟩⟩, ⟨hGt, _⟩⟩
  exact absurd (hGt x x (hRef x)) (Nat.lt_irrefl _)

theorem qinmin_xinmin_both_consistent :
    (∃ m, Read_QinMin m) ∧ (∃ m, Read_XinMin m) := by
  refine ⟨?_, ?_⟩
  · exact ⟨⟨Bool, fun _ _ => True, fun _ => 0⟩,
           fun _ => trivial, fun _ _ _ => trivial, ⟨true, false, by decide, trivial⟩⟩
  · exact ⟨⟨Bool, fun x y => x = true ∧ y = false, fun b => if b then 1 else 0⟩,
           fun _ _ ⟨hx, hy⟩ => by subst hx; subst hy; decide, ⟨true, false, rfl, rfl⟩⟩

/-! ## 3. *Xin ji Li* (`心即理`) vs. *Xin yu Li* (`心与理`) & the Five Hegemons (`五伯`, §321) -/

structure ActionPrincipleModel where
  Deed : Type
  extConform  : Deed → Prop   -- outward propriety ("外面做得好看", e.g., 攘夷狄、尊周室)
  pureMind    : Deed → Prop   -- purity of heart ("纯乎天理、无私心")
  trulyRight  : Deed → Prop   -- accords with Principle ("当理 / 王道之真")

/-- Yangming (§321): an act accords with Principle (`当理`) iff outward appropriateness AND
    pure, unselfish mind concur ("此心在物则为理"). -/
def Read_WangDao_XinJiLi (m : ActionPrincipleModel) : Prop :=
  ∀ d, m.trulyRight d ↔ (m.extConform d ∧ m.pureMind d)

/-- Externalist / Hegemon evaluation criticized in §321 ("人却说他做得当理，只心有未纯"):
    splits mind and principle so external conformity alone suffices for `trulyRight`. -/
def Read_ExternalConformity (m : ActionPrincipleModel) : Prop :=
  ∀ d, m.trulyRight d ↔ m.extConform d

/-- The Five Hegemons (`五伯`) witness: outwardly conforms (`extConform`), selfish motive
    (`¬ pureMind`), proving `Read_WangDao_XinJiLi` denies `trulyRight` while externalism affirms it! -/
theorem five_hegemons_separation :
    (∀ m d, Read_WangDao_XinJiLi m → m.extConform d → ¬ m.pureMind d → ¬ m.trulyRight d) ∧
    (∃ m d, Read_ExternalConformity m ∧ m.extConform d ∧ ¬ m.pureMind d ∧ m.trulyRight d) := by
  refine ⟨fun m d hW _ hnp htr => hnp (hW d |>.mp htr).2, ?_⟩
  exact ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True⟩, (),
         fun _ => Iff.rfl, trivial, id, trivial⟩

/-- §33 Cheng-Zhu vs. Yangming: `"心即性，性即理"` entails mind-principle identity directly,
    whereas treating `心` and `理` as merely correlated leaves open mind-independent principles. -/
structure XinXingLiModel where
  Entity : Type
  isXin  : Entity → Prop
  isXing : Entity → Prop
  isLi   : Entity → Prop

def XinEqXing (m : XinXingLiModel) : Prop := ∀ e, m.isXin e ↔ m.isXing e
def XingEqLi  (m : XinXingLiModel) : Prop := ∀ e, m.isXing e ↔ m.isLi e
def XinEqLi   (m : XinXingLiModel) : Prop := ∀ e, m.isXin e ↔ m.isLi e

theorem xin_ji_li_from_xing (m : XinXingLiModel)
    (h1 : XinEqXing m) (h2 : XingEqLi m) : XinEqLi m :=
  fun e => (h1 e).trans (h2 e)

theorem xing_ji_li_alone_insufficient :
    ∃ m : XinXingLiModel, XingEqLi m ∧ (∀ e, m.isXin e → m.isXing e) ∧ ¬ XinEqLi m := by
  let m : XinXingLiModel := {
    Entity := Bool
    isXin := fun e => e = true
    isXing := fun _ => True
    isLi := fun _ => True
  }
  exact ⟨m, fun _ => Iff.rfl, fun _ _ => trivial, fun hEq => Bool.false_ne_true ((hEq false).mpr trivial)⟩

end YangmingLean.TranslationAudit
