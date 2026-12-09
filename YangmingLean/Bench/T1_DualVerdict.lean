/-
  YangmingLean v1.0.0 — Track 1 (`T1_DUAL_VERDICT`): 48 Certified Dual-Polarity Reference Proofs
  24 PROVABLE + 24 REFUTABLE (exact 50/50 split), organized as 24 minimal-contrast pairs.
  Uses computational `Verdict : Type` (blocking `Classical.em` trivialization!).
  Held separate from `T1_Spec.lean` so candidate evaluation environments never import this module.
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Bench.T1_Spec

namespace YangmingLean.Bench.T1

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit


/-! ## Module M1: *Xin ji Li* (心即理, §3, §32, §33, §321) — Tasks 01–06 (3 pairs) -/

/-- YM-M1-T1-0001 (PROVABLE, paired with 0002): §33 `"心即性，性即理"` entails `心即理`. -/
def ym_m1_t1_0001 : Verdict Target_01 :=
  .provable fun m h1 h2 => xin_ji_li_from_xing m h1 h2

/-- YM-M1-T1-0002 (REFUTABLE, paired with 0001): §33 `性即理` with one-way `心 ⊆ 性` does NOT entail `心即理`. -/
def ym_m1_t1_0002 : Verdict Target_02 :=
  .refutable fun hAll => by
    rcases xing_ji_li_alone_insufficient with ⟨m, hXL, hSub, hNot⟩
    exact hNot (hAll m hXL hSub)

/-- YM-M1-T1-0003 (PROVABLE, paired with 0004): §321 Five Hegemons (`五伯`) under `Read_WangDao_XinJiLi`
    cannot count as truly according with Principle (`当理`) without pure mind. -/
def ym_m1_t1_0003 : Verdict Target_03 :=
  .provable five_hegemons_separation.1

/-- YM-M1-T1-0004 (REFUTABLE, paired with 0003): §321 Under externalist evaluation, selfish outward
    conformity is NOT ruled out from `trulyRight`. -/
def ym_m1_t1_0004 : Verdict Target_04 :=
  .refutable fun hAll => by
    rcases five_hegemons_separation.2 with ⟨m, d, hExt, hConf, hImp, hRight⟩
    exact hAll m d hExt hConf hImp hRight

/-- YM-M1-T1-0005 (PROVABLE, paired with 0006): §3 Relational filial-piety transfer — if every
    norm grasped by unobstructed *liangzhi* is mind-grounded and `A7` holds, then some active norm
    is both mind-grounded and realized when `A4` holds. -/
def ym_m1_t1_0005 : Verdict Target_05 :=
  .provable fun m _ h4 h7 hG => by
    rcases h7 with ⟨t, n, hLZ, hUn⟩
    exact ⟨t, n, hG t n hLZ, h4 t n hLZ hUn, hUn⟩

/-- YM-M1-T1-0006 (REFUTABLE, paired with 0005): §3 Without `A4` (unity), mind-grounded *liangzhi*
    alone does NOT guarantee action onset (`actsOn`). -/
def ym_m1_t1_0006 : Verdict Target_06 :=
  .refutable fun hAll => by
    let c : Config := cfgOfList [.A7_activeLiangzhi]
    let m := canonicalModel c
    have hBg : CoreBackground m := canonicalModel_bg c
    have h7 : switchProp m .A7_activeLiangzhi := ⟨0, .innate, Or.inl ⟨rfl, rfl, by decide⟩, id⟩
    have hG : ∀ t n, m.liangzhi t n → m.mindGrounded n := fun _ _ _ => trivial
    rcases hAll m hBg h7 hG with ⟨_, _, _, hAct, _⟩
    simp [m, canonicalModel, c, cfgOfList] at hAct

/-! ## Module M2: *Flowers in the Valley* (岩中花树, §275) — Tasks 07–12 (3 pairs) -/

/-- YM-M2-T1-0007 (PROVABLE, paired with 0008): §275 Under `CoreBackground`, phenomenal clarity
    (`manifest`) requires both objective existence and attending consciousness. -/
def ym_m2_t1_0007 : Verdict Target_07 :=
  .provable fun _ o hBg hMan => hBg.manifestNeedsAttend o hMan

/-- YM-M2-T1-0008 (REFUTABLE, paired with 0007): §275 Existence alone does NOT entail phenomenal
    manifestation (`颜色一时明白`) — an unattended deep-valley flower stays quiescent (`同归于寂`). -/
def ym_m2_t1_0008 : Verdict Target_08 :=
  .refutable fun hAll => by
    let m := canonicalModel profile_Yangming_QianDehong
    have hM := hAll m .grassFlower (canonicalModel_bg _) trivial
    simp [m, canonicalModel] at hM

/-- YM-M2-T1-0009 (PROVABLE, paired with 0010): §275 Berkeleyan idealism plus accessibility of
    attended objects strictly entails epistemic correlationism. -/
def ym_m2_t1_0009 : Verdict Target_09 :=
  .provable flower_three_way_hierarchy.1

/-- YM-M2-T1-0010 (REFUTABLE, paired with 0009): §275 Combining `Read_Correlationist` AND
    `Read_Manifestation` still does NOT force Berkeleyan `esse est percipi`. -/
def ym_m2_t1_0010 : Verdict Target_10 :=
  .refutable fun hAll => by
    rcases flower_three_way_hierarchy.2.1 with ⟨m, hC, hM, hNotB⟩
    exact hNotB (hAll m hC hM)

/-- YM-M2-T1-0011 (PROVABLE, paired with 0012): Cross-module `MUS-4` (M2×M4×M5) — active *liangzhi*
    (`A7`) plus exhaustive externalist *gewu* (`A8`) rules out unobserved valley-flower realism (`A9`). -/
def ym_m2_t1_0011 : Verdict Target_11 :=
  .provable fun m hBg h7 h8 h9 => unsat_mus4 m hBg h7 h8 h9

/-- YM-M2-T1-0012 (REFUTABLE, paired with 0011): Dropping exhaustive externalist *gewu* (`A8`),
    active *liangzhi* (`A7`) is fully compatible with unobserved valley flowers (`A9`). -/
def ym_m2_t1_0012 : Verdict Target_12 :=
  .refutable fun hAll => by
    have hCon : Consistent profile_Yangming_QianDehong := consistent_of_musFree _ (by decide)
    rcases hCon with ⟨m, hBg, hSat⟩
    exact hAll m hBg (hSat .A7_activeLiangzhi (by decide)) (hSat .A9_unseenRealism (by decide))

/-! ## Module M3: *Unity of Knowledge & Action* (知行合一, §5, §226) — Tasks 13–20 (4 pairs) -/

/-- YM-M3-T1-0013 (PROVABLE, paired with 0014): `MUS-3` trilemma — immediate unity (`A4`) plus
    knowledge monism (`A6`) strictly precludes unobstructed delayed knowledge (`A5`). -/
def ym_m3_t1_0013 : Verdict Target_13 :=
  .provable fun m hBg h4 h6 h5 => unsat_mus3 m hBg h4 h5 h6

/-- YM-M3-T1-0014 (REFUTABLE, paired with 0013): Dropping knowledge monism (`A6`), Yangming's
    unity (`A4`) IS compatible with unobstructed hearsay knowledge lacking action (`A5`). -/
def ym_m3_t1_0014 : Verdict Target_14 :=
  .refutable fun hAll => by
    rcases consistent_of_musFree profile_Yangming_QianDehong (by decide) with ⟨m, hBg, hSat⟩
    exact hAll m hBg (hSat .A4_immediateUnity (by decide)) (hSat .A5_unobstructedDelay (by decide))

/-- YM-M3-T1-0015 (PROVABLE, paired with 0016): §226 Active unobstructed *liangzhi* plus unity (`A4`)
    guarantees internal volitional action onset (`actsOn`). -/
def ym_m3_t1_0015 : Verdict Target_15 :=
  .provable fun m _ h4 h7 => by
    rcases h7 with ⟨t, n, hLZ, hUn⟩
    exact ⟨t, n, h4 t n hLZ hUn⟩

/-- YM-M3-T1-0016 (REFUTABLE, paired with 0015): §226 Active *liangzhi* plus unity (`A4`) does NOT
    entail external material success (`extSuccess`) — refuting crude consequentialism. -/
def ym_m3_t1_0016 : Verdict Target_16 :=
  .refutable fun hAll => by
    let m := canonicalModel profile_Yangming_QianDehong
    have hBg := canonicalModel_bg profile_Yangming_QianDehong
    have h4 : switchProp m .A4_immediateUnity := by
      intro t n hLZ _
      rcases hLZ with ⟨ht, hn, h7⟩ | ⟨_, _, _, h6⟩
      · exact ⟨ht, hn, h7, by decide⟩
      · simp [profile_Yangming_QianDehong, cfgOfList] at h6
    have h7 : switchProp m .A7_activeLiangzhi := ⟨0, .innate, Or.inl ⟨rfl, rfl, by decide⟩, id⟩
    rcases hAll m hBg h4 h7 with ⟨_, _, hSucc⟩
    exact hSucc

/-- YM-M3-T1-0017 (PROVABLE, paired with 0018): Huang (2017) — intellectualist `knowing-that`
    unity entails skill-qualified `knowing-how` unity. -/
def ym_m3_t1_0017 : Verdict Target_17 :=
  .provable huang2017_three_way_separation.1

/-- YM-M3-T1-0018 (REFUTABLE, paired with 0017): Huang (2017) — `knowing-to` unity does NOT entail
    `knowing-how` unity (an agent may know-that and know-how yet lack motivational inclination). -/
def ym_m3_t1_0018 : Verdict Target_18 :=
  .refutable fun hAll => by
    rcases huang2017_three_way_separation.2.2 with ⟨m, hTo, hNotHow⟩
    exact hNotHow (hAll m hTo)

/-- YM-M3-T1-0019 (PROVABLE, paired with 0020): Lederman (2022) / §5 smell analogy — unblocked
    introspective acquaintance implies immediate spontaneous response (`好好色 / 恶恶臭`). -/
def ym_m3_t1_0019 : Verdict Target_19 :=
  .provable fun _ x hLaw hA hW hU => hLaw x ⟨hA, hW, hU⟩

/-- YM-M3-T1-0020 (REFUTABLE, paired with 0019): §5 Blocked-nose (`鼻塞人`) countermodel — omitting
    `unblocked` allows visible belief and acquaintance without spontaneous dislike/response. -/
def ym_m3_t1_0020 : Verdict Target_20 :=
  .refutable fun hAll => by
    let m : IntrospectiveModel := {
      Item := Unit, believe := fun _ => True, acquainted := fun _ => True,
      awareOf := fun _ => True, unblocked := fun _ => False, responds := fun _ => False
    }
    exact hAll m () (fun _ ⟨_, _, hu⟩ => hu) trivial trivial trivial

/-! ## Module M4: *Gewu & Investigation of Bamboo* (格物致知, §1, §7, §318) — Tasks 21–26 (3 pairs) -/

/-- YM-M4-T1-0021 (PROVABLE, paired with 0022): Cross-module 4-way `MUS-5` (M2×M3×M4) — even
    WITHOUT `A7`, combining delayed knowledge (`A5`), monism (`A6`), and exhaustive *gewu* (`A8`)
    contradicts unobserved valley-flower realism (`A9`). -/
def ym_m4_t1_0021 : Verdict Target_21 :=
  .provable fun m hBg h5 h6 h8 h9 => unsat_mus5 m hBg h5 h6 h8 h9

/-- YM-M4-T1-0022 (REFUTABLE, paired with 0021): Dropping knowledge monism (`A6`), delayed hearsay
    (`A5`) + exhaustive *gewu* (`A8`) + unobserved flower (`A9`) stay consistent when `liangzhi` is empty! -/
def ym_m4_t1_0022 : Verdict Target_22 :=
  .refutable fun hAll => by
    let c := cfgOfList [.A5_unobstructedDelay, .A8_exhaustiveExtGewu, .A9_unseenRealism]
    rcases consistent_of_musFree c (by decide) with ⟨m, hBg, hSat⟩
    exact hAll m hBg
      (hSat .A5_unobstructedDelay (by decide))
      (hSat .A8_exhaustiveExtGewu (by decide))
      (hSat .A9_unseenRealism (by decide))

/-- YM-M4-T1-0023 (PROVABLE, paired with 0024): §318 Under Zhu Xi's exhaustive *gewu* gloss,
    even one unexhausted external bamboo blocks `attainsZhi`. -/
def ym_m4_t1_0023 : Verdict Target_23 :=
  .provable fun _ hZ ⟨o, hExt, hNotEx⟩ hAtt => hNotEx (hZ hAtt o hExt)

/-- YM-M4-T1-0024 (REFUTABLE, paired with 0023): §318 Under Yangming's rectification *gewu* gloss,
    an unexhausted external bamboo does NOT prevent attaining `attainsZhi`. -/
def ym_m4_t1_0024 : Verdict Target_24 :=
  .refutable fun hAll => by
    let m : GewuLexModel := {
      Thing := Unit, Intention := Unit,
      externalThing := fun _ => True, exhausted := fun _ => False,
      engaged := fun _ => True, rectified := fun _ => True,
      hasAffair := fun _ _ => True, attainsZhi := True
    }
    exact hAll m ⟨fun _ _ => trivial, fun _ => trivial⟩ ⟨(), trivial, id⟩ trivial

/-- YM-M4-T1-0025 (PROVABLE, paired with 0026): §1 `亲民` (reflexive symmetric kinship) is strictly
    incompatible with `新民` (strict rank-decreasing top-down renovation) on the same relation. -/
def ym_m4_t1_0025 : Verdict Target_25 :=
  .provable fun m hQ hX => qinmin_xinmin_incompatible m ⟨hQ, hX⟩

/-- YM-M4-T1-0026 (REFUTABLE, paired with 0025): §1 `Read_QinMin` (reflexive, symmetric, non-trivial)
    does NOT entail universal pairwise linkage across disconnected communities. -/
def ym_m4_t1_0026 : Verdict Target_26 :=
  .refutable fun hAll => by
    -- 3-person world: w0 ~ w1 connected, w2 isolated
    let m : PeopleModel := {
      Person := W3
      rel := fun x y => x = y ∨ (x = .w0 ∧ y = .w1) ∨ (x = .w1 ∧ y = .w0)
      rank := fun _ => 0
    }
    have hQ : Read_QinMin m := by
      refine ⟨fun _ => Or.inl rfl, ?_, ⟨.w0, .w1, by decide, Or.inr (Or.inl ⟨rfl, rfl⟩)⟩⟩
      intro x y hxy
      cases x <;> cases y <;> simp [m] at hxy ⊢
    have h02 := hAll m hQ .w0 .w2
    simp [m] at h02

/-! ## Module M5: *Extension of Liangzhi* (致良知, Modal K–S5 & §227) — Tasks 27–32 (3 pairs) -/

/-- YM-M5-T1-0027 (PROVABLE, paired with 0028): `S5` frame equivalence — reflexive + Euclidean
    entails BOTH symmetric (`AxiomB`) AND transitive (`Axiom4`). -/
def ym_m5_t1_0027 : Verdict Target_27 :=
  .provable fun F h =>
    ⟨axiomB_of_symmetric F (symmetric_of_refl_eucl F h.1 h.2),
     (axiom4_iff_transitive F).mpr (transitive_of_refl_eucl F h.1 h.2)⟩

/-- YM-M5-T1-0028 (REFUTABLE, paired with 0027): `S4` (reflexive + transitive) does NOT entail
    `Axiom5` (negative introspection / infallible awareness of moral blind spots). -/
def ym_m5_t1_0028 : Verdict Target_28 :=
  .refutable fun hAll => by
    rcases s4_does_not_entail_axiom5 with ⟨F, hT, h4, hNot5⟩
    exact hNot5 (hAll F ⟨(axiomT_iff_reflexive F).mp hT, (axiom4_iff_transitive F).mp h4⟩)

/-- YM-M5-T1-0029 (PROVABLE, paired with 0030): Under `ConditionallyReflexive`, removing `siYu`
    obscuration at world `w` guarantees factivity of *liangzhi* at `w`. -/
def ym_m5_t1_0029 : Verdict Target_29 :=
  .provable fun F p w hCR hC hL => liangzhi_veridical_when_unobscured F hCR p w hC hL

/-- YM-M5-T1-0030 (REFUTABLE, paired with 0029): `ConditionallyReflexive` does NOT guarantee
    unconditional `AxiomT` (an obscured mind can hold a false apparent conviction). -/
def ym_m5_t1_0030 : Verdict Target_30 :=
  .refutable fun hAll => by
    rcases obscured_factivity_failure with ⟨F, hCR, hNotT⟩
    exact hNotT (hAll F hCR)

/-- YM-M5-T1-0031 (PROVABLE, paired with 0032): Dynamic `致良知` purification of any transitive
    epistemic frame yields a full `S4` frame (factive + positively introspective). -/
def ym_m5_t1_0031 : Verdict Target_31 :=
  .provable fun F hTr => ⟨fun _ => Or.inl rfl, purify_preserves_transitivity F hTr⟩

/-- YM-M5-T1-0032 (REFUTABLE, paired with 0031): Purifying a transitive frame does NOT force
    `Axiom5` (negative introspection). -/
def ym_m5_t1_0032 : Verdict Target_32 :=
  .refutable fun hAll => by
    rcases purify_preserves_s4_without_forcing_s5 with ⟨F, hTr, _, _, hNot5⟩
    exact hNot5 (hAll F hTr)

/-! ## Module M6: *Tianquan Four Sentences* (天泉证道, §101, §315) — Tasks 33–38 (3 pairs) -/

/-- YM-M6-T1-0033 (PROVABLE, paired with 0034): `MUS-1` (§315 flat reading) — `A0` (no valence in `Ti`)
    and `A1` (both good & evil in `Yi`) rule out flat collapse `A2` (`Yi ⊆ Ti`). -/
def ym_m6_t1_0033 : Verdict Target_33 :=
  .provable fun m hBg h0 h1 h2 => unsat_mus1 m hBg h0 h1 h2

/-- YM-M6-T1-0034 (REFUTABLE, paired with 0033): Donglin / Liu Zongzhou escape — dropping `A0`
    makes valenced intention (`A1`) consistent with flat `Ti = Yi` (`A2`). -/
def ym_m6_t1_0034 : Verdict Target_34 :=
  .refutable fun hAll => by
    rcases consistent_of_musFree profile_Donglin_GoodSubstance (by decide) with ⟨m, hBg, hSat⟩
    exact hAll m hBg (hSat .A1_valencedYi (by decide)) (hSat .A2_flatTiYi (by decide))

/-- YM-M6-T1-0035 (PROVABLE, paired with 0036): Cross-module 5-way `MUS-2` (Donglin critique of
    radical Wang Ji *Siwu*) — `A0 ∧ A2 ∧ A4 ∧ A7` forces rejection of valence-requiring praxis (`A3`). -/
def ym_m6_t1_0035 : Verdict Target_35 :=
  .provable fun m hBg h0 h2 h4 h7 h3 => unsat_mus2 m hBg h0 h2 h3 h4 h7

/-- YM-M6-T1-0036 (REFUTABLE, paired with 0035): Dropping immediate unity (`A4`) breaks `MUS-2` —
    `A0 ∧ A2 ∧ A7 ∧ A3` is jointly consistent! -/
def ym_m6_t1_0036 : Verdict Target_36 :=
  .refutable fun hAll => by
    let c := cfgOfList [.A0_noValenceTi, .A2_flatTiYi, .A7_activeLiangzhi, .A3_praxisNeedsValence]
    rcases consistent_of_musFree c (by decide) with ⟨m, hBg, hSat⟩
    exact hAll m hBg
      (hSat .A0_noValenceTi (by decide))
      (hSat .A2_flatTiYi (by decide))
      (hSat .A7_activeLiangzhi (by decide))
      (hSat .A3_praxisNeedsValence (by decide))

/-- YM-M6-T1-0037 (PROVABLE, paired with 0038): §315 *Siyou* (`四有`) universal convergence —
    every initial habit burden eventually reaches and stays at purity under `stepSiyou`. -/
def ym_m6_t1_0037 : Verdict Target_37 :=
  .provable fun s => ⟨s.habit, siyou_universally_converges s⟩

/-- YM-M6-T1-0038 (REFUTABLE, paired with 0037): §315 Naive *Siwu* (`四无`) stall — does NOT
    converge for arbitrary initial habit-laden states (`s.habit > 0`). -/
def ym_m6_t1_0038 : Verdict Target_38 :=
  .refutable fun hAll => by
    rcases hAll ⟨1⟩ with ⟨T, hP⟩
    exact siwu_stalls_on_impure ⟨1⟩ Nat.zero_lt_one T hP

/-! ## Module M7: *Pure Gold Analogy* (精金喻, §99, §313) — Tasks 39–44 (3 pairs) -/

/-- YM-M7-T1-0039 (PROVABLE, paired with 0040): §99 Mixing two pure-gold ingots preserves purity
    and exact purity-ratio equality. -/
def ym_m7_t1_0039 : Verdict Target_39 :=
  .provable fun a b ha hb => by
    have hm := (mix_pureGold_preserves a b ha hb).1
    exact ⟨hm, pureGold_all_equal_purity a (a.mix b) ha hm⟩

/-- YM-M7-T1-0040 (REFUTABLE, paired with 0039): §99 Equal purity (`成色`) does NOT entail equal
    weight (`分两`) — Yao (10,000 *yi*) vs. Boyi (4,500 *yi*). -/
def ym_m7_t1_0040 : Verdict Target_40 :=
  .refutable fun hAll => by
    have hEq := hAll ingotYao ingotBoyi (pureGold_all_equal_purity _ _ rfl rfl)
    simp [ingotYao, ingotBoyi, Ingot.totalMass] at hEq

/-- YM-M7-T1-0041 (PROVABLE, paired with 0042): §99 Mediantry inequality — alloy mixing always
    stays between the lower and upper component purities. -/
def ym_m7_t1_0041 : Verdict Target_41 :=
  .provable mix_between_purities

/-- YM-M7-T1-0042 (REFUTABLE, paired with 0041): §99 Mixing a pure ingot with an arbitrary ingot
    does NOT guarantee pure gold (any copper/lead impurity contaminates the mixture). -/
def ym_m7_t1_0042 : Verdict Target_42 :=
  .refutable fun hAll => by
    let imp : Ingot := ⟨10, 1, by decide⟩
    have hP := hAll ingotYao imp rfl
    simp [Ingot.mix, Ingot.isPureGold, ingotYao, imp] at hP

/-- YM-M7-T1-0043 (PROVABLE, paired with 0044): §99 One round of fire-refining (`烈火锻炼`) strictly
    raises the exact purity ratio of any gold-bearing impure ingot. -/
def ym_m7_t1_0043 : Verdict Target_43 :=
  .provable fun a hg hi => (refineOnce_strictly_raises_purity a hg hi).1

/-- YM-M7-T1-0044 (REFUTABLE, paired with 0043): §99 Refining does NOT conserve total mass
    (burning off slag strictly decreases `totalMass`). -/
def ym_m7_t1_0044 : Verdict Target_44 :=
  .refutable fun hAll => by
    let imp : Ingot := ⟨10, 2, by decide⟩
    have hEq := hAll imp (by decide) (by decide)
    simp [Ingot.refineOnce, Ingot.totalMass, imp] at hEq

/-! ## Module M8: *One Body & Graded Care* (一体之仁 / 厚薄, §276, *Daxuewen*) — Tasks 45–48 (2 pairs) -/

/-- YM-M8-T1-0045 (PROVABLE, paired with 0046): §276 + *Daxuewen* — any universal positive care
    scheme honoring the 5-tier strict hierarchy forces `care .parent ≥ 5`. -/
def ym_m8_t1_0045 : Verdict Target_45 :=
  .provable graded_triage_min_parent_rank

/-- YM-M8-T1-0046 (REFUTABLE, paired with 0045): §276 Universal care + graded triage does NOT
    entail Yangist egoism (`care .self > care .parent`). -/
def ym_m8_t1_0046 : Verdict Target_46 :=
  .refutable fun hAll => by
    have hE := hAll schemeYangming
      three_way_ethical_separation.1.1
      three_way_ethical_separation.1.2.2
    exact three_way_ethical_separation.2.2.1 schemeYangming three_way_ethical_separation.1.2.1 hE

/-- YM-M8-T1-0047 (PROVABLE, paired with 0048): `MUS-6` — under `CoreBackground` (universal
    connectedness + closeness pair), strict differential love (`A10`) refutes Mohist equality (`A11`). -/
def ym_m8_t1_0047 : Verdict Target_47 :=
  .provable fun m hBg h10 h11 => unsat_mus6 m hBg h10 h11

/-- YM-M8-T1-0048 (REFUTABLE, paired with 0047): §276 Universal positive care ("万物一体，同是爱的")
    does NOT entail Mohist flat impartiality (`兼爱无差等`). -/
def ym_m8_t1_0048 : Verdict Target_48 :=
  .refutable fun hAll =>
    three_way_ethical_separation.2.1 schemeYangming
      three_way_ethical_separation.1.2.2
      (hAll schemeYangming three_way_ethical_separation.1.1)

end YangmingLean.Bench.T1
