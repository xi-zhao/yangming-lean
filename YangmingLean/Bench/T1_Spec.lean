/-
  YangmingLean v1.0.0 — Track 1 (`T1_DUAL_VERDICT`): Proof-Free Specification Module
  Contains ONLY target propositions `Target_01`..`Target_48` (ZERO reference proofs `ym_*`).
  Candidate stubs import THIS module so untrusted evaluation never mounts reference proofs.
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Core.Certificate
import YangmingLean.Core.Unified
import YangmingLean.Core.ModalEpistemic
import YangmingLean.Core.CultivationDynamics
import YangmingLean.Core.TranslationAudit

namespace YangmingLean.Bench.T1

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit


/-! ## Module M1: *Xin ji Li* (心即理, §3, §32, §33, §321) — Tasks 01–06 (3 pairs) -/

/-- YM-M1-T1-0001 (polarity hidden, paired with 0002): §33 `"心即性，性即理"` entails `心即理`. -/
def Target_01 : Prop :=
  ∀ m : XinXingLiModel, XinEqXing m → XingEqLi m → XinEqLi m

/-- YM-M1-T1-0002 (polarity hidden, paired with 0001): §33 `性即理` with one-way `心 ⊆ 性` does NOT entail `心即理`. -/
def Target_02 : Prop :=
  ∀ m : XinXingLiModel, XingEqLi m → (∀ e, m.isXin e → m.isXing e) → XinEqLi m

/-- YM-M1-T1-0003 (polarity hidden, paired with 0004): §321 Five Hegemons (`五伯`) under `Read_WangDao_XinJiLi`
    cannot count as truly according with Principle (`当理`) without pure mind. -/
def Target_03 : Prop :=
  ∀ (m : ActionPrincipleModel) (d : m.Deed),
    Read_WangDao_XinJiLi m → m.extConform d → ¬ m.pureMind d → ¬ m.trulyRight d

/-- YM-M1-T1-0004 (polarity hidden, paired with 0003): §321 Under externalist evaluation, selfish outward
    conformity is NOT ruled out from `trulyRight`. -/
def Target_04 : Prop :=
  ∀ (m : ActionPrincipleModel) (d : m.Deed),
    Read_ExternalConformity m → m.extConform d → ¬ m.pureMind d → ¬ m.trulyRight d

/-- YM-M1-T1-0005 (polarity hidden, paired with 0006): §3 Relational filial-piety transfer — if every
    norm grasped by unobstructed *liangzhi* is mind-grounded and `A7` holds, then some active norm
    is both mind-grounded and realized when `A4` holds. -/
def Target_05 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A4_immediateUnity →
    switchProp m .A7_activeLiangzhi →
    (∀ t n, m.liangzhi t n → m.mindGrounded n) →
    ∃ t n, m.mindGrounded n ∧ m.actsOn t n ∧ ¬ m.obscured t

/-- YM-M1-T1-0006 (polarity hidden, paired with 0005): §3 Without `A4` (unity), mind-grounded *liangzhi*
    alone does NOT guarantee action onset (`actsOn`). -/
def Target_06 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A7_activeLiangzhi →
    (∀ t n, m.liangzhi t n → m.mindGrounded n) →
    ∃ t n, m.mindGrounded n ∧ m.actsOn t n ∧ ¬ m.obscured t

/-! ## Module M2: *Flowers in the Valley* (岩中花树, §275) — Tasks 07–12 (3 pairs) -/

/-- YM-M2-T1-0007 (polarity hidden, paired with 0008): §275 Under `CoreBackground`, phenomenal clarity
    (`manifest`) requires both objective existence and attending consciousness. -/
def Target_07 : Prop :=
  ∀ (m : YMModel) (o : m.Thing),
    CoreBackground m → m.manifest o → m.existsObj o ∧ m.attended o

/-- YM-M2-T1-0008 (polarity hidden, paired with 0007): §275 Existence alone does NOT entail phenomenal
    manifestation (`颜色一时明白`) — an unattended deep-valley flower stays quiescent (`同归于寂`). -/
def Target_08 : Prop :=
  ∀ (m : YMModel) (o : m.Thing),
    CoreBackground m → m.existsObj o → m.manifest o

/-- YM-M2-T1-0009 (polarity hidden, paired with 0010): §275 Berkeleyan idealism plus accessibility of
    attended objects strictly entails epistemic correlationism. -/
def Target_09 : Prop :=
  ∀ m : FlowerModel,
    (∀ o, m.attended o → m.knowable o) →
    Read_Berkeleyan m →
    Read_Correlationist m

/-- YM-M2-T1-0010 (polarity hidden, paired with 0009): §275 Combining `Read_Correlationist` AND
    `Read_Manifestation` still does NOT force Berkeleyan `esse est percipi`. -/
def Target_10 : Prop :=
  ∀ m : FlowerModel,
    Read_Correlationist m →
    Read_Manifestation m →
    Read_Berkeleyan m

/-- YM-M2-T1-0011 (polarity hidden, paired with 0012): Cross-module `MUS-4` (M2×M4×M5) — active *liangzhi*
    (`A7`) plus exhaustive externalist *gewu* (`A8`) rules out unobserved valley-flower realism (`A9`). -/
def Target_11 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A7_activeLiangzhi →
    switchProp m .A8_exhaustiveExtGewu →
    ¬ switchProp m .A9_unseenRealism

/-- YM-M2-T1-0012 (polarity hidden, paired with 0011): Dropping exhaustive externalist *gewu* (`A8`),
    active *liangzhi* (`A7`) is fully compatible with unobserved valley flowers (`A9`). -/
def Target_12 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A7_activeLiangzhi →
    ¬ switchProp m .A9_unseenRealism

/-! ## Module M3: *Unity of Knowledge & Action* (知行合一, §5, §226) — Tasks 13–20 (4 pairs) -/

/-- YM-M3-T1-0013 (polarity hidden, paired with 0014): `MUS-3` trilemma — immediate unity (`A4`) plus
    knowledge monism (`A6`) strictly precludes unobstructed delayed knowledge (`A5`). -/
def Target_13 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A4_immediateUnity →
    switchProp m .A6_knowledgeMonism →
    ¬ switchProp m .A5_unobstructedDelay

/-- YM-M3-T1-0014 (polarity hidden, paired with 0013): Dropping knowledge monism (`A6`), Yangming's
    unity (`A4`) IS compatible with unobstructed hearsay knowledge lacking action (`A5`). -/
def Target_14 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A4_immediateUnity →
    ¬ switchProp m .A5_unobstructedDelay

/-- YM-M3-T1-0015 (polarity hidden, paired with 0016): §226 Active unobstructed *liangzhi* plus unity (`A4`)
    guarantees internal volitional action onset (`actsOn`). -/
def Target_15 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A4_immediateUnity →
    switchProp m .A7_activeLiangzhi →
    ∃ t n, m.actsOn t n

/-- YM-M3-T1-0016 (polarity hidden, paired with 0015): §226 Active *liangzhi* plus unity (`A4`) does NOT
    entail external material success (`extSuccess`) — refuting crude consequentialism. -/
def Target_16 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A4_immediateUnity →
    switchProp m .A7_activeLiangzhi →
    ∃ t n, m.extSuccess t n

/-- YM-M3-T1-0017 (polarity hidden, paired with 0018): Huang (2017) — intellectualist `knowing-that`
    unity entails skill-qualified `knowing-how` unity. -/
def Target_17 : Prop :=
  ∀ m : MoralKnowModel, Read_KnowingThat m → Read_KnowingHow m

/-- YM-M3-T1-0018 (polarity hidden, paired with 0017): Huang (2017) — `knowing-to` unity does NOT entail
    `knowing-how` unity (an agent may know-that and know-how yet lack motivational inclination). -/
def Target_18 : Prop :=
  ∀ m : MoralKnowModel, Read_KnowingTo m → Read_KnowingHow m

/-- YM-M3-T1-0019 (polarity hidden, paired with 0020): Lederman (2022) / §5 smell analogy — unblocked
    introspective acquaintance implies immediate spontaneous response (`好好色 / 恶恶臭`). -/
def Target_19 : Prop :=
  ∀ (m : IntrospectiveModel) (x : m.Item),
    SmellAnalogyLaw m → m.acquainted x → m.awareOf x → m.unblocked x → m.responds x

/-- YM-M3-T1-0020 (polarity hidden, paired with 0019): §5 Blocked-nose (`鼻塞人`) countermodel — omitting
    `unblocked` allows visible belief and acquaintance without spontaneous dislike/response. -/
def Target_20 : Prop :=
  ∀ (m : IntrospectiveModel) (x : m.Item),
    SmellAnalogyLaw m → m.believe x → m.acquainted x → m.awareOf x → m.responds x

/-! ## Module M4: *Gewu & Investigation of Bamboo* (格物致知, §1, §7, §318) — Tasks 21–26 (3 pairs) -/

/-- YM-M4-T1-0021 (polarity hidden, paired with 0022): Cross-module 4-way `MUS-5` (M2×M3×M4) — even
    WITHOUT `A7`, combining delayed knowledge (`A5`), monism (`A6`), and exhaustive *gewu* (`A8`)
    contradicts unobserved valley-flower realism (`A9`). -/
def Target_21 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A5_unobstructedDelay →
    switchProp m .A6_knowledgeMonism →
    switchProp m .A8_exhaustiveExtGewu →
    ¬ switchProp m .A9_unseenRealism

/-- YM-M4-T1-0022 (polarity hidden, paired with 0021): Dropping knowledge monism (`A6`), delayed hearsay
    (`A5`) + exhaustive *gewu* (`A8`) + unobserved flower (`A9`) stay consistent when `liangzhi` is empty! -/
def Target_22 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A5_unobstructedDelay →
    switchProp m .A8_exhaustiveExtGewu →
    ¬ switchProp m .A9_unseenRealism

/-- YM-M4-T1-0023 (polarity hidden, paired with 0024): §318 Under Zhu Xi's exhaustive *gewu* gloss,
    even one unexhausted external bamboo blocks `attainsZhi`. -/
def Target_23 : Prop :=
  ∀ m : GewuLexModel,
    Gloss_ZhuXi_Investigate m →
    (∃ o, m.externalThing o ∧ ¬ m.exhausted o) →
    ¬ m.attainsZhi

/-- YM-M4-T1-0024 (polarity hidden, paired with 0023): §318 Under Yangming's rectification *gewu* gloss,
    an unexhausted external bamboo does NOT prevent attaining `attainsZhi`. -/
def Target_24 : Prop :=
  ∀ m : GewuLexModel,
    Gloss_Yangming_Rectify m →
    (∃ o, m.externalThing o ∧ ¬ m.exhausted o) →
    ¬ m.attainsZhi

/-- YM-M4-T1-0025 (polarity hidden, paired with 0026): §1 `亲民` (reflexive symmetric kinship) is strictly
    incompatible with `新民` (strict rank-decreasing top-down renovation) on the same relation. -/
def Target_25 : Prop :=
  ∀ m : PeopleModel, Read_QinMin m → ¬ Read_XinMin m

/-- YM-M4-T1-0026 (polarity hidden, paired with 0025): §1 `Read_QinMin` (reflexive, symmetric, non-trivial)
    does NOT entail universal pairwise linkage across disconnected communities. -/
def Target_26 : Prop :=
  ∀ m : PeopleModel, Read_QinMin m → ∀ x y, m.rel x y

/-! ## Module M5: *Extension of Liangzhi* (致良知, Modal K–S5 & §227) — Tasks 27–32 (3 pairs) -/

/-- YM-M5-T1-0027 (polarity hidden, paired with 0028): `S5` frame equivalence — reflexive + Euclidean
    entails BOTH symmetric (`AxiomB`) AND transitive (`Axiom4`). -/
def Target_27 : Prop :=
  ∀ F : EpistemicFrame, IsS5 F → AxiomB F ∧ Axiom4 F

/-- YM-M5-T1-0028 (polarity hidden, paired with 0027): `S4` (reflexive + transitive) does NOT entail
    `Axiom5` (negative introspection / infallible awareness of moral blind spots). -/
def Target_28 : Prop :=
  ∀ F : EpistemicFrame, IsS4 F → Axiom5 F

/-- YM-M5-T1-0029 (polarity hidden, paired with 0030): Under `ConditionallyReflexive`, removing `siYu`
    obscuration at world `w` guarantees factivity of *liangzhi* at `w`. -/
def Target_29 : Prop :=
  ∀ (F : EpistemicFrame) (p : F.World → Prop) (w : F.World),
    ConditionallyReflexive F → ¬ F.obscured w → LBox F p w → p w

/-- YM-M5-T1-0030 (polarity hidden, paired with 0029): `ConditionallyReflexive` does NOT guarantee
    unconditional `AxiomT` (an obscured mind can hold a false apparent conviction). -/
def Target_30 : Prop :=
  ∀ F : EpistemicFrame, ConditionallyReflexive F → AxiomT F

/-- YM-M5-T1-0031 (polarity hidden, paired with 0032): Dynamic `致良知` purification of any transitive
    epistemic frame yields a full `S4` frame (factive + positively introspective). -/
def Target_31 : Prop :=
  ∀ F : EpistemicFrame, Transitive F → IsS4 (purify F)

/-- YM-M5-T1-0032 (polarity hidden, paired with 0031): Purifying a transitive frame does NOT force
    `Axiom5` (negative introspection). -/
def Target_32 : Prop :=
  ∀ F : EpistemicFrame, Transitive F → Axiom5 (purify F)

/-! ## Module M6: *Tianquan Four Sentences* (天泉证道, §101, §315) — Tasks 33–38 (3 pairs) -/

/-- YM-M6-T1-0033 (polarity hidden, paired with 0034): `MUS-1` (§315 flat reading) — `A0` (no valence in `Ti`)
    and `A1` (both good & evil in `Yi`) rule out flat collapse `A2` (`Yi ⊆ Ti`). -/
def Target_33 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A0_noValenceTi →
    switchProp m .A1_valencedYi →
    ¬ switchProp m .A2_flatTiYi

/-- YM-M6-T1-0034 (polarity hidden, paired with 0033): Donglin / Liu Zongzhou escape — dropping `A0`
    makes valenced intention (`A1`) consistent with flat `Ti = Yi` (`A2`). -/
def Target_34 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A1_valencedYi →
    ¬ switchProp m .A2_flatTiYi

/-- YM-M6-T1-0035 (polarity hidden, paired with 0036): Cross-module 5-way `MUS-2` (Donglin critique of
    radical Wang Ji *Siwu*) — `A0 ∧ A2 ∧ A4 ∧ A7` forces rejection of valence-requiring praxis (`A3`). -/
def Target_35 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A0_noValenceTi →
    switchProp m .A2_flatTiYi →
    switchProp m .A4_immediateUnity →
    switchProp m .A7_activeLiangzhi →
    ¬ switchProp m .A3_praxisNeedsValence

/-- YM-M6-T1-0036 (polarity hidden, paired with 0035): Dropping immediate unity (`A4`) breaks `MUS-2` —
    `A0 ∧ A2 ∧ A7 ∧ A3` is jointly consistent! -/
def Target_36 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A0_noValenceTi →
    switchProp m .A2_flatTiYi →
    switchProp m .A7_activeLiangzhi →
    ¬ switchProp m .A3_praxisNeedsValence

/-- YM-M6-T1-0037 (polarity hidden, paired with 0038): §315 *Siyou* (`四有`) universal convergence —
    every initial habit burden eventually reaches and stays at purity under `stepSiyou`. -/
def Target_37 : Prop :=
  ∀ s : LearnerState, ∃ T : Nat, ∀ t : Nat, t ≥ T → isPure (iterStep stepSiyou t s)

/-- YM-M6-T1-0038 (polarity hidden, paired with 0037): §315 Naive *Siwu* (`四无`) stall — does NOT
    converge for arbitrary initial habit-laden states (`s.habit > 0`). -/
def Target_38 : Prop :=
  ∀ s : LearnerState, ∃ T : Nat, isPure (iterStep stepSiwu T s)

/-! ## Module M7: *Pure Gold Analogy* (精金喻, §99, §313) — Tasks 39–44 (3 pairs) -/

/-- YM-M7-T1-0039 (polarity hidden, paired with 0040): §99 Mixing two pure-gold ingots preserves purity
    and exact purity-ratio equality. -/
def Target_39 : Prop :=
  ∀ a b : Ingot, a.isPureGold → b.isPureGold → (a.mix b).isPureGold ∧ a.purityEq (a.mix b)

/-- YM-M7-T1-0040 (polarity hidden, paired with 0039): §99 Equal purity (`成色`) does NOT entail equal
    weight (`分两`) — Yao (10,000 *yi*) vs. Boyi (4,500 *yi*). -/
def Target_40 : Prop :=
  ∀ a b : Ingot, a.purityEq b → a.totalMass = b.totalMass

/-- YM-M7-T1-0041 (polarity hidden, paired with 0042): §99 Mediantry inequality — alloy mixing always
    stays between the lower and upper component purities. -/
def Target_41 : Prop :=
  ∀ a b : Ingot, a.purityLe b → a.purityLe (a.mix b) ∧ (a.mix b).purityLe b

/-- YM-M7-T1-0042 (polarity hidden, paired with 0041): §99 Mixing a pure ingot with an arbitrary ingot
    does NOT guarantee pure gold (any copper/lead impurity contaminates the mixture). -/
def Target_42 : Prop :=
  ∀ a b : Ingot, a.isPureGold → (a.mix b).isPureGold

/-- YM-M7-T1-0043 (polarity hidden, paired with 0044): §99 One round of fire-refining (`烈火锻炼`) strictly
    raises the exact purity ratio of any gold-bearing impure ingot. -/
def Target_43 : Prop :=
  ∀ (a : Ingot) (hg : a.pureGold > 0), a.impurity > 0 → a.purityLt (a.refineOnce hg)

/-- YM-M7-T1-0044 (polarity hidden, paired with 0043): §99 Refining does NOT conserve total mass
    (burning off slag strictly decreases `totalMass`). -/
def Target_44 : Prop :=
  ∀ (a : Ingot) (hg : a.pureGold > 0), a.impurity > 0 → (a.refineOnce hg).totalMass = a.totalMass

/-! ## Module M8: *One Body & Graded Care* (一体之仁 / 厚薄, §276, *Daxuewen*) — Tasks 45–48 (2 pairs) -/

/-- YM-M8-T1-0045 (polarity hidden, paired with 0046): §276 + *Daxuewen* — any universal positive care
    scheme honoring the 5-tier strict hierarchy forces `care .parent ≥ 5`. -/
def Target_45 : Prop :=
  ∀ s : CareScheme, UniversalCare s → GradedTriage s → s.care .parent ≥ 5

/-- YM-M8-T1-0046 (polarity hidden, paired with 0045): §276 Universal care + graded triage does NOT
    entail Yangist egoism (`care .self > care .parent`). -/
def Target_46 : Prop :=
  ∀ s : CareScheme, UniversalCare s → GradedTriage s → Egoist s

/-- YM-M8-T1-0047 (polarity hidden, paired with 0048): `MUS-6` — under `CoreBackground` (universal
    connectedness + closeness pair), strict differential love (`A10`) refutes Mohist equality (`A11`). -/
def Target_47 : Prop :=
  ∀ m : YMModel,
    CoreBackground m →
    switchProp m .A10_diffLove →
    ¬ switchProp m .A11_impartialSym

/-- YM-M8-T1-0048 (polarity hidden, paired with 0047): §276 Universal positive care ("万物一体，同是爱的")
    does NOT entail Mohist flat impartiality (`兼爱无差等`). -/
def Target_48 : Prop :=
  ∀ s : CareScheme, UniversalCare s → MohistFlat s

end YangmingLean.Bench.T1
