/-
  YangmingLean v1.0.0 — Track 2 (`T2_MIN_BRIDGE`): Proof-Free Specification Module
  Contains ONLY context types and `B49..B66` `{Base, Target, NonTriv, Sec, Over}` predicates.
  Reference bridges (`B*_Bridge`) and reference proofs (`ym_*_needed`, `ym_*_noncirc`, `ym_*`)
  live exclusively in `T2_MinBridge.lean` so candidate stubs NEVER see the reference bridge!
  Coverage across all 8 modules: M1(2), M2(2), M3(3), M4(2), M5(3), M6(2), M7(2), M8(2) = 18.
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Core.Certificate
import YangmingLean.Core.Unified
import YangmingLean.Core.ModalEpistemic
import YangmingLean.Core.CultivationDynamics
import YangmingLean.Core.TranslationAudit

namespace YangmingLean.Bench.T2

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit

/-! ## M1 (*Xin ji Li*, 2 tasks: 0049–0050) -/

/-- YM-M1-T2-0049: §33 Bridging `性即理` (`XingEqLi`) to `isXin ⊆ isLi` with converse `isXing ⊆ isXin`. -/
def B49_Base (m : XinXingLiModel) : Prop := XingEqLi m
def B49_Target (m : XinXingLiModel) : Prop := ∀ e, m.isXin e → m.isLi e
def B49_NonTriv (m : XinXingLiModel) : Prop := (∃ e, m.isXin e) ∧ (∃ e, ¬ m.isXin e)
def B49_Sec (m : XinXingLiModel) : Prop := ∀ e, m.isXing e → m.isXin e
def B49_Over (m : XinXingLiModel) : Prop := ∀ e, m.isXin e

/-- YM-M1-T2-0050: §321 Bridging outward conformity (`extConform`) to `trulyRight` without externalism. -/
structure DeedCtx where
  m : ActionPrincipleModel
  d : m.Deed

def B50_Base (c : DeedCtx) : Prop :=
  (∀ d, c.m.extConform d → c.m.pureMind d → c.m.trulyRight d) ∧ c.m.extConform c.d
def B50_Target (c : DeedCtx) : Prop := c.m.trulyRight c.d
def B50_NonTriv (c : DeedCtx) : Prop := ∃ d', c.m.extConform d' ∧ ¬ c.m.pureMind d'
def B50_Sec (c : DeedCtx) : Prop := c.m.pureMind c.d ∧ c.m.extConform c.d
def B50_Over (c : DeedCtx) : Prop := ∀ d', c.m.trulyRight d'

/-! ## M2 (*Flowers in the Valley*, 2 tasks: 0051–0052) -/

/-- YM-M2-T2-0051: §275 Bridging existence of a flower to phenomenal manifestation without Berkeley. -/
structure FlowerCtx where
  m : FlowerModel
  o : m.Obj

def B51_Base (c : FlowerCtx) : Prop :=
  (∀ o, c.m.existsObj o → c.m.attended o → c.m.manifest o) ∧ c.m.existsObj c.o
def B51_Target (c : FlowerCtx) : Prop := c.m.manifest c.o
def B51_NonTriv (c : FlowerCtx) : Prop := ∃ o', c.m.existsObj o' ∧ ¬ c.m.attended o'
def B51_Sec (c : FlowerCtx) : Prop := c.m.attended c.o
def B51_Over (c : FlowerCtx) : Prop := Read_Berkeleyan c.m

/-- YM-M2-T2-0052: §275 Bridging `Read_Manifestation` to knowability of manifest objects & all existing objects without Berkeley. -/
def B52_Base (m : FlowerModel) : Prop := Read_Manifestation m
def B52_Target (m : FlowerModel) : Prop := ∀ o, m.manifest o → m.knowable o
def B52_NonTriv (m : FlowerModel) : Prop := ∃ o, m.existsObj o ∧ ¬ m.attended o
def B52_Sec (m : FlowerModel) : Prop := ∀ o, m.existsObj o → m.knowable o
def B52_Over (m : FlowerModel) : Prop := Read_Berkeleyan m

/-! ## M3 (*Unity of Knowledge & Action*, 3 tasks: 0053–0055) -/

/-- YM-M3-T2-0053: §5 Bridging `infoKnow` under `CoreBackground ∧ A4` to action onset and active *liangzhi*. -/
def B53_Base (m : YMModel) : Prop :=
  CoreBackground m ∧ switchProp m .A4_immediateUnity ∧ ∃ t n, m.infoKnow t n ∧ ¬ m.obscured t
def B53_Target (m : YMModel) : Prop := ∃ t n, m.actsOn t n
def B53_NonTriv (m : YMModel) : Prop := ∃ o, m.existsObj o ∧ ¬ m.attended o
def B53_Sec (m : YMModel) : Prop := switchProp m .A7_activeLiangzhi
def B53_Over (m : YMModel) : Prop := ∃ t n, m.extSuccess t n

/-- YM-M3-T2-0054: Huang (2017) — bridging `knowThat ∧ knowHow` to `acts` under `Read_KnowingTo`. -/
structure MoralCtx where
  m : MoralKnowModel
  x : m.Act

def B54_Base (c : MoralCtx) : Prop := Read_KnowingTo c.m ∧ c.m.knowThat c.x ∧ c.m.knowHow c.x
def B54_Target (c : MoralCtx) : Prop := c.m.acts c.x
def B54_NonTriv (c : MoralCtx) : Prop := ∃ y, c.m.knowThat y ∧ ¬ c.m.acts y
def B54_Sec (c : MoralCtx) : Prop := c.m.knowTo c.x ∧ c.m.knowThat c.x
def B54_Over (c : MoralCtx) : Prop := ∀ y, c.m.acts y

/-- YM-M3-T2-0055: Lederman (2022) / §5 — bridging `believe ∧ acquainted` to `responds` and `GenuineAcquaintance`. -/
structure IntroCtx where
  m : IntrospectiveModel
  x : m.Item

def B55_Base (c : IntroCtx) : Prop := SmellAnalogyLaw c.m ∧ c.m.believe c.x ∧ c.m.acquainted c.x
def B55_Target (c : IntroCtx) : Prop := c.m.responds c.x
def B55_NonTriv (c : IntroCtx) : Prop := ∃ y, c.m.believe y ∧ ¬ c.m.unblocked y ∧ ¬ c.m.responds y
def B55_Sec (c : IntroCtx) : Prop := GenuineAcquaintance c.m c.x
def B55_Over (c : IntroCtx) : Prop := ∀ y, c.m.responds y

/-! ## M4 (*Gewu & Bamboo*, 2 tasks: 0056–0057) -/

/-- YM-M4-T2-0056: §318 Bridging Yangming rectification sufficiency with unexhausted bamboo to `attainsZhi`. -/
def B56_Base (m : GewuLexModel) : Prop :=
  ((∀ i, m.rectified i) → m.attainsZhi) ∧ ∃ o, m.externalThing o ∧ ¬ m.exhausted o
def B56_Target (m : GewuLexModel) : Prop := m.attainsZhi
def B56_NonTriv (m : GewuLexModel) : Prop := ∃ o, m.externalThing o ∧ m.engaged o
def B56_Sec (m : GewuLexModel) : Prop := (∀ i, m.rectified i) ∧ ¬ Gloss_ZhuXi_Investigate m
def B56_Over (m : GewuLexModel) : Prop := ∀ o, m.externalThing o → m.exhausted o

/-- YM-M4-T2-0057: §133 Bridging `ZhuXiTemporal` knowing at `t=0` to action at `t=1`. -/
structure TempCtx where
  m : TemporalCultModel
  n : m.Norm

def B57_Base (c : TempCtx) : Prop := ZhuXiTemporal c.m ∧ c.m.know 0 c.n
def B57_Target (c : TempCtx) : Prop := c.m.act 1 c.n
def B57_NonTriv (c : TempCtx) : Prop := ¬ c.m.act 0 c.n
def B57_Sec (c : TempCtx) : Prop := c.m.know 1 c.n ∧ ¬ c.m.obscured 1
def B57_Over (c : TempCtx) : Prop := c.m.extSuccess 1 c.n

/-! ## M5 (*Extension of Liangzhi*, 3 tasks: 0058–0060) -/

/-- YM-M5-T2-0058: Bridging arbitrary Kripke frame `K` to conscience consistency `AxiomD` AND factivity `AxiomT`. -/
def B58_Base (F : EpistemicFrame) : Prop := IsK F
def B58_Target (F : EpistemicFrame) : Prop := AxiomD F
def B58_NonTriv (F : EpistemicFrame) : Prop := ∃ w u : F.World, w ≠ u ∧ F.acc w u
def B58_Sec (F : EpistemicFrame) : Prop := AxiomT F
def B58_Over (F : EpistemicFrame) : Prop := Axiom5 F

/-- YM-M5-T2-0059: Bridging `IsK` to positive introspection `Axiom4` AND factivity `AxiomT` without forcing `AxiomB`. -/
def B59_Base (F : EpistemicFrame) : Prop := IsK F
def B59_Target (F : EpistemicFrame) : Prop := Axiom4 F
def B59_NonTriv (F : EpistemicFrame) : Prop := ∃ w u : F.World, F.acc w u ∧ ¬ F.acc u w
def B59_Sec (F : EpistemicFrame) : Prop := AxiomT F
def B59_Over (F : EpistemicFrame) : Prop := AxiomB F

/-- YM-M5-T2-0060: §227 Bridging `NormativeOmniscience` to `sageKnows f` without encyclopedic omniscience. -/
structure FactCtx where
  m : SageKnowModel
  f : m.Fact

def B60_Base (c : FactCtx) : Prop := NormativeOmniscience c.m
def B60_Target (c : FactCtx) : Prop := c.m.sageKnows c.f
def B60_NonTriv (c : FactCtx) : Prop := ∃ g, c.m.isEmpiricalDetail g ∧ ¬ c.m.sageKnows g
def B60_Sec (c : FactCtx) : Prop := ∃ h, c.m.isHeavenlyPrinciple h ∧ c.m.sageKnows h
def B60_Over (c : FactCtx) : Prop := EncyclopedicOmniscience c.m

/-! ## M6 (*Tianquan Four Sentences*, 2 tasks: 0061–0062) -/

/-- YM-M6-T2-0061: §315 Tianquan stratification bridge — from `CoreBackground` to `A0 ∧ A1`
    with strict `Ti/Yi` disjointness and effective *gewu* praxis (`cultivate` & `remove`). -/
def B61_Base (m : YMModel) : Prop := CoreBackground m
def B61_Target (m : YMModel) : Prop := switchProp m .A0_noValenceTi ∧ switchProp m .A1_valencedYi
def B61_NonTriv (m : YMModel) : Prop := ∃ s1 s2 s3, m.isTi s1 ∧ m.isYi s2 ∧ m.isYi s3 ∧ s1 ≠ s2 ∧ s2 ≠ s3
def B61_Sec (m : YMModel) : Prop :=
  (∀ s, m.isTi s → ¬ m.isYi s) ∧ (∃ s, m.cultivate s) ∧ (∃ s, m.remove s)
def B61_Over (m : YMModel) : Prop := ∀ s, m.isYi s → ¬ m.good s ∧ ¬ m.evil s

/-- YM-M6-T2-0062: §315 Bridging `LearnerState` to 1-step *Siyou* purity AND eternal *Siwu* invariance. -/
def B62_Base (_ : LearnerState) : Prop := True
def B62_Target (s : LearnerState) : Prop := isPure (iterStep stepSiyou 1 s)
def B62_NonTriv (s : LearnerState) : Prop := iterStep stepSiwu 10 s = s
def B62_Sec (s : LearnerState) : Prop :=
  (∀ t, isPure (iterStep stepSiwu t s)) ∧ (∀ t, iterStep stepSiwu t s = iterStep stepSiyou t s)
def B62_Over (s : LearnerState) : Prop := s.habit > 0

/-! ## M7 (*Pure Gold Analogy*, 2 tasks: 0063–0064) -/

/-- YM-M7-T2-0063: §99 Bridging an ingot pair to equal purity (`purityEq`) with pure-gold mixing preservation. -/
structure IngotPair where
  a : Ingot
  b : Ingot

def B63_Base (_ : IngotPair) : Prop := True
def B63_Target (p : IngotPair) : Prop := p.a.purityEq p.b
def B63_NonTriv (p : IngotPair) : Prop := p.a.totalMass ≠ p.b.totalMass
def B63_Sec (p : IngotPair) : Prop := (p.a.mix p.b).isPureGold
def B63_Over (p : IngotPair) : Prop := p.a.totalMass = p.b.totalMass

/-- YM-M7-T2-0064: §99 Bridging an ingot to conditional refining purity gain AND active mass-decreasing slag burn. -/
def B64_Base (_ : Ingot) : Prop := True
def B64_Target (a : Ingot) : Prop :=
  a.impurity > 0 → ∃ hg : a.pureGold > 0, a.purityLt (a.refineOnce hg)
def B64_NonTriv (a : Ingot) : Prop := a.impurity ≥ 2
def B64_Sec (a : Ingot) : Prop :=
  a.impurity > 0 ∧ ∃ hg : a.pureGold > 0, (a.refineOnce hg).totalMass < a.totalMass
def B64_Over (a : Ingot) : Prop := ∃ hg : a.pureGold > 0, (a.refineOnce hg).isPureGold

/-! ## M8 (*One Body & Graded Care*, 2 tasks: 0065–0066) -/

/-- YM-M8-T2-0065: §276 Bridging `UniversalCare` to saving parent over stranger under scarcity. -/
def B65_Base (s : CareScheme) : Prop := UniversalCare s
def B65_Target (s : CareScheme) : Prop := savesFirst s .parent .stranger
def B65_NonTriv (s : CareScheme) : Prop := SelfParentEqual s
def B65_Sec (s : CareScheme) : Prop := s.care .parent ≥ 5 ∧ ¬ MohistFlat s
def B65_Over (s : CareScheme) : Prop := Egoist s

/-- YM-M8-T2-0066: §276 Bridging `UniversalCare` to anti-egoism (`¬ Egoist`) with mutual self–parent balance. -/
def B66_Base (s : CareScheme) : Prop := UniversalCare s
def B66_Target (s : CareScheme) : Prop := ¬ Egoist s
def B66_NonTriv (s : CareScheme) : Prop := GradedTriage s
def B66_Sec (s : CareScheme) : Prop := s.care .self ≥ s.care .parent
def B66_Over (s : CareScheme) : Prop := MohistFlat s

end YangmingLean.Bench.T2
