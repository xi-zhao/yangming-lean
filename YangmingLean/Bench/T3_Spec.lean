/-
  YangmingLean v1.0.0 — Track 3 (`T3_COMPETING_READING`): Proof-Free Specification Module
  Contains ONLY neutral signatures and `R67_*`..`R84_*` reading predicates (ZERO proofs).
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Core.Certificate
import YangmingLean.Core.Unified
import YangmingLean.Core.ModalEpistemic
import YangmingLean.Core.CultivationDynamics
import YangmingLean.Core.TranslationAudit

namespace YangmingLean.Bench.T3

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit


/-! ## M1 (*Xin ji Li*, 2 tasks: 0067–0068) -/

/-- YM-M1-T3-0067: §33 Yangming (`心即理`) vs. Cheng-Zhu (`心与理`, allowing `isLi` outside `isXin`). -/
def R67_NonTriv (m : XinXingLiModel) : Prop := ∃ e, m.isXin e
def R67_Disputed (m : XinXingLiModel) : Prop := XinEqLi m
def R67_Consensus (m : XinXingLiModel) : Prop := XingEqLi m
def R67_ReadA (m : XinXingLiModel) : Prop := XinEqXing m ∧ XingEqLi m
def R67_ReadB (m : XinXingLiModel) : Prop := (∀ e, m.isXin e → m.isXing e) ∧ XingEqLi m

/-- YM-M1-T3-0068: §321 Wangdao (`王道之真`) vs. Five Hegemons externalism (`伯道之伪`). -/
def R68_NonTriv (m : ActionPrincipleModel) : Prop :=
  (∃ d, m.extConform d ∧ m.pureMind d) ∧ (∃ d, m.extConform d ∧ ¬ m.pureMind d)
def R68_Disputed (m : ActionPrincipleModel) : Prop :=
  ∀ d, m.extConform d → ¬ m.pureMind d → ¬ m.trulyRight d
def R68_Consensus (m : ActionPrincipleModel) : Prop :=
  ∀ d, m.extConform d → m.pureMind d → m.trulyRight d
def R68_ReadA (m : ActionPrincipleModel) : Prop := Read_WangDao_XinJiLi m
def R68_ReadB (m : ActionPrincipleModel) : Prop := Read_ExternalConformity m

/-! ## M2 (*Flowers in the Valley*, 2 tasks: 0069–0070) -/

/-- YM-M2-T3-0069: §275 Berkeleyan idealism (`esse est percipi`) vs. phenomenological manifestation. -/
def R69_NonTriv (m : FlowerModel) : Prop := ∃ o, m.existsObj o
def R69_Disputed (m : FlowerModel) : Prop := Read_Berkeleyan m
def R69_Consensus (m : FlowerModel) : Prop := ∀ o, m.manifest o → m.existsObj o ∧ m.attended o
def R69_ReadA (m : FlowerModel) : Prop := Read_Berkeleyan m ∧ Read_Manifestation m
def R69_ReadB (m : FlowerModel) : Prop := Read_Manifestation m

/-- YM-M2-T3-0070: §275 Epistemic correlationism vs. robust unknowable realism (both satisfying manifestation). -/
def R70_NonTriv (m : FlowerModel) : Prop := ∃ o, m.existsObj o ∧ ¬ m.attended o
def R70_Disputed (m : FlowerModel) : Prop := Read_Correlationist m
def R70_Consensus (m : FlowerModel) : Prop := Read_Manifestation m
def R70_ReadA (m : FlowerModel) : Prop := Read_Correlationist m ∧ Read_Manifestation m
def R70_ReadB (m : FlowerModel) : Prop := Read_Manifestation m

/-! ## M3 (*Unity of Knowledge & Action*, 3 tasks: 0071–0073) -/

/-- YM-M3-T3-0071: §5 Wang Yangming (`知行合一`) vs. Zhu Xi (`先知后行`) — diverge at `t=0`,
    converge identically at the asymptotic sage limit (`t ≥ T + 1`)! -/
def R71_NonTriv (m : TemporalCultModel) : Prop := ∃ n, m.know 0 n ∧ ¬ m.obscured 0
def R71_Disputed (m : TemporalCultModel) : Prop := ∀ t n, m.know t n → ¬ m.obscured t → m.act t n
def R71_Consensus (m : TemporalCultModel) : Prop := SageLimitConsensus m
def R71_ReadA (m : TemporalCultModel) : Prop := YangmingTemporal m
def R71_ReadB (m : TemporalCultModel) : Prop := ZhuXiTemporal m

/-- YM-M3-T3-0072: Huang (2017) — intellectualist `Knowing-That` vs. skill-based `Knowing-How`. -/
def R72_NonTriv (m : MoralKnowModel) : Prop := ∃ x, m.knowThat x
def R72_Disputed (m : MoralKnowModel) : Prop := Read_KnowingThat m
def R72_Consensus (m : MoralKnowModel) : Prop := Read_KnowingHow m
def R72_ReadA (m : MoralKnowModel) : Prop := Read_KnowingThat m
def R72_ReadB (m : MoralKnowModel) : Prop := Read_KnowingHow m

/-- YM-M3-T3-0073: Huang (2017) — skill-based `Knowing-How` vs. motivational `Knowing-To`. -/
def R73_NonTriv (m : MoralKnowModel) : Prop := ∃ x, m.knowThat x ∧ m.knowHow x
def R73_Disputed (m : MoralKnowModel) : Prop := Read_KnowingHow m
def R73_Consensus (m : MoralKnowModel) : Prop := ∀ x, m.knowTo x → m.acts x
def R73_ReadA (m : MoralKnowModel) : Prop := Read_KnowingHow m ∧ ∀ x, m.knowTo x → m.knowThat x ∧ m.knowHow x
def R73_ReadB (m : MoralKnowModel) : Prop := Read_KnowingTo m

/-! ## M4 (*Gewu & Qinmin*, 3 tasks: 0074–0076) -/

/-- YM-M4-T3-0074: §318 Zhu Xi *Gewu* (`穷至事物之理`) vs. Yangming *Gewu* (`正意`). -/
def R74_NonTriv (m : GewuLexModel) : Prop := ∃ o, m.externalThing o
def R74_Disputed (m : GewuLexModel) : Prop := (∃ o, m.externalThing o ∧ ¬ m.exhausted o) → ¬ m.attainsZhi
def R74_Consensus (m : GewuLexModel) : Prop :=
  (∀ o, m.externalThing o → m.exhausted o) → (∀ i, m.rectified i) → m.attainsZhi
def R74_ReadA (m : GewuLexModel) : Prop :=
  Gloss_ZhuXi_Investigate m ∧ ((∀ o, m.externalThing o → m.exhausted o) → m.attainsZhi)
def R74_ReadB (m : GewuLexModel) : Prop := Gloss_Yangming_Rectify m

/-- YM-M4-T3-0075: §318 Sima Guang *Gewu* (`捍御外物`) vs. Yangming *Gewu* (`事上磨练`). -/
def R75_NonTriv (m : GewuLexModel) : Prop := ∃ o, m.externalThing o
def R75_Disputed (m : GewuLexModel) : Prop := (∃ o, m.externalThing o ∧ m.engaged o) → ¬ m.attainsZhi
def R75_Consensus (m : GewuLexModel) : Prop :=
  (∀ o, m.externalThing o → ¬ m.engaged o) → (∀ i, m.rectified i) → m.attainsZhi
def R75_ReadA (m : GewuLexModel) : Prop :=
  Gloss_SimaGuang_WardOff m ∧ ((∀ o, m.externalThing o → ¬ m.engaged o) → m.attainsZhi)
def R75_ReadB (m : GewuLexModel) : Prop := Gloss_Yangming_Rectify m

/-- YM-M4-T3-0076: §1 Yangming `亲民` (*Ancient Text Daxue*) vs. Zhu Xi `新民` (*Daxue Zhangju*). -/
def R76_NonTriv (m : PeopleModel) : Prop := ∃ x y, x ≠ y ∧ m.rel x y
def R76_Disputed (m : PeopleModel) : Prop := ∀ x y, m.rel x y → m.rel y x
def R76_Consensus (m : PeopleModel) : Prop := ∃ x y, m.rel x y
def R76_ReadA (m : PeopleModel) : Prop := Read_QinMin m
def R76_ReadB (m : PeopleModel) : Prop := Read_XinMin m

/-! ## M5 (*Extension of Liangzhi*, 2 tasks: 0077–0078) -/

/-- YM-M5-T3-0077: Modal `S5` (infallible negative introspection) vs. `S4` (factive positive introspection). -/
def R77_NonTriv (F : EpistemicFrame) : Prop := ∃ w u : F.World, w ≠ u ∧ F.acc w u
def R77_Disputed (F : EpistemicFrame) : Prop := Axiom5 F
def R77_Consensus (F : EpistemicFrame) : Prop := AxiomT F ∧ Axiom4 F
def R77_ReadA (F : EpistemicFrame) : Prop := IsS5 F
def R77_ReadB (F : EpistemicFrame) : Prop := IsS4 F

/-- YM-M5-T3-0078: §227 Encyclopedic sage omniscience vs. Yangming's normative-only omniscience (`只知天理`). -/
def R78_NonTriv (m : SageKnowModel) : Prop := (∃ f, m.isHeavenlyPrinciple f) ∧ (∃ g, m.isEmpiricalDetail g)
def R78_Disputed (m : SageKnowModel) : Prop := EncyclopedicOmniscience m
def R78_Consensus (m : SageKnowModel) : Prop := NormativeOmniscience m
def R78_ReadA (m : SageKnowModel) : Prop := EncyclopedicOmniscience m
def R78_ReadB (m : SageKnowModel) : Prop := NormativeOmniscience m

/-! ## M6 (*Tianquan Four Sentences*, 2 tasks: 0079–0080) -/

/-- YM-M6-T3-0079: §315 Qian Dehong (`四有`, size-8 MCS) vs. Wang Ji (`四无`, size-7 MCS) over `YMModel`. -/
def R79_NonTriv (m : YMModel) : Prop := CoreBackground m
def R79_Disputed (m : YMModel) : Prop := switchProp m .A1_valencedYi
def R79_Consensus (m : YMModel) : Prop :=
  switchProp m .A0_noValenceTi ∧ switchProp m .A4_immediateUnity ∧
  switchProp m .A7_activeLiangzhi ∧ switchProp m .A9_unseenRealism ∧ switchProp m .A10_diffLove
def R79_ReadA (m : YMModel) : Prop := Satisfies profile_Yangming_QianDehong m
def R79_ReadB (m : YMModel) : Prop := Satisfies profile_WangJi_Siwu m

/-- YM-M6-T3-0080: §315 Yangming (`无善无恶`) vs. Donglin / Liu Zongzhou (`性善本体`, `¬A0`) over `YMModel`. -/
def R80_NonTriv (m : YMModel) : Prop := CoreBackground m
def R80_Disputed (m : YMModel) : Prop := switchProp m .A0_noValenceTi
def R80_Consensus (m : YMModel) : Prop :=
  switchProp m .A1_valencedYi ∧ switchProp m .A3_praxisNeedsValence ∧
  switchProp m .A4_immediateUnity ∧ switchProp m .A7_activeLiangzhi ∧ switchProp m .A10_diffLove
def R80_ReadA (m : YMModel) : Prop := Satisfies profile_Yangming_QianDehong m
def R80_ReadB (m : YMModel) : Prop := Satisfies profile_Donglin_GoodSubstance m

/-! ## M7 (*Pure Gold & Streets Full of Sages*, 2 tasks: 0081–0082) -/

/-- Shared sage-classification criterion signature over `Ingot`. -/
structure SageCriterion where
  qualifies : Ingot → Prop

/-- YM-M7-T3-0081: §99 Purity-only sagehood (`论成色`) vs. capacity-threshold sagehood (`论分两 ≥ 9000`). -/
def R81_NonTriv (c : SageCriterion) : Prop := ¬ c.qualifies ⟨10000, 1, by decide⟩
def R81_Disputed (c : SageCriterion) : Prop := c.qualifies ingotBoyi
def R81_Consensus (c : SageCriterion) : Prop := c.qualifies ingotYao ∧ c.qualifies ingotConfucius
def R81_ReadA (c : SageCriterion) : Prop := ∀ g, c.qualifies g ↔ g.isPureGold
def R81_ReadB (c : SageCriterion) : Prop := ∀ g, c.qualifies g ↔ (g.isPureGold ∧ g.totalMass ≥ 9000)

/-- YM-M7-T3-0082: §313 "满街都是圣人" — latent-gold potentiality reading vs. actualized-purity reading. -/
def R82_NonTriv (c : SageCriterion) : Prop := ¬ c.qualifies ⟨0, 10, by decide⟩
def R82_Disputed (c : SageCriterion) : Prop := ∀ g : Ingot, g.pureGold > 0 → c.qualifies g
def R82_Consensus (c : SageCriterion) : Prop := ∀ g : Ingot, g.isPureGold → c.qualifies g
def R82_ReadA (c : SageCriterion) : Prop := ∀ g, c.qualifies g ↔ g.pureGold > 0
def R82_ReadB (c : SageCriterion) : Prop := ∀ g, c.qualifies g ↔ g.isPureGold

/-! ## M8 (*One Body & Graded Care*, 2 tasks: 0083–0084) -/

/-- YM-M8-T3-0083: §276 Confucian graded one-body (`厚薄之序`) vs. Mohist impartial care (`兼爱`). -/
def R83_NonTriv (s : CareScheme) : Prop := s.care .stone ≥ 1
def R83_Disputed (s : CareScheme) : Prop := savesFirst s .parent .stranger
def R83_Consensus (s : CareScheme) : Prop := UniversalCare s
def R83_ReadA (s : CareScheme) : Prop := UniversalCare s ∧ SelfParentEqual s ∧ GradedTriage s
def R83_ReadB (s : CareScheme) : Prop := UniversalCare s ∧ MohistFlat s

/-- YM-M8-T3-0084: §276 Confucian self–parent equality (`无彼此厚薄`) vs. Yangist egoism (`为我`). -/
def R84_NonTriv (s : CareScheme) : Prop := s.care .parent ≥ 1
def R84_Disputed (s : CareScheme) : Prop := SelfParentEqual s
def R84_Consensus (s : CareScheme) : Prop := UniversalCare s
def R84_ReadA (s : CareScheme) : Prop := UniversalCare s ∧ SelfParentEqual s ∧ GradedTriage s
def R84_ReadB (s : CareScheme) : Prop := UniversalCare s ∧ Egoist s

end YangmingLean.Bench.T3
